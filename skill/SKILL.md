---
name: storage-analyzer
author: Lhbacxc
description: >
  macOS / Windows 只读存储分析助手（自动识别系统）。扫描整机磁盘占用，找出
  占空间大户，把每一项分成 🟢可自动清理 / 🟡需人工判断 / 🔴谨慎清理 三级并给出
  可执行处置方案，生成排版精美、可折叠、路径可选中复制的交互式 HTML 报告，并可
  起本地服务在网页上一键清理（移回收站/直接删/资源管理器定位）。扫描全程只读。
  默认以管理员权限分析与下探，跑完会留下一个「双击即可重新拉起报告」的脚本。
  务必在以下场景使用：用户说"存储分析""磁盘满了""C盘/硬盘满了""空间不够"
  "清理空间""清理磁盘""占空间""哪些东西占地方""帮我看看存储""看一下电脑存储/空间"
  "存储空间""电脑空间不够""内存满了/不够/不足""看下内存/存储"（中文口语里
  "内存"常指存储空间）"storage analysis""disk cleanup""清缓存""磁盘清理"；
  或用户抱怨电脑没空间、想知道什么东西吃硬盘、想要清理建议时。注意：若用户明确
  指运行内存/RAM（如"哪个进程吃内存""内存占用高"想看活动监视器），那是 RAM
  不是存储，不属于本 skill。
metadata:
  version: "1.1.0"
---

# Storage Analyzer

只读扫描 → 规则引擎分级 → 生成交互式 HTML 报告（路径可复制、可网页一键清理）。

## 铁律

- **全程只读。** 扫描只跑统计、列目录、读元信息。禁止 rm / mv / del / 清空回收站 / 改权限。
- **删除只由用户点击触发。** 报告里的按钮与命令供用户自己执行；即使用户在对话里说
  「帮我删」，也先停下确认，不要代跑。
- **估算要说清楚。** 「可释放空间」一律标注为估算；权限拒绝读不到的目录要在报告里
  说明「这部分未计入」，不要让总和假装等于已用量。
- **路径与命令保留原文**，不翻译、不改写、不美化。

## 权限：默认按「最高权限」跑

分析质量取决于能不能读到系统目录，所以**默认提权**，不要因为怕麻烦就降级。

### 开工前先问一句（必做）

真实扫描前，用**一句话**跟用户确认权限，并把「管理员」标注为推荐项，例如：

> 这次我按**管理员权限**扫描（会弹一次 UAC，能读到 `C:\Windows`、`ProgramData`，
> 数字更准）。如果你想用普通权限，回我一句「普通权限」就行。

规则：

- **默认 = 管理员。** 用户没特别说，就按管理员跑，不要再追问第二遍。
- 只有用户明确说「普通权限 / 不用提权 / 别弹 UAC」，才加 `--no-admin` 走普通权限，
  并在摘要里说明「部分目录未计入」。
- 用户已经说过「随便你 / 你自己定」→ 直接用管理员，别再问。
- 中途 UAC 被点了「否」→ 按第 3 行处理（降级 + 报告挂黄条），不要反复重试弹窗。

| 场景 | 做法 |
|---|---|
| 扫描 / 下钻 | 命令后加 `--admin`，脚本自己弹 UAC（`ShellExecuteExW` + `runas`）；用户要普通权限时加 `--no-admin` |
| 报告服务 | `server.py ... --admin`。管理员下系统目录（`ProgramData`、`Windows\SoftwareDistribution`）的清理按钮才真正生效 |
| UAC 被取消 | 脚本自动降级继续，并在 `scan.json` 写 `elevated=false`、报告顶部挂黄条说明「N 个目录未计入」。**不要**把它当失败重试，直接把这个事实讲给用户 |

提权后的子进程输出会落到 `*.admin.log` 由父进程回显，Bash 里仍能拿到结果。
提权链路是「`ShellExecuteExW(runas)` → 失败（如受限宿主返回错误码 5）则退回
`powershell Start-Process -Verb RunAs` → 都失败才降级」。两层都失败时看日志里的原因，
不要自己乱改权限或直接跑。
`--admin` 在非 Windows 上是空操作。

**下探也要「到底」**：遇到体积大但用途不明的目录，不要只看一层就下结论。
`probe.py <目录> --depth 2 --admin` 一次看到两级（哪一层在吃空间），
必要时再加 `FILES:<目录>` 找超大单文件。规则引擎已内置一级/两级下探（`breakdown`），
agent 的活是**核对它给出的结论**，而不是照抄。

## 依赖

全部脚本为 **Python 3 标准库**，零第三方依赖，不要 pip install。

| 平台 | 解释器 | 说明 |
|---|---|---|
| Windows | `python` 或 `py -3`（命令示例里的 `python3` 换成它） | 本机若无 PATH 可用已知绝对路径，如 `D:\Software\Miniconda\python.exe` |
| macOS | `python3` | 自带 |

