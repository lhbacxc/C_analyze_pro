# -*- coding: utf-8 -*-
"""把 analysis JSON 渲染成交互式 HTML 报告（三栏工作台）。

三条不能丢的约定：
1. 所有路径都可拖选复制，另配「复制」按钮（`data-copy`，由 theme.JS 统一委托）。
2. 「移到回收站 / 直接删除 / 在资源管理器打开」三个按钮始终渲染，不可用时置虚线态，
   点击用 `data-why` 说明原因（没有安全路径 / 本地服务未运行 / 不可定位）。
3. 左右两栏各自滚动：左侧是清单（按风险分档 + 筛选 + 搜索），右侧是选中项的详情；
   总览是第一项，含环形占比图、占用排行、执行建议与长期建议。
"""
import html
import json
import math
import os
import re
from theme import CSS, render_js

REASON_NO_TRASH = ("这一项没有「已核实的安全删除路径」：目录里混着用户数据或应用运行必需的文件，"
                   "整套删掉会掉登录态、丢聊天附件。请按上面的步骤在应用内清理，或先下钻确认后再手工挑。")

TIERS = [
    ("green", "可自动清理", "纯缓存与临时文件，删掉会被自动重建，不影响功能与个人数据。"),
    ("yellow", "需人工判断", "含用户数据或需要挑拣，建议打开看一眼再决定。"),
    ("red", "谨慎清理", "不建议手删的项，按正规流程卸载或迁移才能真正释放。"),
]

BAD_WORDS = ("不可恢复", "会丢失", "无法恢复", "风险", "注意", "务必", "不建议", "误删",
             "失效", "会掉", "将丢失")
SAFE_WORDS = ("不会丢失", "不影响", "不会删除", "无需", "不会影响", "不用关闭")

ICON_INFO = ('<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
             '<circle cx="8" cy="8" r="6.6" stroke="currentColor" stroke-width="1.4"/>'
             '<path d="M8 7.2v4" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/>'
             '<circle cx="8" cy="5" r=".9" fill="currentColor"/></svg>')
ICON_CHECK = ('<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
              '<circle cx="8" cy="8" r="6.6" stroke="currentColor" stroke-width="1.4"/>'
              '<path d="M5.2 8.2l2 2 3.6-3.9" stroke="currentColor" stroke-width="1.5" '
              'stroke-linecap="round" stroke-linejoin="round"/></svg>')
ICON_WARN = ('<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true">'
             '<path d="M8 2.4l5.6 10.2H2.4L8 2.4z" stroke="currentColor" stroke-width="1.4" '
             'stroke-linejoin="round"/><path d="M8 6.4v3.2" stroke="currentColor" '
             'stroke-width="1.4" stroke-linecap="round"/><circle cx="8" cy="11.2" r=".85" '
             'fill="currentColor"/></svg>')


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


def _norm(t):
    """把分析脚本里的「绿/黄/红灯」与拼写统一到界面用词。"""
    return (str(t).replace("绿灯", "绿色档").replace("黄灯", "琥珀档").replace("红灯", "红色档")
            .replace("Powershell", "PowerShell").replace("powershell", "PowerShell"))


def _note(text):
    """按文案语义选 info / warn：先认「不会…」这类安抚句，再认风险词。"""
    if any(w in text for w in SAFE_WORDS):
        return '<div class="info">%s%s</div>' % (ICON_CHECK, e(text))
    if any(w in text for w in BAD_WORDS):
        return '<div class="warn">%s%s</div>' % (ICON_WARN, e(text))
    return '<div class="info">%s%s</div>' % (ICON_CHECK, e(text))


