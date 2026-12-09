# AGENTS.md

`storage-analyzer` 技能的补全与维护仓库。技能本体在 `./skill/`（`SKILL.md` 是路由器与铁律），
本文件只写**长期有效的执行规则与约束**，细节读对应文档，不要在这里重复。

## 入口

| 目的 | 读这里 |
|---|---|
| 跑一次分析（流程、铁律、权限模型） | `./skill/SKILL.md` |
| 改报告外观 / 交互 | `./skill/scripts/ui.py`（结构）、`./skill/scripts/theme.py`（CSS/JS） |
| 改扫描 / 分级规则 | `./skill/scripts/scan.py`、`analyze.py`、`rules_win.py`、`rules_extra.py` |
| 改服务端与安全策略 | `./skill/scripts/server.py` |
| `analysis.json` 字段规范 | `./skill/references/analysis-schema.md` |
| Windows 目录归属 / 腾讯系布局 / 提权约束 | `./skill/references/windows.md` |
| 变更历史 | `./CHANGELOG.md` |

## 硬约束

- **真实扫描前必须与用户确认权限**：默认管理员（`--admin`，会弹 UAC），只有用户明确说
  「普通权限 / 别弹 UAC」才用 `--no-admin`；不得自行降级，也不要把这一步省掉。
  用户已表示「你自己定」则直接用管理员。
- **扫描与查看全程只读**：`scan.py` / `probe.py` / `analyze.py` 不得写、删、改权限。
  删除只能由用户在报告页面点击触发。
- **两份副本要同步**：`./skill/`（本仓库，CRLF）与
  `~/.workbuddy/skills/storage-analyzer/`（安装版，LF）内容必须一致；改完用脚本按
  「项目 CRLF / 安装版 LF」同步，别手工复制。
- **报告里的三个按钮必须始终渲染**：可用时实心、不可用时虚线 + `data-why` 说明原因。
  不要把不可用的按钮藏掉（用户明确要求「不可用要说明原因」）。
- **路径必须可选中复制**：任何展示路径的元素都要 `user-select:text`，并且点击文字不能折叠
  卡片（`theme.py` 在 capture 阶段判断选区）。
- **系统禁区不可放宽**：`server.py` 的 `DENY_PREFIX` / `DENY_EXACT` 只允许
  `C:\Windows\SoftwareDistribution\Download` 这一个例外；新增例外要同时改
  `SKILL.md` 与 `references/analysis-schema.md` 的说明。
- **token 落盘是有意为之**：`helper.json` 与导出的本地副本都含 token，用于让 `file://`
  页面调用 127.0.0.1 服务；对外分享只能用不带 helper 的纯静态报告。

## 验证口径

改动后用 Python 直跑一遍 `scan → analyze → server --export`，并在无头 Edge 下检查：
路径 `user-select`、选字不折叠、复制按钮不折叠、虚线按钮点击给原因、`file://` 能调
`/api/status`（CORS 预检）。已验证过的坑见 `./CHANGELOG.md` 的 v1.1.0 一节。
