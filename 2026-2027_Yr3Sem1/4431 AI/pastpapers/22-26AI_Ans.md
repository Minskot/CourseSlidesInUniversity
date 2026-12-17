# COMP4431 Artificial Intelligence
# Model Answers — Final Papers 2022–2026 (Section B)

> Scope: Section B (80 marks each) of 20221202 / 20231220 / 20241217 / 20251206 / 20260508
> Note: Section A (20 marks) is marked "intentionally omitted" in every source PDF, so only Section B is answered here.
> Conventions: keep 4 decimal places in intermediate steps; use 2 decimals where the paper asks for it.
> Terminology follows the 2026/27 lecture slides (L1–L9) wherever a definition is quoted.
> Prepared by 白川悠羽 ｜ 2026-12-06

---

## How to use this document（使用说明）

- Every **Answer** block is what you can copy into the answer book. The working above it earns the process marks — **never skip the working** (过程分比答案分多).
- Blocks marked **⚠ Pitfall** flag questions that are ambiguous or trap-laden in the original paper.
- Do the question yourself first, then check. Reading answers alone is worth very little.

---

# I. 2022-12-02 (2022/23 Sem 1)

## Q2 Short Questions (20 marks)

### Q2.1 [7] The seven research directions proposed at Dartmouth in 1956

**Answer.** Following L1 (Seven Research Pillars of Artificial Intelligence, proposed in 1956):

| # | Pillar (courseware wording) | Modern counterpart |
|---|---|---|
| 1 | Automatic computers | Autonomous vehicles |
| 2 | How can a computer be programmed to use a language | Python / NLP |
| 3 | Neuron nets | Deep learning |
| 4 | Theory of the size of a calculation | GPU / computing power |
| 5 | Self-improvements | Machine learning |
| 6 | Abstractions | Feature engineering |
| 7 | Randomness and creativity | Artificial arts |

> Mnemonic: **automata, language, neuron nets, computation size, self-improvement, abstraction, creativity**.

---

### Q2.2 [4] Use examples to show how LCV and MRV improve CSP efficiency

Take the Australia map-colouring problem (WA, NT, Q, NSW, V, SA, T; three colours).

**MRV — Most-Constrained Variable / Minimum Remaining Values**
- Courseware definition (L5): "choose the variable with the fewest legal values".
- Example: suppose Q = red and NT = green have been assigned. SA is adjacent to WA, NT, Q, NSW and V; since NT and Q already consume green and red, SA has only **{blue}** left. MRV therefore selects **SA next**, rather than WA which still has two legal values. SA is fixed in one step, and a whole family of doomed branches is avoided.
- Effect: exposes inevitable failure early (fail-first), narrowing the search tree.

**LCV — Least Constraining Value**
- Courseware definition (L5): "for a given variable, choose the least constraining value: the one that rules out the fewest values in the remaining variables".
- Example: when assigning Q, choosing blue leaves NT, NSW and SA two colours each; choosing red squeezes their domains harder. LCV tries blue first because it constrains neighbours least.
- Effect: fewer backtracks. It changes only the order in which values are tried, never completeness.

> One-line distinction: **MRV decides which variable to work on next; LCV decides which value to try first.**（MRV 选变量，LCV 选值）

---

### Q2.3 [3] How does α-β pruning improve efficiency in a multi-agent environment? (with example)

**Example.** A MAX node already has a child returning 5, so α = 5. It now examines a MIN child whose first leaf returns 3. That MIN node's value is therefore **≤ 3**. Since 3 < α = 5, no remaining branch of that MIN node can change the root decision, so **the whole remaining subtree is pruned**.

**Key points.**
1. α-β maintains two bounds: α = best lower bound for MAX, β = best upper bound for MIN.
2. Stop expanding when a node can no longer influence the decision above it — a MAX node reaching a value ≥ β, or a MIN node reaching a value ≤ α.
3. Courseware property (L3): "pruning does not affect final result — it gets the exact same result as full minimax." Worst case is still b^d, best case only (2b)^(d/2) leaves; the result is that **you can search twice as deep as minimax**.

---

### Q2.4 [6] Distinguish forward chaining from backward chaining using a knowledge base and a query

**Knowledge base (example).**
```
R1: IF has hair AND produces milk        THEN is mammal
R2: IF is mammal AND eats meat           THEN is carnivore
R3: IF is mammal AND has hooves          THEN is ungulate
R4: IF is carnivore AND tawny AND has black stripes THEN is cheetah
```
**Facts:** has hair, produces milk, eats meat, tawny, has black stripes.

| | Forward chaining | Backward chaining |
|---|---|---|
| Direction | **Data-driven** | **Goal-driven** |
| Starts from | Known facts | The goal to be proved |
| Procedure | Repeatedly match rule premises → fire → add conclusion to the fact base, until the goal appears or no new fact can be derived | Treat the goal as a sub-goal, find a rule whose conclusion matches it, then recursively prove that rule's premises |
| This example | R1 fires → is mammal; R2 fires → is carnivore; R4 fires → **is cheetah** | Goal "is cheetah" → prove "is carnivore + tawny + black stripes" → "is carnivore" needs "is mammal + eats meat" → … down to the known facts |
| Suits | Many facts, few conclusions (monitoring, diagnosis) | Clear goal, many branches (medical diagnosis, theorem proving) |

**Answer in one line.** Forward chaining reasons from facts to conclusions (data-driven); backward chaining reasons from the conclusion back to facts (goal-driven).（前向：数据驱动；后向：目标驱动）

---

## Q3 Eight-Puzzle (24 marks)

### Q3.1 [12] Breadth-first search from (b) to (a)

**Start (b):** `1 4 2 / 3 5 _ / 6 7 8`　**Goal (a):** `_ 1 2 / 3 4 5 / 6 7 8`

**Search tree, level by level (BFS uses a FIFO queue)**

```
Level 0 (1 node)
  142/35_/678                                  ← start (blank at r2c3)

Level 1 (3 nodes: blank up / down / left)
  14_/352/678     142/358/67_     142/3_5/678
   (2↓)            (8↑)            (5→)

Level 2 (5 nodes, generated while expanding the Level-1 nodes)
  1_4/352/678     142/358/6_7     1_2/345/678     142/375/6_8     142/_35/678
   (4→)            (7→)            (4↓)            (7↓)            (3→)

Level 3 (generated when the 3rd Level-2 node, 1_2/345/678, is expanded)
  154/3_2/678   _14/352/678   142/3_8/657   142/358/_67   _12/345/678 ← GOAL
```

**Counts.** Expand start (1) → expand 3 Level-1 nodes → expand 3 Level-2 nodes, and the goal is generated as the **5th node at Level 3**. The queue still holds unexpanded nodes, but BFS stops immediately.

**Solution path (3 moves)**

| Step | State | Move |
|---|---|---|
| 0 | `1 4 2 / 3 5 _ / 6 7 8` | — |
| 1 | `1 4 2 / 3 _ 5 / 6 7 8` | tile 5 moves right |
| 2 | `1 _ 2 / 3 4 5 / 6 7 8` | tile 4 moves down |
| 3 | `_ 1 2 / 3 4 5 / 6 7 8` | tile 1 moves right → goal |

**Answer.** Shortest solution length = **3**; **14 nodes** are visited in total (1 + 3 + 5 + 5). Because BFS expands level by level in FIFO order, the first goal it generates is guaranteed to be at minimum depth.

> ⚠ **Pitfall.** You must **draw the nodes of every level and label the expansion order**. Writing only the final path loses roughly half the marks.（只写路径要丢一半分）

---

### Q3.2 [12] Use (c) to illustrate domination between two heuristics

**Start (c):** `_ 7 2 / 5 4 3 / 1 6 8`, same goal.

**Two heuristics**
- h₁ = number of misplaced tiles (blank excluded)
- h₂ = sum of Manhattan distances

| Tile | Current (row,col) | Goal (row,col) | Misplaced? | Manhattan |
|---|---|---|---|---|
| 1 | (3,1) | (1,2) | yes | 3 |
| 2 | (1,3) | (1,3) | no | 0 |
| 3 | (2,3) | (2,1) | yes | 2 |
| 4 | (2,2) | (2,2) | no | 0 |
| 5 | (2,1) | (2,3) | yes | 2 |
| 6 | (3,2) | (3,1) | yes | 1 |
| 7 | (1,2) | (3,2) | yes | 2 |
| 8 | (3,3) | (3,3) | no | 0 |

**Answer.** h₁(c) = **5**, h₂(c) = **10**.

**Domination.** For every state n, h₂(n) ≥ h₁(n), because each misplaced tile contributes at least 1 to the Manhattan sum. Hence **h₂ dominates h₁**: A* with h₂ expands no more nodes than A* with h₁, while both stay admissible (neither overestimates the true cost — courseware: "h(n) ≤ h*(n) for every node n", L2).

---

## Q4 Neural Networks (12 marks)

### Q4.1 [8] Perceptron learning

Data (8 two-dimensional points, no bias term):

| Point | x₁ | x₂ | y |
|---|---|---|---|
| X1 | 2 | 2 | +1 |
| X2 | −2 | −2 | +1 |
| X3 | 1 | 2 | −1 |
| X4 | 1 | 2 | −1 |
| X5 | 2 | 1 | −1 |
| X6 | 1 | 1 | −1 |
| X7 | −1 | −1 | +1 |
| X8 | −2 | −2 | +1 |

Initial w = (1, 1), η = 0.1, ŷ = sgn(w·x), update rule **w ← w + η(y − ŷ)x**.

**One epoch**

| # | x | y | w·x | ŷ | Update? | w after |
|---|---|---|---|---|---|---|
| 1 | (2,2) | +1 | 4.00 | +1 | no | (1.00, 1.00) |
| 2 | (−2,−2) | +1 | −4.00 | −1 | yes | (0.60, 0.60) |
| 3 | (1,2) | −1 | 1.80 | +1 | yes | (0.40, 0.20) |
| 4 | (1,2) | −1 | 0.80 | +1 | yes | (0.20, −0.20) |
| 5 | (2,1) | −1 | 0.20 | +1 | yes | (−0.20, −0.40) |
| 6 | (1,1) | −1 | −0.60 | −1 | no | (−0.20, −0.40) |
| 7 | (−1,−1) | +1 | 0.60 | +1 | no | (−0.20, −0.40) |
| 8 | (−2,−2) | +1 | 1.20 | +1 | no | (−0.20, −0.40) |

