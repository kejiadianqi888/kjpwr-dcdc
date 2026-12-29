# -*- coding: utf-8 -*-
"""按 content/images.json 下载图片/样册到 img/ 与 assets/；记录 URL 指纹，URL 变化时强制重新下载"""
import hashlib, json, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = json.loads((ROOT / "content" / "images.json").read_text(encoding="utf-8"))
STAMP = ROOT / "img" / ".urls.json"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36"}


def target(name):
    return (ROOT / "assets" / name) if name.endswith(".pdf") else (ROOT / "img" / name)


def main():
    seen = json.loads(STAMP.read_text(encoding="utf-8")) if STAMP.exists() else {}
    ok = fail = skip = 0
    for name, url in MAP.items():
        dst = target(name)
        dst.parent.mkdir(parents=True, exist_ok=True)
        sig = hashlib.md5(url.encode()).hexdigest()
        if dst.exists() and dst.stat().st_size > 5000 and seen.get(name) == sig:
            skip += 1
            continue
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            if len(data) < 5000 or data[:15].lower().startswith(b"<!doctype") or data[:5] == b"<html":
                raise ValueError("bad payload %d bytes" % len(data))
            dst.write_bytes(data)
            seen[name] = sig
            ok += 1
            print("OK", name, len(data))
        except Exception as e:  # noqa
            fail += 1
            print("FAIL", name, repr(e)[:160])
    STAMP.write_text(json.dumps(seen, ensure_ascii=False, indent=0), encoding="utf-8")
    print("done ok=%d skip=%d fail=%d" % (ok, skip, fail))
    if fail:
        sys.exit(1)


if __name__ == "__main__":
    main()
