# -*- coding: utf-8 -*-
"""方案 2 · Blackbox —— 工程终端风，近黑单色 + 酸性绿，信息密度最高。"""
from prep import e, SHARED_JS

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
:root{
  --bg:#08090a; --bg2:#0b0d0e; --ink:#e9edf0; --ink2:#9aa4ad; --ink3:#606b74; --ink4:#3d464e;
  --rule:rgba(255,255,255,.075); --rule2:rgba(255,255,255,.13);
  --acc:#b9f24a; --acc-dim:rgba(185,242,74,.13);
  --g:#4ade80; --y:#fbbf24; --r:#f87171; --o:#3f4a54;
  --mono:"JetBrains Mono","Cascadia Mono","SF Mono",ui-monospace,Consolas,monospace;
  --sans:-apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",system-ui,sans-serif;
}
html{scroll-behavior:smooth;scroll-padding-top:70px}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:13.5px;
  line-height:1.62;-webkit-font-smoothing:antialiased;font-variant-numeric:tabular-nums;
  background-image:radial-gradient(1200px 520px at 50% -18%,#12161a 0%,rgba(8,9,10,0) 70%);}
::selection{background:var(--acc);color:#08090a}
/* 顶栏 */
.bar{position:sticky;top:0;z-index:40;border-bottom:1px solid var(--rule);
  background:rgba(8,9,10,.86);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px)}
.bar-in{max-width:1060px;margin:0 auto;padding:0 32px;height:52px;display:flex;align-items:center;gap:18px;
  font-family:var(--mono);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink3)}
.bar .brand{color:var(--ink);letter-spacing:.18em;display:flex;align-items:center;gap:9px}
.bar .brand i{width:9px;height:9px;background:var(--acc);display:block}
.bar .sep{color:var(--ink4)}
.bar .r{margin-left:auto;display:flex;gap:18px}
.bar .live{color:var(--acc);display:flex;align-items:center;gap:7px}
.bar .live::before{content:"";width:5px;height:5px;border-radius:50%;background:var(--acc);
  box-shadow:0 0 0 3px rgba(185,242,74,.15);animation:pulse 2.4s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}
/* 骨架 */
.wrap{max-width:1060px;margin:0 auto;padding:0 32px 110px}
.lbl{font-family:var(--mono);font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--ink3)}
/* Hero */
.hero{padding:56px 0 34px;border-bottom:1px solid var(--rule)}
.hero .lbl{margin-bottom:16px;display:flex;align-items:center;gap:12px}
.hero .lbl::after{content:"";flex:1;height:1px;background:var(--rule)}
h1{font-size:clamp(30px,4vw,44px);line-height:1.1;letter-spacing:-.03em;font-weight:600;margin:0 0 10px}
h1 .dim{color:var(--ink3);font-weight:400}
.hero .meta{font-family:var(--mono);font-size:11px;color:var(--ink3);letter-spacing:.04em;
  display:flex;flex-wrap:wrap;gap:0 8px}
.hero .meta b{color:var(--ink2);font-weight:500}
.hero .meta span::after{content:"/";color:var(--ink4);margin-left:8px}
.hero .meta span:last-child::after{content:""}
/* 计量条 */
.gauge{margin-top:34px}
.gauge-top{display:flex;align-items:baseline;gap:14px;margin-bottom:11px}
.gauge-num{font-family:var(--mono);font-size:clamp(38px,5vw,54px);font-weight:600;letter-spacing:-.05em;
  line-height:.9;color:var(--ink)}
.gauge-unit{font-family:var(--mono);font-size:12px;letter-spacing:.16em;text-transform:uppercase;
  color:var(--ink3)}
.gauge-pct{margin-left:auto;font-family:var(--mono);font-size:12px;color:var(--acc);letter-spacing:.1em}
.gauge-bar{position:relative;height:16px;display:flex;background:var(--bg2);
  border:1px solid var(--rule2);overflow:hidden}
