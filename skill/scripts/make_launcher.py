# -*- coding: utf-8 -*-
"""生成「双击重新拉起报告」的脚本（Windows: 启动报告.cmd）。

用法:
    python make_launcher.py analysis.json [report.html]

产物：与 analysis.json 同目录的 `启动报告.cmd`。双击它会
  1) 起本地报告服务（若已在运行则直接开浏览器）；
  2) 顺手导出 report.html（按钮可点的本地副本）。
关掉那个黑窗口就等于停止服务。

单独用它可以在服务停掉之后、不重新扫描的情况下把页面拉回来。
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import winutil  # noqa: E402
from server import write_launcher  # noqa: E402


def main():
    winutil.init_stdio()
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if not args:
        print(__doc__)
        return 2
    analysis = os.path.abspath(args[0])
    report = os.path.abspath(args[1]) if len(args) > 1 else \
        os.path.join(os.path.dirname(analysis), "report.html")
    p = write_launcher(os.path.dirname(analysis), os.path.basename(analysis),
                       os.path.abspath(os.path.join(HERE, "server.py")),
                       os.path.basename(report))
    print("已生成双击启动脚本: %s" % p)
    print("双击它即可重新拉起本地报告页面（关闭黑窗口即停止服务）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
