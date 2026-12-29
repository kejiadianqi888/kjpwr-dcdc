#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""图片加速构建步骤：为 img/ 下每张图生成多尺寸 WebP 变体到 img/opt/，并写出 manifest.json。

build.py 读取 manifest.json 输出 <picture> + srcset + width/height + 懒加载，
使移动端只下载约 1/4 体积的图片，首屏之外的图片延迟加载。
用法：python3 scripts/optimize_images.py [--only-missing]
"""
import json
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:  # 未安装 Pillow 时跳过，站点自动回退到原始 JPG/PNG
    print("Pillow not installed, skip image optimization")
    sys.exit(0)

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "img"
OUT = SRC / "opt"
WIDTHS = (480, 960, 1440)
QUALITY_PHOTO = 74   # 照片/机柜实拍
QUALITY_QR = 92      # 二维码/logo 类，保清晰
MAX_WIDTH = 1600

only_missing = "--only-missing" in sys.argv


def variants_for(im, is_png):
    w0, h0 = im.size
    ws = sorted({min(w, w0) for w in WIDTHS} | {min(w0, MAX_WIDTH)})
    return ws


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {}
    src_bytes = out_bytes_first = 0
    total_opt_bytes = 0
    for f in sorted(SRC.iterdir()):
        if f.suffix.lower() not in (".jpg", ".jpeg", ".png") or not f.is_file():
            continue
        try:
            im = Image.open(f)
        except Exception as e:
            print("skip", f.name, e)
            continue
        w0, h0 = im.size
        ws = variants_for(im, f.suffix.lower() == ".png")
        variants = []
        for w in ws:
            name = f"{f.stem}-{w}.webp"
            outp = OUT / name
            if only_missing and outp.exists():
                variants.append([w, name, outp.stat().st_size])
                continue
            img = im if w == w0 else im.resize((w, max(1, round(h0 * w / w0))), Image.LANCZOS)
            if img.mode in ("RGBA", "LA", "P"):
                q = QUALITY_QR if f.suffix.lower() == ".png" else QUALITY_PHOTO
                img.convert("RGBA").save(outp, "WEBP", quality=q, method=6, exact=True)
            else:
                img.convert("RGB").save(outp, "WEBP", quality=QUALITY_PHOTO, method=6)
            variants.append([w, name, outp.stat().st_size])
        manifest[f.name] = {"w": w0, "h": h0, "v": variants}
        src_bytes += f.stat().st_size
        out_bytes_first += variants[-1][2]
        total_opt_bytes += sum(v[2] for v in variants)
        print(f"{f.name:26s} {w0}x{h0} {f.stat().st_size//1024:4d}KB -> {variants[-1][2]//1024:3d}KB (orig width webp), {len(variants)} sizes")
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"optimized {len(manifest)} images: src {src_bytes//1024}KB, webp(max) {out_bytes_first//1024}KB, all variants {total_opt_bytes//1024}KB")
    print(f"manifest: {OUT / 'manifest.json'}")


if __name__ == "__main__":
    main()