.gauge-bar i{display:block;height:100%}
.gauge-bar i.g{background:var(--g)} .gauge-bar i.y{background:var(--y)}
.gauge-bar i.r{background:var(--r)} .gauge-bar i.o{background:var(--o)}
.gauge-bar::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:repeating-linear-gradient(90deg,transparent 0 13px,rgba(8,9,10,.75) 13px 15px)}
.gauge-scale{display:flex;justify-content:space-between;margin-top:7px;font-family:var(--mono);
  font-size:10px;color:var(--ink4);letter-spacing:.08em}
/* 数据键值 */
.kv-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin-top:30px;
  border-top:1px solid var(--rule)}
.kv-grid > div{padding:16px 0 4px;border-right:1px solid var(--rule)}
.kv-grid > div:last-child{border-right:none}
.kv-grid .k{font-family:var(--mono);font-size:9.5px;letter-spacing:.18em;text-transform:uppercase;
  color:var(--ink3);margin-bottom:6px}
.kv-grid .v{font-family:var(--mono);font-size:19px;font-weight:600;letter-spacing:-.02em}
.kv-grid .v small{font-size:11px;font-weight:400;color:var(--ink3);margin-left:5px;letter-spacing:0}
.kv-grid .v.hi{color:var(--acc)}
/* 图例 */
.key{display:flex;flex-wrap:wrap;gap:0 26px;margin-top:18px;font-family:var(--mono);font-size:10.5px;
  color:var(--ink2);letter-spacing:.03em}
.key span{display:inline-flex;align-items:center;gap:8px}
.key i{width:9px;height:9px;display:block}
/* 区块标题 */
.sec{margin-top:58px}
.sec-h{display:flex;align-items:center;gap:14px;margin-bottom:2px}
.sec-h .no{font-family:var(--mono);font-size:10.5px;color:var(--acc);letter-spacing:.14em;
  border:1px solid rgba(185,242,74,.35);padding:1px 7px}
.sec-h h2{font-size:15px;font-weight:600;letter-spacing:.02em;margin:0}
.sec-h .fill{flex:1;height:1px;background:var(--rule)}
.sec-h .note{font-family:var(--mono);font-size:10px;color:var(--ink4);letter-spacing:.1em;
  text-transform:uppercase}
/* 排行表 */
.tbl{margin-top:20px;border-top:1px solid var(--rule2)}
.tbl .hd,.tbl .tr{display:grid;grid-template-columns:34px minmax(0,1fr) 120px 84px 56px;gap:16px;
  align-items:center;padding:11px 10px 11px 0}
.tbl .hd{font-family:var(--mono);font-size:9.5px;letter-spacing:.18em;text-transform:uppercase;
  color:var(--ink4);border-bottom:1px solid var(--rule);padding-top:0;padding-bottom:8px}
.tbl .tr{border-bottom:1px solid var(--rule);transition:background .14s}
.tbl .tr:hover{background:rgba(255,255,255,.025)}
.tbl .rk{font-family:var(--mono);font-size:10.5px;color:var(--ink4);letter-spacing:.06em}
.tbl .nm{font-size:13.2px;font-weight:500;display:flex;align-items:baseline;gap:9px;flex-wrap:wrap;
  min-width:0}
.tbl .ty{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;
  color:var(--ink3);border:1px solid var(--rule2);padding:0 5px;white-space:nowrap}
.tbl .pth{font-family:var(--mono);font-size:10.5px;color:var(--ink4);margin-top:2px;
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap;user-select:text;cursor:text}
.tbl .sh{height:5px;background:var(--bg2);border:1px solid var(--rule);position:relative}
.tbl .sh i{display:block;height:100%;background:var(--ink2)}
.tbl .tr:nth-child(2) .sh i{background:var(--acc)}
.tbl .sz{font-family:var(--mono);font-size:12.5px;font-weight:500;text-align:right;white-space:nowrap}
.tbl .pc{font-family:var(--mono);font-size:10.5px;color:var(--ink3);text-align:right}
/* 建议 */
.lede{margin:22px 0 0;font-size:15px;line-height:1.8;color:var(--ink);max-width:74ch;letter-spacing:-.005em}
.lede b{color:var(--acc);font-weight:600}
ol.pri{list-style:none;margin:26px 0 0;padding:0;border-top:1px solid var(--rule)}
ol.pri li{counter-increment:p;display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;
  padding:12px 0;border-bottom:1px solid var(--rule);font-size:12.8px;color:var(--ink2);
  transition:background .14s}
