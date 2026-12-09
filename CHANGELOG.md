# CHANGELOG

## v1.2.0 — 2026-12-09

报告换版：深色 GitHub 风 → 暖纸色三栏工作台。`ui.py` 重写、`theme.py` 整套替换，
视觉方案来自 `design_lab/v5_studio.py`（经 9 轮只看截图的独立评审收敛）。

### 变化

- **信息架构**：左清单（三档 + 切档 + 搜索）／中详情／右操作；「总览」为第一项，含环形占比图、
  占用排行（Top 6，补回旧版有、设计稿一度删掉的那块）、执行建议、长期建议。条目从手风琴
  改为「选中项切换」，支持 `J`/`K` 与 `#<序号>` 直链。
- **视觉**：暖纸底 `#f1eee7` + 墨色主操作，字号整体放大一档；三档色（墨绿 `#3f6b3d` /
  琥珀 `#96690f` / 砖红 `#9b2c22`）在清单色条、分组圆点、环形图、图例四处统一。
- **危险操作**：三个按钮顺序改为「移到回收站 → 在资源管理器打开 →（分隔线）直接删除」，
  危险项上方先写「不可恢复 · 删除后无法还原」，不再与可还原操作并排同权。
- **提示条**：静态副本 / 权限不足从大横幅收成顶部窄条（`.notes`），不挤占首屏。
- **路径**：自动提取「共同前缀」，列表只显示差异段，默认 4 条其余折叠；顶部路径不再重复拼
  「等 N 个位置」（`analyze.py` 已写过一次）。
- **图表**：环形图表示整盘构成（71% 已用 + 29% 空槽），空槽用「透明填充 + 内外 1px 发丝边」，
  不用浅色块——浅色块会被读成「环没画完」。空槽口径在下方写明「系统及其他 = 已用总量扣除前三档」。
- **口径**：首屏主数字 = 可释放（绿 + 琥珀），副标题明说「另有 3.9 GB 谨慎项不计入此数」。

### 保持不变（回归时重点检查）

三个按钮始终渲染（不可用为虚线 + `data-why` 说明原因）、路径可拖选复制、`helper` 直连
`127.0.0.1` 服务、`X-Token` 校验、浏览器 `confirm` 二次确认、系统禁区白名单。

### 验证

- 样例：`build_report.py examples/analysis.sample.json` → 30 个 pane / 筛选 8 项 / 搜索 `edge`=1 /
  不可用按钮点击给出原因（自检脚本 `scripts/_selftest_report.py`）。
- 真机（管理员，`denied_total=50`）：`scan → analyze`（绿 8 / 黄 19 / 红 2）`→ server --export`；
  live 模式三按钮可用、`#2` 直链可打开、390 宽无横向溢出、`/api/status` 正常。

## 报告改版设计稿（design_lab）— 2026-12-09

不改技能行为，只做报告视觉方案。新增 `./design_lab/`：四套互不相同的设计语言
＋一个对比页，都能用同一份 `examples/analysis.sample.json` 直接出稿。

- 方案：`v1_aperture`（浅色极简，Linear 风，带深浅切换）、`v2_blackbox`（工程终端，
  等宽+酸性绿）、`v3_workbench`（三栏主从，JS 切换 + J/K 键）、`v4_folio`（编辑排版，
  暖白纸+衬线+旁注+环形图）、`v5_studio`（**当前主推**：C 的分栏 + D 的环形图，
  暖纸底、墨色主操作、字号整体放大）。
- 流程：`shots.py` 按固定 5 个角度截图 → 独立评审只看截图给 P0/P1/P2 → 按严重度修 →
  重拍。E 方案共过 9 轮，P0 由 3 条降到 0、P1 由 20 条降到 0。
- 修掉的真实问题：窄屏横向溢出与半行裁切、1920 下「三套对齐基准」、环形图满环标 71%
  的误导、档位色条与图例不同色、危险操作与安全操作同级并排、「不会丢失」用警示色、
  10 条路径配 11 个「复制」、数字口径 50.3 / 54.2 对不上。