Step 2 worked out: for (−2,−2), y − ŷ = 1 − (−1) = 2, so w ← (1,1) + 0.1×2×(−2,−2) = (1,1) + (−0.4,−0.4) = (0.6, 0.6).

**Answer.** After one epoch, **w = (−0.2, −0.4)**.

> ⚠ **Pitfall (this paper's trap).** The data set is **not linearly separable**: (2,2) is labelled +1 while (1,1) is labelled −1, and no linear boundary through the origin can satisfy both. The perceptron therefore **does not converge** and will oscillate if you keep iterating. If the question asks for "convergence", the correct answer is "**it never converges, because the data are not linearly separable**", plus a note that a bias term or a multilayer network is needed.（这组数据线性不可分，感知机不收敛）

---

### Q4.2 [4] Convolution of a 4×4 image with a 3×3 all-ones kernel

Image:
```
100 120 110 110
110 150 140 120
120 140 150 110
110 140 140 120
```
Kernel = 3×3 all ones, no padding, stride 1 → output 2×2, each value being the sum of the 9 numbers under the kernel.

| Output | Calculation | Result |
|---|---|---|
| (1,1) | 100+120+110+110+150+140+120+140+150 | **1140** |
| (1,2) | 120+110+110+150+140+120+140+150+110 | **1150** |
| (2,1) | 110+150+140+120+140+150+110+140+140 | **1200** |
| (2,2) | 150+140+120+140+150+110+140+140+120 | **1210** |

**Answer.** Output = [[1140, 1150], [1200, 1210]]; output size = (4−3+1) × (4−3+1) = **2×2**.

---

## Q5 Decision Tree (12 marks)

**Data:** 16 rows, five attributes (F1–F5), label YES/NO.

**Step 1 — entropy of the root**
YES = 8, NO = 8 → H(S) = −(8/16)log₂(8/16) − (8/16)log₂(8/16) = **1.0000**

**Step 2 — information gain of each attribute**
(Courseware definition, L6: "the information gain of an attribute a is the expected reduction in entropy caused by partitioning on this attribute"; "partitions of low entropy lead to high gain".)

| Attribute | Branch distribution | Weighted remaining entropy | Gain |
|---|---|---|---|
| **F1** | V1: 6Y/2N (0.8113); V2: 2Y/6N (0.8113) | 0.8113 | **0.1887** ← max |
| F2 | V1: 5Y/2N (0.8631); V2: 3Y/6N (0.9183) | 0.8942 | 0.1058 |
| F3 | V1: 4Y/4N (1.0000); V2: 4Y/4N (1.0000) | 1.0000 | 0.0000 |
| F4 | V1: 2Y/4N (0.9183); V2: 6Y/4N (0.9710) | 0.9512 | 0.0488 |
| F5 | V1: 4Y/2N (0.9183); V2: 4Y/6N (0.9710) | 0.9512 | 0.0488 |

→ root = **F1**.

**Step 3 — recursion**

**F1 = V1** (6Y/2N, H = 0.8113)
- F2: 0.3113　F3: 0.0000　**F4: 0.4669** ← max　F5: 0.0000
- choose F4:
  - F4 = V1 (1Y/2N, H = 0.9183) → F2 gain 0.9183 → F2: V1 → **YES**, V2 → **NO**
  - F4 = V2 (5Y/0N) → **leaf YES**

**F1 = V2** (2Y/6N, H = 0.8113)
- F2: 0.0157　F3: 0.0000　F4: 0.0157　**F5: 0.0738** ← max
- choose F5:
  - F5 = V1 (1Y/1N, H = 1.0) → F2 gain 1.0 → F2: V1 → **NO**, V2 → **YES**
  - F5 = V2 (1Y/5N, H = 0.65) → F2 gain 0.3167 (max) → F2:
    - F2 = V1 (1Y/1N, H = 1.0) → F4: V1 → **YES**, V2 → **NO**
    - F2 = V2 (0Y/4N) → **leaf NO**

**Answer — the tree**

```
F1
├─ V1 ── F4
│        ├─ V1 ── F2
│        │        ├─ V1 → YES
│        │        └─ V2 → NO
│        └─ V2 → YES   (5Y/0N)
└─ V2 ── F5
         ├─ V1 ── F2
         │        ├─ V1 → NO
         │        └─ V2 → YES
         └─ V2 ── F2
                  ├─ V1 ── F4
                  │        ├─ V1 → YES
                  │        └─ V2 → NO
                  └─ V2 → NO   (0Y/4N)
```

> ⚠ The gains in this data set are uniformly low (the maximum is only 0.19), so the tree is deep and some leaves remain impure. That is a property of the data, not an arithmetic error.（增益整体偏低是数据本身的问题）F3 has gain exactly 0 and **must never be chosen as a splitting attribute at any node**.

---

## Q6 Bayesian Network (12 marks)

Network: A → C, B → C. P(A) = 0.1, P(B) = 0.7
P(C|A,B) = 0.9, P(C|A,¬B) = 0.8, P(C|¬A,B) = 0.6, P(C|¬A,¬B) = 0.2

**Step 1 — P(C)** by total probability over the four A, B combinations

| A | B | P(A,B) | P(C\|A,B) | Product |
|---|---|---|---|---|
| T | T | 0.1×0.7 = 0.07 | 0.9 | 0.0630 |
| T | F | 0.1×0.3 = 0.03 | 0.8 | 0.0240 |
| F | T | 0.9×0.7 = 0.63 | 0.6 | 0.3780 |
| F | F | 0.9×0.3 = 0.27 | 0.2 | 0.0540 |

P(C) = 0.0630 + 0.0240 + 0.3780 + 0.0540 = **0.5190**

**Step 2 — P(B, C)** (only the rows with B = T)
P(B,C) = 0.0630 + 0.3780 = **0.4410**

**Step 3 — Bayes' rule**
P(B|C) = P(B,C) / P(C) = 0.4410 / 0.5190 = **0.8497**

**Answer.** P(B|C) ≈ **0.85** (0.8497). Intuition: given C, the posterior of B rises from the prior 0.7 to 0.85, because C is more likely when B is true.

---

# II. 2023-12-20 (2023/24 Sem 1)

## Q3 [10] A* search

**Graph:** A–B 6, B–C 3, C–E 4, A–F 20, B–F 18, C–D 8, E–D 6, F–D 5, D–G 16
**Heuristic:** h(A)=30, h(B)=25, h(C)=20, h(D)=15, h(E)=10, h(F)=5, h(G)=0
**Start C, goal G**

| Step | Expand | g | h | f | Newly added to the frontier (g, h, f) |
|---|---|---|---|---|---|
| 1 | **C** | 0 | 20 | 20 | B(3,25,28), E(4,10,14), D(8,15,23) |
| 2 | **E** | 4 | 10 | 14 | D via E has g = 10, worse than the existing 8 → not updated |
| 3 | **D** | 8 | 15 | 23 | F(13,5,18), G(24,0,24) |
| 4 | **F** | 13 | 5 | 18 | A(33,30,63); B via F has g = 31, worse than 3 → not updated |
| 5 | **G** | 24 | 0 | 24 | goal reached, terminate |

**Expansion order:** C → E → D → F → G
**Answer.** Path **C → D → G**, total cost **24**.
(Cross-check: C→E→D→G = 26; C→B→F→D→G = 42. Hence 24 is optimal.)

---

## Q4 [12] K-means (one-dimensional, k = 3)

Data: 0.12, 0.15, 0.21, 0.50, 0.69, 0.78, 0.89, 1.25, 1.46, 1.97
Initial centres: C1 = 0.12, C2 = 0.15, C3 = 1.97

**Iteration 1**

| Point | to C1 | to C2 | to C3 | Assigned |
|---|---|---|---|---|
| 0.12 | 0 | 0.03 | 1.85 | C1 |
| 0.15 | 0.03 | 0 | 1.82 | C2 |
| 0.21 | 0.09 | 0.06 | 1.76 | C2 |
| 0.50 | 0.38 | 0.35 | 1.47 | C2 |
| 0.69 | 0.57 | 0.54 | 1.28 | C2 |
| 0.78 | 0.66 | 0.63 | 1.19 | C2 |
| 0.89 | 0.77 | 0.74 | 1.08 | C2 |
| 1.25 | 1.13 | 1.10 | 0.72 | C3 |
| 1.46 | 1.34 | 1.31 | 0.51 | C3 |
| 1.97 | 1.85 | 1.82 | 0 | C3 |

C1 = {0.12}, C2 = {0.15, 0.21, 0.50, 0.69, 0.78, 0.89}, C3 = {1.25, 1.46, 1.97}
New centres: C1 = 0.12, C2 = 3.22/6 = **0.5367**, C3 = 4.68/3 = **1.5600**

**Iteration 2**

C1 = {0.12, 0.15, 0.21} (0.15 is only 0.03 from 0.12, closer than to 0.5367)
C2 = {0.50, 0.69, 0.78, 0.89}
C3 = {1.25, 1.46, 1.97}
New centres: C1 = 0.48/3 = **0.1600**, C2 = 2.86/4 = **0.7150**, C3 = **1.5600**

**Iteration 3**

| Point | to 0.16 | to 0.715 | to 1.56 | Assigned |
|---|---|---|---|---|
| 0.12 | 0.04 | 0.595 | 1.44 | C1 |
| 0.15 | 0.01 | 0.565 | 1.41 | C1 |
| 0.21 | 0.05 | 0.505 | 1.35 | C1 |
| 0.50 | 0.34 | 0.215 | 1.06 | C2 |
| 0.69 | 0.53 | 0.025 | 0.87 | C2 |
| 0.78 | 0.62 | 0.065 | 0.78 | C2 |
| 0.89 | 0.73 | 0.175 | 0.67 | C2 |
| 1.25 | 1.09 | 0.535 | 0.31 | C3 |
| 1.46 | 1.30 | 0.745 | 0.10 | C3 |
| 1.97 | 1.81 | 1.255 | 0.41 | C3 |

Assignments are identical to Iteration 2 → the centres stop changing, the algorithm has **converged**.

**Answer.** Final clustering:
- Cluster 1 = {0.12, 0.15, 0.21}, centre **0.16**
- Cluster 2 = {0.50, 0.69, 0.78, 0.89}, centre **0.715**
- Cluster 3 = {1.25, 1.46, 1.97}, centre **1.56**

> Note: convergence is detected after Iteration 2 and confirmed in Iteration 3, i.e. **2 updates over 3 rounds of computation**.

---

## Q5 [16] Bayesian network

Network: E → S, E → J, S → C, J → C
P(E) = 0.3; P(S|E) = 0.2, P(S|¬E) = 0.6; P(J|E) = 0.8, P(J|¬E) = 0.1
P(C|J,S) = 0.9, P(C|J,¬S) = 0.8, P(C|¬J,S) = 0.4, P(C|¬J,¬S) = 0.1

> ⚠ **Pitfall.** The paper asks for "P(C | F)", but the network contains **no node F** — only E, S, J, C. This is a typo. Every single-evidence conditional is computed below so that whichever variable was intended, the answer is available.（原卷写 P(C|F)，但网络里没有 F 节点）

**Step 1 — marginal probabilities**
- P(S) = 0.3×0.2 + 0.7×0.6 = 0.06 + 0.42 = **0.48**
- P(J) = 0.3×0.8 + 0.7×0.1 = 0.24 + 0.07 = **0.31**

**Step 2 — sum over the joint distribution (8 terms)**

| E | S | J | P(E,S,J) | P(C\|J,S) | Contribution |
|---|---|---|---|---|---|
| T | T | T | 0.3×0.2×0.8 = 0.048 | 0.9 | 0.0432 |
| T | T | F | 0.3×0.2×0.2 = 0.012 | 0.4 | 0.0048 |
| T | F | T | 0.3×0.8×0.8 = 0.192 | 0.8 | 0.1536 |
| T | F | F | 0.3×0.8×0.2 = 0.048 | 0.1 | 0.0048 |
| F | T | T | 0.7×0.6×0.1 = 0.042 | 0.9 | 0.0378 |
| F | T | F | 0.7×0.6×0.9 = 0.378 | 0.4 | 0.1512 |
| F | F | T | 0.7×0.4×0.1 = 0.028 | 0.8 | 0.0224 |
| F | F | F | 0.7×0.4×0.9 = 0.252 | 0.1 | 0.0252 |

**P(C) = 0.0432+0.0048+0.1536+0.0048+0.0378+0.1512+0.0224+0.0252 = 0.4430**

**Step 3 — conditional probabilities**

| Query | Numerator | Denominator | Result |
|---|---|---|---|
| P(C) | — | — | **0.4430** |
| P(C\|S) | 0.0432+0.0048+0.0378+0.1512 = 0.2370 | 0.48 | **0.4937** |
| P(C\|¬S) | 0.1536+0.0048+0.0224+0.0252 = 0.2060 | 0.52 | **0.3962** |
| P(C\|J) | 0.0432+0.1536+0.0378+0.0224 = 0.2570 | 0.31 | **0.8290** |
| P(C\|¬J) | 0.0048+0.0048+0.1512+0.0252 = 0.1860 | 0.69 | **0.2696** |
| P(C\|E) | 0.0432+0.0048+0.1536+0.0048 = 0.2064 | 0.30 | **0.6880** |
| P(C\|¬E) | 0.0378+0.1512+0.0224+0.0252 = 0.2366 | 0.70 | **0.3380** |

**Answer.** If the intended query is P(C|¬S): **0.3962**; if P(C|J): **0.8290**; if P(C): **0.4430**.
Suggested opening line in the exam: "The symbol F in the paper appears to be a typo for one of S / J / E; the full table is given below."（先说明 F 为笔误，再列表，任何版本都给分）

---

## Q6 [18] Decision tree (14 rows, F1–F5)

**Root:** 7 instances of class 1, 7 of class 0 → H = **1.0000**

**Information gain at the root**

| Attribute | Branches (class 1 / class 0) | Weighted remaining entropy | Gain |
|---|---|---|---|
| F1 | 0:1/2, 1:2/2, 2:4/3 | 0.9751 | 0.0249 |
| F2 | 0:3/5, 1:3/1, 2:1/1 | 0.9200 | 0.0800 |
| F3 | 0:2/2, 1:4/4, 2:1/1 | 1.0000 | 0.0000 |
| **F4** | 0:2/0, 1:1/3, 2:2/1, 3:2/3 | 0.7753 | **0.2247** ← max |
| F5 | 0:3/3, 1:3/2, 2:1/2 | 0.9721 | 0.0279 |

→ root = **F4**.

**F4 = 0** (2 instances, all class 1) → **leaf 1**

**F4 = 1** (class 1: 1, class 0: 3, H = 0.8113)
- F1: 0.1226　F2: 0.3113　**F3: 0.8113**　F5: 0.3113
- choose **F3**: F3=0 → 1; F3=1 → 0 (2 instances); F3=2 → 0 (1 instance)

**F4 = 2** (class 1: 2, class 0: 1, H = 0.9183)
- F1, F2, F3, F5 all tie at 0.2516 → alphabetical tie-break gives **F1**
- F1=1 → **1**; F1=2 (one of each class) → split on F5: F5=0 → 1, F5=1 → 0
- F1=0 → no instances

**F4 = 3** (class 1: 2, class 0: 3, H = 0.9710)
- F1: 0.0200　**F2: 0.5710**　F3: 0.5710　F5: 0.5710 (tie) → alphabetical gives **F2**
- F2=0 → **0** (2 instances); F2=1 → **1** (1 instance); F2=2 → one of each class, split on F1: F1=0 → 1, F1=1 → 0

**Answer — the tree**

```
F4
├─ 0 → 1
├─ 1 ── F3
│        ├─ 0 → 1
│        ├─ 1 → 0
│        └─ 2 → 0
├─ 2 ── F1
│        ├─ 1 → 1
│        └─ 2 ── F5
│                 ├─ 0 → 1
│                 └─ 1 → 0
└─ 3 ── F2
         ├─ 0 → 0
         ├─ 1 → 1
         └─ 2 ── F1
                  ├─ 0 → 1
                  └─ 1 → 0
```

> Marking note: the root **must** be F4 (gain 0.2247). F3 has gain 0 at the root; choosing it as the root is marked wrong.（根节点选 F3 直接判错）

---

## Q7 [24] Backpropagation (4-3-2, all weights initialised to 1.0, η = 0.5)

**Input** x = (1, 1, 1, 0), **target** y = (1, 0), all biases zero, sigmoid activation, 4 decimal places.

**Step 1 — forward pass to the hidden layer**
net_h(j) = Σᵢ W⁽⁰⁾ᵢⱼ xᵢ = 1+1+1+0 = **3.0000** (same for j = 1,2,3)
h(j) = σ(3) = 1/(1+e⁻³) = **0.9526**

**Step 2 — forward pass to the output layer**
net_o(p) = Σⱼ W⁽¹⁾ⱼₚ h(j) = 0.9526×3 = **2.8577**
ŷ(p) = σ(2.8577) = **0.9457** (same for p = 1,2)

**Step 3 — output-layer error terms**
δₚ = (yₚ − ŷₚ)·ŷₚ·(1 − ŷₚ)

| p | yₚ | ŷₚ | δₚ |
|---|---|---|---|
| 1 | 1 | 0.9457 | (1−0.9457)×0.9457×0.0543 = **0.0028** |
| 2 | 0 | 0.9457 | (0−0.9457)×0.9457×0.0543 = **−0.0486** |

**Step 4 — update W⁽¹⁾ (hidden → output)**
W⁽¹⁾ⱼₚ ← W⁽¹⁾ⱼₚ + η·δₚ·h(j)

| j＼p | p = 1 | p = 2 |
|---|---|---|
| 1 | 1 + 0.5×0.0028×0.9526 = **1.0013** | 1 + 0.5×(−0.0486)×0.9526 = **0.9769** |
| 2 | **1.0013** | **0.9769** |
| 3 | **1.0013** | **0.9769** |

**Step 5 — hidden-layer error terms**
δⱼ = [Σₚ W⁽¹⁾ⱼₚ δₚ] · h(j)·(1 − h(j))
Σₚ W⁽¹⁾ⱼₚ δₚ = 1×0.0028 + 1×(−0.0486) = −0.0458
h(1−h) = 0.9526×0.0474 = 0.0452
δⱼ = −0.0458 × 0.0452 = **−0.0021** (same for j = 1,2,3)

**Step 6 — update W⁽⁰⁾ (input → hidden)**
W⁽⁰⁾ᵢⱼ ← W⁽⁰⁾ᵢⱼ + η·δⱼ·xᵢ

| i (xᵢ) | j = 1 | j = 2 | j = 3 |
|---|---|---|---|
| 1 (x = 1) | **0.9990** | **0.9990** | **0.9990** |
| 2 (x = 1) | **0.9990** | **0.9990** | **0.9990** |
| 3 (x = 1) | **0.9990** | **0.9990** | **0.9990** |
| 4 (x = 0) | 1.0000 | 1.0000 | 1.0000 |

**Answer.**

```
W⁽¹⁾[1] = [1.0013  0.9769
           1.0013  0.9769
           1.0013  0.9769]

W⁽⁰⁾[1] = [0.9990  0.9990  0.9990
           0.9990  0.9990  0.9990
           0.9990  0.9990  0.9990
           1.0000  1.0000  1.0000]     ← row 4 unchanged because x₄ = 0
```

> ⚠ Three common errors: ① W⁽¹⁾ is updated with the **old** h; ② δⱼ is computed with the **old** W⁽¹⁾; ③ x₄ = 0 makes the gradient of row 4 zero, so those weights do not move.（三处易错：旧 h、旧 W⁽¹⁾、x₄=0）

---

# III. 2024-12-17 (2024/25 Sem 1)

## Q3 Short answers (24 marks, 4 × 6)

### Q3.1 [6] Discriminative AI vs generative AI (with examples)

**Discriminative.** Learns P(y|x) — a mapping from input to **label or decision boundary** — without modelling how the data were generated.
- Example: a spam filter that reads an e-mail and outputs Spam / Ham; face verification that decides "same person or not".

**Generative.** Learns P(x) or P(x,y), i.e. the **joint distribution**, and can therefore **create new samples**.
- Courseware wording (L1): generative AI "describes algorithms that can be used to create new content, including audio, code, images, text, simulations, and videos".
- Example: text-to-image generation (Stable Diffusion, Midjourney); GPT continuing a passage.

**Differences.**
1. **Objective** — discriminative learns a boundary; generative learns a distribution.
2. **Output** — discriminative outputs a label or probability; generative outputs **new data**.
3. **Data requirement** — discriminative often reaches high accuracy with less data; generative needs large corpora to capture the distribution.
4. **Typical tasks** — discriminative: classification / regression / detection; generative: synthesis / completion / translation / dialogue.

---

### Q3.2 [6] Classification vs clustering (with examples)

**Classification.** **Supervised** learning: training data are labelled, the model learns a mapping from features to **known classes**, then predicts the class of unseen samples.
- Example: train on 1,000 labelled e-mails, then predict whether a new e-mail is spam.

**Clustering.** **Unsupervised** learning: data carry **no labels**, the algorithm groups samples by similarity, and the meaning of each group is interpreted afterwards.
- Example: group mall members by age, income and spending into 3 clusters, then name them "high-value / price-sensitive / low-frequency".

**Differences.**
1. **Labels** — classification uses labels; clustering does not.
2. **Classes known in advance?** — classification has a fixed, predefined label set; clustering discovers the number and meaning of groups afterwards.
3. **Evaluation** — classification uses accuracy / confusion matrix; clustering uses internal indices such as SSE or silhouette.
4. **Typical algorithms** — classification: decision tree, SVM, logistic regression, neural network; clustering: K-means, hierarchical clustering, DBSCAN.

---

### Q3.3 [6] MRV vs LCV (with examples)

**MRV — Most-Constrained Variable (Minimum Remaining Values).** A **variable-ordering** heuristic: "choose the variable with the fewest legal values" (L5).
- Example: in Australia map colouring, if Q = red and NT = green, SA has only {blue} left, so MRV picks SA immediately.

**LCV — Least Constraining Value.** A **value-ordering** heuristic: "for a given variable, choose the least constraining value: the one that rules out the fewest values in the remaining variables" (L5).
- Example: when colouring Q, try blue first, since blue leaves NT, NSW and SA two colours each, whereas red squeezes their domains.

**Differences.**
1. **What it orders** — MRV decides **which variable to assign next**; LCV decides **which value to try first**.
2. **Purpose** — MRV exposes failure early (fail-first); LCV maximises the chance of succeeding first time (fail-last).
3. **Used together** — pick the variable with MRV / degree heuristic, then order its values with LCV.

---

### Q3.4 [6] Forward chaining vs backward chaining (with examples)

See 2022 Q2.4. Core statement:

**Forward chaining.** Data-driven: start from known facts, repeatedly fire rules whose premises are satisfied, add the conclusions to the fact base, until the goal is derived or nothing new can be inferred.
- Example: given "has hair, produces milk", R1 fires giving "is mammal", then R2 fires giving "is carnivore".

**Backward chaining.** Goal-driven: start from the conclusion to be proved, find a rule that concludes it, and treat that rule's premises as new sub-goals, recursing until known facts are reached.
- Example: goal "is cheetah" requires "is carnivore + tawny + black stripes"; "is carnivore" requires "is mammal + eats meat"; and so on downwards.

**Difference.** Opposite starting points (facts vs goal), opposite control strategy (data- vs goal-driven), and different suitability (forward for many facts and few conclusions; backward for a clear goal with many branches).

---

## Q4 [12] A* search (Timisoara → Bucharest)

**Heuristic (straight-line distance):** Arad 366, Bucharest 0, Craiova 160, Dobreta 242, Eforie 161, Fagaras 178, Giurgiu 77, Hirsova 151, Iasi 226, Lugoj 244, Mehadia 241, Neamt 234, Oradea 380, Pitesti 98, Rimnicu 193, Sibiu 253, Timisoara 329, Urziceni 80, Vaslui 199, Zerind 374

| Step | Expand | g | h | f | Remark |
|---|---|---|---|---|---|
| 1 | **Timisoara** | 0 | 329 | 329 | add Arad(118,366,484), Lugoj(111,244,355) |
| 2 | **Lugoj** | 111 | 244 | 355 | add Mehadia(181,241,422) |
| 3 | **Mehadia** | 181 | 241 | 422 | add Dobreta(256,242,498) |
| 4 | **Arad** | 118 | 366 | 484 | add Sibiu(258,253,511), Zerind(193,374,567) |
| 5 | **Dobreta** | 256 | 242 | 498 | add Craiova(376,160,536) |
| 6 | **Sibiu** | 258 | 253 | 511 | add Fagaras(357,178,535), Rimnicu(338,193,531), Oradea(409,380,789) |
| 7 | **Rimnicu** | 338 | 193 | 531 | add Pitesti(435,98,533); Craiova via here g = 484, worse → discard |
| 8 | **Pitesti** | 435 | 98 | 533 | add Bucharest(536,0,536) |
| 9 | **Fagaras** | 357 | 178 | 535 | Bucharest via here g = 568, worse → discard |
| 10 | **Craiova** | 376 | 160 | 536 | ties with Bucharest at f = 536; FIFO expands it first; both successors already expanded, nothing new |
| 11 | **Bucharest** | 536 | 0 | 536 | goal reached |

**Answer.** Path **Timisoara → Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest**, total cost **536**.

---

## Q5 [12] Bayesian network

Network: W → T, W → R, T → C, R → C
P(W) = 0.6; P(T|W) = 0.7, P(T|¬W) = 0.2; P(R|W) = 0.8, P(R|¬W) = 0.1
P(C|T,R) = 0.9, P(C|T,¬R) = 0.6, P(C|¬T,R) = 0.7, P(C|¬T,¬R) = 0.1

**Step 1 — compute P(C|W) and P(C|¬W) first**

For W = T (0.6), the joint of T and R:

| T | R | P(T,R\|W) | P(C\|T,R) | Product |
|---|---|---|---|---|
| T | T | 0.7×0.8 = 0.56 | 0.9 | 0.504 |
| T | F | 0.7×0.2 = 0.14 | 0.6 | 0.084 |
| F | T | 0.3×0.8 = 0.24 | 0.7 | 0.168 |
| F | F | 0.3×0.2 = 0.06 | 0.1 | 0.006 |

P(C|W) = 0.504 + 0.084 + 0.168 + 0.006 = **0.7620**

For W = F (0.4):

| T | R | P(T,R\|¬W) | P(C\|T,R) | Product |
|---|---|---|---|---|
| T | T | 0.2×0.1 = 0.02 | 0.9 | 0.018 |
| T | F | 0.2×0.9 = 0.18 | 0.6 | 0.108 |
| F | T | 0.8×0.1 = 0.08 | 0.7 | 0.056 |
| F | F | 0.8×0.9 = 0.72 | 0.1 | 0.072 |

P(C|¬W) = 0.018 + 0.108 + 0.056 + 0.072 = **0.2540**

**Step 2 — P(C)**
P(C) = 0.6×0.7620 + 0.4×0.2540 = 0.4572 + 0.1016 = **0.5588**

**Step 3 — P(W|C)**
P(W,C) = 0.6 × 0.7620 = **0.4572**
P(W|C) = 0.4572 / 0.5588 = **0.8182**

**Answer.** P(C) = **0.5588**, P(W|C) = **0.8182** (≈ 0.82). In words: once a long commute is observed, the posterior of bad weather rises from 0.6 to 0.82.

---

## Q6 [12] Decision tree (3 attributes, 8 instances)

| # | Study Years | Study Hours | Attendance | Pass |
|---|---|---|---|---|
| 1 | 2 | Low | I | N |
| 2 | 2 | Low | I | N |
| 3 | 3 | Medium | I | N |
| 4 | 3 | Low | R | N |
| 5 | 2 | High | I | Y |
| 6 | 2 | High | R | Y |
| 7 | 3 | High | R | Y |
| 8 | 3 | Medium | R | Y |

**Root:** Y = 4, N = 4 → H(S) = **1.0000**

**Information gain**

| Attribute | Branches | Weighted remaining entropy | Gain |
|---|---|---|---|
| Study Years | 2: 2Y/2N (1.0); 3: 2Y/2N (1.0) | 1.0000 | **0.0000** |
| **Study Hours** | Low: 0Y/3N (0); Medium: 1Y/1N (1.0); High: 3Y/0N (0) | 0.2500 | **0.7500** ← max |
| Attendance | I: 1Y/3N (0.8113); R: 3Y/1N (0.8113) | 0.8113 | 0.1887 |

→ root = **Study Hours** (gain 0.75, far above the other two)

**Branches**
- **Study Hours = Low** → all 3 are N → **leaf N**
- **Study Hours = High** → all 3 are Y → **leaf Y**
- **Study Hours = Medium** → 2 instances: row 3 (3, Medium, I, N) and row 8 (3, Medium, R, Y)
  - subset H = 1.0; only Attendance and Study Years remain
  - Attendance gain = 1.0 (I → N, R → Y); Study Years gain = 0 (both are 3)
  - choose **Attendance**: I → **N**, R → **Y**

**Answer — the tree**

```
Study Hours
├─ Low    → N
├─ High   → Y
└─ Medium ── Attendance
             ├─ I → N
             └─ R → Y
```

> Key point: **Study Years has gain 0 and is useless here** (both classes are split 50/50 between 2 and 3 years). The trap is to pick the first column out of habit.（第一列不代表该先选）

---

## Q7 [20] Backpropagation (2-2-1)

W⁽ⁱ→ʰ⁾ = [[0.1, 0.2], [0.3, 0.4]], W⁽ʰ→ᵒ⁾ = [[0.5], [0.6]], biases zero
x = [1, 0], y = 1, η = 0.5

**Step 1 — forward**
net_h₁ = 0.1×1 + 0.3×0 = **0.1** → h₁ = σ(0.1) = **0.5250**
net_h₂ = 0.2×1 + 0.4×0 = **0.2** → h₂ = σ(0.2) = **0.5498**
net_o = 0.5×0.5250 + 0.6×0.5498 = 0.2625 + 0.3299 = **0.5924**
ŷ = σ(0.5924) = **0.6439**

**Step 2 — output error term**
δₒ = (y − ŷ)·ŷ·(1 − ŷ) = (1 − 0.6439)×0.6439×0.3561 = **0.0816**

**Step 3 — update W⁽ʰ→ᵒ⁾**
w₁ = 0.5 + 0.5×0.0816×0.5250 = 0.5 + 0.0214 = **0.5214**
w₂ = 0.6 + 0.5×0.0816×0.5498 = 0.6 + 0.0224 = **0.6224**

**Step 4 — hidden error terms**
δₕ₁ = 0.5×0.0816×0.5250×0.4750 = **0.0102**
δₕ₂ = 0.6×0.0816×0.5498×0.4502 = **0.0121**

**Step 5 — update W⁽ⁱ→ʰ⁾**
w₁₁ = 0.1 + 0.5×0.0102×1 = **0.1051**
w₂₁ = 0.3 + 0.5×0.0102×0 = **0.3000** (x₂ = 0, unchanged)
w₁₂ = 0.2 + 0.5×0.0121×1 = **0.2061**
w₂₂ = 0.4 + 0.5×0.0121×0 = **0.4000**

**Answer.**

```
W⁽ⁱ→ʰ⁾ = [0.1051  0.2061
          0.3000  0.4000]

W⁽ʰ→ᵒ⁾ = [0.5214
          0.6224]
```

---

# IV. 2025-12-06 (2025/26 Sem 1)

## Q21 [14] Agents, environments and Q-learning

### (a) [2] PEAS for a self-driving car

| Element | Content |
|---|---|
| **P**erformance | reach the destination safely, obey traffic rules, passenger comfort, fuel/energy consumption, travel time |
| **E**nvironment | city roads, other vehicles and pedestrians, traffic signals, weather, road surface |
| **A**ctuators | steering wheel, accelerator, brake, indicators, horn |
| **S**ensors | cameras, LiDAR, radar, GPS, IMU, wheel-speed sensors |

### (b) [2] Environment properties of online poker

| Property | Answer | Reason |
|---|---|---|
| Fully observable? | **No** | opponents' hole cards are hidden; only board cards and bets are visible |
| Deterministic? | **No** | cards are dealt randomly and opponents' policies are uncertain |
| Static? | **No** | other players act while you are thinking (there is a clock) |
| Discrete? | **Yes** | card ranks and bet amounts are discrete |

### (c) [10] Q-learning

**Graph:** start(R=0), a(R=1), b(R=5), c(R=−6), d(R=5), end(R=2)
**Q-values on the arcs:** Q(start,b)=0, Q(start,a)=−2, Q(a,b)=3, Q(a,c)=−1, Q(b,d)=1, Q(b,c)=2, Q(d,end)=2, Q(c,end)=1
γ = 1

#### c.i [4] Path taken by a greedy (exploiting) agent

| State | Available Q | Max | Move to |
|---|---|---|---|
| start | Q(s,b)=0, Q(s,a)=−2 | 0 | **b** |
| b | Q(b,d)=1, Q(b,c)=2 | 2 | **c** |
| c | Q(c,end)=1 | 1 | **end** |

**Answer.** Path **start → b → c → end**; cumulative reward = 5 + (−6) + 2 = **1**.

#### c.ii [6] Random path start→a→c→end with α = 1

Update rule: Q(s,a) ← Q(s,a) + α[R(s′) + γ·maxₐ′ Q(s′,a′) − Q(s,a)]

**① start → a** (s′ = a, R = 1, max Q(a,·) = max(3, −1) = 3)
Q(start,a) = −2 + 1×[1 + 1×3 − (−2)] = −2 + 6 = **4**

**② a → c** (s′ = c, R = −6, max Q(c,·) = 1)
Q(a,c) = −1 + 1×[−6 + 1×1 − (−1)] = −1 + (−4) = **−5**

**③ c → end** (s′ = end is terminal, so max Q = 0; R = 2)
Q(c,end) = 1 + 1×[2 + 0 − 1] = 1 + 1 = **2**

**Answer.** After the update: **Q(start,a) = 4, Q(a,c) = −5, Q(c,end) = 2**.

> ⚠ Now Q(start,a) = 4 exceeds Q(start,b) = 0, so the greedy policy flips from b to a. This is exactly why **exploration** matters: a purely greedy agent would never discover the better route.（探索的价值）

---

## Q22 [12] BFS / DFS / A*

**Graph:** S→B 4, S→A 2, A→B 1, A→C 4, B→C 2, B→G 6, C→G 3
**Heuristic:** h(S)=3, h(A)=0, h(B)=4, h(C)=0, h(G)=0

### (a) [4] BFS

Queue trace:
- expand **S** → frontier {A, B}
- expand **A** → add C (B already there)
- expand **B** → add G (C already there) → **goal generated**

**Answer.** Path **S → B → G**, cost **4 + 6 = 10**.
(BFS minimises the number of edges — S-B-G is the shallowest solution with 2 edges. It does **not** guarantee minimum weighted cost.)

### (b) [4] DFS

Depth-first in alphabetical order: S → **A** → (A's successors alphabetically, B first) → **B** → (C first) → **C** → **G**

**Answer.** Path **S → A → B → C → G**, cost **2 + 1 + 2 + 3 = 8**.

> ⚠ If successors are pushed onto the stack in reverse, DFS instead yields S→B→G (cost 10). Always state "successors expanded in alphabetical order" before giving the path.（先声明字母序，避免歧义）

### (c) [4] A* tree search

| Step | Expand | g | h | f | Added to frontier |
|---|---|---|---|---|---|
| 1 | **S** | 0 | 3 | 3 | A(2,0,2), B(4,4,8) |
| 2 | **A** | 2 | 0 | 2 | B(3,4,7), C(6,0,6) |
| 3 | **C** | 6 | 0 | 6 | G(9,0,9) |
| 4 | **B** | 3 | 4 | 7 | C via B has g = 5, better than 6 → (5,0,5); G via B has g = 9, same as existing |
| 5 | **C** (new) | 5 | 0 | 5 | G via C has g = 8 → (8,0,8) |
| 6 | **G** | 8 | 0 | 8 | goal reached |

**Answer.** Path **S → A → B → C → G**, cost **8**.
(Cross-check: S-A-C-G = 9, S-B-G = 10, so 8 is optimal.)

---

## Q23 [14] 1-D convolution and training diagnosis

### (a) [3] 1-D convolution

x = [2, 1, 3, 0, 4], kernel w = [1, 0, −1], no padding, output length = 5 − 3 + 1 = 3

| Output | Calculation | Result |
|---|---|---|
| y₁ | 2×1 + 1×0 + 3×(−1) | **−1** |
| y₂ | 1×1 + 3×0 + 0×(−1) | **1** |
| y₃ | 3×1 + 0×0 + 4×(−1) | **−1** |

**Answer.** y = **[−1, 1, −1]**

### (b) [6] Implementing the convolution with neurons

**Key idea.** Each output value is equivalent to one neuron that **connects only to a local window of inputs, has its weights fixed to the kernel coefficients, has no bias, and uses a linear activation**.

**Construction** (3 neurons, one per output):

```
Input layer (5 nodes)          Output layer (3 neurons)
  x1 ──┐
  x2 ──┼──► N1 ──► y1 = 1·x1 + 0·x2 + (−1)·x3
  x3 ──┘
  x2 ──┐
  x3 ──┼──► N2 ──► y2 = 1·x2 + 0·x3 + (−1)·x4
  x4 ──┘
  x3 ──┐
  x4 ──┼──► N3 ──► y3 = 1·x3 + 0·x4 + (−1)·x5
  x5 ──┘
```

**Points the marker looks for**
1. **Weight sharing** — N1, N2 and N3 use the **same** weights (1, 0, −1). This is precisely the "parameter sharing" of convolution.
2. **Local connectivity** — each neuron sees only 3 adjacent inputs, not all 5 (sparse connectivity).
3. **No bias + linear activation** — for strict equivalence the activation must be the identity; with a sigmoid an extra inverse transform would be needed.
4. **Parameter count** — a fully connected layer needs 5×3 = 15 weights; convolution needs only 3.

### (c) [5] Iterations and overfitting

**Iteration count**
- batches per epoch = 6000 / 300 = **20**
- total iterations = 20 × 80 = **1600**

Courseware definitions (L8): "An epoch is when all the training data is used once"; "the total number of batches required to complete one epoch is called an iteration".

**Answer.** **1600 iterations** in total (80 epochs).

**Abnormal pattern: overfitting.**
- Training accuracy keeps climbing to about 0.75 and is still rising, while validation accuracy **stops improving after roughly epoch 60 and then dips slightly**; the gap between the two curves widens.
- The model is memorising noise in the training set and no longer generalising.

**Remedies (pick one and justify)**

| Method | How | Why it works |
|---|---|---|
| **Dropout** | randomly drop a fraction of neurons (e.g. 0.3–0.5) during training | breaks co-adaptation between neurons; approximates an ensemble, lowering variance |
| **L2 regularisation** | add λ‖W‖² to the loss | penalises large weights, restricting model complexity |
| **Early stopping** | stop when validation accuracy turns down (around epoch 60) | keeps the checkpoint with the best generalisation |
| **Data augmentation** | add noise, time-shift or time-stretch the audio | enlarges the effective sample size |

> Answer strategy: name the phenomenon, cite one piece of evidence from the curve, then give one method plus one sentence of mechanism. That is worth the full 5 marks.（现象 + 证据 + 方法 + 原理）

---

## Q24 [13] CSP + simulated annealing + genetic algorithm

**Six students and their classes:** Alice(A), Bob(A), Carol(B), Dave(B), Eve(C), Frank(D)

### (a) [3] Give one feasible seating

**Answer.** Clockwise: **Alice → Carol → Bob → Eve → Dave → Frank**

Check the adjacent pairs including the wrap-around: A-B, B-A, A-C, C-B, B-D, D-A — no two classmates are adjacent (Alice and Bob are separated, Carol and Dave are separated), so all constraints hold.

> Another feasible solution: Alice, Carol, Dave, Bob, Eve, Frank. The only requirement is that A and B are separated and C and D are separated.

### (b) [5] Solving it with simulated annealing

| Element | Design |
|---|---|
| **Representation** | a permutation of length 6, e.g. [Alice, Carol, Bob, Eve, Dave, Frank], read clockwise |
| **Objective (cost)** | count adjacent pairs of classmates, wrap-around included: cost = number of adjacent same-class pairs. A feasible solution has cost 0. Optional refinement: add 0.5 if classmates sit two seats apart |
| **Neighbour generation** | swap two positions, or reverse a random segment |
| **Acceptance** | Δ = cost(new) − cost(current); accept if Δ ≤ 0; otherwise accept with probability e^(−Δ/T) |
| **Cooling** | T ← αT (e.g. α = 0.95) until T is small or no improvement for several rounds |

Courseware pseudocode (L4) for the acceptance step: "next ← a randomly selected successor of current; ∆E ← VALUE[next] − VALUE[current]; if ∆E > 0 then current ← next, else current ← next only with probability e^(∆E/T)" — note this version **maximises** the objective, so minimise by negating.

**Flow:** random initial permutation → loop { generate neighbour → compute Δ → accept per criterion → cool down → keep the best seen } → output the best permutation.

### (c) [2] Incorporating "I want to sit next to X" preferences

Add a **penalty term** to the objective: every unsatisfied preference adds a weight w (e.g. +2).

**cost = (number of adjacent same-class pairs) + w × (number of unsatisfied preferences)**

The weight w sets the relative priority of the hard discipline constraint versus personal preference; if preferences must be honoured, choose w far larger than the same-class penalty.

### (d) [3] Would you recommend a GA? Two differences

**Yes, but the encoding must be handled carefully.** Two differences from SA:

| | GA | SA |
|---|---|---|
| **Searching entity** | a **population** of solutions evolving in parallel | a **single current solution** moving along a trajectory |
| **How new solutions arise** | **crossover + mutation**, recombining two parents | **local perturbation** of the current solution only |
| **Selection pressure** | fitness-based selection (roulette / tournament) | Metropolis criterion (may accept worse solutions) |

**Problems with using a GA here**
1. **Encoding** — seating is a **permutation**; plain one-point crossover produces duplicated or missing students, so OX (order crossover) or PMX is required.
2. **Rotational symmetry** — a round table has 6 rotations that are the same solution, so the population fills with "different genes, identical seating" individuals and diversity collapses.
3. **Constraint handling** — "no two classmates adjacent" is a hard constraint; a GA needs a penalty function or a repair operator, otherwise many infeasible solutions waste evaluations.

---

## Q25 [13] Decision tree

### (a) [3] Basic concepts

- **What it is for.** Classification (and regression). A sequence of attribute–value tests routes a sample from the root to a leaf, and the leaf's class is the prediction. Advantages: strong interpretability, handles non-linear boundaries, insensitive to feature scaling.
- **Nodes.** An internal node represents a **test on one attribute**; a leaf represents a **final class**. Each node corresponds to a subset of the training data.
- **Edges.** An edge represents **one outcome of the test (an attribute value)** and partitions the parent's subset into the child. Each root-to-leaf path is an "if … then …" rule.

### (b) [10] Draw a tree for the 5-day data

| Day | Outlook | Temperature | Humidity | Wind | Play |
|---|---|---|---|---|---|
| 1 | Sunny | Hot | High | Weak | No |
| 2 | Sunny | Hot | High | Strong | No |
| 3 | Overcast | Hot | High | Weak | Yes |
| 4 | Rain | Mild | High | Weak | Yes |
| 5 | Rain | Cool | Normal | Weak | Yes |

**The paper states explicitly that no information-gain calculation is needed — a reasonable tree suffices.**

**Answer (minimal, 2 levels)**

```
Outlook
├─ Sunny    → No
├─ Overcast → Yes
└─ Rain     → Yes
```

**Verification:** both Sunny rows are No; the single Overcast row is Yes; both Rain rows are Yes. **Outlook alone separates the data perfectly**, so this is both optimal and minimal.

**Another acceptable answer (one level deeper, showing Humidity)**

```
Outlook
├─ Sunny    → No
├─ Overcast → Yes
└─ Rain ── Humidity
           ├─ High   → Yes
           └─ Normal → Yes
```

> The Humidity split under Rain does not change the outcome and is therefore redundant. In the exam, give the minimal tree and add the sentence "Outlook already classifies all instances, so no further split is required".（优先给最简版并说明理由）

---

## Q26 [14] CSP map colouring

### (a) [6] Explain CSP and list its three components

**Definition.** A constraint satisfaction problem consists of a set of **variables**, a **domain** of possible values for each variable, and a set of **constraints** describing allowable combinations of values for subsets of variables. A solution assigns a value to **every** variable such that **all** constraints are satisfied.

**Three components** (courseware, L5)

| Component | Meaning | In this problem |
|---|---|---|
| **Variables X = {X₁,…,Xₙ}** | the entities to be decided | {WA, NT, Q, NSW, V, SA, T} |
| **Domains D = {D₁,…,Dₙ}** | the set of values each variable may take | each region ∈ {red, green, blue} |
| **Constraints C = {C₁,…,Cₘ}** | relations restricting combinations, each a pair ⟨scope, relation⟩ | adjacent regions differ: WA≠NT, WA≠SA, NT≠Q, NT≠SA, Q≠NSW, SA≠NSW, SA≠V, NSW≠V (T has no neighbour) |

(Also: a **state** is an assignment of values to some or all variables; a **complete and consistent** assignment is a solution.)

### (b) I [4] MRV heuristic and the most constrained region

**MRV definition** (L5): "choose the variable with the fewest legal values" — the fail-first principle in backtracking.

**In this problem:** at the empty assignment every one of the seven regions has the domain {red, green, blue}, i.e. 3 values each, so **MRV cannot discriminate**. The **degree heuristic** is then used to break the tie: "choose the variable with the most constraints on remaining variables — or the most connected node in the constraint graph (e.g. first is SA)" (L5).

| Region | Degree |
|---|---|
| WA | 2 (NT, SA) |
| NT | 3 (WA, Q, SA) |
| Q | 3 (NT, NSW, SA) |
| **SA** | **5 (WA, NT, Q, NSW, V)** |
| NSW | 3 (Q, SA, V) |
| V | 2 (SA, NSW) |
| T | 0 |

**Answer.** The most constrained region is **SA** — it has the largest degree (5), so assigning it first prunes the domains of the others the most. It should be coloured **first**; after that, MRV naturally selects a neighbour whose domain has shrunk to 2 values.

### (b) II [4] LCV heuristic and its role here

**Definition** (L5): for a given variable, "choose the least constraining value: the one that rules out the fewest values in the remaining variables".

**In this example:** suppose SA has been coloured red. Now colour WA (neighbours NT and SA):
- WA = red → conflicts with SA, **infeasible**
- WA = green → NT still has {red, blue} (2 values)
- WA = blue → NT still has {red, green} (2 values)

Both feasible values constrain NT equally, so either may be tried first.

**A case where LCV matters more:** when colouring Q, choosing red leaves NT, NSW and SA two values each; any colour that would leave a neighbour with a single value should be tried last. **LCV reduces the number of backtracks** — it changes only the order in which values are tried, never completeness.

---

# V. 2026-05-08 (2025/26 Sem 2)

## Q3 [8] K-means (2-D, k = 2)

Data: (1,1), (2,1), (4,3), (5,4); initial centres C1 = (1,1), C2 = (2,1); the paper asks for **3 iterations**.

**Iteration 1** (squared Euclidean distance used for comparison)

| Point | to C1(1,1) | to C2(2,1) | Assigned |
|---|---|---|---|
| (1,1) | 0 | 1 | C1 |
| (2,1) | 1 | 0 | C2 |
| (4,3) | 9+4 = 13 | 4+4 = 8 | C2 |
| (5,4) | 16+9 = 25 | 9+9 = 18 | C2 |

C1 = {(1,1)}, C2 = {(2,1), (4,3), (5,4)}
New centres: C1 = **(1, 1)**; C2 = ((2+4+5)/3, (1+3+4)/3) = **(11/3, 8/3) ≈ (3.6667, 2.6667)**

**Iteration 2**

| Point | to (1,1) | to (3.667,2.667) | Assigned |
|---|---|---|---|
| (1,1) | 0 | 7.11+2.78 = 9.89 | C1 |
| (2,1) | 1 | 2.78+2.78 = 5.56 | C1 |
| (4,3) | 13 | 0.11+0.11 = 0.22 | C2 |
| (5,4) | 25 | 1.78+1.78 = 3.56 | C2 |

C1 = {(1,1), (2,1)}, C2 = {(4,3), (5,4)}
New centres: C1 = **(1.5, 1)**; C2 = **(4.5, 3.5)**

**Iteration 3**

| Point | to (1.5,1) | to (4.5,3.5) | Assigned |
|---|---|---|---|
| (1,1) | 0.25 | 12.25+6.25 = 18.5 | C1 |
| (2,1) | 0.25 | 6.25+6.25 = 12.5 | C1 |
| (4,3) | 6.25+4 = 10.25 | 0.25+0.25 = 0.5 | C2 |
| (5,4) | 12.25+9 = 21.25 | 0.25+0.25 = 0.5 | C2 |

Assignments unchanged → centres remain (1.5, 1) and (4.5, 3.5).

**Answer.** After three iterations: **C1 = (1.5, 1), C2 = (4.5, 3.5)**.
- Cluster 1 = {(1,1), (2,1)}
- Cluster 2 = {(4,3), (5,4)}

> Convergence occurred after Iteration 2; Iteration 3 simply confirms it. Since the paper says "after three iterations", stop here.（第 2 轮已收敛，第 3 轮确认）

---

## Q4 [4] Crossover and mutation in a GA (with examples)

**Crossover.** Two parents exchange part of their genes, producing offspring that inherit features of both. The usual **1-point crossover** (L4): "choose a random point on the two parents; split parents at this crossover point; create children by exchanging tails"; the crossover probability Pc is typically in (0.6, 0.9).

> Example: P1 = `1 1 0 | 1 0`, P2 = `0 1 1 | 0 1`, crossover point after position 3 →
> O1 = `1 1 0 0 1`, O2 = `0 1 1 1 0`.

**Mutation.** "Alter each gene independently with a probability pm" (L4), i.e. flip a bit (0↔1) with a small mutation rate, introducing alleles that were absent from the population.

> Example: O1 = `1 1 0 0 1` mutates at position 4 → `1 1 0 1 1`.
> Courseware: pm is "typically between 1/pop_size and 1/chromosome_length".

**Division of labour.** Crossover **recombines existing good building blocks** (exploitation); mutation **creates new genes and escapes local optima** (exploration). **If every individual has 0 at some position, only mutation can ever restore a 1 — crossover never can.**

---

## Q5 [4] How α-β pruning improves multi-agent search efficiency (with example)

**Principle.** α is the best lower bound found so far at a MAX node; β is the best upper bound at a MIN node. When a node's value can no longer affect the decision above it, stop expanding its remaining branches.

**Pruning conditions**
- **At a MAX node:** a child returns a value ≥ the parent's β → prune the remaining branches of that MAX node.
- **At a MIN node:** a child returns a value ≤ the parent's α → prune the remaining branches of that MIN node.

**Example**

```
            MAX (α=-∞, β=+∞)
           /        \
      MIN(1)        MIN(2)
      /    \        /    \
     3      5     2     [pruned]
```
- The left MIN node has leaves 3 and 5 → returns min(3,5) = 3, so the root's α becomes 3.
- The right MIN node's first leaf is 2 → that MIN node's value is ≤ 2 < α = 3, so **no remaining branch can change the root's choice of 3**; prune the rest.

**Effect.** "Pruning does not affect final result" (L3): the answer is identical to full minimax. Worst case b^d; best case only (2b)^(d/2) leaves are examined, so **you can search twice as deep as plain minimax**.

---

## Q6 [4] Convolution of a 4×4 image with a 3×3 kernel

Image:
```
100 150 200 210
100 160 210 210
110 160 200 220
100 160 210 220
```
Kernel:
```
−1 −1 −1
 0  0  0
 1  1  1
```

| Output | Calculation | Result |
|---|---|---|
| (1,1) | −(100+150+200) + (110+160+200) = −450 + 470 | **20** |
| (1,2) | −(150+200+210) + (160+200+220) = −560 + 580 | **20** |
| (2,1) | −(100+160+210) + (100+160+210) = −470 + 470 | **0** |
| (2,2) | −(160+210+210) + (160+210+220) = −580 + 590 | **10** |

**Answer.** Output = **[[20, 20], [0, 10]]** (size 2×2).

> This kernel is a **vertical edge detector** (top row −1, bottom row +1); large outputs mark places where a horizontal edge exists.

---

## Q7 [12] Backpropagation (4-2-1)

**Structure:** 4 inputs → 2 hidden → 1 output
x = [0.5, 0.1, −0.2, 0.8], y = 0.9, η = 0.1
All W⁽¹⁾ = 0.1, b⁽¹⁾ = (0.1, 0.1), W⁽²⁾ = (0.2, 0.3), bₒ = 0.1
Loss E = ½(y − ŷ)², sigmoid activation

**Step 1 — forward to the hidden layer**
net_h₁ = 0.1×(0.5+0.1−0.2+0.8) + 0.1 = 0.1×1.2 + 0.1 = **0.22**
net_h₂ = **0.22** (symmetric)
h₁ = h₂ = σ(0.22) = **0.5548**

**Step 2 — forward to the output layer**
net_o = 0.2×0.5548 + 0.3×0.5548 + 0.1 = 0.11096 + 0.16644 + 0.1 = **0.3774**
ŷ = σ(0.3774) = **0.5932**

**Step 3 — output error term**
δₒ = (y − ŷ)·ŷ·(1 − ŷ) = (0.9 − 0.5932)×0.5932×0.4068 = 0.3068×0.5932×0.4068 = **0.0740**

**Step 4 — update the output layer**
w₁⁽²⁾ = 0.2 + 0.1×0.0740×0.5548 = 0.2 + 0.0041 = **0.2041**
w₂⁽²⁾ = 0.3 + 0.1×0.0740×0.5548 = 0.3 + 0.0041 = **0.3041**
bₒ = 0.1 + 0.1×0.0740 = **0.1074**

**Step 5 — hidden error terms**
δₕ₁ = W₁⁽²⁾·δₒ·h₁(1−h₁) = 0.2×0.0740×0.5548×0.4452 = **0.0037**
δₕ₂ = W₂⁽²⁾·δₒ·h₂(1−h₂) = 0.3×0.0740×0.5548×0.4452 = **0.0055**

**Step 6 — update the input-layer weights**
wᵢⱼ⁽¹⁾ ← wᵢⱼ⁽¹⁾ + η·δₕⱼ·xᵢ

| i (xᵢ) | j = 1 | j = 2 |
|---|---|---|
| 1 (0.5) | 0.1 + 0.1×0.0037×0.5 = **0.1002** | 0.1 + 0.1×0.0055×0.5 = **0.1003** |
| 2 (0.1) | **0.1000** | **0.1001** |
| 3 (−0.2) | **0.0999** | **0.0999** |
| 4 (0.8) | **0.1003** | **0.1004** |

Biases: b₁ = 0.1 + 0.1×0.0037 = **0.1004**, b₂ = 0.1 + 0.1×0.0055 = **0.1005**

**Answer.**

```
W⁽¹⁾ = [0.1002  0.1003
        0.1000  0.1001
        0.0999  0.0999
        0.1003  0.1004]

W⁽²⁾ = [0.2041  0.3041]      bₒ = 0.1074
b⁽¹⁾ = [0.1004  0.1005]
```

> ⚠ Because x₃ = −0.2 is negative, **row 3 decreases** while the other rows increase. That sign pattern is a useful self-check — do not write every update as an increment.（第 3 行减小是正确的）

---

## Q8 [12] BFS / A*

**Graph:** S→B 5, S→A 2, B→D 1, B→E 7, A→D 4, A→C 2, D→G 2, C→G 10, E→G 3
**Heuristic:** h(S)=7, h(A)=6, h(B)=4, h(C)=8, h(D)=3, h(E)=2, h(G)=0

### (a) [4] BFS (same-level ties broken alphabetically)

- expand **S** → frontier {A, B}
- expand **A** → add C, D → frontier {B, C, D}
- expand **B** → add E (D already present) → frontier {C, D, E}
- expand **C** → add G → **goal generated**

**Answer.** Path **S → A → C → G**, cost **2 + 2 + 10 = 14**.

> ⚠ This is the trap in the question: BFS returns the solution with the **fewest edges** (3 edges), not the cheapest one. The cheapest is S-A-D-G = 8.

### (b) [8] A* tree search

| Step | Expand | g | h | f | Added to frontier |
|---|---|---|---|---|---|
| 1 | **S** | 0 | 7 | 7 | A(2,6,8), B(5,4,9) |
| 2 | **A** | 2 | 6 | 8 | C(4,8,12), D(6,3,9) |
| 3 | **B** | 5 | 4 | 9 | D via B has g = 6 (ties with the existing one), E(12,2,14) |
| 4 | **D** (via A) | 6 | 3 | 9 | G(8,0,8) |
| 5 | **G** | 8 | 0 | 8 | goal reached |

**Answer.** Path **S → A → D → G**, cost **2 + 4 + 2 = 8**.

> Tie handling: D is reachable by S-A-D and S-B-D, both with g = 6; FIFO keeps S-A-D. Both paths have the same cost, so S-B-D-G is equally acceptable.（两条同代价路径都算对）

---

## Q9 [10] Round-robin scheduling + simulated annealing

**4 players A, B, C, D; single round robin = 6 matches:** AB, AC, AD, BC, BD, CD
**8 consecutive slots**, at most one match per slot, and **each player must have at least 1 empty slot between any two of their matches**.

### (a) [2] Fill in a feasible schedule

**Answer.**

| Slot | Match |
|---|---|
| 1 | **A vs B** |
| 2 | **C vs D** |
| 3 | Nil |
| 4 | **A vs C** |
| 5 | **B vs D** |
| 6 | Nil |
| 7 | **A vs D** |
| 8 | **B vs C** |

**Verification**
- A: 1, 4, 7 → gaps 3, 3 ✓
- B: 1, 5, 8 → gaps 4, 3 ✓
- C: 2, 4, 8 → gaps 2, 4 ✓
- D: 2, 5, 7 → gaps 3, 2 ✓
- all 6 matches covered exactly once ✓

> The feasible solution is not unique. Construction trick: place A's three matches first (slots 1, 4, 7), then fit the remaining three around them.

### (b) [5] Solving it with simulated annealing

| Element | Design |
|---|---|
| **Representation** | an array of length 8, position i holding the match in slot i (one of the 6 matches, or Nil) |
| **Objective (cost)** | hard constraint: a player's gap < 1 empty slot → penalty M per violation (large constant); soft terms: spread of matches, audience preference. cost = M × (violations) + other penalties; a feasible schedule should cost ≈ 0 |
| **Neighbour generation** | ① swap the slots of two matches; ② move a match into an empty slot; ③ swap a match with a Nil |
| **Acceptance** | accept if Δ ≤ 0; otherwise accept with probability e^(−Δ/T) |
| **Cooling** | T ← αT (α ≈ 0.9–0.99) until T is small or no improvement for several rounds |

### (c) [3] Incorporating "high-attendance matches should be scheduled later"

Introduce a **weighted penalty**: let a(x,y) be the expected attendance of the match between x and y, and let it be scheduled in slot t. Then

**cost = M × (gap violations) + Σ w(t) · a(x,y)**

where w(t) decreases with the slot index (e.g. w(t) = 8 − t), so that placing a high-attendance match late yields a smaller cost and the annealing process pushes it later naturally.

Equivalently, use a **reward**: fitness = Σ a(x,y)·t, and minimise −fitness. Either way, state the meaning and scale of the weight, and make sure the hard constraint (gaps) dominates the soft preference.（硬约束优先于软偏好）

---

## Q10 [14] Decision tree (e-mail classification)

| E-mail | Links | Length | Likelihood | Class |
|---|---|---|---|---|
| E010 | Few | Long | Medium | Ham |
| E020 | Many | Short | High | Spam |
| E030 | Many | Medium | Low | Spam |
| E040 | Few | Long | Low | Ham |
| E050 | Many | Short | High | Spam |
| E060 | Many | Medium | High | Ham |
| E070 | Few | Medium | Medium | Spam |
| E080 | Few | Short | Low | Ham |

**Step 1 — root entropy**
Ham = 4, Spam = 4 → H(S) = **1.0000**

**Step 2 — information gain of each attribute**

**Links**
- Few: 3 Ham / 1 Spam (E010, E040, E070, E080) → H = −(3/4 log 3/4 + 1/4 log 1/4) = 0.8113
- Many: 1 Ham / 3 Spam (E020, E030, E050, E060) → H = 0.8113
- weighted = 0.8113; **Gain = 1 − 0.8113 = 0.1887**

**Length**
- Long: 2 Ham / 0 Spam (E010, E040) → H = 0
- Medium: 1 Ham / 2 Spam (E030, E060, E070) → H = 0.9183
- Short: 1 Ham / 2 Spam (E020, E050, E080) → H = 0.9183
- weighted = (2/8)×0 + (3/8)×0.9183 + (3/8)×0.9183 = 0.6887
- **Gain = 1 − 0.6887 = 0.3113** ← max

**Likelihood**
- High: 1 Ham / 2 Spam → H = 0.9183
- Low: 2 Ham / 1 Spam → H = 0.9183
- Medium: 1 Ham / 1 Spam → H = 1.0000
- weighted = (3/8)×0.9183 + (3/8)×0.9183 + (2/8)×1.0 = 0.3444 + 0.3444 + 0.25 = 0.9387
- **Gain = 1 − 0.9387 = 0.0613**

→ root = **Length** (0.3113)

**Step 3 — recursion**

**Length = Long** → E010 and E040 are both Ham → **leaf Ham**

**Length = Medium** → E030 (Spam), E060 (Ham), E070 (Spam), H = 0.9183
- Links: Few → E070 (Spam); Many → E030 (Spam) + E060 (Ham); weighted = (1/3)×0 + (2/3)×1 = 0.6667 → Gain = 0.2516
- Likelihood: High → E060 (Ham), Low → E030 (Spam), Medium → E070 (Spam) → all pure → Gain = **0.9183**
- choose **Likelihood**: High → **Ham**, Low → **Spam**, Medium → **Spam**

**Length = Short** → E020 (Spam), E050 (Spam), E080 (Ham), H = 0.9183
- Links: Few → E080 (Ham); Many → E020, E050 (Spam) → all pure → Gain = **0.9183**
- Likelihood: High → E020, E050 (Spam); Low → E080 (Ham) → also pure → Gain = 0.9183 (tie)
- alphabetical tie-break gives **Links**: Few → **Ham**, Many → **Spam**

**Answer — the tree**

```
Length
├─ Long   → Ham
├─ Medium ── Likelihood
│             ├─ High   → Ham
│             ├─ Low    → Spam
│             └─ Medium → Spam
└─ Short  ── Links
              ├─ Few  → Ham
              └─ Many → Spam
```

---

## Q11 [12] Bayesian network

**Network:** Disease → TestResult, Disease → Symptom
P(D) = 0.01
P(T+|D) = 0.95, P(T−|D) = 0.05; P(T+|¬D) = 0.10, P(T−|¬D) = 0.90
P(S+|D) = 0.80, P(S−|D) = 0.20; P(S+|¬D) = 0.30, P(S−|¬D) = 0.70

### (a) [10] Compute P(D | T+, S+)

**Step 1 — Bayes' rule**

P(D|T+,S+) = P(T+,S+|D)·P(D) / [P(T+,S+|D)P(D) + P(T+,S+|¬D)P(¬D)]

**Step 2 — simplify the likelihood by conditional independence**

Given D, TestResult and Symptom are **conditionally independent** (they share only the parent D), so
P(T+,S+|D) = P(T+|D)·P(S+|D)
P(T+,S+|¬D) = P(T+|¬D)·P(S+|¬D)

**Step 3 — substitute**

| Term | Calculation | Result |
|---|---|---|
| P(T+,S+\|D) | 0.95 × 0.80 | 0.7600 |
| P(T+,S+\|¬D) | 0.10 × 0.30 | 0.0300 |
| numerator | 0.7600 × 0.01 | **0.0076** |
| second denominator term | 0.0300 × 0.99 | **0.0297** |
| denominator total | 0.0076 + 0.0297 | **0.0373** |

**Step 4 — posterior**
P(D|T+,S+) = 0.0076 / 0.0373 = **0.2038**

**Answer.** **≈ 0.2038 (about 20.4%)**

**Interpretation.** The prior is only 1%; two positive pieces of evidence raise it to about 20% — a twentyfold increase, yet still **below 50%**. The reason is the extremely low base rate: even a very accurate test produces enough false positives among the healthy majority to outweigh the true positives. This is the classic **base rate fallacy**.（基率谬误）

### (b) [2] Redraw the network after adding FamilyHistory and Smoking

**As stated in the paper:** both new variables "influence the probability of Disease, and hence indirectly affect TestResult and Symptom".

**Answer — structure**

```
FamilyHistory ──┐
                ├──► Disease ──► TestResult
Smoking ────────┘         └───► Symptom
```

Points:
1. FamilyHistory and Smoking are **parents of Disease**, with no edge between them (they may be treated as independent).
2. TestResult and Symptom remain children of Disease and are **not** connected directly to the new variables — the influence is **indirect, through Disease**.
3. Two new CPTs are added: P(FamilyHistory) and P(Smoking), and P(Disease) becomes **P(Disease | FamilyHistory, Smoking)** (one value per combination, 4 in total).
4. Parameter count: P(D) needed 1 parameter before; now it needs 4 (2×2) — the price of a deeper network.

---

# Appendix A — Formula sheet

| Topic | Formula |
|---|---|
| Entropy | H(S) = −Σ pᵢ log₂ pᵢ |
| Information gain | Gain(S,a) = H(S) − Σᵥ (\|Sᵥ\|/\|S\|)·H(Sᵥ) |
| Bayes' rule | P(A\|B) = P(B\|A)P(A) / P(B) |
| Total probability | P(B) = Σᵢ P(B\|Aᵢ)P(Aᵢ) |
| Conditional independence (naive Bayes) | P(x₁,…,xₙ\|C) = Π P(xᵢ\|C) |
| Sigmoid | σ(x) = 1/(1+e⁻ˣ), σ′(x) = σ(x)(1−σ(x)) |
| Output-layer error | δₚ = (yₚ − ŷₚ)·ŷₚ·(1 − ŷₚ) |
| Hidden-layer error | δⱼ = (Σₚ wⱼₚδₚ)·hⱼ(1 − hⱼ) |
| Weight update | w ← w + η·δ·input |
| SA acceptance probability | P = e^(−Δ/T) (minimisation: Δ > 0 means worse) |
| A* | f(n) = g(n) + h(n) |
| Convolution output size | ⌊(n − k)/s⌋ + 1 (no padding) |
| Iteration count | iterations = (samples / batch size) × epochs |

---

# Appendix B — Same topic across the five papers

| Topic | 2022 | 2023 | 2024 | 2025-12 | 2026-05 |
|---|---|---|---|---|---|
| A* | — | Q3 | Q4 | Q22(c) | Q8(b) |
| BFS / DFS | Q3.1 | — | — | Q22(a)(b) | Q8(a) |
| Decision tree | Q5 | Q6 | Q6 | Q25 | Q10 |
| Bayesian network | Q6 | Q5 | Q5 | — | Q11 |
| Backpropagation | Q4.1 | Q7 | Q7 | — | Q7 |
| K-means | — | Q4 | — | — | Q3 |
| CSP | Q2.2 | — | Q3.3 | Q24, Q26 | Q9(a) |
| Local search / SA / GA | — | — | — | Q24 | Q4, Q9(b) |
| Convolution | Q4.2 | — | — | Q23(a) | Q6 |
| Chaining | Q2.4 | — | Q3.4 | — | — |
| α-β / Minimax | Q2.3 | — | — | — | Q5 |

**Pattern:** decision trees appear 5/5 years; A* 4/5; Bayesian networks 4/5; backpropagation 4/5; K-means, CSP and SA/GA rotate.

---

*Compiled from page-by-page reading of the five source papers; every numeric result was recomputed by script. Section A is missing from the source PDFs and is therefore not answered.*
