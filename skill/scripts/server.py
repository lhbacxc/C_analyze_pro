# -*- coding: utf-8 -*-
"""报告服务：127.0.0.1 + 随机端口 + token，提供移入回收站 / 直接删除 / 打开位置。

用法:
    python server.py analysis.json                       # 起服务并打开浏览器
    python server.py analysis.json --port 52300          # 固定端口
    python server.py analysis.json --export report.html  # 同时导出「可点按钮」的本地副本
    python server.py analysis.json --admin               # 以管理员身份起服务（系统目录也能处理）
    python server.py analysis.json --no-browser          # 不自动开浏览器（脚本/测试用）

安全模型（三套白名单，权限从严到宽）:
  rm    仅允许绿灯 trash_paths
  trash 允许绿灯 + 黄灯 trash_paths
  open  允许上述全部 + 黄灯 path + 红灯 app_paths
路径必须 realpath 命中白名单，且满足其一：位于 $HOME 内，或（服务以管理员身份运行时）
不在系统禁区里。另校验 token 与 Host。

本地静态副本（--export）会把 helper 地址与 token 写进 HTML：file:// 页面因此也能调用
本服务，按钮才可点；服务没起时页面会明确提示原因。
"""
import json
import os
import random
import secrets
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui import build_html  # noqa: E402
import winutil  # noqa: E402

HOME = os.path.realpath(os.environ.get("USERPROFILE", os.path.expanduser("~")))
ANALYSIS = {}
TOKEN = secrets.token_urlsafe(18)
WL_RM, WL_TRASH, WL_OPEN = [], [], []
ELEVATED = False

# 系统禁区：即使以管理员运行、即使写进了白名单，也不允许删除
DENY_PREFIX = [
    "c:\\windows", "c:\\program files", "c:\\program files (x86)",
    "c:\\programdata\\microsoft\\windows", "c:\\$recycle.bin",
    "c:\\system volume information", "c:\\recovery", "c:\\users\\all users",
    "c:\\users\\default", "c:\\perflogs",
]
DENY_EXACT = ["c:\\", "c:\\windows", "c:\\users", "c:\\programdata",
              "c:\\program files", "c:\\program files (x86)"]
# 唯一的系统目录例外：Windows 更新下载缓存（等价于「磁盘清理 → Windows 更新清理」）
ALLOW_EXCEPT = ["c:\\windows\\softwaredistribution\\download"]


def _norm(p):
    try:
        return os.path.realpath(os.path.abspath(p))
    except Exception:
        return None


def _inside_home(p):
    return p and (p == HOME or p.lower().startswith(HOME.lower() + os.sep))


def _dangerous(p):
    """盘根、系统目录、层级过浅的路径一律拒绝写操作。"""
    low = p.lower().rstrip("\\")
    if low in DENY_EXACT:
        return True
    if len(low) <= 3:                      # C:
        return True
    for ok_path in ALLOW_EXCEPT:
        if low == ok_path or low.startswith(ok_path + "\\"):
            return low.count("\\") < 3
    for d in DENY_PREFIX:
        if low == d or low.startswith(d + "\\"):
            return True
    return low.count("\\") < 3             # 至少 C:\a\b 这一层以下


def build_whitelists(a):
    rm, trash, op = [], [], []

    def add(lst, p):
        if isinstance(p, str) and p:
            lst.append(p)

    for key in ("green", "yellow"):
        for it in (a.get("tiers") or {}).get(key) or []:
            for p in it.get("trash_paths") or []:
                add(trash, p)
                if key == "green":
                    add(rm, p)
            if key == "yellow":
                add(op, it.get("open_path") or it.get("path"))
            else:
                add(op, it.get("path"))
            for p in it.get("paths") or []:
                add(op, p)
    for it in (a.get("tiers") or {}).get("red") or []:
        for p in it.get("app_paths") or []:
            add(op, p)
        add(op, it.get("path"))
    return rm, trash, op


