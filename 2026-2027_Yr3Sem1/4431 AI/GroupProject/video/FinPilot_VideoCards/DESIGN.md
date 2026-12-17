# DESIGN.md · FinPilot 视频头尾卡片

> 用途：60 秒演示视频的开场卡（0–9s）与收尾卡（45–60s）。
> 中间 9–45 秒为网页与代码实拍，本 deck 不承担。

## 时长分配（60 秒版）

| 页 | 入点 | 出点 | 秒数 | 画面 |
| --- | --- | --- | --- | --- |
| P1 封面 | 0.0 | 3.5 | 3.5 | 标题卡，静帧可做缓慢推近 |
| P2 问题 | 3.5 | 9.0 | 5.5 | 问题逐字浮现（剪辑时做），停留让 VO 落定 |
| — 实拍 — | 9.0 | 45.0 | 36.0 | DeepSeek 对照 → FinPilot 工作台 → news_demo_sources.json |
| P3 机制 | 45.0 | 51.5 | 6.5 | 三行依次淡入 |
| P4 证据 | 51.5 | 57.0 | 5.5 | 声明句 + 来源卡片条 |
| P5 尾卡 | 57.0 | 60.0 | 3.0 | 定格，可直接作视频封面帧 |

## 全局视觉约定

### ① 画布与安全区

- 画布 1280×720（16:9，与视频同比例，可直接全屏录制）
- padding 上下 60px / 左右 60px，内容区 1160×600
- 无页尾、无页码——本 deck 是视频素材，不是投影片

### ② 配色方案（深色终端风）

| 槽位 | Hex | 用途 |
| --- | --- | --- |
| 底色 | `#0B1420` | 全篇背景，深海军蓝黑 |
| 正文色 | `#F2F6FA` | 主标题、核心句 |
| 次级色 | `#9FB2C6` | 副标题、说明 |
| 弱化色 | `#7F93A8` / `#6E8296` | 眉标、角标 |
| 强调色 | `#E0A458` | 暖琥珀，每页最多 1–2 处 |
| 分隔线 | `rgba(255,255,255,0.10)` | 1px 贯通细线 |

选深色的理由：中间段是 DeepSeek 白底页面与 FinPilot 浅色工作台，头尾用深色形成书挡，剪辑上前后呼应、不抢中间画面。琥珀强调色与产品品牌色（金色金币 / Workspace 按钮）同族，截图入画不打架。

### ③ 字体系统

- 西文：`Segoe UI` → `Helvetica Neue` → `Arial` 回退
- 全篇单一字族，靠字号与字重分层
- 字号阶梯：封面主标 68 / 问题主句 76 / 结论句 50 / 声明句 44 / 过渡句 34 / 副标题 20 / 说明 15–16 / 眉标 14

### ④ 视觉母题

**顶部眉标 + 其下 1px 贯通细线**。除问题页（P2，故意裸版式制造节奏落差）外，每页复用。

### ⑤ 配图清单

| 文件 | 等级 | 来源 | 真实内容 | 使用页 |
| --- | --- | --- | --- | --- |
| `assets/home_hero.png` | L1（600×307，占内容区约 26%） | 用户提供 `images/1.png`（英文首页） | FinPilot 首页 hero：See finance more clearly + 三枚金币 + 两个 CTA | P1 |
| `assets/source_strip.png` | L1（1160×151，占内容区约 25%） | 用户提供 `images/3.jpg` 裁切 | 答案底部两张来源卡：`nvda-ceo-transition-20261112`、`nvda-ceo-8k-20261111`，含中英标题与 View source excerpt | P4 |

未入稿素材（留在 `images/`，剪辑可自取）：

- `2.jpg`：英文工作台整页，含完整答案 + 引用 chip + PILOT 助手 —— 若想封面改放"产品实况"而非"落地页"，用它替换 `home_hero.png`
- `4.jpg`：VS Code 打开 `news_demo_sources.json` —— 与分镜 S4 实拍重复，PPT 不再用
- `5.jpg`：手绘 RAG 流程图（Documents → Vector DB → Top-K → LLM）—— **未采用**，因为本项目没有向量库，用的是 BM25 + 别名门控，图上台会被追问口径

