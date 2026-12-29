#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTTPS 证书自动巡检与自愈脚本（供 .github/workflows/cert-check.yml 调用）。

流程：
1. 连接 https://dcdc.kjpwr.com 读取真实证书，计算剩余有效天数；
2. 调用 GitHub Pages API 检查 cname / https_enforced / https_certificate 状态；
3. 发现证书未批准、剩余 < 15 天或未强制 HTTPS 时：
   - 证书未批准/临近到期：重新 PUT Pages 自定义域以触发 GitHub 重新校验证书；
   - 轮询等待证书变为 approved，然后开启 https_enforced；
4. 若仍异常，则在仓库开/更新 Issue 告警（标签 cert-alert），由 GitHub 邮件通知。

说明：GitHub Pages 对自定义域名的 Let's Encrypt 证书本身由 GitHub 自动续期（到期前约 30 天自动重签），
本脚本只做巡检、补触发和告警，不手工续签。
"""
import json
import os
import socket
import ssl
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

HOST = "dcdc.kjpwr.com"
ALERT_DAYS = 15
API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
REPO = os.environ.get("GITHUB_REPOSITORY", "kejiadianqi888/kjpwr-dcdc")


def gh(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(
        API + path, data=data, method=method,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "kjpwr-dcdc-cert-check/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as r:
            body = r.read().decode("utf-8", "replace")
            return r.status, (json.loads(body) if body.strip() else {})
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try:
            body = json.loads(body)
        except Exception:
            pass
        return e.code, body


def cert_days_left():
    ctx = ssl.create_default_context()
    with socket.create_connection((HOST, 443), timeout=20) as raw:
        with ctx.wrap_socket(raw, server_hostname=HOST) as s:
            cert = s.getpeercert()
    not_after = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    days = (not_after - datetime.now(timezone.utc)).days
    return days, not_after.isoformat(), cert.get("subjectAltName", [])


def pages_state():
    st, d = gh("GET", f"/repos/{REPO}/pages")
    if st != 200 or not isinstance(d, dict):
        return {"http": st, "error": d}
    c = d.get("https_certificate") or {}
    return {
        "http": st,
        "cname": d.get("cname"),
        "https_enforced": d.get("https_enforced"),
        "cert_state": c.get("state"),
        "cert_domains": c.get("domains") or [],
        "build_type": d.get("build_type"),
    }


def put_pages(attempts, debug):
    """依次尝试多种 PUT payload，返回是否成功。"""
    for label, payload in attempts:
        st, d = gh("PUT", f"/repos/{REPO}/pages", payload)
        msg = f"PUT pages({label}) -> {st} {str(d)[:240]}"
        print(msg, flush=True)
        debug.append(msg)
        if st in (200, 204):
            return True
    return False


def trigger_revalidate(debug):
    return put_pages([
        ("revalidate:cname+build_type", {"cname": HOST, "build_type": "workflow"}),
        ("revalidate:cname", {"cname": HOST}),
    ], debug)


def enable_enforced(debug):
    return put_pages([
        ("https_enforced:minimal", {"https_enforced": True}),
        ("https_enforced:cname", {"cname": HOST, "https_enforced": True}),
        ("https_enforced:cname+build_type", {"cname": HOST, "https_enforced": True, "build_type": "workflow"}),
    ], debug)


def upsert_issue(title, body):
    st, d = gh("GET", f"/repos/{REPO}/issues?state=open&labels=cert-alert&per_page=5")
    if st == 200 and isinstance(d, list) and d:
        num = d[0]["number"]
        st2, _ = gh("POST", f"/repos/{REPO}/issues/{num}/comments", {"body": body})
        print(f"issue #{num} comment -> {st2}")
        return
    st2, d2 = gh("POST", f"/repos/{REPO}/issues", {"title": title, "body": body, "labels": ["cert-alert"]})
    print(f"create issue -> {st2} {str(d2)[:120]}")


def close_issue_if_any():
    st, d = gh("GET", f"/repos/{REPO}/issues?state=open&labels=cert-alert&per_page=5")
    if st == 200 and isinstance(d, list):
        for x in d:
            st2, _ = gh("POST", f"/repos/{REPO}/issues/{x['number']}/comments", {"body": "✅ 自动巡检已恢复：证书有效且强制 HTTPS 开启，关闭告警。"})
            st3, _ = gh("PATCH", f"/repos/{REPO}/issues/{x['number']}", {"state": "closed", "state_reason": "completed"})
            print(f"close issue #{x['number']} comment={st2} patch={st3}")


def main():
    ok = True
    report = []
    debug = []
    days, not_after, san = cert_days_left()
    print(f"[1] 实时证书到期: {not_after}，剩余 {days} 天，SAN={san}")
    if days < ALERT_DAYS:
        ok = False
        report.append(f"- 实时证书剩余仅 {days} 天（到期 {not_after}）")
    if not any(v == HOST for _, v in san):
        ok = False
        report.append(f"- 证书不包含 {HOST}: {san}")

    ps = pages_state()
    print("[2] Pages 状态:", json.dumps(ps, ensure_ascii=False))
    if ps.get("cname") != HOST:
        ok = False
        report.append(f"- Pages cname 异常：{ps.get('cname')}")
    if ps.get("cert_state") != "approved":
        ok = False
        report.append(f"- Pages 证书状态异常：{ps.get('cert_state')}")

    need_revalidate = (not ok)
    need_enforce = (not ps.get("https_enforced"))

    if need_revalidate:
        print("[3a] 证书未批准或临近到期，尝试触发 GitHub Pages 重新校验…")
        trigger_revalidate(debug)
        approved = False
        for i in range(12):  # 最多等 3 分钟
            time.sleep(15)
            ps2 = pages_state()
            print(f"    poll#{i + 1}: cert_state={ps2.get('cert_state')} https_enforced={ps2.get('https_enforced')}")
            if ps2.get("cert_state") == "approved":
                approved = True
                break
        if not approved:
            ok = False
            report.append("- 触发重新校验后 3 分钟内证书仍未 approved（GitHub 侧签发可能排队，可稍后重试）")
        else:
            ok = True if days >= ALERT_DAYS and any(v == HOST for _, v in san) else False

    if ok and need_enforce:
        print("[3b] 证书已批准但未强制 HTTPS，尝试开启 https_enforced…")
        enable_enforced(debug)
        time.sleep(5)
        ps3 = pages_state()
        print("[4] 触发后状态:", json.dumps(ps3, ensure_ascii=False))
        if not ps3.get("https_enforced"):
            ok = False
            report.append(f"- 证书已 approved 但 https_enforced 开启失败：{ps3}")

    if ok:
        print("CERT_OK: 证书有效，HTTPS 强制开启")
        close_issue_if_any()
        return 0

    body = (
        f"自动巡检发现 {HOST} 的 HTTPS 证书状态异常：\n\n"
        + "\n".join(report)
        + f"\n\n- Pages 状态：`{json.dumps(ps, ensure_ascii=False)}`\n"
        + f"- 实时证书到期：{not_after}（剩余 {days} 天）\n"
        + f"- 检查时间(UTC)：{datetime.now(timezone.utc).isoformat()}\n\n"
        + "API 调试：\n```\n" + "\n".join(debug) + "\n```\n\n"
        + "GitHub Pages 对自定义域证书会自动续期，通常下次巡检前恢复；若持续异常，请检查西部数码 DNS 中 `dcdc` 的 CNAME 是否仍指向 `kejiadianqi888.github.io`。\n"
    )
    upsert_issue(f"[cert-alert] {HOST} HTTPS 证书巡检异常（剩余 {days} 天）", body)
    print("CERT_ALERT: 已开/更新 Issue 告警")
    return 1


if __name__ == "__main__":
    sys.exit(main())
