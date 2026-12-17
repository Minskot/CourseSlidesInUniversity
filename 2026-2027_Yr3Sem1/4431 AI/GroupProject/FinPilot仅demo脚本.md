# 仅脚本 Demo 脚本 · FinPilot

## 1. 两段要输入的文字（先复制进剪贴板）

**第一题**（语音念，或键盘输入）
```
Does diversification really reduce risk?
```
**第二题**（必须是键盘粘贴）
```
compound principal=500 annual_rate=6 years=10 monthly_contribution=500
```
第一题已实测命中两条来源：`diversification`（19.07）、`risk-tolerance`（11.14），都来自 investor.gov。
第二题实测返回：**Future value 82,849.37**、总投入 60,500.00、利息 22,349.37。
> ⚠️ 第二题**不能**用自然语言问。`If I save 500 a month at 6 percent...` 这种句子检索命中为空，也不会触发计算器，答案会退化成模型自由发挥。
## 2. 主脚本（70 秒）

| 你的操作（按顺序做，单人可完成）                             | 英文台词                                                     |
| ------------------------------------------------------------ | ------------------------------------------------------------ |
| 鼠标从左边三张入口卡横扫到右侧 PILOT 面板，**什么都不要点**  | This is the FinPilot workspace — three entry points on the left, and on the right, PILOT, our 2D companion. |
| ① 点输入框**左侧的麦克风图标** ② 对着麦克风念这一句（慢一点，一次说完），**先别按 Enter** | Let me just ask by voice. ==speaking== `"Does diversification really reduce risk?`" |
| ① 按 **Enter** ② 等答案出完，**期间不要滚动**                | It's retrieving from the local knowledge base, not the open web. |
| ① 等光标停止、答案完全出完，鼠标移到正文里的 `[diversification]` 悬停 1 秒 ③ 点答案下方的**第一张来源卡** ④ 在弹出的摘录里点 **View source excerpt** ⑤ 停 3 秒，让观众看清标题和日期 | Every sentence carries a source tag. This one opens the original — title, publisher, review date. |
| ① 关掉摘录 ② 点答案下方的 **Read aloud** ③ 听 4 秒 ④ 再点一次（变成 Stop reading）停下 | And it reads back — browser speech synthesis, no extra service. |
| ① 鼠标点回输入框， **Ctrl+V** 粘贴， 按 **Enter** ④ 等结果出来， 鼠标指着模式标签 `Formula calculation` | Now a calculation. The numbers come from local code, not from the model. ==Paste== `compound principal=500 annual_rate=6 years=10 monthly_contribution=500` |
| ① 点右侧面板顶部 **Character** 下拉 ② 选 `Legacy robot · 2D/3D` ③ 点一下助手本体，触发一次动作 ④ 点顶部 **Pause motion** ⑤ 停 1 秒再点一次恢复 | PILOT runs on a Canvas2D sprite atlas. Its state follows what the app is doing — thinking, answering, idle. |
| ① 鼠标移回答案区 ② 停在两张来源卡上不要动 ③ 说完最后一句，停 2 秒再下台 | Fin-pilot is your financial agent lives on your desktop, always ready to provide reliable assistance. |

Now, let's watch a short video demonstrating the advantage of Fin-pilot over normal chatting AI tools.