def _donut(segs, size=200, stroke=24):
    """segs 的分数之和 = 整盘容量；剩余部分画成带内外发丝边的空槽（读成「空」而非色块）。"""
    r = (size - stroke) / 2.0
    c = 2 * math.pi * r
    cx = cy = size / 2.0
    gap = 5.0
    parts = ['<svg viewBox="0 0 %d %d" width="%d" height="%d" aria-hidden="true">'
             % (size, size, size, size)]
    parts.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" '
                 'stroke="rgba(32,30,26,.04)" stroke-width="%d"/>' % (cx, cy, r, stroke))
    for rr in (r + stroke / 2.0 - 0.5, r - stroke / 2.0 + 0.5):
        parts.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" '
                     'stroke="rgba(32,30,26,.22)" stroke-width="1"/>' % (cx, cy, rr))
    off = 0.0
    for color, frac in segs:
        ln = max(0.0, frac * c - gap)
        if frac > 0:
            ln = max(ln, 7.0)          # 极小扇区给最小可见弧长
        if ln <= 0.4:
            off += frac * c
            continue
        parts.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="none" stroke="%s" '
                     'stroke-width="%d" stroke-dasharray="%.2f %.2f" '
                     'stroke-dashoffset="%.2f" transform="rotate(-90 %.2f %.2f)"/>'
                     % (cx, cy, r, color, stroke, ln, c - ln, -off, cx, cy))
        off += frac * c
    parts.append('</svg>')
    return "".join(parts)


def _paths_block(paths):
    """共同前缀单独成说明行，列表只留差异段；超过 4 条折叠。"""
    paths = [p for p in paths if p]
    if not paths:
        return ""
    prefix = ""
    if len(paths) > 1:
        pre = os.path.commonprefix(paths)
        cut = pre.rfind("\\")
        if cut >= 17:
            prefix = pre[:cut + 1]
    tails = [p[len(prefix):] if prefix else p for p in paths]
    head = ""
    if prefix:
        head = ('<div class="pfxcap"><em>共同前缀</em><span>%s</span>'
                '<button class="cp" data-copy="%s">复制</button></div>'
                % (e(prefix), e(prefix)))

    def row(t, full):
        return ('<div class="pi"><span title="%s">%s</span>'
                '<button class="cp" data-copy="%s">复制</button></div>'
                % (e(full), e(t), e(full)))

    shown = tails[:4]
    rest = tails[4:]
    body = "".join(row(t, paths[i]) for i, t in enumerate(shown))
    more = ""
    if rest:
        more = ('<details class="more"><summary>展开其余 %d 个位置</summary>'
                '<div class="plist" style="margin-top:8px">%s</div></details>'
                % (len(rest), "".join(row(t, paths[4 + i]) for i, t in enumerate(rest))))
    return ('<div class="blk"><div class="blk-h">涉及 %d 个位置</div>%s'
            '<div class="plist">%s</div>%s</div>'
            % (len(paths), head, body, more))


def render_actions(it, live, helper, kind):
    """三个按钮始终渲染：能用的实心/描边，不能用的虚线并在点击时说明原因。"""
    trash = [p for p in (it.get("trash_paths") or []) if p]
    open_target = it.get("open_path") or it.get("path")
    openable = it.get("openable", True) and bool(open_target)
    can_run = bool(live or helper)

    why_trash = it.get("trash_note") or REASON_NO_TRASH
    why_static = ("这是本地静态副本，没有连上本地服务：浏览器不允许网页删除文件。"
                  "双击报告目录里的「启动报告.cmd」拉起服务后重试。") if not can_run else ""

    btns = []
    # 1. 移到回收站（可还原，主操作）
    if trash and can_run:
        btns.append('<button class="b pri" data-act="trash" data-paths=\'%s\' '
                    'data-label="移入回收站">移到回收站</button>' % attr_json(trash))
    elif trash:
        btns.append('<button class="b off" data-why="%s">移到回收站</button>' % e(why_static))
    else:
        btns.append('<button class="b off" data-why="%s">移到回收站</button>' % e(why_trash))

    # 2. 在资源管理器打开（只读）
    if openable and can_run:
        label = it.get("open_label") or "在资源管理器打开"
        btns.append('<button class="b sec" data-open=\'%s\'>%s</button>'
                    % (attr_json([open_target]), e(label)))
    else:
        if not openable:
            why_open = (it.get("open_why") or it.get("open_note")
                        or "该路径无法在此报告中直接定位（系统保护目录或路径已不存在）。")
        else:
            why_open = why_static
        btns.append('<button class="b off" data-why="%s">在资源管理器打开</button>' % e(why_open))

    # 3. 直接删除（不可恢复，独立危险区）
    if trash and kind == "green" and can_run:
        btns.append('<div class="dgrzone"><div class="dgrnote">不可恢复 · 删除后无法还原</div>'
                    '<button class="b ter" data-act="rm" data-paths=\'%s\' '
                    'data-label="永久删除">直接删除，立即释放</button></div>' % attr_json(trash))
    else:
        if not trash:
            why_rm = why_trash
        elif kind != "green":
            why_rm = ("黄灯/红灯项含用户数据，删了不可恢复，只允许移入回收站（可还原）。")
        else:
            why_rm = why_static
        btns.append('<div class="dgrzone">'
                    '<button class="b off" data-why="%s">直接删除</button></div>' % e(why_rm))
    return "".join(btns)