def allowed_write(paths, wl):
    """写操作（rm/trash）：必须命中白名单 + $HOME 内或管理员 + 不在系统禁区。"""
    ok = []
    norms = [_norm(x) for x in wl if x]
    for p in paths or []:
        rp = _norm(p)
        if not rp:
            continue
        hit = any(rp == w or rp.lower().startswith(w.lower() + os.sep) for w in norms if w)
        if not hit:
            continue
        if _dangerous(rp):
            continue
        if not _inside_home(rp) and not ELEVATED:
            continue
        ok.append(rp)
    return ok


def allowed_open(paths, wl):
    """打开位置：只读操作，命中白名单且存在即可（系统目录也允许定位查看）。"""
    ok = []
    norms = [_norm(x) for x in wl if x]
    for p in paths or []:
        rp = _norm(p)
        if not rp or not os.path.exists(rp):
            continue
        if any(rp == w or rp.lower().startswith(w.lower() + os.sep) for w in norms if w):
            ok.append(rp)
    return ok


def size_of(paths):
    total = 0
    for p in paths:
        try:
            if os.path.isdir(p):
                for root, dirs, files in os.walk(p):
                    for f in files:
                        try:
                            total += os.path.getsize(os.path.join(root, f))
                        except OSError:
                            pass
            else:
                total += os.path.getsize(p)
        except OSError:
            pass
    return total


def fmt(n):
    for u in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024 or u == "TB":
            return "%.1f %s" % (n, u)
        n /= 1024.0


def trash_windows(paths):
    """SHFileOperationW + FOF_ALLOWUNDO → 移入回收站。"""
    import ctypes
    from ctypes import wintypes

    class SHFILEOPSTRUCTW(ctypes.Structure):
        _fields_ = [("hwnd", wintypes.HWND), ("wFunc", wintypes.UINT),
                    ("pFrom", wintypes.LPCWSTR), ("pTo", wintypes.LPCWSTR),
                    ("fFlags", ctypes.c_uint16), ("fAnyOperationsAborted", wintypes.BOOL),
                    ("hNameMappings", ctypes.c_void_p), ("lpszProgressTitle", wintypes.LPCWSTR)]

    FO_DELETE, FOF_ALLOWUNDO, FOF_NOCONFIRMATION = 3, 0x0040, 0x0010
    FOF_SILENT, FOF_NOERRORUI = 0x0004, 0x0400
    src = "\0".join(paths) + "\0\0"
    op = SHFILEOPSTRUCTW(0, FO_DELETE, src, None,
                         FOF_ALLOWUNDO | FOF_NOCONFIRMATION | FOF_SILENT | FOF_NOERRORUI,
                         False, None, None)
    rc = ctypes.windll.shell32.SHFileOperationW(ctypes.byref(op))
    if rc != 0:
        raise OSError("SHFileOperationW 返回 %d" % rc)


def rm_path(p):
    if os.path.isdir(p) and not os.path.islink(p):
        shutil.rmtree(p)
    else:
        os.remove(p)


