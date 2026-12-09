# -*- coding: utf-8 -*-
"""Windows 权限与输出工具：判断管理员、以管理员身份重跑自身、stdout 落盘。

设计要点：
- `--admin` 由各脚本自己解析：非管理员时用 ShellExecuteExW(verb=runas) 重新拉起
  自己（UAC 弹窗），父进程等待并回显子进程日志；用户取消提权时返回失败，
  调用方降级为普通权限继续跑，并把「未提权」写进产物，而不是直接报错退出。
- `--log PATH` 把 stdout/stderr 重定向到文件。提权重跑时父进程拿不到子进程的
  管道输出，所以用它把子进程日志落盘再由父进程回显。
"""
import ctypes
import os
import shutil
import subprocess
import sys

IS_WIN = sys.platform == "win32"
SEE_MASK_NOCLOSEPROCESS = 0x00000040
SW_SHOWNORMAL = 1
INFINITE = 0xFFFFFFFF
ERROR_CANCELLED = 1223


def is_admin():
    """当前进程是否管理员。非 Windows 一律视为「已具备全部权限」。"""
    if not IS_WIN:
        return True
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


# ---------------------------------------------------------------- stdout
def init_stdio():
    """UTF-8 化 stdout/stderr；识别并摘掉 `--log PATH`。"""
    log = None
    argv = sys.argv[:]
    if "--log" in argv:
        i = argv.index("--log")
        if i + 1 < len(argv):
            log = argv[i + 1]
            del argv[i:i + 2]
    sys.argv[:] = argv
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    if log:
        try:
            d = os.path.dirname(os.path.abspath(log))
            if d and not os.path.isdir(d):
                os.makedirs(d, exist_ok=True)
            f = open(log, "w", encoding="utf-8", buffering=1)
            sys.stdout = f
            sys.stderr = f
        except Exception:
            pass


def flush_all():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.flush()
        except Exception:
            pass


# ---------------------------------------------------------------- 提权
class _SHELLEXECUTEINFOW(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_ulong),
                ("fMask", ctypes.c_size_t),
                ("hwnd", ctypes.c_void_p),
                ("lpVerb", ctypes.c_wchar_p),
                ("lpFile", ctypes.c_wchar_p),
                ("lpParameters", ctypes.c_wchar_p),
                ("lpDirectory", ctypes.c_wchar_p),
                ("nShow", ctypes.c_int),
                ("hInstApp", ctypes.c_void_p),
                ("lpIDList", ctypes.c_void_p),
                ("lpClass", ctypes.c_wchar_p),
                ("hkeyClass", ctypes.c_void_p),
                ("dwHotKey", ctypes.c_ulong),
                ("hIcon", ctypes.c_void_p),
                ("hProcess", ctypes.c_void_p)]


def _quote_all(args):
    return subprocess.list2cmdline([str(a) for a in args])


def _elevate_via_powershell(script, args, log, wait):
    """ShellExecuteExW 被沙箱/策略拒掉时的兜底：交给 PowerShell 的 Start-Process -Verb RunAs。

    返回 (launched, exit_code, err)，与 elevate() 同口径。
    """
    py = os.path.abspath(sys.executable)
    params = [os.path.abspath(script)] + [str(a) for a in args]
    if log:
        params += ["--log", os.path.abspath(log)]
    argstr = " ".join('"%s"' % p for p in params)
    tail = "if ($p) { $p.WaitForExit(); exit $p.ExitCode }" if wait else ""
    ps = ("$ErrorActionPreference='Stop'; "
          "$p = Start-Process -FilePath '%s' -ArgumentList '%s' -Verb RunAs -PassThru; %s"
          % (py.replace("'", "''"), argstr.replace("'", "''"), tail))
    try:
        exe = shutil.which("powershell") or os.path.join(
            os.environ.get("SystemRoot", r"C:\Windows"),
            "System32", "WindowsPowerShell", "v1.0", "powershell.exe")
        r = subprocess.run([exe, "-NoProfile", "-NonInteractive", "-Command", ps],
                           capture_output=True, text=True, timeout=3600 if wait else 120)
    except Exception as ex:
        return False, None, "PowerShell 提权兜底也失败：%s" % ex
    msg = (r.stderr or "").strip()
    lowered = msg.lower()
    if "cancel" in lowered or "取消" in msg:
        return False, None, "UAC 被取消"
    if r.returncode != 0 and ("denied" in lowered or "拒绝" in msg):
        return False, None, "UAC 被拒（权限不足）：%s" % msg.splitlines()[-1][:120]
    return True, r.returncode, msg[:200]