def _item_body(it, kind):
    parts = []
    if it.get("desc"):
        parts.append('<div class="blk"><div class="blk-h">说明</div><p>%s</p>%s%s</div>'
                     % (e(it["desc"]),
                        ('<div class="kv"><span class="k">先关闭</span><span><b>%s</b></span></div>'
                         % e(it["close"])) if it.get("close") else "",
                        _note(it["risk"]) if it.get("risk") else ""))
    elif it.get("risk"):
        parts.append('<div class="blk"><div class="blk-h">风险</div>%s</div>' % _note(it["risk"]))
    if it.get("open_note"):
        parts.append('<div class="blk"><div class="blk-h">提示</div>'
                     '<div class="info">%s%s</div></div>' % (ICON_INFO, e(it["open_note"])))
    if it.get("indirect_release"):
        parts.append('<div class="blk"><div class="blk-h">正确的释放方式</div>'
                     '<ul class="todo">%s</ul></div>'
                     % "".join("<li>%s</li>" % e(x) for x in it["indirect_release"]))
    if it.get("steps"):
        parts.append('<div class="blk"><div class="blk-h">正确做法</div>'
                     '<ul class="todo">%s</ul></div>'
                     % "".join("<li>%s</li>" % e(s) for s in it["steps"]))
    if it.get("breakdown"):
        rows = "".join(
            '<div class="tr"><div class="nm%s"><i class="%s"></i>%s</div>'
            '<div class="sz">%s</div></div>'
            % (" l2" if int(r.get("level") or 1) > 1 else "",
               "dir" if r.get("kind") == "dir" else "file",
               e(r.get("name", "")), e(r.get("size", "")))
            for r in it["breakdown"])
        parts.append('<div class="blk"><div class="blk-h">内部构成 · 体积降序 · %d 项</div>'
                     '<div class="tbl"><div class="th2"><span>名称</span>'
                     '<span style="text-align:right">体积</span></div>%s</div></div>'
                     % (len(it["breakdown"]), rows))

    paths = [p for p in (it.get("paths") or []) if p]
    if not paths and it.get("path"):
        paths = [it["path"]]
    parts.append(_paths_block(paths))

    for c in it.get("commands") or []:
        if not c.get("cmd"):
            continue
        if c.get("label"):
            parts.append('<div class="blk"><div class="blk-h">%s</div>'
                         '<div class="cmdbox"><button class="cp" data-copy="%s">复制</button>'
                         '<code class="cmd">%s</code></div></div>'
                         % (e(_norm(c["label"])), e(c["cmd"]), e(c["cmd"])))
        else:
            parts.append('<div class="blk"><div class="cmdbox">'
                         '<button class="cp" data-copy="%s">复制</button>'
                         '<code class="cmd">%s</code></div></div>'
                         % (e(c["cmd"]), e(c["cmd"])))
    return "".join(parts)