class Handler(BaseHTTPRequestHandler):
    server_version = "storage-analyzer"

    def log_message(self, *args):
        pass

    # ---------------------------------------------------------- 基础
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "content-type, x-token")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Private-Network", "true")

    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self._cors()
        self.end_headers()
        self.wfile.write(body)

    def _host_ok(self):
        h = (self.headers.get("Host") or "").split(":")[0]
        return h in ("127.0.0.1", "localhost")

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.send_header("Content-Length", "0")
        self.end_headers()

    # ---------------------------------------------------------- GET
    def do_GET(self):
        if not self._host_ok():
            return self._json(403, {"ok": False, "error": "bad host"})
        path = self.path.split("?")[0]
        if path == "/api/status":
            return self._json(200, {"ok": True, "live": True, "elevated": ELEVATED,
                                    "user": os.environ.get("USERNAME", "")})
        if path not in ("/", "/index.html"):
            return self._json(404, {"ok": False, "error": "not found"})
        body = build_html(ANALYSIS, TOKEN).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    # ---------------------------------------------------------- POST
    def do_POST(self):
        if not self._host_ok():
            return self._json(403, {"ok": False, "error": "bad host"})
        if self.headers.get("X-Token") != TOKEN:
            return self._json(403, {"ok": False, "error": "token 无效（报告与服务不是同一次运行），"
                                                       "请刷新页面或重新导出本地副本"})
        try:
            n = int(self.headers.get("Content-Length") or 0)
            data = json.loads(self.rfile.read(n) or b"{}")
        except Exception:
            return self._json(400, {"ok": False, "error": "bad json"})
        paths = data.get("paths") or []
        if isinstance(paths, str):
            paths = [paths]
        ep = self.path.split("?")[0]

        if ep == "/api/trash":
            ok = allowed_write(paths, WL_TRASH)
            if not ok:
                return self._json(403, {"ok": False, "error": "路径不在允许清单内（或位于系统禁区）"})
            sz = size_of(ok)
            try:
                trash_windows(ok)
            except Exception as ex:
                return self._json(500, {"ok": False, "error": str(ex)})
            return self._json(200, {"ok": True, "count": len(ok), "freed": fmt(sz)})

        if ep == "/api/rm":
            ok = allowed_write(paths, WL_RM)
            if not ok:
                return self._json(403, {"ok": False, "error": "路径不在允许清单内（仅绿灯缓存可直删）"})
            sz = size_of(ok)
            errs = []
            for p in ok:
                try:
                    rm_path(p)
                except Exception as ex:
                    errs.append("%s: %s" % (p, ex))
            if errs and len(errs) == len(ok):
                return self._json(500, {"ok": False, "error": errs[0]})
            return self._json(200, {"ok": True, "count": len(ok) - len(errs), "freed": fmt(sz),
                                    "warn": errs[:2]})

        if ep == "/api/open":
            ok = allowed_open(paths, WL_OPEN)
            if not ok:
                return self._json(403, {"ok": False,
                                        "error": "路径不在清单内或已不存在（可能已删）"})
            p = ok[0]
            try:
                if os.path.isdir(p):
                    subprocess.Popen(["explorer", p])
                else:
                    subprocess.Popen(["explorer", "/select,", p])
            except Exception as ex:
                return self._json(500, {"ok": False, "error": str(ex)})
            return self._json(200, {"ok": True})

        return self._json(404, {"ok": False, "error": "not found"})


# -------------------------------------------------------------- 启动流程
def alive(url):
    try:
        with urllib.request.urlopen(url.rstrip("/") + "/api/status", timeout=0.8) as r:
            return r.status == 200
    except Exception:
        return False


