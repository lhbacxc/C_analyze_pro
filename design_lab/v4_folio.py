# -*- coding: utf-8 -*-
"""方案 4 · Folio —— 编辑排版风：暖白纸色、衬线标题、章节编号、旁注栏、环形图。"""
from prep import e, SHARED_JS

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
:root{
  --paper:#f7f4ed; --paper2:#fbf9f4; --ink:#1b1a17; --ink2:#56504a; --ink3:#8a837a;
  --rule:rgba(27,26,23,.13); --rule2:rgba(27,26,23,.24);
  --seal:#a8342a; --seal-soft:rgba(168,52,42,.09);
  --moss:#2f5d46; --amber:#8a6100; --rust:#a8342a; --stone:#c9bda6;
  --serif:"Noto Serif SC","Source Han Serif SC","Songti SC",SimSun,Georgia,"Times New Roman",serif;
  --sans:-apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",system-ui,sans-serif;
  --mono:"SF Mono","Cascadia Mono",ui-monospace,Consolas,monospace;
}
html{scroll-behavior:smooth;scroll-padding-top:30px}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:14px;
  line-height:1.8;-webkit-font-smoothing:antialiased;font-variant-numeric:tabular-nums;
  background-image:radial-gradient(900px 460px at 82% -8%,#fffdf8 0%,rgba(247,244,237,0) 60%)}
::selection{background:rgba(168,52,42,.16)}
.page{max-width:1120px;margin:0 auto;padding:0 44px}
/* 报头 */
.masthead{padding:46px 0 0}
.mh-top{display:flex;align-items:baseline;justify-content:space-between;gap:20px;
  font-size:10.5px;letter-spacing:.22em;text-transform:uppercase;color:var(--ink3);
  border-bottom:1px solid var(--ink);padding-bottom:9px}
.mh-top b{color:var(--ink);font-weight:600;letter-spacing:.18em}
.mh-mid{display:flex;align-items:flex-end;justify-content:space-between;gap:32px;padding:30px 0 26px;
  border-bottom:1px solid var(--rule2)}
h1{font-family:var(--serif);font-size:clamp(34px,5.2vw,56px);line-height:1.12;letter-spacing:.01em;
  font-weight:700;margin:0;text-wrap:balance}
h1 em{font-style:normal;color:var(--seal)}
.mh-note{max-width:270px;font-size:12px;line-height:1.85;color:var(--ink2);padding-bottom:8px;
  border-left:1px solid var(--rule2);padding-left:16px}
.mh-note b{display:block;font-size:10px;letter-spacing:.18em;text-transform:uppercase;
  color:var(--ink3);margin-bottom:5px;font-weight:600}
.mh-bot{display:flex;flex-wrap:wrap;gap:6px 26px;padding:12px 0;font-size:11px;color:var(--ink3);
  letter-spacing:.06em;border-bottom:1px solid var(--ink)}
.mh-bot span b{color:var(--ink);font-weight:600;letter-spacing:.02em}
/* 章节 */
section{padding:46px 0 0}
.sec{display:grid;grid-template-columns:minmax(0,1fr) 258px;gap:56px;align-items:start}
.sec-h{display:flex;align-items:baseline;gap:16px;margin-bottom:22px}
.sec-h .rn{font-family:var(--serif);font-size:15px;color:var(--seal);letter-spacing:.1em;
  font-weight:600;flex:0 0 auto;min-width:34px}
.sec-h h2{font-family:var(--serif);font-size:23px;font-weight:700;margin:0;letter-spacing:.02em}
.sec-h .fill{flex:1;height:1px;background:var(--rule);margin-bottom:7px}
.sec-h .tag{font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--ink3);
  white-space:nowrap}
/* 旁注 */
.marg{font-size:11.5px;line-height:1.85;color:var(--ink2);padding-top:4px}
.marg h4{font-size:9.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--ink3);
  margin:0 0 8px;font-weight:600;border-bottom:1px solid var(--rule);padding-bottom:6px}