def render_item(it, idx, live, helper, kind):
    paths = [p for p in (it.get("paths") or []) if p]
    single = it.get("path") or (paths[0] if paths else "")
    if not paths and single:
        paths = [single]
    show_path = single
    # analyze.py 有时已把「等 N 个位置」写进 path，别重复拼接
    if len(paths) > 1 and single and "个位置" not in single:
        show_path = "%s 等 %d 个位置" % (single, len(paths))
    tiername = dict((k, t) for k, t, _ in TIERS)[kind]
    cls = "g" if kind == "green" else ("y" if kind == "yellow" else "r")

    tip = ('「移到回收站」可还原，需清空回收站才真正释放。'
           if kind == "green" else '「打开」只定位查看，不会删除任何文件。')
    acts = render_actions(it, live, helper, kind)

    return (
        '<section class="pane" id="p-%d"><div class="dgrid">'
        '<div class="pane-head">'
        '<div class="kicker"><span class="pill %s">%s</span>'
        '<span class="k1">%s</span><span>·</span><span>第 %02d 项</span></div>'
        '<h1>%s<span class="sz">%s</span></h1>'
        '<div class="pathrow"><span>%s</span>'
        '<button class="cp" data-copy="%s">复制路径</button></div>'
        '</div>'
        '<div class="rail"><div class="lbl">操作</div><div class="acts">%s</div>'
        '<div class="tip">%s</div>'
        '<div class="meta"><div><span>类别</span><b>%s</b></div>'
        '<div><span>路径数</span><b>%d</b></div></div></div>'
        '<div class="pane-body">%s</div>'
        '</div></section>'
        % (idx, cls, e(tiername), e(it.get("type") or "—"), idx,
           e(it.get("title")), e(it.get("size")), e(show_path),
           e("\n".join(paths) or show_path), acts, e(tip),
           e(it.get("type") or "—"), len(paths), _item_body(it, kind)))


def _lede(a):
    """首屏结论：只说「谁最大 + 怎么办」，不重复 hero 已给出的数字。"""
    top = a.get("top5") or []
    if not top:
        return e(_norm((a.get("summary") or {}).get("overview") or ""))
    head = "最大占用是 %s（%s）" % (e(top[0].get("name")), e(top[0].get("size")))
    if len(top) > 1:
        head += "，其次是 %s（%s）" % (e(top[1].get("name")), e(top[1].get("size")))
    return (head + "。这两处通常都不该整体删除 —— 真正能回收的，"
            "是其中标注为「可自动清理」的那部分。")


def _rank_block(a):
    top = a.get("top5") or []
    if not top:
        return ""
    mx = max([parse_gb(x.get("size")) for x in top] + [1.0])
    rows = []
    for i, x in enumerate(top, 1):
        w = parse_gb(x.get("size")) / mx * 100
        rows.append(
            '<div class="rk"><span class="i">%02d</span>'
            '<div><div class="nm">%s<span class="ty">%s</span></div>'
            '<div class="p" title="%s">%s</div></div>'
            '<span class="bar"><i style="width:%.0f%%"></i></span>'
            '<span class="sz">%s</span></div>'
            % (i, e(x.get("name")), e(x.get("type") or ""), e(x.get("path")),
               e(x.get("path")), w, e(x.get("size"))))
    return ('<div class="blk"><div class="blk-h">占用排行 · 按单项体量 · 前 %d 名</div>'
            '<div class="rank">%s</div></div>' % (len(top), "".join(rows)))