Windows 编码：脚本内部已 `reconfigure(encoding="utf-8")` 直写 UTF-8 JSON。
**不要**用 PowerShell 的 `>` / `Out-File` 中转扫描 JSON（会写坏中文卷标并混入 BOM）。

## 执行流程

### Step 1 扫描（只读，C 盘约 1-4 分钟）

```bash
python scripts/scan.py scan.json --admin            # 可用 --min-mb 200 提高过滤阈值
```

产物 `scan.json`：`system`（os/hostname/home/disk_name/disks/main_disk/**elevated**/
**denied_total**）+ `groups`（user_profile、appdata_local、appdata_roaming、temp、
downloads、program_files、programdata、c_root、dev_caches）。子项已降序、过滤小于 50MB 的项，
权限拒绝的目录带 `denied` 计数，junction 标 `kind: "reparse"`（体积记 0，不跟进）。

### Step 2 下钻（按需，只读，深度优先）

```bash
python scripts/probe.py "C:\Users\me\AppData\Local\某目录" --depth 2 --admin
python scripts/probe.py FILES:"C:\Users\me" --min-gb 1.5          # 找超大单文件
```

权限口径与扫描一致：默认 `--admin`，用户明确要普通权限才换 `--no-admin`。

判读线索查 `references/windows.md`（或 `references/macos.md`）。常用软件系（腾讯 / 剪映 /
钉钉 / WPS / 迅雷 / 网易云）的目录归属与官方清理入口都在那份文档里。

### Step 3 规则引擎生成分级

```bash
python scripts/analyze.py scan.json analysis.json
```

引擎做五件事：按 `scripts/rules_win.py` / `rules_extra.py` 实测路径体积并套模板文案；
**自动下探 1–2 层**写进 `breakdown`（卡片里直接显示「体积占在哪一层」）；未命中任何规则的
大目录自动生成「需人工判断」卡并带下探结果；同一软件多版本目录自动识别为红灯；
计算 Top6 与 `tier_stats`。

**这一步只是基线，agent 必须复核**（本 skill 的价值在判断，不在脚本）：

1. 读一遍 `tiers`，把 `desc` / `steps` / `risk` 改成本机实际情况，不要留模板空话。
2. 核对 `breakdown`：最大的子目录是否和 `desc` 说的一致？不一致就改文案或改灯级。
3. 处理引擎认不出的「神秘大目录」：用 Step 2 再钻一层确认归属，补进对应灯级。
4. 检查 `trash_paths`：只放**核实过**、删了不影响功能与个人数据的绝对路径。
5. 确认 `summary.overview` 是一句洞察（最大占用 + 能释放多少），不是数字复读。
6. 字段含义与写法约束见 `references/analysis-schema.md`。

### Step 4 生成报告并打开

默认用服务模式（有删除/移回收站/定位三个按钮）：

```bash
python scripts/server.py analysis.json --admin --export report.html
```

- 绑 `127.0.0.1` + 随机端口 + 随机 token；URL 写入 `server_url.txt`，token 写入
  `helper.json`（供导出/复用），并**自动生成 `启动报告.cmd`**。
- `--export report.html` 会额外产出一份**按钮可点的本地副本**：它把 helper 地址与 token
  写进 HTML，`file://` 打开也能调用本服务；服务没起时按钮会说明原因（见下）。
- 需要「可分享的只读文件」时才用纯静态：`python scripts/build_report.py analysis.json report.html`
  （无 helper，按钮置灰并解释原因）。
- 服务已经在跑时重复执行会自动复用（不重复占端口），并顺手刷新本地副本。
- 服务停掉后想再拉起来：双击 `启动报告.cmd`；没有这个文件就用
  `python scripts/make_launcher.py analysis.json` 补生成。

### Step 5 对话里给摘要

结论先行，一段话讲完：总可释放估算 → 最该先清的 2-3 项 → 风险最高的一项 →
一句提醒（读不到的系统目录未计入 / 体积为扫描时刻估算 / 双击 `启动报告.cmd` 可再打开
页面）。细节留给网页。

## 报告交互（用户视角）

- **左清单 + 右详情**：左侧按风险分三档（可自动清理 / 需人工判断 / 谨慎清理，行首色条与
  图例同色），可切档、按名称或路径搜索；选中项在右侧展开，`J`/`K` 或上下键翻动。
  「总览」是清单第一项，含环形占比图、占用排行、执行建议与长期建议。
- **路径可选中、可复制**：详情顶部的路径、占用排行里的路径、「涉及 N 个位置」清单、
  「内部构成」每一行都能拖选；每条路径与命令右侧有「复制」按钮。