.marg p{margin:0 0 10px}
.marg .fig{font-family:var(--serif);font-size:15px;color:var(--ink);font-weight:600}
/* Hero */
.hero{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;align-items:center;
  padding-top:38px}
.big{display:flex;align-items:baseline;gap:12px;margin-bottom:14px}
.big .n{font-family:var(--serif);font-size:clamp(56px,8vw,86px);line-height:.86;font-weight:700;
  letter-spacing:-.02em}
.big .u{font-family:var(--serif);font-size:11px;letter-spacing:.22em;color:var(--ink3);
  writing-mode:vertical-rl;transform:rotate(180deg);height:52px;display:flex;align-items:center;
  text-transform:uppercase}
.lead{font-family:var(--serif);font-size:16.5px;line-height:1.95;color:var(--ink);margin:0;
  max-width:60ch;letter-spacing:.005em}
.lead b{font-weight:700;background:linear-gradient(180deg,transparent 68%,var(--seal-soft) 68%)}
.rule-set{display:flex;flex-direction:column;gap:0;margin-top:26px;border-top:1px solid var(--ink)}
.rule-set .r{display:flex;align-items:baseline;gap:10px;padding:8px 0;border-bottom:1px solid var(--rule)}
.rule-set .k{font-size:11px;letter-spacing:.1em;color:var(--ink3);text-transform:uppercase;
  min-width:96px}
.rule-set .ld{flex:1;border-bottom:1px dotted var(--rule2);transform:translateY(-4px)}
.rule-set .v{font-family:var(--serif);font-size:15px;font-weight:600}
/* 环形图 */
.figwrap{display:flex;flex-direction:column;align-items:center;gap:20px}
.donut{position:relative;width:196px;height:196px;border-radius:50%;
  box-shadow:0 0 0 1px rgba(27,26,23,.1), inset 0 0 0 1px rgba(27,26,23,.04)}
.donut .hole{position:absolute;inset:42px;background:var(--paper);border-radius:50%;
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px}
.donut .hole .p{font-family:var(--serif);font-size:30px;font-weight:700;line-height:1;letter-spacing:-.01em}
.donut .hole .l{font-size:9.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--ink3)}
.dl{width:100%;display:flex;flex-direction:column;gap:5px;margin-top:2px}
.dl div{display:grid;grid-template-columns:11px 1fr auto auto;gap:8px;align-items:center;
  font-size:11.5px;color:var(--ink2);padding-bottom:4px;border-bottom:1px solid var(--rule)}
.dl i{width:8px;height:8px;display:block}
.dl .v{font-family:var(--serif);font-weight:600;color:var(--ink);font-size:12.5px}
.dl .pc{color:var(--ink3);font-size:10.5px;min-width:34px;text-align:right}
/* 排行 */
.rank-list{border-top:1px solid var(--ink)}
.rank{display:grid;grid-template-columns:30px minmax(0,1fr) auto;gap:14px;align-items:baseline;
  padding:11px 0;border-bottom:1px solid var(--rule)}
.rank .i{font-family:var(--serif);font-size:12px;color:var(--ink3);letter-spacing:.06em}
.rank .nm{font-family:var(--serif);font-size:15px;font-weight:600;letter-spacing:.01em}
.rank .nm .ty{font-family:var(--sans);font-size:10px;font-weight:500;color:var(--ink3);
  letter-spacing:.1em;margin-left:9px;text-transform:uppercase}
.rank .p{font-family:var(--mono);font-size:10.5px;color:var(--ink3);margin-top:3px;
  word-break:break-all;user-select:text;cursor:text}
.rank .bar{grid-column:2/3;height:3px;background:rgba(27,26,23,.07);margin:6px 0 4px;
  position:relative;border-radius:0 2px 2px 0}
.rank .bar i{position:absolute;left:0;top:0;height:3px;background:rgba(27,26,23,.62);
  display:block;border-radius:0 2px 2px 0}