def render_overview(a, live, helper, gb):
    s = a.get("system") or {}
    summ = a.get("summary") or {}
    ts = summ.get("tier_stats") or {}
    g, y, r = parse_gb(ts.get("green")), parse_gb(ts.get("yellow")), parse_gb(ts.get("red"))
    used = gb["used"]
    other = max(0.0, used - g - y - r)
    total = gb["total"] or 1.0
    releasable = g + y

    frac = lambda v: v / total
    svg = _donut([("var(--g)", frac(g)), ("var(--y)", frac(y)),
                  ("var(--r)", frac(r)), ("var(--stone)", frac(other))])
    legend = "".join(
        '<div><i style="background:%s"></i><span>%s</span><span class="v">%.1f GB</span></div>'
        % (c, n, v)
        for c, n, v in [("var(--g)", "可自动清理", g), ("var(--y)", "需人工判断", y),
                        ("var(--r)", "谨慎清理", r), ("var(--stone)", "系统及其他", other)])
    legend += ('<div class="free"><i></i><span>磁盘可用</span>'
               '<span class="v">%.1f GB</span></div>' % gb["free"])

    pri = "".join("<li><span>%s</span></li>" % _norm(p) for p in summ.get("priority") or [])
    lt = "".join('<div><i>%02d</i><span>%s</span></div>' % (i + 1, e(_norm(x)))
                 for i, x in enumerate(summ.get("long_term") or []))
    perm = "管理员" if s.get("elevated") else "普通用户"

    return (
        '<section class="pane on" id="p-overview"><div class="ov">'
        '<div class="ov-head">'
        '<div class="kicker"><span class="pill">总览</span>'
        '<span class="k1">%s 盘 · %s</span><span>·</span><span>%s</span></div>'
        '<div class="hero"><div class="lbl">可释放空间 · 含需人工判断</div>'
        '<div class="big"><span class="n">%.1f</span><span class="u">GB</span></div>'
        '<div class="bigsub">其中 <b>%.1f GB</b> 可一键释放；另有 %.1f GB 谨慎项'
        '<span class="note-inline">不计入此数</span>，需按正规流程卸载</div></div>'
        '<div class="usageline">已用 <b>%.1f</b> / %.0f GB · 可用 <b>%.1f GB</b></div>'
        '</div>'
        '<div class="ov-rail">'
        '<div class="fig"><div class="donut">%s<div class="hole">'
        '<span class="p">%.0f%%</span><span class="l">已用</span></div></div>'
        '<div class="dl">%s</div></div>'
        '<p class="dl-note">「系统及其他」= 已用总量扣除前三档，含系统文件、程序本体与用户数据。</p>'
        '<div class="rail"><div class="lbl">本次扫描</div>'
        '<div class="meta">'
        '<div><span>主机</span><b>%s</b></div>'
        '<div><span>用户</span><b>%s</b></div>'
        '<div><span>权限</span><b>%s</b></div>'
        '<div><span>未读取目录</span><b>%d 个</b></div></div>'
        '<div class="tip">扫描全程只读。左侧清单每一项都能单独打开；选中后用 J / K 键上下切换。</div>'
        '</div></div>'
        '<div class="ov-body">'
        '%s'
        '<div class="blk"><div class="blk-h">执行建议 · 按收益与风险排序</div>'
        '<p>%s</p><ol class="pri" style="margin-top:12px">%s</ol></div>'
        '<div class="blk"><div class="blk-h">长期优化建议</div><div class="lt">%s</div></div>'
        '</div>'
        '</div></section>'
        % (e(s.get("disk_name", "C:")), e(s.get("hostname", "")), e(a.get("generated_at", "")),
           releasable, g, r,
           used, gb["total"], gb["free"],
           svg, gb["used_pct"], legend,
           e(s.get("hostname", "")), e(s.get("user", "")), perm, s.get("denied_total") or 0,
           _rank_block(a), _lede(a), pri, lt))


def _notes(a, live, helper):
    s = a.get("system") or {}
    summ = a.get("summary") or {}
    out = []
    if helper:
        out.append('<div class="note n-ok"><span class="dot"></span><span>这是本地副本，已连接服务 %s：'
                   '下方按钮可直接清理；关掉服务窗口后按钮会说明原因。</span></div>' % e(helper))
    elif not live:
        out.append('<div class="note n-warn"><span class="dot"></span><span>这是本地静态副本：浏览器不允许'
                   '网页删除文件或调起资源管理器。双击同目录的「启动报告.cmd」拉起服务后，'
                   '本副本（或服务地址）里的按钮即可点击。</span></div>')
    if not s.get("elevated"):
        out.append('<div class="note n-warn"><span class="dot"></span><span>%s</span></div>'
                   % e(summ.get("perm_note")
                       or ("本次以普通权限扫描：%s 个目录无权限读取，未计入体积，"
                           "实际占用可能略高。以管理员身份重跑可补全。"
                           % (s.get("denied_total") or 0))))
    if not out:
        return ""
    return '<div class="notes"><div class="in">%s</div></div>' % "".join(out)


