# -*- coding: utf-8 -*-
"""固定角度截图（精确视口版）。

坑：Edge headless 的窗口有最小宽度（实测窗口 390 时实际视口 468），
直接 --window-size 拍窄屏会得到「被裁切的大视口」。所以窄视口改用
「外层大窗口 + 指定宽度 iframe + 品红边框定位后裁剪」，保证媒体查询按目标宽度生效。

用法：python shots.py v5_studio.html v5c
"""
import os
import subprocess
import sys

from PIL import Image

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "shots")

# (文件名, 宽, 高, hash)
ANGLES = [
    ("1-overview-1512", 1512, 950, ""),
    ("2-item-1512", 1512, 950, "#2"),
    ("3-wide-1920", 1920, 1080, ""),
    ("4-tablet-834", 834, 1112, ""),
    ("5-mobile-390", 390, 844, ""),
]

WRAP = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{margin:0;padding:0;background:#ffffff}
#f{width:%dpx;height:%dpx;border:2px solid #ff00ff;box-sizing:content-box}
iframe{display:block;width:%dpx;height:%dpx;border:0}
</style></head><body><div id="f"><iframe src="%s"></iframe></div></body></html>"""


def _edge(args):
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars"] + args,
                   capture_output=True)


def _crop_magenta(png, w, h, dst):
    im = Image.open(png).convert("RGB")
    px = im.load()
    W, H = im.size
    xs, ys = [], []
    step = 1
    for y in range(0, H, step):
        for x in range(0, W, step):
            r, g, b = px[x, y]
            if r > 200 and g < 90 and b > 200:
                xs.append(x)
                ys.append(y)
    if not xs:
        im.save(dst)
        return False
    box = (min(xs) + 2, min(ys) + 2, max(xs) - 1, max(ys) - 1)
    im.crop(box).resize((w, h), Image.LANCZOS).save(dst)
    return True


def main():
    html = sys.argv[1]
    prefix = sys.argv[2] if len(sys.argv) > 2 else "shot"
    os.makedirs(OUT, exist_ok=True)
    base = "file:///" + os.path.join(HERE, "out", html).replace("\\", "/")

    for name, w, h, hsh in ANGLES:
        dst = os.path.join(OUT, "%s-%s.png" % (prefix, name))
        if w >= 1000:
            _edge(["--window-size=%d,%d" % (w, h), "--screenshot=" + dst, base + hsh])
            print("%-32s direct  %s" % (os.path.basename(dst), os.path.exists(dst)))
            continue
        wrap_path = os.path.join(HERE, "out", "_wrap.html")
        open(wrap_path, "w", encoding="utf-8").write(WRAP % (w, h, w, h, base + hsh))
        tmp = os.path.join(HERE, "out", "_tmp.png")
        ow = 1512
        oh = max(1000, h + 60)
        _edge(["--window-size=%d,%d" % (ow, oh), "--screenshot=" + tmp,
               "file:///" + wrap_path.replace("\\", "/")])
        ok = _crop_magenta(tmp, w, h, dst)
        print("%-32s iframe  %s" % (os.path.basename(dst), ok))
    for f in ("_wrap.html", "_tmp.png"):
        p = os.path.join(HERE, "out", f)
        if os.path.exists(p):
            os.remove(p)


if __name__ == "__main__":
    main()