- 工具坑：Edge 无头窗口有最小宽度（390 → 468 视口），窄屏截图必须走 `shots.py` 的
  iframe 方案；评审用的视觉模型会被缩略图误导，像素位置要自己注入脚本量。
- 验证：`probe.py` 量 `scrollWidth == innerWidth`（四套都通过）；`selftest.py` 断言
  筛选 / 搜索 / 面板切换（A 29→8→29、搜索 edge=2；C 30 个面板切换正常）。
  尚未接回 `skill/scripts/ui.py`，技能行为不变。

## v1.1.2 — 2026-12-09

管理员实跑的联调补丁。

### 修复的真实缺陷

1. **提权在受限宿主里直接失败**（严重）：被测环境（WorkBuddy 沙箱里的 Bash → python）调用
   `ShellExecuteExW(verb="runas")` 返回 `ERROR_ACCESS_DENIED(5)`，于是「默认管理员」实际一直
   降级成普通权限（`denied_total=656`）。现 `winutil.elevate()` 在 ShellExecuteExW 失败时
   自动兜底走 `powershell Start-Process -Verb RunAs`（含等待、退出码、UAC 取消识别）。
   实测兜底成功：`denied_total` 从 656 变成 50，`C:\ProgramData` 体积从残缺变成 12.4 GB。
2. **提权后的日志里出现误导提示**：子进程原来拿不到 `--admin`，会打印
   「[hint] 未指定权限，本次为普通权限」，看起来像没提权。现把含 `--admin` 的原始参数传给
   子进程，子进程识别到已是管理员后直接继续，日志干净。

### 说明

- 提权链路：`ShellExecuteExW` → 失败则 `powershell Start-Process -Verb RunAs` → 都失败才降级，
  并在 `scan.json` 写 `elevated=false`、报告顶部挂黄条。
- 管理员模式下 `ProgramData` / `Windows\SoftwareDistribution\Download` 等系统目录的清理按钮
  才真正生效；服务本身也要用 `server.py --admin` 起。

## v1.1.1 — 2026-12-09

两条小调整，都是「说出来才改、不说就是默认最好」的口径。

| # | 反馈 | 处理 |
|---|---|---|
| 1 | 真实扫描时应该先问用哪种权限，默认最高，用户说普通才降 | `SKILL.md` 新增「开工前先问一句（必做）」：一句话确认权限并把**管理员**标为推荐；用户没特别说就按管理员跑、不追第二遍；用户已说「你自己定」也直接用管理员；只有明确说「普通权限 / 别弹 UAC」才降级。脚本同步支持 `--no-admin`（跳过 UAC），未指定权限时会打印一行 `[hint] 默认应按管理员跑` |
| 2 | 卡片头部「复制」按钮悬在中间，应与命令块的「复制」上下对齐、放在「约 0.5 GB」下方 | `card_head` 改为右侧竖列：体积在上、复制在下（`.sum-right`），与 `code.cmd` 内 `right:8px` 的复制按钮右对齐；路径行只保留可拖选的路径文本 |

## v1.1.0 — 2026-12-09

按真实使用反馈修的一轮，重点是「报告里的字要能复制、按钮要真能用、要能再打开」。

### 修复