def build_html(a, token="", helper=""):
    s = a.get("system") or {}
    disk = a.get("disk") or {}
    gb_bytes = 1024.0 ** 3
    total = float(disk.get("total") or 0) / gb_bytes
    used = float(disk.get("used") or 0) / gb_bytes
    free = float(disk.get("free") or 0) / gb_bytes
    pct = (used / total * 100) if total else 0
    gb = {"total": total, "used": used, "free": free, "used_pct": pct}
    live = bool(token)

    tiers = a.get("tiers") or {}
    counts = dict((k, len(tiers.get(k) or [])) for k, _, _ in TIERS)

    rows = ['<button class="row s-ov on" data-go="overview" data-tier="ov" data-kw="总览 overview">'
            '<div class="r1"><span class="nm">总览</span>'
            '<span class="sz">%.1f GB</span></div>'
            '<span class="ty">已用 %.0f%% · %d 项 · 三档风险</span></button>'
            % (parse_gb(((a.get("summary") or {}).get("tier_stats") or {}).get("green"))
               + parse_gb(((a.get("summary") or {}).get("tier_stats") or {}).get("yellow")),
               pct, sum(counts.values()))]
    panes = [render_overview(a, live, helper, gb)]
    idx = 0
    for key, title, _ in TIERS:
        items = tiers.get(key) or []
        if not items:
            continue
        rows.append('<div class="glabel" data-for="%s"><i class="dot %s"></i>%s'
                    '<span class="s">%s</span></div>'
                    % (key, key[0], e(title),
                       e(((a.get("summary") or {}).get("tier_stats") or {}).get(key, "—"))))
        for it in items:
            idx += 1
            kw = e((str(it.get("title") or "") + " " + str(it.get("path") or "") + " "
                    + str(it.get("type") or "") + " " + str(it.get("desc") or "")).lower())
            rows.append(
                '<button class="row %s" data-go="%d" data-tier="%s" data-kw="%s">'
                '<div class="r1"><span class="nm">%s</span><span class="sz">%s</span></div>'
                '<span class="ty">%s</span></button>'
                % (key[0], idx, key, kw, e(it.get("title")), e(it.get("size")),
                   e(it.get("type") or "—")))
            panes.append(render_item(it, idx, live, helper, key))

    body = """
<div class="appbar"><div class="appbar-in">
  <div class="logo"><i></i>Storage Analyzer<small>/ 空间报告</small></div>
  <span class="vr"></span>
  <div class="diskchip"><span><b>%s</b> %.1f / %.0f GB<em>已用 %.0f%%</em></span></div>
  <span class="sp"></span>
  <span class="badge live">只读扫描</span>
  <span class="badge">%s</span>
  <span class="stamp">%s</span>
</div></div>
%s
<div class="shell">
  <aside class="list">
    <div class="lhead">
      <div class="t"><h2>清单</h2><span class="cnt"><b id="cnt">%d</b> 项</span></div>
      <div class="tabs" role="tablist">
        <button class="tab" data-tier="all" aria-selected="true">全部</button>
        <button class="tab" data-tier="green" aria-selected="false">可自动清理</button>
        <button class="tab" data-tier="yellow" aria-selected="false">需人工判断</button>
        <button class="tab" data-tier="red" aria-selected="false">谨慎清理</button>
      </div>
      <div class="srch">
        <svg width="14" height="14" viewBox="0 0 16 16" fill="none" aria-hidden="true">
          <circle cx="7" cy="7" r="4.5" stroke="currentColor" stroke-width="1.6"/>
          <path d="M10.4 10.4L14 14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
        </svg>
        <input id="q" type="search" placeholder="搜索名称 / 路径 / 类型" aria-label="搜索条目">
      </div>
    </div>
    <div class="rows" id="rows">%s</div>
    <button class="expand" id="expand">展开全部 %d 项</button>
    <div class="empty" id="empty"><div class="ic">∅</div><p>没有匹配的条目</p>
      <p class="hint">清空关键词，或切回「全部」</p></div>
  </aside>
  <main class="detail" id="detail">%s</main>
</div>
<div id="toast"></div>
""" % (e(s.get("disk_name", "C:")), used, total, pct,
       "管理员" if s.get("elevated") else "普通权限",
       e(a.get("generated_at", "")),
       _notes(a, live, helper),
       sum(counts.values()), "".join(rows), sum(counts.values()), "".join(panes))

    return ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s 盘空间分析报告</title><style>%s</style></head><body>'
            % (e(s.get("disk_name", "C:")), CSS)
            + body + '<script>%s</script></body></html>' % render_js(token, helper))
