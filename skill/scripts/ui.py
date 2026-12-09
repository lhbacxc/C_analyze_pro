# -*- coding: utf-8 -*-
"""把 analysis JSON 渲染成交互式 HTML 报告。

两处关键交互约定：
1. 所有路径都可拖选复制，另配「复制」按钮；点文字不会折叠卡片（由 theme.JS 拦截）。
2. 「移到回收站 / 直接删除 / 在资源管理器打开」三个按钮始终渲染，不可用时
   置为虚线态并在点击时说明原因（没有安全路径 / 本地服务未运行 / 路径在用户目录外）。
"""
import html
import json
import re
from theme import CSS, render_js

REASON_NO_TRASH = ("这张卡没有「已核实的安全删除路径」：目录里混着用户数据或应用运行必需的文件，"
                   "整套删掉会掉登录态、丢聊天附件。请按上面的步骤在应用内清理，或先下钻确认后再手工挑。")


def fmt(n):
    if n is None:
        return "—"
    n = float(n)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024 or unit == "TB":
            return ("%.1f %s" % (n, unit)) if unit in ("GB", "TB") else ("%d %s" % (round(n), unit))
        n /= 1024.0


def e(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def attr_json(o):
    """写进 data-* 属性的 JSON（引号转义成 &quot;，浏览器 dataset 取回后可直接 parse）。"""
    return e(json.dumps(o, ensure_ascii=False))


def parse_gb(txt):
    if not txt:
        return 0.0
    m = re.search(r"([\d.]+)\s*(TB|GB|MB|KB)", str(txt), re.I)
    if not m:
        return 0.0
    v = float(m.group(1))
    u = m.group(2).upper()
    return v * {"TB": 1024.0, "GB": 1.0, "MB": 1 / 1024.0, "KB": 1 / 1048576.0}[u]


def card_head(title, size, path, tag=None, copy_path=None):
    tag_html = '<span class="tag">%s</span>' % e(tag) if tag else ""
    cpath = copy_path if copy_path else path
    return ('<summary><span class="chev" title="展开/折叠">▶</span><span class="sum-main">'
            '<span class="sum-title">%s%s</span>'
            '<span class="pathline"><span class="sum-path sel" title="可拖选复制">%s</span></span>'
            '</span><span class="sum-right"><span class="sum-size">%s</span>'
            '<button class="btn-copy" data-copy="%s" title="复制路径">复制</button></span>'
            '</summary>'
            % (e(title), tag_html, e(path), e(size), e(str(cpath))))


def render_breakdown(it):
    rows = it.get("breakdown") or []
    if not rows:
        return ""
    lis = []
    for r in rows:
        lvl = int(r.get("level") or 1)
        kind = "dir" if r.get("kind") == "dir" else "file"
        lis.append('<li class="l%d"><i class="kdot %s"></i>'
                   '<span class="nm" title="%s">%s</span>'
                   '<span class="sz">%s</span>'
                   '<button class="btn-copy" data-copy="%s" title="复制完整路径">复制</button></li>'
                   % (lvl, kind, e(r.get("path", "")), e(r.get("name", "")),
                      e(r.get("size", "")), e(r.get("path", ""))))
    return ('<div class="brk"><div class="hd"><span>内部构成（自动下探，体积降序）</span>'
            '<span>%d 项</span></div><ul>%s</ul></div>' % (len(lis), "".join(lis)))


def render_paths(it, label):
    paths = [p for p in (it.get("paths") or []) if p]
    single = it.get("path")
    if not paths and single:
        paths = [single]
    if not paths:
        return ""
    if len(paths) == 1 and paths[0] == single:
        return ""  # 单路径已在卡片头部展示，不重复
    lis = "".join('<li><span class="p">%s</span>'
                  '<button class="btn-copy" data-copy="%s" title="复制这条路径">复制</button></li>'
                  % (e(p), e(p)) for p in paths)
    return ('<div class="kv" style="margin-top:14px"><span class="k">%s</span>'
            '<span>%d 个位置</span></div><ul class="pathlist">%s</ul>'
            % (e(label), len(paths), lis))


def render_actions(it, live, helper, kind):
    """三个按钮始终渲染：能用的实心，不能用的虚线并在点击时说明原因。"""
    trash = [p for p in (it.get("trash_paths") or []) if p]
    open_target = it.get("open_path") or it.get("path")
    openable = it.get("openable", True) and bool(open_target)
    can_run = bool(live or helper)
    btns = []

    why_trash = it.get("trash_note") or REASON_NO_TRASH
    if not can_run:
        why_static = ("这是本地静态副本，没有连上本地服务：浏览器不允许网页删除文件。"
                      "双击报告目录里的「启动报告.cmd」拉起服务后重试。")
    else:
        why_static = ""

    # 移到回收站
    if trash:
        if can_run:
            btns.append('<button class="act g" data-act="trash" data-paths=\'%s\' '
                        'data-label="移入回收站">移到回收站</button>' % attr_json(trash))
        else:
            btns.append('<button class="act g off" data-why="%s">移到回收站</button>'
                        % e(why_static))
    else:
        btns.append('<button class="act g off" data-why="%s">移到回收站</button>' % e(why_trash))

    # 直接删除（仅绿灯安全路径）
    if trash and kind == "green" and can_run:
        btns.append('<button class="act r" data-act="rm" data-paths=\'%s\' '
                    'data-label="永久删除">直接删除（立即释放）</button>' % attr_json(trash))
    else:
        if not trash:
            why_rm = why_trash
        elif kind != "green":
            why_rm = ("黄灯/红灯卡不提供「直接删除」：这类目录含用户数据，删了不可恢复，"
                      "只允许移入回收站（可还原）。")
        else:
            why_rm = why_static
        btns.append('<button class="act r off" data-why="%s">直接删除（立即释放）</button>'
                    % e(why_rm))

    # 在资源管理器打开
    if openable and can_run:
        label = it.get("open_label") or "在资源管理器打开"
        btns.append('<button class="act" data-open=\'%s\'>%s</button>'
                    % (attr_json([open_target]), e(label)))
    else:
        if not openable:
            why_open = (it.get("open_why") or it.get("open_note")
                        or "该路径无法在此报告中直接定位（系统保护目录或路径已不存在）。")
        else:
            why_open = why_static
        btns.append('<button class="act off" data-why="%s">在资源管理器打开</button>'
                    % e(why_open))
    return '<div class="btnrow">%s</div>' % "".join(btns)


def _body(it, live, helper, kind):
    parts = []
    if it.get("desc"):
        parts.append("<p>%s</p>" % e(it["desc"]))
    if it.get("close"):
        parts.append('<div class="kv"><span class="k">先关闭</span><span>%s</span></div>'
                     % e(it["close"]))
    if it.get("risk"):
        parts.append('<div class="note">%s</div>' % e(it["risk"]))
    if it.get("open_note"):
        parts.append('<div class="note info">%s</div>' % e(it["open_note"]))
    if it.get("indirect_release"):
        parts.append('<p>正确的释放方式：</p><ul class="steps">%s</ul>'
                     % "".join("<li>%s</li>" % e(x) for x in it["indirect_release"]))
    for i, step in enumerate(it.get("steps") or [], 1):
        if i == 1:
            parts.append('<ul class="steps">')
        parts.append("<li>%s</li>" % e(step))
    if it.get("steps"):
        parts.append("</ul>")

    parts.append(render_breakdown(it))

    if kind == "green":
        parts.append(render_paths(it, "会被清理的路径"))
    elif kind == "yellow" and it.get("trash_paths"):
        parts.append(render_paths(it, "涉及路径"))
        safe = it["trash_paths"]
        parts.append('<div class="note info">可安全移入回收站的子路径（%d）：<br>%s</div>'
                     % (len(safe), "<br>".join(e(p) for p in safe)))
    else:
        parts.append(render_paths(it, "相关路径"))

    for c in it.get("commands") or []:
        if c.get("label"):
            parts.append("<p>%s</p>" % e(c["label"]))
        parts.append('<code class="cmd"><button class="cp" onclick="copyCmd(this)">复制</button>'
                     '<span class="txt">%s</span></code>' % e(c["cmd"]))

    parts.append(render_actions(it, live, helper, kind))

    if kind == "green" and it.get("trash_paths"):
        parts.append('<div class="tip">「移到回收站」可还原，但需清空回收站才真正释放空间；'
                     '「直接删除」立即释放且不可恢复。所有操作单次只作用于上面列出的路径。</div>')
    elif kind == "yellow":
        parts.append('<div class="tip">「打开」只定位查看，不会删除任何文件；'
                     '「移到回收站」可还原，需清空回收站才真正释放空间。</div>')
    elif kind == "red":
        hint = it.get("open_hint") or ("只定位到应用本体，卸载请走上面的正规流程，"
                                       "不要直接删除程序文件夹（会留下注册表与残留项）。")
        parts.append('<div class="tip">%s</div>' % e(hint))
    return "".join(parts)


def render_card(it, live, helper, kind):
    return ('<details class="item">%s<div class="body">%s</div></details>'
            % (card_head(it.get("title"), it.get("size"), it.get("path"), it.get("type"),
                         copy_path="\n".join(it.get("paths") or []) or it.get("path")),
               _body(it, live, helper, kind)))


def build_html(a, token="", helper=""):
    s = a.get("system") or {}
    disk = a.get("disk") or {}
    total = float(disk.get("total") or 0)
    used = float(disk.get("used") or 0)
    free = float(disk.get("free") or 0)
    summ = a.get("summary") or {}
    ts = summ.get("tier_stats") or {}
    g, y, r = parse_gb(ts.get("green")), parse_gb(ts.get("yellow")), parse_gb(ts.get("red"))
    gb = 1024.0 ** 3
    used_gb = used / gb if used else 1
    blue = max(0.0, used_gb - g - y - r)
    pct = lambda v: max(0.0, min(100.0, v / used_gb * 100)) if used_gb else 0
    used_pct_total = (used / total * 100) if total else 0
    live = bool(token)

    out = []
    out.append('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
               '<meta name="viewport" content="width=device-width,initial-scale=1">'
               '<title>C 盘空间分析报告</title><style>%s</style></head><body><div class="wrap">' % CSS)

    # 头部
    out.append('<header class="top"><div class="eyebrow">Storage Analysis · Read Only</div>'
               '<h1>%s 盘空间分析</h1><div class="meta">'
               '<span>%s</span><span class="dot"></span><span>%s</span>'
               '<span class="dot"></span><span>%s</span>'
               '<span class="dot"></span><span>权限：%s</span>'
               '<span class="dot"></span><span>扫描仅读取元信息，未修改任何文件</span>'
               '</div></header>'
               % (e(s.get("disk_name", "C:")), e(a.get("generated_at", "")),
                  e(s.get("hostname", "")), e(s.get("user", "")),
                  "管理员" if s.get("elevated") else "普通用户"))

    # 运行形态提示
    if helper:
        out.append('<div class="banner ok"><span>●</span><span>这是本地副本，已连接服务 %s：'
                   '下方按钮可直接清理；关掉服务窗口后按钮会说明原因。</span></div>' % e(helper))
    elif not live:
        out.append('<div class="banner warn"><span>●</span><span>这是本地静态副本：浏览器不允许'
                   '网页删除文件或调起资源管理器。双击同目录的「启动报告.cmd」拉起服务后，'
                   '本副本（或服务地址）里的按钮即可点击。</span></div>')
    if not s.get("elevated"):
        out.append('<div class="banner warn"><span>●</span><span>%s</span></div>'
                   % e(summ.get("perm_note")
                       or ("本次以普通权限扫描：%s 个目录无权限读取，未计入体积，"
                           "实际占用可能略高。以管理员身份重跑可补全。"
                           % (s.get("denied_total") or 0))))

    # 总览
    out.append('<div class="card"><div class="kpis">'
               '<div class="kpi"><div class="lbl">总容量</div><div class="val">%s</div></div>'
               '<div class="kpi"><div class="lbl">已使用</div><div class="val">%s<small>%s</small></div></div>'
               '<div class="kpi"><div class="lbl">可用</div><div class="val">%s</div></div>'
               '<div class="kpi"><div class="lbl">可释放（估算）</div><div class="val" style="color:#66d97a">%s</div></div>'
               '</div>' % (fmt(total), fmt(used), "%.0f%%" % used_pct_total, fmt(free),
                           "%.1f GB" % (g + y)))
    out.append('<div class="bar" title="已用 %.1f GB / 总 %.1f GB">' % (used_gb, total / gb))
    out.append('<div class="g" style="width:%.2f%%"></div>' % pct(g))
    out.append('<div class="y" style="width:%.2f%%"></div>' % pct(y))
    out.append('<div class="r" style="width:%.2f%%"></div>' % pct(r))
    out.append('<div class="b" style="width:%.2f%%"></div>' % pct(blue))
    out.append("</div>")
    out.append('<div class="legend">'
               '<span class="pill"><i style="background:#3fb950"></i>可自动清理 <b>%s</b></span>'
               '<span class="pill"><i style="background:#e3a008"></i>需人工判断 <b>%s</b></span>'
               '<span class="pill"><i style="background:#f85149"></i>谨慎清理 <b>%s</b></span>'
               '<span class="pill"><i style="background:#4c8dff"></i>系统及其他 <b>%.1f GB</b></span>'
               '<span class="pill"><i style="background:#3a4553"></i>可用 <b>%s</b></span>'
               '</div></div>' % (ts.get("green", "—"), ts.get("yellow", "—"), ts.get("red", "—"), blue, fmt(free)))

    # Top
    top5 = a.get("top5") or []
    if top5:
        mx = max([parse_gb(i.get("size")) for i in top5] + [1])
        out.append('<h2>占用排行 Top %d<span class="num">按单项体量排序</span></h2><div class="card tight"><div class="rank">' % len(top5))
        for i, it in enumerate(top5, 1):
            w = parse_gb(it.get("size")) / mx * 100
            tag = '<span class="tag">%s</span>' % e(it["type"]) if it.get("type") else ""
            out.append('<div class="row"><div class="idx">%02d</div><div><div class="nm">%s%s</div>'
                       '<div class="p sel" title="可拖选复制">%s</div></div><div class="sz">%s</div></div>'
                       '<div class="track"><i style="width:%.1f%%"></i></div>'
                       % (i, e(it.get("name")), tag, e(it.get("path", "")), e(it.get("size")), w))
        out.append("</div></div>")

    # 执行建议
    out.append('<h2>执行建议</h2><div class="card">')
    if summ.get("overview"):
        out.append('<div class="callout">%s</div>' % e(summ["overview"]))
    pr = summ.get("priority") or []
    if pr:
        out.append('<ol class="prio">%s</ol>' % "".join("<li>%s</li>" % p for p in pr))
    out.append("</div>")

    # 三级
    tiers = a.get("tiers") or {}
    meta = [
        ("green", "g", "可自动清理", "纯缓存与临时文件，删掉会被自动重建，不影响任何功能与个人数据。"),
        ("yellow", "y", "需人工判断", "含用户数据或需要挑拣，建议打开看一眼再决定。"),
        ("red", "r", "谨慎清理", "不建议手删的项，按正规流程卸载/迁移才能真正释放。"),
    ]
    for key, cls, title, desc in meta:
        items = tiers.get(key) or []
        if not items:
            continue
        total_size = ts.get(key, "")
        out.append('<section class="tier %s"><div class="tier-h"><span class="badge">%s</span>'
                   '<h3>%s</h3><span class="sum">%s</span></div><p class="tier-desc">%s</p>'
                   % (cls, {"green": "🟢 自动", "yellow": "🟡 判断", "red": "🔴 谨慎"}[key],
                      title, e(total_size), desc))
        for it in items:
            out.append(render_card(it, live, helper, key))
        out.append("</section>")

    # 长期建议
    lt = summ.get("long_term") or []
    if lt:
        out.append('<h2>长期优化建议</h2><div class="card"><div class="longterm">%s</div></div>'
                   % "".join("<div>%s</div>" % e(x) for x in lt))

    out.append('<footer>报告由 storage-analyzer 生成 · 所有体积为扫描时刻的估算值（系统文件、'
               '隐藏卷影副本、硬链接可能造成少量偏差）· 删除前请确认路径 · '
               '路径文字可直接拖选复制，也可点「复制」按钮。</footer>')
    out.append('<div id="toast"></div>')
    out.append("<script>%s</script></div></body></html>" % render_js(token, helper))
    return "".join(out)