| # | 反馈 | 处理 |
|---|---|---|
| 1 | 路径选不中、复制不了；点标题只想复制文字却把卡片折叠了 | 路径/标题/清单/下探行全部 `user-select: text`；`summary` 的 click 在 capture 阶段判断选区，有选区就 `preventDefault` 不折叠；箭头与右侧体积仍是「明确的折叠开关」。另加逐条「复制」按钮（`data-copy` 委托，`navigator.clipboard` 失败时回退 `execCommand`） |
| 2 | 本地副本（静态 HTML）没有三个按钮 | `build_html()` 增加 `helper` 参数：本地副本内嵌 `helper` 地址与 token，`file://` 页面也能 POST 到 `127.0.0.1`（服务端补 CORS + `OPTIONS` + Private Network Access 头）。服务没起时按钮为虚线态，点击直接说明「浏览器不允许网页删文件，双击 启动报告.cmd」。纯静态（无 helper）同样保留三个按钮并解释原因 |
| 3 | 微信清理菜单已改版 | 改成 **设置 → 账号与存储 → 存储空间（右侧「管理」）**，存储位置同页 **设置 → 账号与存储 → 存储位置**；补「清理历史版本冗余聊天数据」与「3.x/4.x 硬链接导致释放量小于显示值」两个坑 |
| 4 | 常用软件系要更细，尤其腾讯系 | 「腾讯系」一张卡拆成 微信 / 腾讯会议 / QQ·TIM / 企业微信 / WeGame / 腾讯系其他（`split` 逐产品出卡）；新增剪映细化、钉钉、WPS、迅雷、网易云音乐。新增 `breakdown` 自动下探 1–2 层，卡片里直接列「体积占在哪一层」 |
| 5 | 应默认最高权限分析、命令也按最高权限 | 新增 `winutil.py`：`--admin` 用 `ShellExecuteExW(verb=runas)` 重跑自身并回显子进程日志；`scan/probe/server` 全部支持。提权失败自动降级并在产物写 `elevated=false`、报告顶部挂黄条。服务端在管理员下才允许 `$HOME` 之外的写操作，且仍受系统禁区限制 |
| 6 | 跑完要一个能双击重新拉起页面的脚本 | `server.py` 每次启动生成 `启动报告.cmd`（起服务 + 刷新本地副本；已在运行则复用）；新增 `make_launcher.py` 可单独补生成 |

### 新增

- `scripts/winutil.py`：管理员判定、UAC 提权重跑（含等待与日志回显）、`--log` 输出落盘
- `scripts/make_launcher.py`：生成双击启动脚本
- `probe.py --depth N`：多层下探（默认 1 层，排查不明目录建议 `--depth 2`）
- `server.py --export / --port / --new / --no-browser / --admin`，`GET /api/status`，`OPTIONS` 预检
- `analysis.json` 新字段：`system.elevated`、`system.denied_total`、`summary.perm_note`、
  每卡 `paths`（完整路径清单）、`breakdown`（下探结果）、`trash_note`、`open_label`/`open_hint`
- `helper.json`（url/token/elevated），供 `build_report.py --from-server` 与复用实例导出

### 设计取舍

- **系统禁区硬拒绝**：即使管理员 + 白名单命中，盘根、`C:\Windows`、`Program Files`、
  层级 < 3 的路径也一律拒绝写操作；唯一例外 `C:\Windows\SoftwareDistribution\Download`
  （等价于「磁盘清理 → Windows 更新清理」）。
- **定位放宽、删除收紧**：`/api/open` 是只读操作，不再要求路径在 `$HOME` 内，
  于是 `ProgramData\NVIDIA...`、`Windows\Installer` 这类卡片也能「打开看看」。
- **重复出卡在引擎层解决**：`build_yellow` 记住已被更具体规则收走的路径，
  `Tencent/*` 的 catch-all 不再重复产出 `xwechat` / `WeMeet`。
- **`启动报告.cmd` 正文保持 ASCII**：`chcp 65001` 之外不写中文 echo，避免控制台代码页差异导致乱码。

### 验证

- `analyze.py`：历史 scan.json → 绿灯 8 / 黄灯 19 / 红灯 2，腾讯系三卡各带 breakdown
- 无头 Edge：路径 `user-select: text`；选字后点击不展开、普通点击展开、复制按钮不折叠、
  箭头点击折叠；虚线按钮点击弹出原因 toast
- `file://` → `127.0.0.1` 的 `fetch` 经 CORS 预检成功（`/api/status` 200），
  黄灯直删仍 403
- 双击脚本：冷启动起服务并导出带 helper 的副本身；二次运行识别「已在运行」并刷新副本

## v1.0.0 — 2026-11-03

### 背景

原版 `storage-analyzer` 技能只下发了 `SKILL.md`（约 12 KB）。其中引用但实际不存在的文件：

| 被引用 | 状态 |
|---|---|
| `scripts/scan.py` | 缺失 |
| `scripts/build_report.py` | 缺失 |
| `scripts/server.py` | 缺失 |
| `references/windows.md` | 缺失（SKILL.md 要求「Windows 读 references/windows.md」） |
| `references/macos.md` | 缺失 |