## 逐页设计

### P1 · 封面

- `type`: cover / `role`: hero / `rhythm`: peak
- `layout`: 杂志对页式（左 504 文案栏 / 右 600 产品截图），左右垂直居中
- `visual`: L1 `assets/home_hero.png` 600×307，圆角 10，1px 浅描边
- `visual_role`: anchor
- `density`: 字数约 40 / 图片 1 张 / 留白约 45%
- `anti_pattern`: 禁止左右等分（504:600 是刻意不等）；禁止给截图加投影；禁止在截图右侧再叠文字；禁止把截图拉成 16:9 导致界面变形
- `description`: 打出产品名 FinPilot 与一句话定位，右侧放英文首页截图，3.5 秒内先"看见产品"；底部一行小字是全片论点"THE MODEL IS FROZEN. THE WORLD ISN'T."，先立论、不剧透。

### P2 · 问题

- `type`: content（留白型 Hero）/ `role`: hero / `rhythm`: peak
- `layout`: 单句独白，左侧悬挂，垂直居中
- `visual`: 无图，76px 疑问句为唯一元素
- `visual_role`: anchor
- `density`: 字数约 12 / 图片 0 / 留白约 65%（显式声明的留白型页）
- `anti_pattern`: 禁止加任何说明文字或图标；禁止把问题拆成卡片；禁止整页居中
- `description`: 全片钩子——"Is Jensen Huang still NVIDIA's CEO?"，`still` 用强调色，暗示"时间"才是这道题的关键。此页无眉标，与 P1 形成版式落差。

### P3 · 机制

- `type`: content / `role`: supporting / `rhythm`: valley
- `layout`: 竖排三段递进（两句短陈述 → 细线 → 一句大结论）
- `visual`: 无图，字号跳跃 34 → 50 构成视觉高潮
- `visual_role`: anchor
- `density`: 字数约 30 / 图片 0 / 留白约 50%
- `anti_pattern`: 禁止把三句做成三张等大卡片；禁止三句同字号平铺
- `description`: 紧接 S4 的 JSON 画面。前两行"没有重训 / 没有新权重"以次级色压低，细线之后用 50px 抬出"Update one knowledge file — and it knows."，把 36 秒实拍压成一句可记住的话。

### P4 · 证据

- `type`: content / `role`: supporting / `rhythm`: valley
- `layout`: 声明句在上，全宽来源卡片条在下，说明行压底
- `visual`: L1 `assets/source_strip.png` 1160×151，圆角 8
- `visual_role`: evidence
- `density`: 字数约 20 / 图片 1 张 / 留白约 35%
- `anti_pattern`: 禁止把两张卡拆成两栏卡片再排版；禁止给截图加白底卡套；禁止在条上叠文字
- `description`: 用真实来源卡收口——两条 ID、两个日期、两个 filing，说明"每条结论都能点开原文"。紧接着的尾卡"Better evidence"由此落地。

### P5 · 尾卡

- `type`: ending / `role`: hero / `rhythm`: peak
- `layout`: 居中收束金句 + 贯通细线 + 课程信息
- `visual`: 无图
- `visual_role`: anchor
- `density`: 字数约 20 / 图片 0 / 留白约 55%
- `anti_pattern`: 禁止只写"Thank you"；禁止堆联系方式；禁止与 P1 同版式
- `description`: 一句"Same model. Better evidence."点破全片对比实验的本质，下方一行课程信息收尾。可作最后一帧定格或视频封面。

## 节奏检查

- Hero 页 3 / 5，Supporting 2 / 5
- P1 左文右图 → P2 裸版式单句 → P3 竖排递进 → P4 图文上下 → P5 居中收束，相邻页构图轴均在变
- 对称版式仅 P5 一页
