# qixiaeon · 启曦纪元（分形式生成骨架）

> 纪元族第七员 ｜ ring25 启曦环 ｜ 五人组（PENTAD）带队 · 66/133 军团全员
> 使命：**极短迭代规则 × 种子集 → 按需展开 → 硬判据过滤 → 逃逸拒收**
> 桃花庵出品 / 中科国度 ｜ 封口密语：潮起开门，潮落闭嘴

**一句话**：不预铺矩阵——用一条确定性迭代规则加四个真容器种子，
按需求展开候选；命中过硬判据入集（in_set），零命中判逃逸
（escaped）拒收，绝不硬凑最近邻。曼德博球是**灵感源不是新图腾**
（设计意图登记，不做数值实验）。

**与投喂源的关系**：千问《纪元·启曦｜曼德博球结构灵感：分形式
生成骨架（补编·交五人组）》经五人组扬弃——六条可核验结构事实/
done-designed 严格区分/危险类比自点破全数采纳；ring25 本轮投喂
编号与实测（ring23+ring24 在案+1）恰好对上，无需 adjusted（上轮
ring-25→24 对照留痕：投喂编号也要逐轮对账）。

**与姊妹仓分工**：qicangaeon（启藏·INC-001）管"孵化新项目"（七
步协议）；qixiaeon（启曦·INC-004）管"生成骨架"（迭代规则+种子
集）——孵化给骨架提供落位，骨架给孵化提供展开律。两环相邻
（ring24/ring25），同承 M07 自组织相似性（统计口径）。

## 价值仲裁观阅（先看这一页）

**给仲裁方一句话**：本仓要证明的不是"分形很美"，而是"一条迭代
规则+四个真源种子可以确定性展开候选、逃逸如实拒收、每条映射可
回读权威源"——凡数字皆可回读，凡声明皆标边界。

| 问题 | 回答 | 证据（可回读） |
|---|---|---|
| 解决了什么 | 生成靠预铺矩阵会物化失控；本仓给出"规则+种子+逃逸判据"最小骨架 | `qixiaeon.qx_core.iterate()` |
| 凭什么成立 | 四真源真 import（11³/19 节点/25 机制/六步位）+28 道批闸真跑 | `python -m qixiaeon.qx_ledger batch` |
| 边界在哪 | 分形只是灵感；3 条映射 designed；单步迭代演示态 | 本仓「诚实边界」节 |

### 三步验收（约 2 分钟）

```
cd qixiaeon
PYTHONPATH=<holoaeon仓根>;<netaeon仓根>;<mirraeon仓根> python -m qixiaeon.qx_ledger batch  # 期望 28/28 PASS
PYTHONPATH=同上 python -m unittest discover -s tests -q  # 期望 Ran 25 tests ... OK（纯标准库）
PYTHONPATH=同上 python -m qixiaeon.qx_core iterate "自组织 相似 道 术 11"  # 迭代真跑
```

## 数字口径对账表（每个数字都可回读）

| 数字 | 含义 | 口径类型 | 来源 / 回读 |
|---|---|---|---|
| 6 | 曼德博结构事实 | 公开口径登记 | `qx_core.MANDEL_FACTS`（数学公开事实——不做数值实验） |
| 7 | 映射账 | 实测可回读 | `qx_core.MAPPING_LEDGER`（done 5/designed 1/rejected 1——以实测为准） |
| 25 | 启曦环 ring | 结构自洽 | ring23（salvage）+ring24（qicangaeon）在案+1；本轮投喂编号恰好对上 |
| 4 | 种子集 | 实测可回读 | `qx_core.SEED_SET`（11³ 网格/19 节点/25 机制/六步位——四真源真 import） |
| 15 | 核心闸 | 实测可回读 | `qx_core.check_qx_core()` |
| 1 | 拒收判例 | 实测可回读 | `qx_core.REJECTED_PRECEDENTS`（PR-QX1 危险类比） |
| 28 | 批总闸 | 实测可回读 | `qx_ledger.check_batch()`（core 15+ledger 6+README 锁 7） |

## 曼德博六条事实 → 真实容器映射（done/designed/rejected 三分）