.rank .sz{font-family:var(--serif);font-size:15px;font-weight:600;text-align:right;white-space:nowrap}
/* 建议 */
.prio{counter-reset:p;list-style:none;margin:0;padding:0;border-top:1px solid var(--ink)}
.prio li{counter-increment:p;display:grid;grid-template-columns:36px minmax(0,1fr);gap:16px;
  padding:13px 0;border-bottom:1px solid var(--rule);font-size:13.4px;line-height:1.8;
  color:var(--ink2)}
.prio li::before{content:counter(p,upper-roman);font-family:var(--serif);font-size:11.5px;
  color:var(--seal);letter-spacing:.06em;padding-top:3px}
.prio li b{color:var(--ink);font-weight:600}
/* 条目 */
.tier{margin-top:38px}
.tier-h{display:flex;align-items:baseline;gap:12px;padding-bottom:9px;border-bottom:1.5px solid var(--ink)}
.tier-h .mk{width:7px;height:7px;display:block;transform:rotate(45deg);margin-bottom:3px}
.tier-h h3{font-family:var(--serif);font-size:17px;font-weight:700;margin:0;letter-spacing:.03em}
.tier-h .n{font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink3)}
.tier-h .sum{margin-left:auto;font-family:var(--serif);font-size:14px;font-weight:600}
.tdesc{font-size:12px;color:var(--ink3);margin:9px 0 0;line-height:1.8;max-width:62ch}
details.it{border-bottom:1px solid var(--rule)}
details.it>summary{list-style:none;cursor:pointer;display:flex;align-items:baseline;gap:10px;
  padding:12px 0 11px;transition:padding .16s}
details.it>summary::-webkit-details-marker{display:none}
details.it>summary:hover{background:linear-gradient(90deg,rgba(27,26,23,.028),transparent 70%)}
details.it>summary:hover .ti{color:var(--seal)}
.it .no{font-family:var(--serif);font-size:10.5px;color:var(--ink3);flex:0 0 22px;
  letter-spacing:.04em;padding-top:1px}
.it .ti{font-family:var(--serif);font-size:14.5px;font-weight:600;letter-spacing:.01em;
  transition:color .16s;flex:0 1 auto;min-width:0}
.it .ty{font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink3);
  flex:0 0 auto;padding-top:2px}
.it .ld{flex:1;border-bottom:1px dotted var(--rule2);transform:translateY(-4px);min-width:16px}
.it .sz{font-family:var(--serif);font-size:14px;font-weight:600;flex:0 0 auto}
.it .cx{font-size:9px;color:var(--ink3);flex:0 0 10px;transition:transform .18s;padding-top:3px}
details[open] .cx{transform:rotate(90deg);color:var(--seal)}
.it .d{padding:4px 0 24px 32px;display:grid;grid-template-columns:minmax(0,1fr) 208px;gap:40px}
.it .d p{margin:0 0 10px;font-size:13.2px;line-height:1.85;color:var(--ink2);max-width:64ch}
.it .path{margin:0 0 12px;font-family:var(--mono);font-size:11px;color:var(--ink3);
  word-break:break-all;user-select:text;cursor:text;line-height:1.7}
.it .kv{display:flex;gap:12px;font-size:12.2px;color:var(--ink2);margin-bottom:7px}
.it .kv .k{color:var(--ink3);flex:0 0 58px;font-size:11px;letter-spacing:.06em}
.it .warn{background:rgba(138,97,0,.07);border-left:2px solid var(--amber);padding:9px 13px;
  font-size:12.2px;color:#6d4d05;margin:10px 0;line-height:1.8}
.it .info{background:rgba(47,93,70,.06);border-left:2px solid var(--moss);padding:9px 13px;
  font-size:12.2px;color:#264d39;margin:10px 0;line-height:1.8}
ul.todo{margin:8px 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:6px}
ul.todo li{position:relative;padding-left:17px;font-size:12.6px;color:var(--ink2);line-height:1.8}
ul.todo li::before{content:"—";position:absolute;left:0;color:var(--ink3)}
/* 构成 */
.brk{margin:14px 0 0;border-top:1px solid var(--rule)}
.brk-h{font-size:9.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--ink3);
  padding:8px 0 6px}
.brk table{width:100%;border-collapse:collapse}
.brk td{padding:5px 0;border-bottom:1px solid var(--rule);font-size:11.5px;vertical-align:top}
.brk td.nm{font-family:var(--mono);font-size:11px;color:var(--ink2);word-break:break-all;
  user-select:text}
.brk td.nm.l2{padding-left:20px;color:var(--ink3)}
.brk td.sz{text-align:right;font-family:var(--serif);font-weight:600;white-space:nowrap;
  padding-left:12px;font-size:12px}
/* 路径 / 命令 */
.paths{margin-top:14px}
.paths .h{font-size:9.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--ink3);
  margin-bottom:6px}