def export_static(path, url):
    try:
        html = build_html(ANALYSIS, TOKEN, helper=url.rstrip("/"))
        d = os.path.dirname(os.path.abspath(path))
        if d and not os.path.isdir(d):
            os.makedirs(d, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print("本地副本（按钮可点）: %s" % os.path.abspath(path), flush=True)
        return True
    except Exception as ex:
        print("导出本地副本失败: %s" % ex, flush=True)
        return False


def write_launcher(folder, analysis_name, server_path, report_name="report.html"):
    """生成双击即可重新拉起报告的 .cmd（内容全为 ASCII，避免控制台乱码）。"""
    py = sys.executable
    cmd = """@echo off
chcp 65001 >nul
title Storage Report - close this window to stop
cd /d "%~dp0"
set "PY={py}"
if not exist "%PY%" set "PY=python"
"%PY%" "{srv}" "%~dp0{ana}" --export "%~dp0{rep}"
if errorlevel 1 (
  echo.
  echo [ERROR] report service failed to start. See messages above.
  pause
)
""".format(py=py, srv=server_path, ana=analysis_name, rep=report_name)
    name = "启动报告.cmd"
    p = os.path.join(folder, name)
    with open(p, "w", encoding="utf-8", newline="\r\n") as f:
        f.write(cmd)
    return p


def main():
    global ANALYSIS, WL_RM, WL_TRASH, WL_OPEN, ELEVATED, TOKEN
    winutil.init_stdio()
    args = sys.argv[1:]
    flags = {"--admin": False, "--new": False, "--no-browser": False, "--no-admin": False}
    for k in flags:
        if k in args:
            flags[k] = True
            args.remove(k)
    port = 0
    if "--port" in args:
        i = args.index("--port")
        port = int(args[i + 1])
        del args[i:i + 2]
    export = ""
    if "--export" in args:
        i = args.index("--export")
        export = args[i + 1]
        del args[i:i + 2]
    if not args:
        print("usage: python server.py analysis.json [--port N] [--export report.html] "
              "[--admin|--no-admin] [--no-browser] [--new]")
        return 2
    analysis_path = os.path.abspath(args[0])
    folder = os.path.dirname(analysis_path)
    url_file = os.path.join(folder, "server_url.txt")
    helper_file = os.path.join(folder, "helper.json")
    with open(analysis_path, encoding="utf-8") as f:
        ANALYSIS = json.load(f)

    # 已有实例：直接复用，避免重复起服务
    if not flags["--new"]:
        try:
            with open(url_file, encoding="utf-8") as f:
                old = f.read().strip()
        except Exception:
            old = ""
        if old and alive(old):
            print("报告服务已在运行: %s" % old, flush=True)
            if export:
                # 复用实例时必须沿用它的 token，否则本地副本的按钮会被拒
                try:
                    with open(helper_file, encoding="utf-8") as f:
                        TOKEN = json.load(f).get("token") or ""
                except Exception:
                    TOKEN = ""
                if TOKEN:
                    export_static(export, old)
                else:
                    print("提示：没找到上次的 token，无法导出可点按钮的副本。"
                          "请先停掉旧服务再运行一次。", flush=True)
            if not flags["--no-browser"]:
                webbrowser.open(old)
            return 0

    # 提权：服务以管理员运行时，系统目录（ProgramData、Windows\\SoftwareDistribution 等）
    # 的清理按钮才真正生效。用户明确要普通权限时加 --no-admin。
    if flags["--admin"] and not flags["--no-admin"] and not winutil.is_admin():
        print("[admin] 正在申请管理员权限（UAC）…", flush=True)
        child = [a for a in sys.argv[1:] if a != "--admin"]
        launched, _, err = winutil.elevate(os.path.abspath(__file__), child, wait=False,
                                          cwd=folder)
        if launched:
            # 等子进程把 server_url.txt 写出来，父进程才能回显地址
            for _ in range(60):
                time.sleep(0.5)
                try:
                    with open(url_file, encoding="utf-8") as f:
                        u = f.read().strip()
                except Exception:
                    continue
                if u and alive(u):
                    print("报告服务（管理员）已启动: %s" % u, flush=True)
                    return 0
            print("已请求提权启动，但未在 30 秒内探到服务；请查看新开的控制台窗口。", flush=True)
            return 0
        print("[admin] 提权失败，改为普通权限运行：%s" % err, flush=True)

    ELEVATED = winutil.is_admin()
    WL_RM, WL_TRASH, WL_OPEN = build_whitelists(ANALYSIS)

    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    real_port = srv.server_address[1]
    url = "http://127.0.0.1:%d/" % real_port
    try:
        with open(url_file, "w", encoding="utf-8") as f:
            f.write(url)
        # 供 --export / 复用实例时取回 token（仅本机文件，与导出的副本同信任级别）
        with open(os.path.join(folder, "helper.json"), "w", encoding="utf-8") as f:
            json.dump({"url": url, "token": TOKEN, "elevated": ELEVATED,
                       "generated_at": ANALYSIS.get("generated_at", "")},
                      f, ensure_ascii=False, indent=1)
    except Exception:
        pass
    print("报告地址: %s" % url, flush=True)
    print("权限: %s ｜ 直删白名单 %d 项 / 移回收站白名单 %d 项 / 打开白名单 %d 项"
          % ("管理员" if ELEVATED else "普通用户", len(WL_RM), len(WL_TRASH), len(WL_OPEN)),
          flush=True)

    if export:
        export_static(export, url)
    launcher = write_launcher(folder, os.path.basename(analysis_path),
                              os.path.abspath(__file__))
    print("双击启动脚本: %s" % launcher, flush=True)

    if not flags["--no-browser"]:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("已停止", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
