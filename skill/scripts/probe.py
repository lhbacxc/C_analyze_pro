# -*- coding: utf-8 -*-
"""只读下钻探查：列目录构成、多层展开，或找大文件。用于「神秘大目录」归属判断。

用法:
    python probe.py <目录1> [<目录2> ...] [--depth 2] [--min-mb 200] [--admin]
    python probe.py FILES:<根目录> [--min-gb 1.5]      # 列出该根下的超大文件
    python probe.py <目录> --admin                     # 提权后再探（读得到系统目录）

--depth 2 表示展开两层（默认 1 层）。agent 排查不明大目录时建议直接用 2 层，
一眼看清「哪一层在吃空间」，不要停在第一层就下结论。
"""
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scan import dir_size  # noqa: E402
import winutil  # noqa: E402

GB = 1024 ** 3
REPARSE = 0x400


def _entries(root):
    try:
        return list(os.scandir(root))
    except OSError as ex:
        print("%s[denied] %s (%s)" % ("", root, ex))
        return []


def _children(root, minsz):
    out = []
    for e in _entries(root):
        try:
            st = e.stat(follow_symlinks=False)
        except OSError:
            continue
        attrs = getattr(st, "st_file_attributes", 0)
        try:
            is_dir = e.is_dir(follow_symlinks=False)
        except OSError:
            is_dir = False
        if attrs & REPARSE:
            if is_dir:
                out.append({"n": e.name, "p": e.path, "s": 0, "k": "reparse"})
            continue
        if is_dir:
            s, denied = dir_size(e.path)
            out.append({"n": e.name, "p": e.path, "s": s, "k": "dir", "d": denied})
        else:
            out.append({"n": e.name, "p": e.path, "s": st.st_size, "k": "file"})
    out = [x for x in out if x["s"] >= minsz or x["k"] == "reparse"]
    out.sort(key=lambda x: -x["s"])
    return out


def tree(root, minsz, depth):
    if not os.path.isdir(root):
        print("\n[missing] %s" % root)
        return

    def walk(path, level, prefix):
        kids = _children(path, minsz)
        for r in kids:
            tag = r["k"]
            if r["k"] == "reparse":
                print("%s%7s  [junction] %s" % (prefix, "-", r["n"]))
                continue
            denied = ("  (无权限 %d 项)" % r["d"]) if r.get("d") else ""
            print("%s%7.2f GB  [%s] %s%s" % (prefix, r["s"] / GB, tag, r["n"], denied))
            if r["k"] == "dir" and level < depth:
                walk(r["p"], level + 1, prefix + "    ")

    print("\n=== %s (depth=%d, >%.0f MB) ===" % (root, depth, minsz / 1024 / 1024))
    walk(root, 1, "  ")


def big_files(root, minsz, limit=30):
    print("\n=== 大文件 (>%.1f GB): %s ===" % (minsz / GB, root))
    found = []
    for dp, dns, fns in os.walk(root):
        for f in fns:
            p = os.path.join(dp, f)
            try:
                st = os.stat(p, follow_symlinks=False)
            except OSError:
                continue
            if getattr(st, "st_file_attributes", 0) & REPARSE:
                continue
            if st.st_size >= minsz:
                found.append((st.st_size, p))
    found.sort(reverse=True)
    for s, p in found[:limit]:
        print("  %7.2f GB  %s" % (s / GB, p))
    if not found:
        print("  （无）")


def main():
    winutil.init_stdio()
    args = sys.argv[1:]

    def take(flag, conv=float, default=None):
        if flag in args:
            i = args.index(flag)
            if i + 1 < len(args):
                v = conv(args[i + 1])
                del args[i:i + 2]
                return v
        return default

    minsz = int(take("--min-mb", float, 30) * 1024 * 1024)
    depth = int(take("--depth", int, 1))
    min_gb_files = take("--min-gb", float, 1.5)
    want_admin = "--admin" in args
    user_no_admin = "--no-admin" in args
    args = [a for a in args if a not in ("--admin", "--no-admin")]

    if want_admin and not user_no_admin:
        target = next((a for a in args if not a.startswith("-")), "probe")
        rc = winutil.ensure_admin(os.path.abspath(__file__),
                                  sys.argv[1:],
                                  log=os.path.abspath("sa_probe_%s.log"
                                                      % os.path.basename(target.replace("FILES:", ""))
                                                      .replace("\\", "_").replace(":", "")[:20]),
                                  label="下钻探查")
        if rc is not None:
            return rc
    elif user_no_admin:
        print("[admin] 用户指定普通权限：跳过提权。", flush=True)
    else:
        print("[hint] 未指定权限：默认应按管理员跑（--admin）；本次为普通权限。", flush=True)

    if not args:
        print(__doc__)
        return 2
    print("管理员权限：%s" % ("是" if winutil.is_admin() else "否（系统目录可能读不到）"))
    for t in args:
        if t.startswith("FILES:"):
            big_files(t[6:], min_gb_files * GB)
        else:
            tree(t, minsz, depth)
    return 0


if __name__ == "__main__":
    sys.exit(main())