.paths li{display:flex;align-items:baseline;gap:10px;font-family:var(--mono);font-size:10.8px;
  color:var(--ink2);padding:5px 0;border-bottom:1px solid var(--rule);list-style:none}
.paths ul{margin:0;padding:0}
.paths li span{flex:1;min-width:0;word-break:break-all;user-select:text;cursor:text}
.cp{font:inherit;font-family:var(--sans);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;
  color:var(--ink3);background:transparent;border:1px solid var(--rule2);border-radius:1px;
  padding:2px 6px;cursor:pointer;transition:.15s;white-space:nowrap}
.cp:hover{color:var(--paper);background:var(--ink);border-color:var(--ink)}
.cp.copied{color:var(--paper);background:var(--moss);border-color:var(--moss)}
.f{font:inherit;font-size:11px;letter-spacing:.06em;color:var(--ink2);background:transparent;
  border:1px solid var(--rule2);border-radius:1px;padding:3px 10px;cursor:pointer;transition:.15s}
.f:hover{color:var(--ink);border-color:var(--ink)}
.f[aria-pressed="true"]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.flt{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:14px 0 4px;padding-bottom:11px;
  border-bottom:1px solid var(--rule)}
.flt .q{margin-left:auto;font:inherit;font-size:11.5px;color:var(--ink);background:transparent;
  border:0;border-bottom:1px solid var(--rule2);padding:4px 2px;width:200px;transition:.15s}
.flt .q::placeholder{color:var(--ink3);letter-spacing:.04em}
.flt .q:focus{outline:none;border-bottom-color:var(--ink)}
code.cmd{display:block;position:relative;margin:8px 0;font-family:var(--mono);font-size:11.5px;
  color:var(--ink);background:rgba(27,26,23,.045);border-left:2px solid var(--rule2);
  padding:9px 64px 9px 12px;white-space:pre-wrap;word-break:break-all;line-height:1.7}
code.cmd .cp{position:absolute;right:8px;top:8px}
/* 操作 */
.acts{display:flex;flex-direction:column;gap:6px}
.acts .lbl{font-size:9.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--ink3);
  margin-bottom:5px;border-bottom:1px solid var(--rule);padding-bottom:6px}
.btn{font:inherit;font-family:var(--sans);font-size:12px;font-weight:550;letter-spacing:.02em;
  padding:8px 11px;cursor:pointer;border:1px solid var(--rule2);background:transparent;
  color:var(--ink);border-radius:2px;transition:.15s;text-align:left;
  display:flex;align-items:center;justify-content:space-between;gap:8px}
