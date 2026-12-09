# -*- coding: utf-8 -*-
"""静态 / 本地副本报告：analysis.json -> 单文件 HTML。

用法:
    python build_report.py analysis.json <输出.html>                 # 纯静态：按钮置灰并说明原因
    python build_report.py analysis.json <输出.html> --from-server    # 读取同目录 helper.json，
                                                                     # 关联正在运行的服务，按钮可点
    python build_report.py analysis.json <输出.html> --helper http://127.0.0.1:52300 --token XXX

说明：浏览器不允许 file:// 页面直接删文件，所以「本地副本可点」的前提是本机报告服务在跑。
最省事的做法是双击 server.py 生成的「启动报告.cmd」——它起服务并顺手导出可点按钮的副本。
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ui import build_html  # noqa: E402
import winutil  # noqa: E402


def main():
    winutil.init_stdio()
    args = sys.argv[1:]
    helper = ""
    token = ""
    from_server = "--from-server" in args
    if from_server:
        args.remove("--from-server")
    if "--helper" in args:
        i = args.index("--helper")
        helper = args[i + 1]
        del args[i:i + 2]
    if "--token" in args:
        i = args.index("--token")
        token = args[i + 1]
        del args[i:i + 2]
    if len(args) < 2:
        print("usage: python build_report.py analysis.json out.html "
              "[--from-server | --helper URL --token TOKEN]")
        return 2
    src, out = os.path.abspath(args[0]), os.path.abspath(args[1])
    with open(src, encoding="utf-8") as f:
        analysis = json.load(f)
    if from_server and not helper:
        hp = os.path.join(os.path.dirname(src), "helper.json")
        try:
            with open(hp, encoding="utf-8") as f:
                info = json.load(f)
            helper, token = info.get("url", ""), info.get("token", "")
            if not (helper and token):
                raise ValueError("helper.json 缺字段")
        except Exception as ex:
            print("提示：没读到 helper.json（%s），将生成纯静态副本。" % ex)
            helper = token = ""
    html = build_html(analysis, token, helper=helper.rstrip("/"))
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    state = ("已关联服务，按钮可点" if (helper and token)
             else "纯静态，按钮置灰（会说明原因）")
    print("本地副本: %s (%.0f KB, %s)" % (out, os.path.getsize(out) / 1024, state))
    return 0


if __name__ == "__main__":
    sys.exit(main())
