# C_analyze_pro

对 `storage-analyzer`（C 盘 / 整机只读存储分析 skill）的**补全与优化**版本。

原版技能只下发了 `SKILL.md`，其中引用的 `scripts/`（扫描、报告、服务端）与
`references/` 全部缺失，实际无法运行。本仓库补上了整套实现，并按真实机器跑通验证。

## 能力

一条链路解决问题：**只读扫描 → 规则分级 → 交互式 HTML 报告 → 网页一键清理 → 双击可复原**。

- 只读扫描全盘，找出占空间大户；跳过 junction / 符号链接，避免重复计数
- **默认提权分析**：`--admin` 自动弹 UAC，读得到系统目录；取消提权则降级并在报告里标注
  「N 个目录未计入」
- 每个目录按 🟢 可自动清理 / 🟡 需人工判断 / 🔴 谨慎清理 三级给出处置方案
- **自动下探 1–2 层**：卡片里直接显示「内部构成」（子目录 / 大文件 + 体积），
  不用打开资源管理器猜归属
- 报告：磁盘分段进度条、Top 排行、优先级清单、可折叠卡片、命令一键复制、
  **路径可拖选复制 + 逐条「复制」按钮**
- 服务模式可在网页上「移到回收站 / 直接删除 / 在资源管理器打开」；**本地副本同样可点**
  （内嵌 helper 与 token），不可用时按钮会说明原因
- 跑完自动生成 `启动报告.cmd`：双击即可重新拉起页面（关闭黑窗口即停止服务）

## 目录结构

```
skill/
├── SKILL.md                    技能入口（流程、铁律、权限模型、安全模型、坑位）
├── scripts/
│   ├── scan.py                 只读扫描 → scan.json（记录 elevated / denied_total）
│   ├── probe.py                下钻探查（--depth 2 多层）/ 大文件清单
│   ├── analyze.py              规则引擎：scan.json → analysis.json（含 breakdown 下探）
│   ├── rules_win.py            Windows 绿灯规则表
│   ├── rules_extra.py          黄灯 / 红灯规则、腾讯系与其他软件系拆卡、长期建议、macOS 规则
│   ├── ui.py + theme.py        HTML 报告渲染（深色主题、可复制路径、三按钮）
│   ├── server.py               服务模式（127.0.0.1 + token + 白名单 + CORS + 本地副本导出）
│   ├── build_report.py         静态 / 本地副本报告
│   ├── make_launcher.py        生成「双击重新拉起报告」的 .cmd
│   └── winutil.py              管理员判定、UAC 提权重跑、日志回显
└── references/
    ├── windows.md              Windows 数据布局、腾讯系/软件系目录、统计陷阱、提权约束
    ├── analysis-schema.md      analysis.json 全字段说明
    └── macos.md                macOS 布局（未真机实测）

examples/
├── scan.sample.json             扫描产物样例
├── analysis.sample.json         分级产物样例
└── report.sample.html           静态报告样例（浏览器直接打开）
```

## 快速开始

依赖：Python 3（标准库即可，**无需 pip install**）。

```bash
python skill/scripts/scan.py scan.json --admin        # 1. 扫描（C 盘约 1-4 分钟）
python skill/scripts/probe.py "C:\Users\me\AppData\Local\某目录" --depth 2 --admin  # 2. 按需下钻
python skill/scripts/analyze.py scan.json analysis.json                            # 3. 自动分级
python skill/scripts/server.py analysis.json --admin --export report.html          # 4. 起服务看报告
```

第 4 步会：开浏览器、写 `server_url.txt` / `helper.json`、导出按钮可点的 `report.html`、
生成 `启动报告.cmd`。服务停掉后双击 `启动报告.cmd` 即可把页面拉回来。

只需一份可分享的只读报告时：

```bash
python skill/scripts/build_report.py analysis.json report.html
```

> Windows 上命令里的 `python` 按本机实际解释器替换；macOS 用 `python3`，`--admin` 为空操作。

## 引擎做了什么

`analyze.py` 是可选的一层自动化，不是判断的替代品：

1. 按规则表实测路径体积，套用文案模板生成三灯（`rules_win.py` / `rules_extra.py`）
2. 自动下探 1–2 层写进 `breakdown`，卡片正文直接列出「体积占在哪一层」
3. 未命中任何规则的大目录 → 自动归「需人工判断」并带下探结果
4. 同一软件出现多个版本目录（如 `AndroidStudio2025.1.2` vs `2026.1.3`）→ 自动归红灯
5. 已被更具体规则收走的路径不再重复出卡（`AppData\Roaming\Tencent\xwechat` 不会既算
   「微信」又算「腾讯系其他」）
6. 计算 Top 与进度条分段比例

生成后 **agent 必须复核**：改写文案为本机实际情况、核对下探结果、确认 `trash_paths`
只包含核实过的安全路径。字段规范见 `references/analysis-schema.md`。

## 安全模型

| 接口 | 允许的路径 |
|---|---|
| `/api/rm` 直接删除 | 仅绿灯 `trash_paths` |
| `/api/trash` 移回收站 | 绿灯 + 黄灯 `trash_paths`（橙灯永不直删） |
| `/api/open` 定位 | 上述全部 + 黄灯 `path` + 红灯 `app_paths`（只读，系统目录也允许） |

写操作三闸：命中白名单 → 不在系统禁区（盘根 / `C:\Windows` / `Program Files` / 层级 < 3；
唯一例外 `C:\Windows\SoftwareDistribution\Download`）→ 位于 `$HOME` 内或服务以管理员运行。
外加 `realpath` 校验、`X-Token`、`Host` 校验、CORS（页面可从 `file://` 调本地服务，
但 token 必须匹配），浏览器每次点击先 `confirm`。Windows 入回收站走
`SHFileOperationW + FOF_ALLOWUNDO`。

## 已验证

Windows 10/11 实测（2026-12）：

- 扫描 C 盘 300 GB / 200 万+ 文件约 40–60 秒（普通权限；`--admin` 补全系统目录）
- 分级：绿灯 8 / 黄灯 19 / 红灯 2，腾讯系已拆成微信 / 腾讯会议 / QQ 三张卡各带下探
- 路径可选中：`user-select: text` + 拖选时不折叠；「复制」按钮与「已复制」回显正常
- 三按钮：绿灯可移回收站 / 直删 / 定位；黄灯无 `trash_paths` 时为虚线态并说明原因
- 本地副本：`file://` 页面经 CORS（含 Private Network Access 预检）成功调用 `127.0.0.1`
  服务，按钮可点；服务未运行时按钮给出「双击 启动报告.cmd」的指引
- 双击脚本：冷启动起服务 + 导出副本；服务在跑时复用实例并刷新副本
- 白名单拦截：无 token → 403、黄灯直删 → 403、不存在路径定位 → 403

修复过的真实缺陷见 [CHANGELOG.md](./CHANGELOG.md)。

## 平台状态

- **Windows**：完整实测（扫描 / 分级 / 服务模式 / 移回收站 / 直删 / 定位 / 本地副本 /
  双击脚本 / 白名单与系统禁区拦截 / 非管理员降级提示）
- **macOS**：`du` 扫描分支与规则表已实现，**未在真机实测**；首次运行需核对
  `~/Library/Containers` 归属判断与访达自动化授权

## 许可

仅供个人使用与学习。原版 skill 版权归原作者。
