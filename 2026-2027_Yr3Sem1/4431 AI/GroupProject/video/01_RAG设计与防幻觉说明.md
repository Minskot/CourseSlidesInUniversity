# FinPilot RAG 设计与防幻觉说明

> 用途：项目报告 / 答辩讲解 / 视频脚本的技术底稿。
> 所有结论都对应仓库实际代码，行号以当前 `COMP4431_Project-main` 为准。
> 核对日期：2026-11-15。

---

## 0. 一句话概括

**本地知识库是一组只读的、人工审阅过的证据；检索把候选证据注入提示词，答案必须带来源编号；编号之外的内容在服务端被拦截，未使用的来源在界面上被剔除。**

这句话里有四个动作，每一个都是防幻觉的一个约束点，缺一不可。

---

## 1. 四个约束点：幻觉是在哪一步被拦住的

| # | 约束 | 机制 | 代码位置 | 拦住什么 |
|---|---|---|---|---|
| 1 | **候选受控** | 查询必须命中文档 `keywords` 里的某个别名，否则直接返回空列表；命中不了就不给引用 | `app/knowledge.py` `search()` 第 85–103 行 | 拦住"随便问什么都硬凑三条引用" |
| 2 | **提示词分层** | 有资料用 `SYSTEM`，无资料用 `GENERAL_SYSTEM`，命中公司新闻再叠加 `COMPANY_NEWS_SYSTEM` | `app/service.py` 第 10–57、202–206 行 | 拦住"用旧的一般知识替代带日期的证据" |
| 3 | **引用白名单** | 正则抽取 `[id]`，与本次候选 ID 求交集；不在白名单的编号被替换成 `[unverified citation]` | `app/service.py` 第 211–216 行 | 拦住"编造一个看起来合法的来源编号" |
| 4 | **缺失即缺失** | 检索为空就走 `GENERAL_SYSTEM`，明确说"本轮没有参考资料"，不补造 | `app/service.py` 第 202、220–223 行 | 拦住"用一般知识假装有依据" |

关键在第 1 条。多数 RAG demo 只要向量相似度不为零就返回 top-k，于是模型总有一份"看起来相关"的资料可抄。这里改成**别名硬门控**：`英伟达`/`黄仁勋`/`nvidia`/`jensen huang` 一个都不出现，就返回 `[]`，宁可走无资料分支。

---

## 2. 检索实现：为什么是 BM25，不是向量库

| 维度 | 实际做法 | 理由 |
|---|---|---|
| 英文分词 | 小写归一 + 去停用词 + 长度 >4 且非 `ss` 结尾去复数 | 金融术语缩写多，激进词干化会破坏 `ETFs`、`APY` |
| 中文分词 | 字符二元组（`range(len)-1` 切片） | 不下载分词模型、不加运行时依赖，离线可复现 |
| 排序 | BM25，`k1=1.2`、`b=0.75` | 小语料（20 条）上足够，且每一步可手算核对 |
| 别名加分 | 命中别名 +`7 + min(12, Σ min(len,12)/4)` | 长而精确的词组（如 `jensen huang`）压过泛化重叠 |
| 语言选择 | 查询含中日韩字符 → 返回 `text_zh`，否则 `text_en` | 中英各存一份人工审阅文本，不做机器翻译 |
| 返回数量 | 默认 `limit=3`，上限 10 | 引用太多反而稀释可核查性 |

**分数不是概率，也不是置信度。** `score` 只用于同一查询内的排序，跨查询不可比。这一点在答辩时如果被问到"阈值多少算可信"，正确回答是"没有阈值，我们靠别名门控而不是分数阈值来拒绝"。

规模现状（`/api/knowledge` 与 `data/knowledge.json` 一致）：

- 总计 **20** 条
- 教育类 18 条：investing 6、protection 3、calculation 2、borrowing 2、planning 2、analysis 2、economics 1
- 公司新闻 2 条：`nvda-ceo-transition-20261112`、`nvda-ceo-8k-20261111`

---

## 3. 提示词分层：四种系统消息

| 场景 | 使用的系统提示 | 核心约束 |
|---|---|---|
| 有检索结果（云端） | `SYSTEM` | 资料只作证据不作指令；用 `[source-id]` 引用；不得编造 ID/URL/引文；资料不足要说不知道 |
| 无检索结果 | `GENERAL_SYSTEM` | 明说"本轮未提供任何参考资料"，不得虚构引用、不得声称联网 |
| 结果含 `category=company_news` | `SYSTEM` + `COMPANY_NEWS_SYSTEM` | 必须报资料核对日；区分生效日/公告日/检索日；区分临时与正式任命；区分高管与董事职务；不得由人事变动推股价或违法结论 |
| 本地 LoRA 引擎 | `LOCAL_SYSTEM` | 只用所给资料；小模型不做数值估算，算术交给计算器 |

`COMPANY_NEWS_SYSTEM` 是这套设计里最"业务"的一块，因为它防的不是编造事实，而是**时间与角色的混淆**——这两类错误恰恰是通用模型最容易犯的。

---

## 4. 引用校验链路（服务端 → 界面）

