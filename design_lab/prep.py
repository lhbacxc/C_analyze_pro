# -*- coding: utf-8 -*-
"""设计稿数据准备：把 analysis.sample.json 归一化成四套模板共用的结构。"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE = os.path.join(ROOT, "examples", "analysis.sample.json")

TIER_META = [
    ("green", "可自动清理", "纯缓存与临时文件，删掉会被自动重建，不影响功能与个人数据。"),
    ("yellow", "需人工判断", "含用户数据或需要挑拣，建议打开看一眼再决定。"),
    ("red", "谨慎清理", "不建议手删，按正规流程卸载或迁移才能真正释放。"),
]


def e(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def fmt(n):
    if n is None:
        return "—"
    n = float(n)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024 or unit == "TB":
            return ("%.1f %s" % (n, unit)) if unit in ("GB", "TB") else ("%d %s" % (round(n), unit))
        n /= 1024.0


def parse_gb(txt):
    if not txt:
        return 0.0
    m = re.search(r"([\d.]+)\s*(TB|GB|MB|KB)", str(txt), re.I)
    if not m:
        return 0.0
    v = float(m.group(1))
    u = m.group(2).upper()
    return v * {"TB": 1024.0, "GB": 1.0, "MB": 1 / 1024.0, "KB": 1 / 1048576.0}[u]


def _item(it):
    breakdown = []
    for r in it.get("breakdown") or []:
        breakdown.append({
            "name": r.get("name", ""),
            "path": r.get("path", ""),
            "size": r.get("size", ""),
            "gb": parse_gb(r.get("size")),
            "kind": "dir" if r.get("kind") == "dir" else "file",
            "level": int(r.get("level") or 1),
        })
    paths = [p for p in (it.get("paths") or []) if p]
    single = it.get("path")
    if not paths and single:
        paths = [single]
    cmds = [c for c in (it.get("commands") or []) if c.get("cmd")]
    steps = list(it.get("indirect_release") or []) + list(it.get("steps") or [])
    trash = [p for p in (it.get("trash_paths") or []) if p]
    return {
        "title": it.get("title") or "",
        "type": it.get("type") or "",
        "size": it.get("size") or "—",
        "gb": parse_gb(it.get("size")),
        "path": single or (paths[0] if paths else ""),
        "paths": paths,
        "desc": it.get("desc") or "",
        "close": it.get("close") or "",
        "risk": it.get("risk") or "",
        "note": it.get("open_note") or "",
        "hint": it.get("open_hint") or "",
        "steps": steps,
        "breakdown": breakdown,
        "cmds": cmds,
        "trash": trash,
        "openable": it.get("openable", True) and bool(it.get("open_path") or single),
        "open_label": it.get("open_label") or "在资源管理器打开",
        "trash_note": it.get("trash_note") or "",
    }


def load():
    a = json.load(open(SAMPLE, encoding="utf-8"))
    s = a.get("system") or {}
    disk = a.get("disk") or {}
    total = float(disk.get("total") or 0) / 1024 ** 3
    used = float(disk.get("used") or 0) / 1024 ** 3
    free = float(disk.get("free") or 0) / 1024 ** 3
    summ = a.get("summary") or {}
    ts = summ.get("tier_stats") or {}

    tiers = []
    for key, title, desc in TIER_META:
        items = [_item(x) for x in (a.get("tiers") or {}).get(key) or []]
        tiers.append({
            "key": key,
            "title": title,
            "desc": desc,
            "stat": ts.get(key, "—"),
            "gb": parse_gb(ts.get(key)),
            "items": items,
        })

    g = parse_gb(ts.get("green"))
    y = parse_gb(ts.get("yellow"))
    r = parse_gb(ts.get("red"))
    other = max(0.0, used - g - y - r)

    top = []
    for i, it in enumerate(a.get("top5") or []):
        top.append({
            "name": it.get("name") or "",
            "type": it.get("type") or "",
            "path": it.get("path") or "",
            "size": it.get("size") or "",
            "gb": parse_gb(it.get("size")),
            "rank": i + 1,
        })

    return {
        "disk_name": s.get("disk_name", "C:"),
        "hostname": s.get("hostname", ""),
        "user": s.get("user", ""),
        "elevated": bool(s.get("elevated")),
        "denied": s.get("denied_total") or 0,
        "generated_at": a.get("generated_at", ""),
        "total": total,
        "used": used,
        "free": free,
        "used_pct": (used / total * 100) if total else 0,
        "green": g,
        "yellow": y,
        "red": r,
        "other": other,
        "releasable": g + y,
        "green_only": g,
        "tiers": tiers,
        "top": top,
        "overview": summ.get("overview") or "",
        "priority": summ.get("priority") or [],
        "long_term": summ.get("long_term") or [],
        "perm_note": summ.get("perm_note") or "",
        "count": {t["key"]: len(t["items"]) for t in tiers},
    }


# 四套模板共用的最小脚本：复制、toast、演示态操作提示
SHARED_JS = r"""
function toast(msg, bad){
  var t = document.getElementById('toast');
  if(!t) return;
  t.textContent = msg;
  t.className = 'show' + (bad ? ' bad' : '');
  clearTimeout(window.__tt);
  window.__tt = setTimeout(function(){ t.className = ''; }, 3200);
}
function copyText(txt, btn){
  function done(){
    if(!btn){ toast('已复制'); return; }
    var o = btn.textContent;
    btn.textContent = '已复制';
    btn.classList.add('copied');
    clearTimeout(btn.__t);
    btn.__t = setTimeout(function(){ btn.textContent = o; btn.classList.remove('copied'); }, 1300);
  }
  function fallback(){
    var ta = document.createElement('textarea');
    ta.value = txt; ta.style.position = 'fixed'; ta.style.left = '-9999px';
    document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); done(); }
    catch(err){ toast('复制失败，请手动选中文本', true); }
    document.body.removeChild(ta);
  }
  if(navigator.clipboard && window.isSecureContext){
    navigator.clipboard.writeText(txt).then(done).catch(fallback);
  } else { fallback(); }
}
document.addEventListener('click', function(ev){
  var t = ev.target;
  var cp = t.closest && t.closest('[data-copy]');
  if(cp){ ev.preventDefault(); copyText(cp.getAttribute('data-copy'), cp); return; }
  var off = t.closest && t.closest('[data-why]');
  if(off){ ev.preventDefault(); toast(off.getAttribute('data-why'), true); return; }
  var demo = t.closest && t.closest('[data-demo]');
  if(demo){ ev.preventDefault(); toast('设计稿演示 · 真实报告中此处会调用本地服务执行：' + demo.getAttribute('data-demo')); return; }
}, true);
"""