.btn:hover{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.btn .k{font-size:9px;letter-spacing:.12em;color:var(--ink3);text-transform:uppercase}
.btn:hover .k{color:rgba(247,244,237,.6)}
.btn.pri{background:var(--ink);border-color:var(--ink);color:var(--paper)}
.btn.pri:hover{background:var(--seal);border-color:var(--seal)}
.btn.pri .k{color:rgba(247,244,237,.55)}
.btn.dgr{color:var(--rust);border-color:rgba(168,52,42,.4)}
.btn.dgr:hover{background:var(--rust);border-color:var(--rust);color:#fff}
.btn.dgr:hover .k{color:rgba(255,255,255,.65)}
.btn.off{color:var(--ink3);border-style:dashed;cursor:help}
.btn.off:hover{background:transparent;color:var(--ink3);border-color:var(--rule)}
.acts .tip{font-size:10.5px;color:var(--ink3);line-height:1.75;margin-top:9px;
  padding-top:9px;border-top:1px solid var(--rule)}
/* 长期 */
.lt{display:grid;grid-template-columns:1fr 1fr;gap:0 46px;border-top:1px solid var(--ink)}
.lt div{display:grid;grid-template-columns:26px minmax(0,1fr);gap:12px;padding:11px 0;
  border-bottom:1px solid var(--rule);font-size:12.6px;color:var(--ink2);line-height:1.8}
.lt div i{font-family:var(--serif);font-size:10.5px;color:var(--seal);font-style:normal;
  padding-top:2px;letter-spacing:.04em}
/* 版权页 */
.colophon{margin-top:64px;border-top:1.5px solid var(--ink);padding:22px 0 90px;
  display:grid;grid-template-columns:minmax(0,1fr) 258px;gap:56px;font-size:11px;
  color:var(--ink3);line-height:1.9}
.colophon b{color:var(--ink);letter-spacing:.14em;text-transform:uppercase;font-size:9.5px;
  display:block;margin-bottom:4px}
:focus-visible{outline:2px solid var(--seal);outline-offset:2px}
#toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,14px);opacity:0;
  background:var(--ink);color:var(--paper);border-radius:2px;padding:10px 18px;font-size:12px;
  box-shadow:0 18px 44px -18px rgba(0,0,0,.5);pointer-events:none;z-index:99;
  max-width:min(560px,88vw);line-height:1.6;transition:.2s}
#toast.show{opacity:1;transform:translate(-50%,0)}
#toast.bad{background:var(--rust)}
.empty{display:none;padding:40px 0;font-size:12.5px;color:var(--ink3)}
.empty.on{display:block}
@media (max-width:980px){
  .page{padding:0 24px}
  .sec,.hero,.colophon{grid-template-columns:1fr;gap:26px}
  .mh-mid{flex-direction:column;align-items:flex-start;gap:18px}
  .mh-note{border-left:none;padding-left:0;border-top:1px solid var(--rule);padding-top:12px;
    max-width:none}
  .it .d{grid-template-columns:1fr;gap:0;padding-left:0}
  .lt{grid-template-columns:1fr}
  .figwrap{align-items:flex-start}
}
@media print{
  body{background:#fff}
  .acts,#toast,details.it .cx{display:none}
  details.it{border-bottom:1px solid #ddd}
  .page{max-width:none;padding:0}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

JS = r"""
(function(){
  var q = document.getElementById('q');
  if(!q) return;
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
    document.querySelectorAll('.tier').forEach(function(b){
      var any = [].slice.call(b.querySelectorAll('details.it')).some(function(el){
        return el.style.display !== 'none'; });
      b.style.display = any ? '' : 'none';
    });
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
})();
"""


def _brk(it):
    if not it["breakdown"]:
        return ""
    rows = "".join(
        '<tr><td class="nm%s">%s</td><td class="sz">%s</td></tr>'
        % (" l2" if r["level"] > 1 else "", e(r["name"]), e(r["size"]))
        for r in it["breakdown"])
    return ('<div class="brk"><div class="brk-h">内部构成 · 体积降序 · %d 项</div>'
            '<table>%s</table></div>' % (len(it["breakdown"]), rows))


def _item(it, tier, idx):
    kw = e((it["title"] + " " + it["path"] + " " + it["type"] + " " + it["desc"]).lower())
    left = ['<div class="path">%s</div>' % e(it["path"])]
    if it["desc"]:
        left.append("<p>%s</p>" % e(it["desc"]))
    if it["close"]:
        left.append('<div class="kv"><span class="k">先关闭</span><span>%s</span></div>' % e(it["close"]))
    if it["risk"]:
        left.append('<div class="warn">%s</div>' % e(it["risk"]))
    if it["note"]:
        left.append('<div class="info">%s</div>' % e(it["note"]))
    if it["steps"]:
        left.append('<ul class="todo">%s</ul>' % "".join("<li>%s</li>" % e(s) for s in it["steps"]))
    left.append(_brk(it))
    if len(it["paths"]) > 1:
        lis = "".join('<li><span>%s</span><button class="cp" data-copy="%s">复制</button></li>'
                      % (e(p), e(p)) for p in it["paths"])
        left.append('<div class="paths"><div class="h">涉及 %d 个位置</div><ul>%s</ul></div>'
                    % (len(it["paths"]), lis))
    for c in it["cmds"]:
        if c.get("label"):
            left.append('<div class="kv"><span class="k">命令</span><span>%s</span></div>'
                        % e(c["label"]))
        left.append('<code class="cmd"><button class="cp" data-copy="%s">复制</button>%s</code>'
                    % (e(c["cmd"]), e(c["cmd"])))

    acts = ['<div class="lbl">操作</div>']
    if it["trash"]:
        acts.append('<button class="btn pri" data-demo="移到回收站"><span>移到回收站</span>'
                    '<span class="k">Recycle</span></button>')
    else:
        why = it["trash_note"] or "该目录混有用户数据或运行必需文件，没有已核实的安全删除路径。"
        acts.append('<button class="btn off" data-why="%s"><span>移到回收站</span>'
                    '<span class="k">N/A</span></button>' % e(why))
    if it["trash"] and tier == "green":
        acts.append('<button class="btn dgr" data-demo="永久删除"><span>直接删除</span>'
                    '<span class="k">Delete</span></button>')
    else:
        why = ("黄灯/红灯项含用户数据，只允许移入回收站（可还原）。" if it["trash"]
               else (it["trash_note"] or "没有已核实的安全删除路径。"))
        acts.append('<button class="btn off" data-why="%s"><span>直接删除</span>'
                    '<span class="k">N/A</span></button>' % e(why))
    if it["openable"]:
        acts.append('<button class="btn" data-demo="在资源管理器中定位"><span>%s</span>'
                    '<span class="k">Open</span></button>' % e(it["open_label"]))
    else:
        acts.append('<button class="btn off" data-why="该路径无法在此报告中直接定位。">'
                    '<span>在资源管理器打开</span><span class="k">N/A</span></button>')

    tip = ('可还原，需清空回收站才真正释放；直接删除不可恢复。'
           if tier == "green" else '「打开」只定位查看，不会删除任何文件。')
    return (
        '<details class="it" data-tier="%s" data-kw="%s"><summary>'
        '<span class="no">%02d</span><span class="ti">%s</span>'
        '<span class="ty">%s</span><span class="ld"></span>'
        '<span class="sz">%s</span><span class="cx">▶</span></summary>'
        '<div class="d"><div>%s</div><div class="acts">%s<div class="tip">%s</div></div></div>'
        '</details>'
        % (tier, kw, idx, e(it["title"]), e(it["type"] or "—"), e(it["size"]),
           "".join(left), "".join(acts), e(tip)))


def build(d):
    total = d["total"]
    pc = lambda v: (v / total * 100) if total else 0.0
    segs = [("var(--moss)", d["green"], "可自动清理"),
            ("var(--amber)", d["yellow"], "需人工判断"),
            ("var(--rust)", d["red"], "谨慎清理"),
            ("var(--stone)", d["other"], "系统及其他")]
    pu = lambda v: (v / d["used"] * 100) if d["used"] else 0.0
    stops, acc = [], 0.0
    for color, v, _ in segs:
        acc += pu(v)
        stops.append("%s %.2f%% %.2f%%" % (color, acc - pu(v), acc))
    donut = ("background:conic-gradient(from -90deg," + ",".join(stops) + ");")
    dl = "".join('<div><i style="background:%s"></i><span>%s</span>'
                 '<span class="v">%.1f GB</span><span class="pc">%.0f%%</span></div>'
                 % (c, n, v, pu(v)) for c, v, n in segs)
    dl += ('<div style="border-bottom:none;color:var(--ink3);padding-top:4px">'
           '<i style="background:transparent;border:1px solid var(--rule2)"></i>'
           '<span>磁盘可用 · 不计入环内</span>'
           '<span class="v" style="color:var(--ink3)">%.1f GB</span>'
           '<span class="pc">%.0f%%</span></div>' % (d["free"], pc(d["free"])))

    mx = max([x["gb"] for x in d["top"]] + [1])
    rank = "".join(
        '<div class="rank"><span class="i">%02d</span>'
        '<div><div class="nm">%s<span class="ty">%s</span></div>'
        '<div class="p" title="%s">%s</div></div>'
        '<span class="sz">%s</span>'
        '<div class="bar"><i style="width:%.1f%%"></i></div></div>'
        % (x["rank"], e(x["name"]), e(x["type"]), e(x["path"]), e(x["path"]),
           e(x["size"]), x["gb"] / mx * 100)
        for x in d["top"])

    pri = "".join("<li><span>%s</span></li>" % p for p in d["priority"])
    lt = "".join('<div><i>%02d</i><span>%s</span></div>' % (i + 1, e(x))
                 for i, x in enumerate(d["long_term"]))

    roman = {"green": "Ⅳ", "yellow": "Ⅴ", "red": "Ⅵ"}
    mk = {"green": "var(--moss)", "yellow": "var(--amber)", "red": "var(--rust)"}
    tiers, idx = [], 0
    for t in d["tiers"]:
        if not t["items"]:
            continue
        items = []
        for it in t["items"]:
            idx += 1
            items.append(_item(it, t["key"], idx))
        tiers.append(
            '<div class="tier"><div class="tier-h"><span class="mk" '
            'style="background:%s"></span><h3>%s</h3><span class="n">%d 项</span>'
            '<span class="sum">%s</span></div><p class="tdesc">%s</p>%s</div>'
            % (mk[t["key"]], e(t["title"]), len(t["items"]), e(t["stat"]), e(t["desc"]),
               "".join(items)))

    total_items = sum(d["count"].values())
    body = f"""
<div class="page">
  <header class="masthead">
    <div class="mh-top"><span>Storage Analysis · 磁盘审计</span>
      <span><b>{e(d['disk_name'])}</b> · {e(d['generated_at'])}</span></div>
    <div class="mh-mid">
      <h1>{e(d['disk_name'])} 盘<em>空间</em>分析报告</h1>
      <div class="mh-note"><b>本报告说明</b>
        扫描只读取文件元信息，未修改、移动或删除任何内容。全部 {total_items} 项按可清理风险
        分为三档，每一档都标注了具体路径、体积与操作方式，请逐项确认后再执行。</div>
    </div>
    <div class="mh-bot">
      <span>主机 <b>{e(d['hostname'])}</b></span>
      <span>用户 <b>{e(d['user'])}</b></span>
      <span>权限 <b>{'管理员' if d['elevated'] else '普通用户'}</b></span>
      <span>未读取目录 <b>{d['denied']}</b></span>
      <span>条目 <b>{total_items}</b></span>
    </div>
  </header>

  <div class="hero">
    <div>
      <div class="big"><span class="n">{d['used']:.1f}</span><span class="u">GB</span></div>
      <p class="lead">{d['overview']}</p>
      <div class="rule-set">
        <div class="r"><span class="k">总容量</span><span class="ld"></span>
          <span class="v">{d['total']:.0f} GB</span></div>
        <div class="r"><span class="k">可用</span><span class="ld"></span>
          <span class="v">{d['free']:.1f} GB</span></div>
        <div class="r"><span class="k">可立刻释放</span><span class="ld"></span>
          <span class="v">{d['green_only']:.1f} GB</span></div>
        <div class="r"><span class="k">最多可释放</span><span class="ld"></span>
          <span class="v">{d['releasable']:.1f} GB</span></div>
      </div>
    </div>
    <div class="figwrap">
      <div class="donut" style="{donut}"><div class="hole">
        <span class="p">{d['used_pct']:.0f}%</span><span class="l">已用</span></div></div>
      <div class="dl">{dl}</div>
    </div>
  </div>

  <section>
    <div class="sec">
      <div>
        <div class="sec-h"><span class="rn">Ⅱ</span><h2>占用排行</h2>
          <span class="fill"></span><span class="tag">按单项体量</span></div>
        <div class="rank-list">{rank}</div>
      </div>
      <aside class="marg"><h4>怎么读这一节</h4>
        <p>排名靠前的目录往往不是「垃圾」，而是<strong>该搬到数据盘</strong>的东西。AppData 里既有可清缓存，
        也有聊天记录与登录态，不要整体删除。</p>
        <p class="fig">前 {len(d['top'])} 项合计约
          {sum(x['gb'] for x in d['top']):.1f} GB</p>
        <p>路径可直接拖选复制，便于在资源管理器里定位。</p>
      </aside>
    </div>
  </section>

  <section>
    <div class="sec">
      <div>
        <div class="sec-h"><span class="rn">Ⅲ</span><h2>执行建议</h2>
          <span class="fill"></span><span class="tag">按收益与风险排序</span></div>
        <ol class="prio">{pri}</ol>
      </div>
      <aside class="marg"><h4>操作原则</h4>
        <p>先做<strong>零风险</strong>的缓存清理，再处理需要判断的目录，最后才考虑迁移与系统级回收。</p>
        <p>每一档的边界是「删了会不会丢东西」：绿灯删了会自动重建，黄灯要看一眼，红灯只走正规流程。</p>
      </aside>
    </div>
  </section>

  <section>
    <div class="sec">
      <div>
        <div class="sec-h"><span class="rn">Ⅳ—Ⅵ</span><h2>逐项清单</h2>
          <span class="fill"></span><span class="tag">{total_items} 项</span></div>
        <div class="flt">
          <button class="f" data-tier="all" aria-pressed="true">全部 {total_items}</button>
          <button class="f" data-tier="green" aria-pressed="false">可自动清理 {d['count']['green']}</button>
          <button class="f" data-tier="yellow" aria-pressed="false">需人工判断 {d['count']['yellow']}</button>
          <button class="f" data-tier="red" aria-pressed="false">谨慎清理 {d['count']['red']}</button>
          <input class="q" id="q" type="search" placeholder="检索名称 / 路径" aria-label="搜索条目">
        </div>
        {''.join(tiers)}
        <div class="empty" id="empty">没有匹配的条目，请调整关键词或筛选。</div>
      </div>
      <aside class="marg"><h4>三档的含义</h4>
        <p><strong style="color:var(--moss)">可自动清理</strong><br>纯缓存与临时文件，删除后由程序自动重建。</p>
        <p><strong style="color:var(--amber)">需人工判断</strong><br>混有用户数据，需打开确认后再挑拣。</p>
        <p><strong style="color:var(--rust)">谨慎清理</strong><br>不建议手删，按卸载或迁移流程处理。</p>
      </aside>
    </div>
  </section>

  <section>
    <div class="sec">
      <div>
        <div class="sec-h"><span class="rn">Ⅶ</span><h2>长期优化建议</h2>
          <span class="fill"></span><span class="tag">把清理变成习惯</span></div>
        <div class="lt">{lt}</div>
      </div>
      <aside class="marg"><h4>一句话</h4>
        <p>磁盘不是靠一次大扫除解决的，而是靠把「会长的东西」放到别的盘、把「会重建的东西」交给程序自己管。</p>
      </aside>
    </div>
  </section>

  <div class="colophon">
    <div><b>Colophon</b>
      报告由 storage-analyzer 生成。体积为扫描时刻的估算值，系统文件、卷影副本与硬链接
      可能造成少量偏差。删除前请确认路径。</div>
    <div><b>Reading</b>路径文字可拖选复制，也可点「复制」。三档分区与条目编号在全文中保持一致。</div>
  </div>
</div>
<div id="toast"></div>
"""
    return ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>方案 D · Folio — C 盘空间分析</title><style>' + CSS + '</style></head><body>'
            + body + '<script>' + SHARED_JS + JS + '</script></body></html>')