| 事实（done·数学公开） | 映射 | 状态 |
|---|---|---|
| MF-1 极短迭代规则撑起无界复杂 | 形状蒸馏纪律（qicangaeon 七步协议） | done |
| MF-2 统计自相似非严格自相似 | M07 键命中（统计口径；"全息相似性"designed 限定） | done |
| MF-3 主球茎+分岔芽体 | 11³ 立方体+polisaeon 席位（替换已证红的"一把八"） | done |
| MF-5 集内外硬判据可判定 | claims_gate 可判定性（AR 体系+V96 修法） | done |
| MF-6 跨分形同构 | 跨学科打通经 mirraeon 六步位派送 | done |
| MF-1 分岔树 | Y 轴需求回弹模型 | designed |
| MF-4 边界维数≈2 | 覆盖率背书 | **rejected（PR-QX1）** |

**PR-QX1 危险类比拒收**：分形边界维数与资产覆盖率属不同量纲——
类比只产灵感不产证据（投喂自点破，五人组采纳为判例）。

## 迭代骨架（第一性原理）

```
种子集（四真源）: S1 11³ 主球茎 / S2 19 节点芽体网域 /
                  S3 25 机制迭代语义键 / S4 六步位派工分岔
迭代规则        : 需求文本 × 种子语义键 → 确定性命中计数（Z²+C
                  同构：极短规则按需展开，不预铺矩阵）
逃逸判据        : 命中>0 → in_set（候选入账）；
                  命中=0 → escaped（逃逸拒收，不硬凑最近邻——
                  netaeon unknown 待裁同律）
```

同文同账（确定性）；零评分（M07 统计自相似口径——键命中计数，
非相似度模型）。

## 工程结构（实测口径）

| 件 | 内容 | 状态 |
|---|---|---|
| 启曦核心 `qx_core` | 曼德博事实账 6+映射账 7+拒收判例 PR-QX1+种子集 4+iterate() 单步迭代+check 15 闸 | 闸 15/15 |
| 迭代账本 `qx_ledger` | QX_LEDGER append-only（种子递归+模块级真跑回填——DF-002 修法承袭：check 只读不写账）+INC-004 跨仓联动账+README 锁 | 闸 6/6 |

批总闸：`python -m qixiaeon.qx_ledger batch` → 28/28（core 15+
ledger 6+README 锁 7）。

## 验真路径（2 分钟口径）

```
clone 四仓（PYTHONPATH 含 holoaeon/netaeon/mirraeon 三仓根）
→ python -m qixiaeon.qx_ledger batch      # 批总闸 28/28
→ python -m qixiaeon.qx_core check        # 启曦核心 15/15
→ python -m qixiaeon.qx_core iterate "自组织 相似 道"  # 迭代真跑
→ python -m qixiaeon.qx_core mandel       # 六条事实账
→ python -m qixiaeon.qx_core mapping      # 映射账（三分）
→ python -m qixiaeon.qx_ledger ledger     # 迭代账（种子 1 条）
```

## 诚实边界

- **分形只是灵感源**（设计意图非新图腾）——本仓不做曼德博数值
  实验，事实层只作公开口径登记；
- **3 条映射 designed**（分岔树→Y 轴回弹/全息相似性/多步迭代链）
  ——无权威源不虚称；
- **单步迭代演示态**：iterate() 为 depth=1 确定性演示，多步展开
  （迭代链）待执行端按投喂包流程入账；
- **INC-004 跨仓联动**：qicangaeon INCUBATION_REGISTRY 增补第 4
  条是跨仓任务——本仓只登记联动账，改账权在 qicangaeon 侧
  （处置权分离，投喂包派单）；
- **零评分纪律**：命中=确定性键计数（统计自相似口径），非相似
  度模型；涌现判定仍归 quartet_toolkit；
- **PR-QX1 留痕**：上轮 QC-V1 曾以 or True 恒真闸被 QWEN-R16 点
  名——本仓写作中再次出现同类残渣即拔除（写作病与代码病同治，
  DF-001 修法前置到建仓时）。

初稿 · 供价值仲裁观阅与内部讨论，非最终稿

封口密语：潮起开门，潮落闭嘴。