def elevate(script, args, log=None, wait=True, cwd=None):
    """以管理员身份重跑 `script`（UAC）。

    先试 ShellExecuteExW(verb=runas)；被沙箱/策略拒绝（常见 ERROR_ACCESS_DENIED=5）时
    自动退回 PowerShell 的 Start-Process -Verb RunAs。
    返回 (launched, exit_code, last_error)。launched=False 表示提权被拒/失败
    （典型原因：用户点了 UAC 的「否」，或当前会话无法弹窗）。
    """
    if not IS_WIN:
        return False, None, "非 Windows 平台无需提权"
    argv = [str(a) for a in args]
    if log:
        argv += ["--log", os.path.abspath(log)]
    info = _SHELLEXECUTEINFOW()
    info.cbSize = ctypes.sizeof(_SHELLEXECUTEINFOW)
    info.fMask = SEE_MASK_NOCLOSEPROCESS
    info.lpVerb = "runas"
    info.lpFile = sys.executable
    info.lpParameters = _quote_all([os.path.abspath(script)] + argv)
    info.lpDirectory = cwd or os.path.dirname(os.path.abspath(script))
    info.nShow = SW_SHOWNORMAL
    try:
        ok = ctypes.windll.shell32.ShellExecuteExW(ctypes.byref(info))
    except Exception as ex:  # pragma: no cover - 仅异常路径
        ok = False
        first_err = str(ex)
    else:
        first_err = ""
    if not ok:
        err = first_err or ("ShellExecuteExW 失败（错误码 %s）"
                            % (ctypes.get_last_error() or ctypes.windll.kernel32.GetLastError()))
        launched, code, perr = _elevate_via_powershell(script, args, log, wait)
        if launched:
            return launched, code, ""
        return False, None, "%s；兜底也失败：%s" % (err, perr)
    hproc = info.hProcess
    if not wait or not hproc:
        return True, None, ""
    code = None
    try:
        ctypes.windll.kernel32.WaitForSingleObject(ctypes.c_void_p(hproc), INFINITE)
        buf = ctypes.c_ulong(0)
        if ctypes.windll.kernel32.GetExitCodeProcess(ctypes.c_void_p(hproc), ctypes.byref(buf)):
            code = buf.value
    finally:
        try:
            ctypes.windll.kernel32.CloseHandle(ctypes.c_void_p(hproc))
        except Exception:
            pass
    return True, code, ""


def echo_log(path):
    """把子进程落盘的日志回显到当前 stdout。"""
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except Exception:
        return
    sys.stdout.write(text)
    flush_all()


def ensure_admin(script, args, log=None, label="本次运行"):
    """供各脚本 main() 调用的统一入口。

    - 已是管理员：返回 None（继续执行）
    - 成功提权并等待结束：回显日志后返回子进程退出码
    - 提权失败：返回 None（降级继续），并打印原因
    """
    if "--admin" not in args:
        return None
    rest = [a for a in args if a != "--admin"]
    if is_admin():
        print("[admin] 已具备管理员权限，直接执行。", flush=True)
        return None
    if log is None:
        base = next((a for a in rest if not a.startswith("-")), "admin")
        log = os.path.join(os.getcwd(), "sa_admin_%s.log" % os.path.basename(base).replace(".", "_")[:24])
    print("[admin] 正在申请管理员权限（UAC）…", flush=True)
    # 把含 --admin 的原始参数传下去：子进程已是管理员，会直接继续，
    # 也就不会再打印「未指定权限」这种容易误导的提示。
    launched, code, err = elevate(script, args, log=log, wait=True)
    if launched:
        echo_log(log)
        print("[admin] 提权进程结束（exit=%s）" % code, flush=True)
        return 0 if code in (None, 0) else code
    print("[admin] 提权失败，降级为普通权限继续：%s" % err, flush=True)
    print("[admin] 影响：%s 中系统目录（C:\\Windows、部分 ProgramData）不可读，"
          "体积可能偏小；相关条目会在报告里标注「未计入」。" % label, flush=True)
    return None