ol.pri li:hover{background:rgba(255,255,255,.02)}
ol.pri li::before{content:counter(p,decimal-leading-zero);font-family:var(--mono);font-size:10.5px;
  color:var(--acc);letter-spacing:.08em;padding-top:2px}
ol.pri li > span{min-width:0;max-width:78ch}
ol.pri li b{color:var(--ink);font-weight:600}
/* 筛选 */
.tools{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:26px 0 6px;
  padding:12px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.tools .lbl{margin-right:4px}
.f{font:inherit;font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;
  color:var(--ink3);background:transparent;border:1px solid var(--rule2);padding:5px 10px;
  cursor:pointer;transition:.14s}
.f:hover{color:var(--ink);border-color:var(--ink3)}
.f[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:#08090a;font-weight:600}
.f .c{opacity:.6;margin-left:5px}
.tools .srch{margin-left:auto;display:flex;align-items:center;gap:0;border-bottom:1px solid var(--rule2)}
.tools .srch input{font:inherit;font-family:var(--mono);font-size:11px;color:var(--ink);
  background:transparent;border:0;padding:5px 6px;width:210px;letter-spacing:.02em}
.tools .srch input::placeholder{color:var(--ink4)}
.tools .srch input:focus{outline:none}
.tools .srch span{font-family:var(--mono);font-size:11px;color:var(--acc);padding-right:2px}
.tools .srch:focus-within{border-color:var(--acc)}
/* 三级 */
.tblock{margin-top:34px}
.th{display:flex;align-items:center;gap:12px;padding:9px 0;border-bottom:1px solid var(--rule2)}
.th .rail{width:3px;height:14px;display:block}
.th .rail.g{background:var(--g)} .th .rail.y{background:var(--y)} .th .rail.r{background:var(--r)}
.th .code{font-family:var(--mono);font-size:9.5px;letter-spacing:.18em;color:var(--ink3)}
.th h3{font-size:13.5px;font-weight:600;margin:0;letter-spacing:.02em}
.th .n{font-family:var(--mono);font-size:10px;color:var(--ink4);letter-spacing:.1em}
.th .sz{margin-left:auto;font-family:var(--mono);font-size:12px;color:var(--ink2)}
.tdesc{font-size:12px;color:var(--ink3);margin:10px 0 4px;max-width:70ch}
/* 条目 */
details.it{border-bottom:1px solid var(--rule)}
details.it>summary{list-style:none;cursor:pointer;display:grid;
  grid-template-columns:16px minmax(0,1fr) 92px;gap:14px;align-items:center;padding:12px 10px 12px 0;
  transition:background .14s}
details.it>summary::-webkit-details-marker{display:none}
details.it>summary:hover{background:rgba(255,255,255,.028)}
details.it[open]>summary{background:rgba(185,242,74,.05)}
.mk{font-family:var(--mono);font-size:10px;color:var(--ink4);transition:transform .18s,color .18s;
  text-align:center}
details[open] .mk{transform:rotate(90deg);color:var(--acc)}
.it .t{min-width:0}
.it .t1{display:flex;align-items:baseline;gap:9px;flex-wrap:wrap;font-size:13.2px;font-weight:500}
.it .ty{font-family:var(--mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;
  color:var(--ink3);border:1px solid var(--rule2);padding:0 5px}
.it .pth{display:block;font-family:var(--mono);font-size:10.5px;color:var(--ink4);margin-top:2px;
  overflow:hidden;text-overflow:ellipsis;white-space:nowrap;user-select:text;cursor:text;
  max-width:100%}
.it .sz{font-family:var(--mono);font-size:12.5px;text-align:right;white-space:nowrap}
.it .d{padding:4px 0 20px 30px;display:grid;grid-template-columns:minmax(0,1fr) 236px;gap:34px}
.it .d p{margin:12px 0 0;font-size:12.6px;color:var(--ink2);line-height:1.7;max-width:66ch}
.it .kv{display:flex;gap:10px;font-family:var(--mono);font-size:11px;margin-top:9px;color:var(--ink2)}
.it .kv .k{color:var(--ink4);flex:0 0 58px;letter-spacing:.06em}
.it .warn{border-left:2px solid var(--y);background:rgba(251,191,36,.06);padding:9px 12px;
  font-size:12px;color:#e8c37a;margin-top:12px;line-height:1.65}
.it .info{border-left:2px solid var(--acc);background:var(--acc-dim);padding:9px 12px;
  font-size:12px;color:#cfe89a;margin-top:12px;line-height:1.65}
ul.todo{margin:12px 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:6px}
ul.todo li{position:relative;padding-left:16px;font-size:12.4px;color:var(--ink2);line-height:1.65}
ul.todo li::before{content:"–";position:absolute;left:0;color:var(--ink4);font-family:var(--mono)}
/* 构成 */
.brk{margin-top:18px;border:1px solid var(--rule);background:var(--bg2)}
.brk-h{display:flex;justify-content:space-between;padding:7px 11px;font-family:var(--mono);
  font-size:9.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--ink4);
  border-bottom:1px solid var(--rule)}
.brk table{width:100%;border-collapse:collapse}
.brk td{padding:5px 11px;border-bottom:1px solid var(--rule);font-size:11.5px}
.brk tr:last-child td{border-bottom:none}
.brk tr:hover td{background:rgba(255,255,255,.02)}
.brk td.nm{font-family:var(--mono);font-size:10.8px;color:var(--ink2);word-break:break-all;
  user-select:text}
.brk td.nm.l2{padding-left:24px;color:var(--ink3)}
.brk td.sz{text-align:right;font-family:var(--mono);font-size:10.8px;white-space:nowrap;color:var(--ink)}
.brk td.ic{width:18px;padding-right:0}
.brk .kd{display:block;width:5px;height:5px;background:var(--ink4)}
.brk .kd.dir{background:var(--acc);opacity:.8}
/* 路径 / 命令 */
.paths{margin-top:18px}
.paths .h{font-family:var(--mono);font-size:9.5px;letter-spacing:.16em;text-transform:uppercase;
  color:var(--ink4);margin-bottom:7px}
.paths ul{list-style:none;margin:0;padding:0}
.paths li{display:flex;align-items:center;gap:10px;font-family:var(--mono);font-size:10.8px;
  color:var(--ink2);padding:5px 0;border-bottom:1px solid var(--rule)}
.paths li span{flex:1;min-width:0;word-break:break-all;user-select:text;cursor:text}
.cp{font:inherit;font-family:var(--mono);font-size:9px;letter-spacing:.12em;text-transform:uppercase;
  color:var(--ink4);background:transparent;border:1px solid var(--rule2);padding:2px 6px;
  cursor:pointer;transition:.14s;white-space:nowrap}
.cp:hover{color:var(--acc);border-color:var(--acc)}
.cp.copied{color:#08090a;background:var(--acc);border-color:var(--acc)}
code.cmd{display:block;position:relative;margin-top:10px;font-family:var(--mono);font-size:11.5px;
  color:var(--ink);background:var(--bg2);border:1px solid var(--rule2);border-left:2px solid var(--acc);
  padding:9px 66px 9px 12px;white-space:pre-wrap;word-break:break-all;line-height:1.6}
code.cmd .cp{position:absolute;right:7px;top:7px}
/* 操作 */
.acts{display:flex;flex-direction:column;gap:6px}
.acts .lbl{margin-bottom:4px}
.b{font:inherit;font-size:12px;font-weight:500;letter-spacing:.02em;padding:9px 12px;cursor:pointer;
  border:1px solid var(--rule2);background:transparent;color:var(--ink);transition:.14s;
  display:flex;align-items:center;justify-content:space-between;gap:8px;text-align:left}
.b:hover{border-color:var(--acc);color:var(--acc);background:var(--acc-dim)}
.b:active{transform:translateY(1px)}
.b .k{font-family:var(--mono);font-size:9.5px;letter-spacing:.14em;color:var(--ink4)}
.b:hover .k{color:var(--acc)}
.b.pri{background:var(--acc);border-color:var(--acc);color:#08090a;font-weight:600}
.b.pri .k{color:rgba(8,9,10,.55)}
.b.pri:hover{background:#cdf86f;color:#08090a}
.b.dgr{color:#fca5a5;border-color:rgba(248,113,113,.3)}
.b.dgr:hover{background:rgba(248,113,113,.1);border-color:var(--r);color:#fecaca}
.b.off{color:var(--ink4);border-style:dashed;cursor:help}
.b.off:hover{color:var(--ink3);border-color:var(--rule2);background:transparent}
.b.off .k{opacity:.6}
.acts .tip{font-size:11px;color:var(--ink4);line-height:1.65;margin-top:8px;padding-top:9px;
  border-top:1px solid var(--rule)}
:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
/* 长期 */
.lt{margin-top:22px;border-top:1px solid var(--rule)}
.lt div{display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;padding:11px 0;
  border-bottom:1px solid var(--rule);font-size:12.5px;color:var(--ink2);line-height:1.65}
.lt div:hover{background:rgba(255,255,255,.02)}
.lt div i{font-family:var(--mono);font-size:10px;color:var(--ink4);font-style:normal;letter-spacing:.08em;
  padding-top:2px}
footer{max-width:1060px;margin:0 auto;padding:26px 32px 80px;border-top:1px solid var(--rule);
  font-family:var(--mono);font-size:10px;letter-spacing:.06em;color:var(--ink4);line-height:1.9}
#toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,14px);opacity:0;
  background:var(--acc);color:#08090a;font-family:var(--mono);font-size:11px;letter-spacing:.04em;
  padding:10px 16px;box-shadow:0 18px 44px -14px #000;pointer-events:none;z-index:99;
  max-width:min(560px,88vw);line-height:1.6;transition:opacity .2s,transform .2s}
#toast.show{opacity:1;transform:translate(-50%,0)}
#toast.bad{background:var(--r);color:#1a0505}
.empty{display:none;padding:44px 0;font-family:var(--mono);font-size:11px;color:var(--ink4);
  letter-spacing:.08em}
.empty.on{display:block}
@media (max-width:900px){
  .bar-in,.wrap,footer{padding-left:18px;padding-right:18px}
  .bar .r{display:none}
  .kv-grid{grid-template-columns:1fr 1fr}
  .kv-grid > div:nth-child(2){border-right:none}
  .it .d{grid-template-columns:1fr;gap:0;padding-left:0}
  .tbl .hd,.tbl .tr{grid-template-columns:26px minmax(0,1fr) 76px}
  .tbl .sh,.tbl .pc{display:none}
  .tbl .hd > span:nth-child(4),.tbl .hd > span:nth-child(5){display:none}
  .it>summary{grid-template-columns:14px minmax(0,1fr) 78px;gap:10px}
  .tools .srch{margin-left:0;width:100%}
  .tools .srch input{width:100%}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""

JS = r"""
(function(){
  var q = document.getElementById('q');
  var chips = [].slice.call(document.querySelectorAll('.f[data-tier]'));
  var cur = 'all';
  function apply(){
    var kw = (q.value || '').trim().toLowerCase();
    var n = 0;
    [].slice.call(document.querySelectorAll('details.it')).forEach(function(el){
      var ok = (cur === 'all' || el.getAttribute('data-tier') === cur) &&
               (!kw || (el.getAttribute('data-kw') || '').indexOf(kw) > -1);
      el.style.display = ok ? '' : 'none';
      if(ok) n++;
    });
    document.querySelectorAll('.tblock').forEach(function(b){
      var any = [].slice.call(b.querySelectorAll('details.it')).some(function(el){
        return el.style.display !== 'none'; });
      b.style.display = any ? '' : 'none';
    });
    document.getElementById('cnt').textContent = String(n).padStart(2, '0');
    document.getElementById('empty').classList.toggle('on', n === 0);
  }
  chips.forEach(function(c){
    c.addEventListener('click', function(){
      cur = c.getAttribute('data-tier');
      chips.forEach(function(x){ x.setAttribute('aria-pressed', x === c ? 'true' : 'false'); });
      apply();
    });
  });
  q.addEventListener('input', apply);
  apply();
})();
"""


def _pct(v, base):
    return max(0.0, min(100.0, v / base * 100)) if base else 0.0


def _rows(d):
    out = []
    mx = max([x["gb"] for x in d["top"]] + [1])
    for x in d["top"]:
        out.append(
            '<div class="tr"><span class="rk">%02d</span>'
            '<div><div class="nm">%s<span class="ty">%s</span></div>'
            '<div class="pth" title="%s">%s</div></div>'
            '<div class="sh"><i style="width:%.0f%%"></i></div>'
            '<span class="sz">%s</span><span class="pc">%.1f%%</span></div>'
            % (x["rank"], e(x["name"]), e(x["type"]), e(x["path"]), e(x["path"]),
               x["gb"] / mx * 100, e(x["size"]), _pct(x["gb"], d["used"])))
    return "".join(out)


def _brk(it):
    if not it["breakdown"]:
        return ""
    rows = "".join(
        '<tr><td class="ic"><i class="kd %s"></i></td><td class="nm%s">%s</td>'
        '<td class="sz">%s</td></tr>'
        % (r["kind"], " l2" if r["level"] > 1 else "", e(r["name"]), e(r["size"]))
        for r in it["breakdown"])
    return ('<div class="brk"><div class="brk-h"><span>INTERNAL · SIZE DESC</span>'
            '<span>%d</span></div><table>%s</table></div>' % (len(it["breakdown"]), rows))


def _paths(it):
    if len(it["paths"]) <= 1:
        return ""
    lis = "".join('<li><span>%s</span><button class="cp" data-copy="%s">COPY</button></li>'
                  % (e(p), e(p)) for p in it["paths"])
    return '<div class="paths"><div class="h">%d PATHS</div><ul>%s</ul></div>' % (len(it["paths"]), lis)


def _cmds(it):
    out = []
    for c in it["cmds"]:
        if c.get("label"):
            out.append('<div class="kv"><span class="k">CMD</span><span>%s</span></div>'
                       % e(c["label"]))
        out.append('<code class="cmd"><button class="cp" data-copy="%s">COPY</button>%s</code>'
                   % (e(c["cmd"]), e(c["cmd"])))
    return "".join(out)


def _item(it, tier):
    kw = e((it["title"] + " " + it["path"] + " " + it["type"] + " " + it["desc"]).lower())
    left = []
    if it["desc"]:
        left.append("<p>%s</p>" % e(it["desc"]))
    if it["close"]:
        left.append('<div class="kv"><span class="k">CLOSE</span><span>%s</span></div>' % e(it["close"]))
    if it["risk"]:
        left.append('<div class="warn">%s</div>' % e(it["risk"]))
    if it["note"]:
        left.append('<div class="info">%s</div>' % e(it["note"]))
    if it["steps"]:
        left.append('<ul class="todo">%s</ul>' % "".join("<li>%s</li>" % e(s) for s in it["steps"]))
    left.append(_brk(it))
    left.append(_paths(it))
    left.append(_cmds(it))

    acts = ['<div class="lbl">ACTION</div>']
    if it["trash"]:
        acts.append('<button class="b pri" data-demo="移到回收站"><span>移到回收站</span>'
                    '<span class="k">RECYCLE</span></button>')
    else:
        why = it["trash_note"] or "该目录混有用户数据或运行必需文件，没有已核实的安全删除路径。"
        acts.append('<button class="b off" data-why="%s"><span>移到回收站</span>'
                    '<span class="k">N/A</span></button>' % e(why))
    if it["trash"] and tier == "green":
        acts.append('<button class="b dgr" data-demo="永久删除"><span>直接删除</span>'
                    '<span class="k">RM</span></button>')
    else:
        why = ("黄灯/红灯项含用户数据，只允许移入回收站（可还原）。" if it["trash"]
               else (it["trash_note"] or "没有已核实的安全删除路径。"))
        acts.append('<button class="b off" data-why="%s"><span>直接删除</span>'
                    '<span class="k">N/A</span></button>' % e(why))
    if it["openable"]:
        acts.append('<button class="b" data-demo="在资源管理器中定位"><span>%s</span>'
                    '<span class="k">OPEN</span></button>' % e(it["open_label"]))
    else:
        acts.append('<button class="b off" data-why="该路径无法在此报告中直接定位。">'
                    '<span>在资源管理器打开</span><span class="k">N/A</span></button>')

    tip = ('RECYCLE 可还原，需清空回收站才真正释放；RM 立即释放且不可恢复。'
           '所有操作单次只作用于列出的路径。' if tier == "green"
           else 'OPEN 只定位查看，不会删除任何文件。')
    return (
        '<details class="it" data-tier="%s" data-kw="%s"><summary>'
        '<span class="mk">▸</span>'
        '<span class="t"><span class="t1">%s<span class="ty">%s</span></span>'
        '<span class="pth" title="可拖选复制">%s</span></span>'
        '<span class="sz">%s</span></summary>'
        '<div class="d"><div>%s</div><div class="acts">%s<div class="tip">%s</div></div></div>'
        '</details>'
        % (tier, kw, e(it["title"]), e(it["type"]), e(it["path"]), e(it["size"]),
           "".join(left), "".join(acts), e(tip)))


def build(d):
    used = d["used"]
    segs = [("g", d["green"]), ("y", d["yellow"]), ("r", d["red"]), ("o", d["other"])]
    bar = "".join('<i class="%s" style="width:%.2f%%"></i>' % (c, _pct(v, used)) for c, v in segs)
    key = "".join(
        '<span><i style="background:var(--%s)"></i>%s <b style="color:var(--ink2)">%.1f GB</b>'
        '</span>' % (c, n, v)
        for c, n, v in [("g", "可自动清理", d["green"]), ("y", "需人工判断", d["yellow"]),
                        ("r", "谨慎清理", d["red"]), ("o", "系统及其他", d["other"])])

    tiers = []
    code = {"green": "GREEN", "yellow": "YELLOW", "red": "RED"}
    for t in d["tiers"]:
        if not t["items"]:
            continue
        tiers.append(
            '<div class="tblock"><div class="th"><span class="rail %s"></span>'
            '<span class="code">%s</span><h3>%s</h3><span class="n">%02d ITEMS</span>'
            '<span class="sz">%s</span></div><p class="tdesc">%s</p>%s</div>'
            % (t["key"][0], code[t["key"]], e(t["title"]), len(t["items"]), e(t["stat"]),
               e(t["desc"]), "".join(_item(it, t["key"]) for it in t["items"])))

    pri = "".join("<li><span>%s</span></li>" % p for p in d["priority"])
    lt = "".join('<div><i>%02d</i><span>%s</span></div>' % (i + 1, e(x))
                 for i, x in enumerate(d["long_term"]))
    total_items = sum(d["count"].values())

    body = f"""
<div class="bar"><div class="bar-in">
  <span class="brand"><i></i>STORAGE-ANALYZER</span>
  <span class="sep">/</span><span>{e(d['disk_name'])}</span>
  <span class="sep">/</span><span>READ-ONLY</span>
  <span class="r"><span class="live">SCAN OK</span><span>{e(d['generated_at'])}</span></span>
</div></div>
<div class="wrap">
  <div class="hero">
    <div class="lbl">DISK REPORT · {e(d['disk_name'])} · {e(d['hostname'])}</div>
    <h1>{e(d['disk_name'])} 盘空间分析<span class="dim"> / 逐项清单</span></h1>
    <div class="meta">
      <span><b>{e(d['user'])}</b></span>
      <span>{'ADMIN' if d['elevated'] else 'USER · %d DIRS DENIED' % d['denied']}</span>
      <span>{e(d['generated_at'])}</span>
      <span>NO WRITE PERFORMED</span>
    </div>
    <div class="gauge">
      <div class="gauge-top">
        <span class="gauge-num">{d['used']:.1f}</span>
        <span class="gauge-unit">GB / {d['total']:.0f} GB 已用</span>
        <span class="gauge-pct">{d['used_pct']:.0f}% FULL</span>
      </div>
      <div class="gauge-bar">{bar}</div>
      <div class="gauge-scale"><span>0</span><span>{d['total']*0.25:.0f}</span>
        <span>{d['total']*0.5:.0f}</span><span>{d['total']*0.75:.0f}</span>
        <span>{d['total']:.0f} GB</span></div>
      <div class="key">{key}</div>
    </div>
    <div class="kv-grid">
      <div><div class="k">TOTAL</div><div class="v">{d['total']:.0f}<small>GB</small></div></div>
      <div><div class="k">FREE</div><div class="v">{d['free']:.1f}<small>GB</small></div></div>
      <div><div class="k">RELEASABLE · GREEN</div><div class="v hi">{d['green_only']:.1f}<small>GB</small></div></div>
      <div><div class="k">MAX · GREEN+YELLOW</div><div class="v">{d['releasable']:.1f}<small>GB</small></div></div>
    </div>
  </div>

  <section class="sec">
    <div class="sec-h"><span class="no">02</span><h2>占用排行</h2><span class="fill"></span>
      <span class="note">TOP {len(d['top'])} · BY SIZE</span></div>
    <div class="tbl">
      <div class="hd"><span>RANK</span><span>ITEM / PATH</span><span>SHARE</span>
        <span style="text-align:right">SIZE</span><span style="text-align:right">%</span></div>
      {_rows(d)}
    </div>
  </section>

  <section class="sec">
    <div class="sec-h"><span class="no">03</span><h2>执行建议</h2><span class="fill"></span>
      <span class="note">BY GAIN / RISK</span></div>
    <p class="lede">{d['overview']}</p>
    <ol class="pri">{pri}</ol>
  </section>

  <section class="sec">
    <div class="sec-h"><span class="no">04—06</span><h2>逐项清单</h2><span class="fill"></span>
      <span class="note">VISIBLE <span id="cnt">{total_items:02d}</span> / {total_items:02d}</span></div>
    <div class="tools">
      <span class="lbl">FILTER</span>
      <button class="f" data-tier="all" aria-pressed="true">ALL<span class="c">{total_items}</span></button>
      <button class="f" data-tier="green" aria-pressed="false">GREEN<span class="c">{d['count']['green']}</span></button>
      <button class="f" data-tier="yellow" aria-pressed="false">YELLOW<span class="c">{d['count']['yellow']}</span></button>
      <button class="f" data-tier="red" aria-pressed="false">RED<span class="c">{d['count']['red']}</span></button>
      <div class="srch"><span>/</span><input id="q" type="search" placeholder="grep 名称 / 路径 / 类型"
        aria-label="搜索条目"></div>
    </div>
    {''.join(tiers)}
    <div class="empty" id="empty">NO MATCH · 清空关键词或切换 FILTER 重试</div>
  </section>

  <section class="sec">
    <div class="sec-h"><span class="no">07</span><h2>长期优化建议</h2><span class="fill"></span>
      <span class="note">HABITS &gt; CLEANUPS</span></div>
    <div class="lt">{lt}</div>
  </section>
</div>
<footer>STORAGE-ANALYZER · REPORT · 体积为扫描时刻估算值（系统文件 / 卷影副本 / 硬链接可能造成少量偏差）<br>
删除前请确认路径 · 路径可拖选复制，或点 COPY · 所有写操作需在本地服务运行时逐项确认</footer>
<div id="toast"></div>
"""
    return ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>方案 B · Blackbox — C 盘空间分析</title><style>' + CSS + '</style></head><body>'
            + body + '<script>' + SHARED_JS + JS + '</script></body></html>')