即按照原 SKILL.md 的描述**无法执行任何一步**。本次按文档描述的产出（scan.json 结构、
analysis JSON 字段、三套白名单、报告阅读流）重新实现，并在真实机器上跑通。

### 新增

- `scripts/scan.py`：`os.scandir` 递归 + 线程池并行；`system.disks` 走
  `GetDiskFreeSpaceExW`（Windows）/ `statvfs`（macOS）；输出 UTF-8 JSON
- `scripts/probe.py`：单目录下钻 + `FILES:` 大文件清单，用于判断神秘大目录归属
- `scripts/analyze.py` + `rules_win.py` + `rules_extra.py`：规则引擎（详见下）
- `scripts/ui.py` + `scripts/theme.py`：深色报告渲染（分段进度条、可折叠卡片、命令复制）
- `scripts/server.py`：`127.0.0.1` + 随机端口 + 随机 token，三套白名单接口
- `scripts/build_report.py`：静态报告（原文档提到但从未存在）
- `references/`：`windows.md`、`analysis-schema.md`、`macos.md`

### 设计取舍

- **用规则引擎替代硬编码脚本**：第一版分析是手写的、路径写死在代码里，换台机器就废。
  现改为声明式规则表（`patterns` 支持环境变量与通配，`split` 可逐项拆卡），
  体积实测后套模板；未命中规则的大目录自动归黄灯；同软件多版本目录自动归红灯。
- **保留人工复核环节**：引擎只给基线，`SKILL.md` 明确要求 agent 复核文案与
  `trash_paths`，把判断留给人（本 skill 的价值在判断，不在脚本）。
- **命令与路径同源**：`cmd` 留空时命令由实测路径自动生成，避免「报告里写的路径」
  与「命令里删的路径」不一致。

### 修复的真实缺陷

1. **磁盘容量读成剩余空间**（严重）：`GetDiskFreeSpaceExW` 的第 3、4 个参数都被传成了
   同一个 `c_ulonglong` 变量，`total` 被 `totalFree` 覆盖 → 报告显示
   「总容量 74.8 GB / 已用 0 B / 100%」。改为 `avail` / `total` / `total_free` 三个
   独立变量后恢复正常（300.0 / 225.3 / 74.7 GB）。
2. **junction 重复计数**：`C:\Users\<user>\Local Settings` 与 `Application Data` 是指向
   `AppData\Local` / `AppData\Roaming` 的 junction，被当普通目录跟进去后 AppData 虚高到
   74.2 GB（实际 70.6 GB）。现按 `FILE_ATTRIBUTE_REPARSE_POINT` 跳过。
3. **报告按钮出现在不该出现的地方**：`C:\Windows\Installer`、`ProgramData` 等
   `$HOME` 之外的路径也渲染了「在资源管理器打开」，点击必然 403。改为路径超出
   `$HOME` 时置 `openable: false`，并补 `open_label` / `open_hint` 覆盖按钮文案。
4. **长命令被「复制」按钮压住**：命令块右侧留白从 84px 调到 96px。
5. **大数值标签缺间距**：KPI 里的百分比与数值粘连（`225.3 GB75%`），补 `margin-left`。

### 验证

- 扫描：C 盘 300 GB，40–60 秒
- 分级：绿灯 10 / 黄灯 17 / 红灯 2（29 张卡），体积分别为 28.9 / 47.3 / 3.8 GB
- 静态报告 47 KB：`rm` / `trash` 调用数 0
- 服务模式：页面 200，11 个移回收站、10 个直删、27 个定位按钮；无 token → 拒绝，
  伪造 `Host` → 403

### 已知限制

- macOS 分支未真机实测（`du -sk` 扫描 + 规则表已就绪）
- `C:\Windows\Temp`、部分 `ProgramData` 子目录、个别回收站条目在非管理员下读不到，
  报告需说明「这部分未计入」
- 体积为扫描时刻估算值：硬链接、卷影副本会造成少量偏差

### 移除

- 首版手写的 `analysis.py`（写死本机路径、无法复用），由规则引擎取代