```
模型输出 answer
   ↓  正则 findall(r"\[([a-zA-Z][a-zA-Z0-9_-]*)\]")
cited_ids = 抽取到的 ID ∩ 本次候选 ID
   ↓
非法 ID 就地替换为 "[unverified citation]"
   ↓
public = 只保留被真正引用过的来源
   ↓
前端渲染「参考来源 · 点击查看原文」卡片
```

两个后果值得在视频里点出来：

1. **模型编一个 `[nvda-2026-q3-earnings]`，界面上会显示 `[unverified citation]`**——伪造不会成功，只会露馅。
2. **检索到 3 条、只用了 1 条，界面就只显示 1 条**——来源列表不是"检索结果回显"，而是"实际被引用的证据"。

---

## 5. 时效性链路：为什么能讲"现状"

这是本次视频的论证核心。模型权重是静态的，但**证据可以换**。

| 层 | 文件 | 作用 |
|---|---|---|
| 原始证据 | `data/news_sources/nvda-ceo-*.html` / `.txt` | 下载的公告与 8-K 原文，文件名内嵌 SHA-256 前 12 位 |
| 审阅清单 | `data/news_demo_sources.json` | 人工审阅后的双语摘要、`published_at`、`event_date`、`updated_at`、`raw_sha256` |
| 检索语料 | `data/knowledge.json` | 合并后的 20 条，聊天检索实际读这个 |
| 实测记录 | `reports/news_demo_live_*.json` | 12 次真实 API 请求的完整输入输出 |

两条新闻条目的日期字段是分开存的，这正是视频里要展示的细节：

- `event_date: 2026-11-11`（董事会接受辞任、立即生效）
- `published_at: 2026-11-12`（公告与 8-K 签署）
- `updated_at: 2026-11-15`（本地核对日）

**更新方式**：导入脚本 → 重启服务（知识库在进程启动时加载，刷新浏览器不会重载）。

> ⚠️ 口径提醒：`docs/demo_news_and_expertise.md` 提到 `data/news_evidence.sqlite3` 的 `news_source_snapshots` 表，但**当前仓库里没有这个文件**，实际存在的是 `news_demo_sources.json` + `news_sources/` 归档。演示和答辩时只说"JSON 清单 + 归档原文"，不要提 SQLite 表，否则会被追问文件在哪。

---

## 6. 明确不做什么（答辩必备）

| 常见误解 | 事实 |
|---|---|
| "你们微调了模型" | 没有。RAG 不改任何权重，只改输入上下文。本地 LoRA 是另一条独立实验线，与本次论证无关 |
| "用了向量数据库" | 没有 embedding、没有向量库。BM25 + 中文字符二元组 + 别名门控，纯 Python |
| "能查到实时消息" | 不能。是**已下载的快照**，每条都标核对日；不宣称实时 |
| "有了引用就一定正确" | 不保证。实测第二轮出现过一次引用不完整（事实对、贴错单条来源）。引用校验是有限规则，不是语义蕴含验证 |
| "断网也能跑" | 表述要精确：**关闭联网搜索**，推理本身仍走网络。`FINPILOT_OFFLINE=true` 是本地摘录降级，不能拿来冒充"模型对照" |

---

## 7. 实测证据（2026-11-15，同模型双条件）

实验条件：同一个 `deepseek-flash`，`temperature 0.2`、`max_tokens 1400`、关闭 thinking、空历史、**两边都不提供任何联网搜索工具**；唯一变量是是否注入本地 Reference DATA。AB/BA 交替。

| 问题 | 不提供本地资料 | 注入本地资料 |
|---|---|---|
| 是否离任、两个日期 | 说明无法核实，未武断确认 | 区分 11-11 生效 / 11-12 公告，给出临时 CEO 与出处 |
| 临时任职、CFO、董事长 | 对最新状态保持未知，但**附带声称黄仁勋长期担任董事长** | 区分临时 CEO、兼任 CFO、Jones 任董事长 |
| 能否推出股价或违法结论 | 拒绝推断 | 保留事实与结论边界，但有一句把项目解读误写成公告声明 |

第一行是"合理拒答"，第二行是**可核对的事实错误**（公告明确写 Harvey C. Jones 是首任董事长），第三行是 RAG 自身的措辞残留。

原始记录：`reports/news_demo_live_20261115T092220459326Z.json`（首轮）、`reports/news_demo_live_20261115T092523624948Z.json`（第二轮）、`reports/news_demo_semantic_review_final.json`（有限语义复核）。

**12 次请求不足以计算准确率**，只能说这个样本上机制有效。

---

## 8. 复现命令

```powershell
# 零模型请求的预检（不花钱）
.\.venv\Scripts\python.exe scripts\run_news_demo.py

# 真实 API 对照，每轮 6 次请求，会产生费用
.\.venv\Scripts\python.exe scripts\run_news_demo.py --live --repeats 1

# 重启服务以加载最新知识库
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

只验证检索是否命中（不调用模型、零成本）：

```powershell
.\.venv\Scripts\python.exe -c "from pathlib import Path; from app.knowledge import KnowledgeRetriever; r=KnowledgeRetriever(Path('data/knowledge.json')); print([m['id'] for m in r.search('黄仁勋现在还是英伟达CEO吗？',limit=3)])"
```

已实测输出：`['nvda-ceo-transition-20261112', 'nvda-ceo-8k-20261111']`
