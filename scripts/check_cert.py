#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTTPS 证书自动巡检脚本（供 .github/workflows/cert-check.yml 调用）。

说明：
- dcdc.kjpwr.com 的 Let's Encrypt 证书由 GitHub Pages 自动签发与续期（到期前约 30 天自动重签），无需手工续签；
- 本脚本每天检查线上真实证书剩余天数与 Pages 证书状态，异常时尝试通过 Pages build 触发重校验，
  仍异常则在本仓库开/更新 cert-alert Issue，由 GitHub 邮件通知；恢复后自动关闭 Issue。
- 注意：GITHUB_TOKEN 无权调用 PUT /pages 修改 https_enforced（会返回 403 Resource not accessible by integration），
  因此强制 HTTPS 需在仓库 Settings → Pages 中勾选 Enforce HTTPS；若被关闭，本脚本会开 Issue 提醒。
"""
import json
import os
import socket
import ssl
import sys
import time
import traceback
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


def request_pages_build(debug):
    """尝试请求一次 Pages 构建以触发证书重校验；无权限时仅记录，不抛错。"""
    st, d = gh("POST", f"/repos/{REPO}/pages/builds", {})
    msg = f"POST /pages/builds -> {st} {str(d)[:200]}"
    print(msg, flush=True)
    debug.append(msg)
    return st in (200, 201, 204)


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
            st2, _ = gh("POST", f"/repos/{REPO}/issues/{x['number']}/comments", {"body": "自动巡检已恢复：证书有效且强制 HTTPS 开启，关闭告警。"})
            st3, _ = gh("PATCH", f"/repos/{REPO}/issues/{x['number']}", {"state": "closed", "state_reason": "completed"})
            print(f"close issue #{x['number']} comment={st2} patch={st3}")


def main():
    report = []
    debug = []
    days, not_after, san = cert_days_left()
    print(f"[1] 实时证书到期: {not_after}，剩余 {days} 天，SAN={san}")
    san_ok = any(v == HOST for _, v in san)
    days_ok = days >= ALERT_DAYS
    if not days_ok:
        report.append(f"- 实时证书剩余仅 {days} 天（到期 {not_after}）")
    if not san_ok:
        report.append(f"- 证书不包含 {HOST}: {san}")

    ps = pages_state()
    print("[2] Pages 状态:", json.dumps(ps, ensure_ascii=False))
    cname_ok = ps.get("cname") == HOST
    cert_ok = ps.get("cert_state") == "approved"
    if not cname_ok:
        report.append(f"- Pages cname 异常：{ps.get('cname')}")
    if not cert_ok:
        report.append(f"- Pages 证书状态异常：{ps.get('cert_state')}")

    if not (days_ok and san_ok and cname_ok and cert_ok):
        print("[3] 检测到证书异常或临近到期，尝试请求 Pages 构建以触发重校验…")
        request_pages_build(debug)
        for i in range(8):
            time.sleep(15)
            ps = pages_state()
            print(f"    poll#{i + 1}: cert_state={ps.get('cert_state')} https_enforced={ps.get('https_enforced')}")
            if ps.get("cert_state") == "approved" and days_ok and san_ok and cname_ok:
                cert_ok = True
                break

    enforced_ok = bool(ps.get("https_enforced"))
    if not enforced_ok:
        report.append("- Pages 未开启强制 HTTPS（https_enforced=false），请在仓库 Settings → Pages 勾选 Enforce HTTPS（GET/PUT Pages 需网页登录，GITHUB_TOKEN 无修改权限）")

    if days_ok and san_ok and cname_ok and cert_ok and enforced_ok:
        print("CERT_OK: 证书有效且已强制 HTTPS")
        close_issue_if_any()
        return 0

    if cert_ok and days_ok and san_ok and cname_ok:
        summary = "证书已签发（剩余 %d 天），但强制 HTTPS 未开启" % days
    else:
        summary = "证书剩余 %d 天，状态异常" % days
    body = (
        f"自动巡检发现 {HOST} 的 HTTPS 状态异常：\n\n"
        + "\n".join(report)
        + f"\n\n- Pages 状态：`{json.dumps(ps, ensure_ascii=False)}`\n"
        + f"- 实时证书到期：{not_after}（剩余 {days} 天）\n"
        + f"- 检查时间(UTC)：{datetime.now(timezone.utc).isoformat()}\n\n"
        + ("API 调试：\n```\n" + "\n".join(debug) + "\n```\n\n" if debug else "")
        + "处理建议：GitHub Pages 对自定义域证书会自动续期（到期前约 30 天重签）；若长期异常，请检查西部数码 DNS 中 `dcdc` 的 CNAME 是否仍指向 `kejiadianqi888.github.io`，并在仓库 Settings → Pages 确认域名与 Enforce HTTPS。\n"
    )
    upsert_issue(f"[cert-alert] {HOST} HTTPS 巡检异常（{summary}）", body)
    print("CERT_ALERT: 已开/更新 Issue 告警")
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception:
        tb = traceback.format_exc()
        print(tb)
        try:
            upsert_issue(f"[cert-alert] {HOST} 证书巡检脚本异常", "巡检脚本未捕获异常：\n```\n" + tb + "\n```\n")
        except Exception as e2:
            print("failed to report traceback:", e2)
        sys.exit(1)
