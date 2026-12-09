# -*- coding: utf-8 -*-
"""生成四套设计稿到 design_lab/out/，并输出对比页 index.html。"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import prep  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

VARIANTS = [
    ("v5_studio", "v5_studio.html", "E · Studio", "分栏工作台 + 环形图 · 暖纸底色",
     "按你的选择合成并迭代十轮：C 的分栏结构（左清单 / 中详情 / 右操作）、D 的环形占比图，"
     "暖纸底色、字号放大、去掉黑底；经独立美术评审逐轮打磨，修掉窄屏裁切、大屏错位、"
     "图表误导与数字口径问题。当前主推方向。",
     ["C 的分栏结构", "D 的环形图", "暖纸色 · 非黑", "字号放大", "已过 10 轮评审"]),
    ("v1_aperture", "v1_aperture.html", "A · Aperture", "现代极简 · 浅色为主",
     "Linear / Vercel 气质。去掉卡片套卡片，用发丝线和大留白分层；超大数字做视觉主角，"
     "左侧粘性目录 + 滚动高亮；带深浅主题切换、实时筛选与搜索。",
     ["浅色 + 深色双主题", "超大字重排版", "发丝分隔线代替嵌套卡片", "筛选 / 搜索可用"]),
    ("v2_blackbox", "v2_blackbox.html", "B · Blackbox", "工程终端 · 近黑单色",
     "给工程师看的仪表盘：等宽字体、大写微标签、块状字符计量条，几乎没有圆角与阴影，"
     "靠网格和色阶建立秩序。信息密度最高，扫读最快。",
     ["近黑 + 荧光绿单色强调", "等宽字体骨架", "表格化行内展开", "密度最高"]),
    ("v3_workbench", "v3_workbench.html", "C · Workbench", "三栏工作台 · 应用式",
     "换掉信息架构而不是换皮：左边条目列表、中间详情、右边操作栏。点条目即切换，"
     "像用文件管理器一样清理磁盘。适合真的坐下来干活。",
     ["三栏主从布局", "列表点击切换详情", "右侧固定操作栏", "最像「工具」"]),
    ("v4_folio", "v4_folio.html", "D · Folio", "编辑排版 · 暖白纸张",
     "不像仪表盘，像一份印出来的审计报告：暖白纸色、衬线标题、章节编号、旁注栏、"
     "首字下沉与环形图。气质最贵，适合发给别人看。",
     ["暖白纸色 + 衬线标题", "正文/旁注双栏", "环形占比图", "最像「文档」"]),
]


def main():
    d = prep.load()
    os.makedirs(OUT, exist_ok=True)
    built = []
    for mod_name, fname, label, sub, desc, traits in VARIANTS:
        try:
            mod = importlib.import_module(mod_name)
        except ModuleNotFoundError:
            print("  skip (missing): %s" % mod_name)
            continue
        html = mod.build(d)
        path = os.path.join(OUT, fname)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        built.append((fname, label, sub, desc, traits))
        print("  wrote %s  (%.1f KB)" % (fname, len(html.encode("utf-8")) / 1024))

    idx = os.path.join(OUT, "index.html")
    with open(idx, "w", encoding="utf-8", newline="\n") as f:
        f.write(_index(built, d))
    print("  wrote index.html")
    print("total %d variants" % len(built))


def _index(built, d):
    cards = []
    for fname, label, sub, desc, traits in built:
        chips = "".join("<span>%s</span>" % t for t in traits)
        cards.append(f"""
    <article class="v">
      <a class="thumb" href="{fname}">
        <iframe src="{fname}" loading="lazy" tabindex="-1" aria-hidden="true"></iframe>
        <span class="open">打开完整页面 ↗</span>
      </a>
      <div class="vmeta">
        <h2>{label}</h2><p class="sub">{sub}</p>
        <p class="desc">{desc}</p>
        <div class="chips">{chips}</div>
        <a class="cta" href="{fname}">查看 {label.split(' · ')[0]} →</a>
      </div>
    </article>""")

    return f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>报告改版 · 4 个设计方案</title>
<style>
*,*::before,*::after{{box-sizing:border-box}}
:root{{
  --bg:#0c0d10; --panel:#131519; --ink:#f2f3f6; --ink2:#a0a7b4; --ink3:#6b7382;
  --line:rgba(255,255,255,.09); --accent:#8b8bff;
}}
body{{margin:0;background:radial-gradient(900px 420px at 15% -8%,#1b1d2b 0%,#0c0d10 60%) no-repeat,#0c0d10;
  color:var(--ink);font:14px/1.6 -apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",system-ui,sans-serif;
  -webkit-font-smoothing:antialiased}}
.wrap{{max-width:1240px;margin:0 auto;padding:56px 32px 100px}}
.eb{{font-size:11.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--accent);font-weight:650}}
h1{{font-size:clamp(28px,3.6vw,40px);letter-spacing:-.035em;line-height:1.15;margin:12px 0 12px;font-weight:660}}
.lead{{color:var(--ink2);font-size:14px;max-width:70ch;margin:0 0 8px}}
.lead b{{color:var(--ink);font-weight:600}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:44px}}
.v{{background:var(--panel);border:1px solid var(--line);border-radius:16px;overflow:hidden;
  transition:border-color .2s,transform .2s,box-shadow .2s}}
.v:hover{{border-color:rgba(139,139,255,.4);transform:translateY(-2px);box-shadow:0 24px 60px -30px #000}}
.thumb{{position:relative;display:block;height:344px;overflow:hidden;background:#0a0b0e;
  border-bottom:1px solid var(--line)}}
.thumb iframe{{position:absolute;top:0;left:0;width:1280px;height:1000px;border:0;
  transform:scale(.455);transform-origin:top left;pointer-events:none}}
.thumb .open{{position:absolute;left:0;right:0;bottom:0;padding:26px 18px 12px;font-size:12px;
  color:#fff;text-align:right;letter-spacing:.02em;
  background:linear-gradient(transparent,rgba(0,0,0,.72));opacity:0;transition:opacity .2s}}
.v:hover .thumb .open{{opacity:1}}
.vmeta{{padding:20px 22px 22px}}
.vmeta h2{{font-size:16px;margin:0;letter-spacing:-.015em;font-weight:650}}
.vmeta .sub{{color:var(--accent);font-size:12px;margin:5px 0 10px;letter-spacing:.02em}}
.vmeta .desc{{color:var(--ink2);font-size:12.8px;line-height:1.68;margin:0 0 14px}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:16px}}
.chips span{{font-size:11px;color:var(--ink3);border:1px solid var(--line);border-radius:999px;
  padding:3px 9px}}
.cta{{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;font-weight:600;color:var(--ink);
  text-decoration:none;border-bottom:1px solid var(--accent);padding-bottom:2px}}
.cta:hover{{color:var(--accent)}}
.foot{{margin-top:56px;padding-top:22px;border-top:1px solid var(--line);color:var(--ink3);
  font-size:12px;line-height:1.8}}
.foot b{{color:var(--ink2);font-weight:600}}
@media (max-width:900px){{.grid{{grid-template-columns:1fr}}.thumb{{height:260px}}
  .thumb iframe{{transform:scale(.34)}}}}
</style></head><body><div class="wrap">
<div class="eb">Storage Analyzer · Report Redesign</div>
<h1>四个方向，同一份数据</h1>
<p class="lead">当前报告的问题是<b>「一堆圆角矩形堆叠」</b>：卡片套卡片、灰字过小过密、Top 榜进度条像断线、
三级分区靠 🟢🟡🔴 emoji 撑场面。下面四套是完全不同的设计语言，数据、条目、操作逻辑全部一致，
只有气质和信息架构不同 —— 挑一个（或混搭）我就把它接回 <b>ui.py</b>。</p>
<div class="grid">{''.join(cards)}</div>
<div class="foot">缩略图是真实页面的等比缩放，点「打开完整页面」查看全尺寸与交互。<br>
四套都已实现：手风琴展开、路径拖选与复制、三级筛选、关键词搜索、禁用按钮说明原因。</div>
</div></body></html>"""


if __name__ == "__main__":
    main()
