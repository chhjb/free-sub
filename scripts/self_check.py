#!/usr/bin/env python3
"""输出完整性自检（Actions 跑完后执行）。"""
import json
import os
import sys

OUT = "output"
REQUIRED = [
    "status.json",
    "clash.yaml",
    "clash-top.yaml",
    "v2ray.txt",
    "v2ray-top.txt",
    "singbox.json",
    "links.txt",
]
OPTIONAL = [
    "clash-verified.yaml",
    "v2ray-verified.txt",
    "clash-asia.yaml",
    "v2ray-asia.txt",
    "source_reputation.json",
]


def main():
    errors = []
    warns = []
    for fn in REQUIRED:
        path = os.path.join(OUT, fn)
        if not os.path.exists(path):
            errors.append(f"缺少 {fn}")
            continue
        sz = os.path.getsize(path)
        if sz < 50:
            errors.append(f"{fn} 过小 ({sz}B)")
    for fn in OPTIONAL:
        path = os.path.join(OUT, fn)
        if not os.path.exists(path):
            warns.append(f"可选缺失 {fn}")
        elif os.path.getsize(path) < 30:
            warns.append(f"{fn} 过小")

    status_path = os.path.join(OUT, "status.json")
    if os.path.exists(status_path):
        try:
            s = json.load(open(status_path, encoding="utf-8"))
            u = int(s.get("unique") or 0)
            if u < 5:
                errors.append(f"unique 过少: {u}")
            print(f"[status] unique={u} residential={s.get('residential')} updated={s.get('updated')}")
            feeds = s.get("feeds") or {}
            for k in ("clash_top", "clash_verified", "v2ray_top"):
                if k not in feeds:
                    warns.append(f"status.feeds 无 {k}")
        except Exception as e:
            errors.append(f"status.json 解析失败: {e}")

    # clash yaml 粗检
    for fn in ("clash.yaml", "clash-top.yaml"):
        path = os.path.join(OUT, fn)
        if os.path.exists(path):
            text = open(path, encoding="utf-8", errors="ignore").read(2000)
            if "proxies:" not in text:
                errors.append(f"{fn} 无 proxies:")

    for w in warns:
        print("[WARN]", w)
    if errors:
        for e in errors:
            print("[ERR]", e)
        sys.exit(1)
    print("[OK] self_check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