- **三个按钮**：移到回收站 / 在资源管理器打开 / 直接删除（立即释放）。
  「直接删除」单独隔开，上方先写「不可恢复 · 删除后无法还原」，避免和可还原操作并排误点。
  不可用时按钮是虚线态，**点击会直接说明原因**，常见三类：
  没有核实过的安全路径（含用户数据的目录）／黄灯不给直删／本地副本没连上服务。
- **内部构成**：自动下探的结果（子目录/大文件 + 体积），二级缩进，用来判断「这事归谁」。
- **路径收敛**：一张卡涉及多条路径时先给「共同前缀」，列表只显示差异段，默认展开 4 条，
  其余折叠成「展开其余 N 个位置」；顶部路径也标「等 N 个位置」。

## 安全模型（server.py 强制）

三套白名单，权限从严到宽：

| 接口 | 允许的路径 |
|---|---|
| `POST /api/rm`（直接删除） | 仅绿灯 `trash_paths` |
| `POST /api/trash`（移回收站） | 绿灯 + 黄灯 `trash_paths`（橙灯永远不能直删） |
| `POST /api/open`（资源管理器定位） | 上述全部 + 黄灯 `path` + 红灯 `app_paths`；只读操作，系统目录也允许定位 |

写操作还要过三道闸：命中白名单 → 不在系统禁区（盘根、`C:\Windows`、`Program Files`、
`C:\Windows\Installer`、层级 < 3 的路径一律拒绝；唯一例外是
`C:\Windows\SoftwareDistribution\Download`）→ 位于 `$HOME` 内或服务以管理员运行。
另加 `realpath` 校验、`X-Token`、`Host` 校验；浏览器每次点击先 `confirm`。
Windows 入回收站走 `SHFileOperationW + FOF_ALLOWUNDO`。

## 扩展规则表

`scripts/rules_win.py`（绿灯，字段：`patterns` / `min_gb` / `desc` / `close` / `risk` /
`cmd` / `drill` / `hide`）、`scripts/rules_extra.py`（黄灯 `match`+`steps`、红灯 `match`+
`indirect_release`、腾讯系与其他软件系的拆卡规则、长期建议、macOS 规则）。

- 加绿灯：给 `patterns`（支持环境变量与 `*`），`cmd` 留空则引擎自动生成
  `Remove-Item` 命令（基于实测路径，保证和卡片一致）。
- 加黄灯：给 `match` 与至少 3 条 `steps`；`drill: 2` 让卡片多钻一层；
  `split: true` 表示每个匹配项单独出一张卡（同类软件拆卡就用它）；
  确有待核实的安全子路径才加 `trash_globs`。
- 加红灯：给 `indirect_release`（正规卸载/清理步骤），不给删除按钮。
- 画册式的「一个软件一张卡」优先于「一大类一张卡」：腾讯系已按微信 / 腾讯会议 / QQ /
  企业微信 / WeGame / 其他拆开，新增软件照此办理。

## 常见坑

- **网页上按钮是虚线**：① 开的是纯静态报告（改用 `server.py --export`）；
  ② 该卡确实没有 `trash_paths`（把鼠标点一下按钮，它会说原因）；
  ③ 本地副本与服务不是同一次运行（token 对不上）——双击 `启动报告.cmd` 重新导出即可。
- **改完 `analysis.json` 要重启服务**：白名单在启动时构建，改 JSON 后重新 `server.py`
  会复用旧实例，需先停掉旧窗口（或加 `--new` 起新端口）。
- **Bash 后台拿不到 stdout**：所以 `server.py` 把 URL 写进 `server_url.txt`，从文件读端口。
- **体积会和 `scan.json` 不一致**：`analyze.py` 是实时测量，用户中途清过东西时数字会变小，
  这是对的，不要当 bug 去「修正」。
- **PowerShell 里 `$Recycle.Bin`**：路径带 `$`，Bash 下要用**单引号**，否则变量被吞成 `C:Recycle.Bin`。
- **junction**：`Local Settings` / `Application Data` 会让统计翻倍，新写扫描逻辑必须跳过
  reparse point。
- **硬链接**：微信 3.x 的 `WeChat Files` 与 4.x 的 `xwechat_files` 附件可能是硬链接，
  删掉旧目录释放的空间会小于文件夹显示值——文案里不许承诺具体数字。
- **`启动报告.cmd` 用 ASCII 正文**：`chcp 65001` 之外的正文保持英文，避免不同控制台
  代码页把中文 echo 显示成乱码。

## 平台状态

- **Windows**：完整实测（扫描 / 分级 / 服务模式 / 移回收站 / 直删 / 定位 / 本地副本 /
  双击脚本 / 白名单与系统禁区拦截 / 非管理员降级提示）。
- **macOS**：`du` 扫描分支与规则表已实现，**未在真机实测**；首次运行需核对
  `~/Library/Containers` 归属判断、`du` 耗时与访达自动化授权。`--admin` 在 macOS 是空操作。
