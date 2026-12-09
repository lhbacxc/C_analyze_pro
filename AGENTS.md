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
| 重拍 / 对比报告的视觉方案 | `./design_lab/`（`build.py` 出稿，`shots.py` 按固定角度截图） |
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

## 设计稿工作流（`design_lab/`）

报告视觉方案的试验场，与 `skill/` 解耦：`prep.py` 把 `examples/analysis.sample.json`
归一化成共用数据，每套模板一个 `v*.py`（`build(d) -> 完整 HTML`），`build.py` 汇总出口。
历史方案 A 极简浅色 / B 工程终端 / C 三栏工作台 / D 编辑排版；**当前主推 E**
（`v5_studio.py`：C 的分栏结构 + D 的环形图 + 暖纸色 + 放大字号）。**E 已经接回
`skill/scripts/ui.py` / `theme.py`**，技能出报告用的就是这套版式；`design_lab/` 之后只当
试验场——改完某个 `v*.py` 想上线，才动 `ui.py` / `theme.py`。

- 出稿：`cd design_lab && python build.py` → `out/*.html` 与对比页 `out/index.html`
- 截图：`python shots.py v5_studio.html <tag>`（固定 5 个角度：1512 总览 / 1512 详情 /
  1920 / 834 / 390，另可加手机端详情）
- 自检：`python probe.py <html> <out>` 量横向溢出与元素矩形；
  `python selftest.py <html> <out> v3` 模拟筛选 / 搜索 / 面板切换并断言

- **窄屏截图必须走 `shots.py`**：Edge 无头窗口有最小宽度（给 390 实际得到 468 视口），
  直接 `--window-size` 拍出来是被裁切的大视口；`shots.py` 用定宽 iframe + 品红边框
  定位后裁剪缩放绕开这个坑。
- **改完 DOM 必须验标签平衡**：一个多余的 `</div>` 会让后面的 pane 全部掉出容器，
  整页看起来「空白」，且构建不报错、很难一眼发现。
- **数字口径要闭合**：可释放 50.3 = 绿 14.4 + 琥珀 35.9；红灯 3.9 不计入，界面上必须写明
  「不计入此数」，否则用户拿计算器一算就对不上。

## 验证口径

改动后用 Python 直跑一遍 `scan → analyze → server --export`，并在无头 Edge 下检查：
路径 `user-select`、选字不折叠、复制按钮不折叠、虚线按钮点击给原因、`file://` 能调
`/api/status`（CORS 预检）。已验证过的坑见 `./CHANGELOG.md` 的 v1.1.0 一节。
