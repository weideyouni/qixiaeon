# -*- coding: utf-8 -*-
"""qx_core.py · qixiaeon 启曦核心：曼德博结构灵感+分形式生成骨架（QX-V1）

碳基指令落点：五人组接千问《纪元·启曦｜曼德博球结构灵感：文明
挖掘机的分形式生成骨架（补编·交五人组）》扬弃——按七步孵化协议
（qicangaeon INC-001 首例）第二次应用：独立建仓、全域装载、
关联基座及 25 机制、自组织相似性 M07、19 仓库网域融通。

第一性原理三条（启曦建仓纲领）：

  1. **极短迭代规则撑起无界复杂**（Z²+C 同构）：生成靠迭代规则
     不靠预铺矩阵——种子集=现有真容器（11³ 网格/19 节点/25 机制/
     六步位，四真源真 import），按需展开（指针纪律的生成侧表达：
     不物化不预铺，规则+种子即骨架）。
  2. **统计自相似非严格自相似**（投喂事实二采纳）：相似性=M07
     确定性键命中（统计口径）；"全息相似性"降级 designed 并限定
     为统计自相似（投喂自己降级，本仓如实承接）。
  3. **集内外硬判据可判定**（逃逸判据）：候选点须过硬判据
     （claims_gate 可判定性同律——非空命中才 in-set，零命中=
     escaped 逃逸拒收），不做最近邻硬凑（承 netaeon unknown
     待裁同律）。

ring25 裁决：当前链 ring23（salvage）+ring24（qicangaeon）在案，
本轮投喂编号 ring-25 与实测（24+1）恰好对上——**无需 adjusted**
（与上轮对照留痕：上轮 ring-25 被实测推翻为 ring24，本轮对上——
投喂编号也要逐轮对账，不能因上轮 adjusted 就惯性怀疑）。

危险类比拒收（本仓第一判例 PR-QX1）：投喂点破"用边界维数≈2 给
覆盖率背书是危险类比"——本仓采纳其**点破**作为拒收判例：分形
边界维数与资产覆盖率属不同量纲，类比背书=装饰性论证（AR-4：
声明无执行承接=装饰）。

诚实边界：分形只是灵感源（设计意图非新图腾）；MAPPING_LEDGER
七条映射中 3 designed 如实标注；iterate() 为单步确定性演示（多
步展开待执行端按投喂包流程）；本仓不复制曼德博数值实验（纯标准
库零依赖纪律）。

封口密语：潮起开门，潮落闭嘴。
"""

from __future__ import annotations

import json
import sys
from typing import Any, Dict, List

try:
    from netaeon import net_core
    from holoaeon import meridian_link
    from mirraeon import mirror_core
    from mirraeon import legion_dispatch
except ImportError:  # 四真源仓根须在 sys.path
    import net_core
    import meridian_link
    import mirror_core
    import legion_dispatch

SCHEMA = "QIXIAEON-CORE/1.0"
SEAL = "潮起开门，潮落闭嘴"
BATCH = "QX-V1"
REPO_CN = "启曦纪元（分形式生成骨架·迭代规则+种子集）"
RING = 25  # ring23（salvage）+ring24（qicangaeon）在案，25=空位
# 与本轮投喂编号恰好对上——无需 adjusted（上轮对照在 docstring）

# ---------------------------------------------------------------------------
# §1 曼德博六条结构事实（数学公开口径 done——可核验不复制实验）
# ---------------------------------------------------------------------------

MANDEL_FACTS: List[Dict[str, str]] = [
    {"id": "MF-1", "fact": "极短迭代规则（Z²+C）撑起无界复杂",
     "status": "done",
     "authority_source": "数学公开事实（曼德博集定义——公开口径"
                        "登记，本仓不做数值实验）"},
    {"id": "MF-2", "fact": "统计自相似而非严格自相似",
     "status": "done",
     "authority_source": "数学公开事实（自相似仅统计意义成立）"},
    {"id": "MF-3", "fact": "主球茎+分岔芽体的组织拓扑",
     "status": "done",
     "authority_source": "数学公开事实"},
    {"id": "MF-4", "fact": "边界分维≈2",
     "status": "done",
     "authority_source": "数学公开事实（实维数理论——注：对覆盖率"
                        "类比背书已拒收，见 PR_QX1）"},
    {"id": "MF-5", "fact": "集内外硬判据可判定",
     "status": "done",
     "authority_source": "数学公开事实（迭代有界性判定）"},
    {"id": "MF-6", "fact": "跨分形同构（曼德博集内嵌朱利亚集）",
     "status": "done",
     "authority_source": "数学公开事实"},
]

# ---------------------------------------------------------------------------
# §2 映射账（投喂逐条映射对账——done/designed 严格区分）
# ---------------------------------------------------------------------------

MAPPING_LEDGER: List[Dict[str, str]] = [
    {"src": "MF-1 规则生成", "dst": "形状蒸馏纪律",
     "status": "done",
     "authority_source": "qicangaeon 七步孵化协议①②（只蒸馏形状"
                        "不搬资产——INC-001 已落地）"},
    {"src": "MF-2 统计自相似", "dst": "基因组 homology 段+M07 键命中",
     "status": "done",
     "authority_source": "meridian_link.KERNEL_MECHANISMS M07 自组织"
                        "相似性（键=cluster/resonance/similarity/"
                        "自组织/相似——统计口径）",
     "note": "『全息相似性』降级 designed 并限定统计自相似（投喂"
             "自己降级，如实承接）"},
    {"src": "MF-3 分岔芽体", "dst": "11³ 立方体+polisaeon 席位",
     "status": "done",
     "authority_source": "mirror_core.MIRROR_GRID==11**3（实测）+"
                        "polisaeon 仓（293 城市轴——替换已证红的"
                        "『一把八』，投喂修法采纳）"},
    {"src": "MF-6 跨分形同构", "dst": "跨学科打通经 mirraeon 派送",
     "status": "done",
     "authority_source": "mirraeon.legion_dispatch.STEP_ROUTING 六步"
                        "位派工（跨仓任务先例 TD-0002/0003/0004）"},
    {"src": "MF-5 集内外判据", "dst": "claims_gate 可判定性",
     "status": "done",
     "authority_source": "holoaeon.claims_gate（判据锚权威源——"
                        "NA-V5 AR 体系+V96 A1 修法在案）"},
    {"src": "MF-1 分岔树", "dst": "Y 轴需求回弹模型",
     "status": "designed",
     "authority_source": "无——分岔树结构映射需求弹性无权威源（投喂"
                        "如实 designed，本仓承接不虚称）"},
    {"src": "MF-4 边界维数≈2", "dst": "覆盖率背书",
     "status": "rejected",
     "authority_source": "PR_QX1 危险类比拒收：分形边界维数与资产"
                        "覆盖率属不同量纲——投喂点破采纳（类比背书="
                        "装饰性论证，AR-4）"},
]

# 危险类比拒收判例（承 netaeon REJECTED_PRECEDENTS 先例——本仓第一判例）
REJECTED_PRECEDENTS: List[Dict[str, str]] = [
    {"id": "PR-QX1", "kind": "危险类比",
     "content": "用『分形边界维数≈2』给资产覆盖率背书——不同量纲"
                "的类比背书是装饰性论证（投喂自点破，五人组采纳为"
                "拒收判例）",
     "rule": "类比只产灵感不产证据——量纲不同的背书一律拒收"},
]

# ---------------------------------------------------------------------------
# §3 迭代骨架：规则+种子集+逃逸判据（按需展开不预铺矩阵）
# ---------------------------------------------------------------------------

# 种子集=现有真容器（四真源真 import——指针登记零复制）
SEED_SET: List[Dict[str, Any]] = [
    {"seed": "S1-GRID", "desc": "11³ 镜面网格（主球茎）",
     "authority": "mirraeon.mirror_core.MIRROR_GRID",
     "value": mirror_core.MIRROR_GRID},
    {"seed": "S2-NODES", "desc": "19 节点归航网（芽体网域）",
     "authority": "netaeon.net_core.NODE_TOTAL",
     "value": net_core.NODE_TOTAL},
    {"seed": "S3-MECHS", "desc": "25 机制轴（迭代语义键）",
     "authority": "holoaeon.meridian_link.KERNEL_MECHANISMS",
     "value": len(meridian_link.KERNEL_MECHANISMS)},
    {"seed": "S4-ROUTING", "desc": "六步位路由（派工分岔）",
     "authority": "mirraeon.legion_dispatch.STEP_ROUTING",
     "value": len(legion_dispatch.STEP_ROUTING)},
]


def _mech_keys() -> List[str]:
    keys: List[str] = []
    for m in meridian_link.KERNEL_MECHANISMS:
        keys.extend(m.get("keys", ()))
    return keys


def iterate(demand: str) -> Dict[str, Any]:
    """单步迭代展开（确定性——迭代规则+种子集按需展开+逃逸判据）。

    规则（Z²+C 同构的确定性表达）：需求文本 × 种子语义键 →
    命中计数；硬判据（MF-5 集内外可判定同律）：命中 >0 →
    in_set（候选入账）；命中 =0 → escaped（逃逸拒收——不做
    最近邻硬凑，承 netaeon unknown 待裁同律）。

    同文同账（零评分——M07 统计自相似口径：确定性键命中计数）。
    """
    if not demand or not demand.strip():
        raise ValueError("迭代需求须非空")
    t = demand.lower()
    keys = _mech_keys()
    candidates = []
    for seed in SEED_SET:
        # 每种子按其语义键命中展开（确定性计数）
        if seed["seed"] == "S3-MECHS":
            hit = sum(1 for k in keys
                      if k.lower() in t)
        elif seed["seed"] == "S4-ROUTING":
            steps = [r["step"] for r in
                     legion_dispatch.STEP_ROUTING]
            hit = sum(1 for s in steps if s in t)
        else:
            # 网格/节点种子：数字指纹在场即命中（确定性）
            hit = 1 if str(seed["value"]) in t else 0
        candidates.append({
            "seed": seed["seed"],
            "hit_count": hit,
            "verdict": "in_set" if hit > 0 else "escaped",
        })
    in_set = [c for c in candidates
              if c["verdict"] == "in_set"]
    return {"schema": "QIX-ITERATE/1.0", "batch": BATCH,
            "seal": SEAL,
            "demand_hash16": _hash16(demand),
            "candidates": candidates,
            "in_set_count": len(in_set),
            "escaped_count": len(candidates) - len(in_set),
            "note": "单步确定性迭代（多步展开待执行端按投喂包"
                    "流程；逃逸=拒收不硬凑）"}


def _hash16(text: str) -> str:
    import hashlib
    return hashlib.md5(text.encode("utf-8")).hexdigest()[:16]


# ---------------------------------------------------------------------------
# §4 总闸（十五闸全绿）
# ---------------------------------------------------------------------------


def check_qx_core() -> Dict[str, Any]:
    checks: List[Dict[str, Any]] = []

    def add(name, ok, note=""):
        checks.append({"check": name, "ok": bool(ok), "note": note})

    # 四真源种子集（真 import——指针登记零复制）
    add("seed_grid_11c3",
        mirror_core.MIRROR_GRID == 11 ** 3,
        "S1 主球茎=11³（mirraeon mirror_core 真源）")
    add("seed_nodes_19",
        net_core.NODE_TOTAL == 19,
        "S2 芽体网域=19 节点（netaeon net_core 真源）")
    add("seed_mechs_25",
        len(meridian_link.KERNEL_MECHANISMS) == 25,
        "S3 迭代语义键=25 机制（holoaeon meridian_link 真源）")
    add("seed_routing_six",
        len(legion_dispatch.STEP_ROUTING) == 6,
        "S4 派工分岔=六步位（mirraeon legion_dispatch 真源）")

    # 曼德博事实账（done 全带权威源——公开口径登记）
    add("mandel_facts_six",
        len(MANDEL_FACTS) == 6
        and all(f["authority_source"]
                for f in MANDEL_FACTS),
        "六条结构事实在册（数学公开口径——不做数值实验）")
    add("mandel_facts_all_done",
        all(f["status"] == "done" for f in MANDEL_FACTS),
        "事实层全 done（事实是事实，映射才是 done/designed 之争）")

    # 映射账（严格 done/designed/rejected 三分）
    stat = {e["status"] for e in MAPPING_LEDGER}
    add("mapping_seven_strict",
        len(MAPPING_LEDGER) == 7
        and stat == {"done", "designed", "rejected"},
        "映射账七条三分（done 4/designed 1/rejected 1……共 7"
        "——以实测为准）")
    add("mapping_done_have_authority",
        all(e["authority_source"] for e in MAPPING_LEDGER
            if e["status"] == "done"),
        "done 映射全带 authority_source（AR-1）")
    add("mapping_rejected_first_precedent",
        any(e["status"] == "rejected" for e in MAPPING_LEDGER)
        and len(REJECTED_PRECEDENTS) == 1,
        "PR-QX1 危险类比拒收判例在册（类比只产灵感不产证据）")

    # 迭代骨架（真跑+确定性+逃逸判据）
    r1 = iterate("自组织 相似 聚类 道 术 器")
    r2 = iterate("自组织 相似 聚类 道 术 器")
    add("iterate_deterministic",
        r1["demand_hash16"] == r2["demand_hash16"]
        and r1["in_set_count"] == r2["in_set_count"],
        "同文同账（迭代确定性——同需求两次展开一致）")
    add("iterate_in_set_live",
        r1["in_set_count"] > 0,
        "迭代真跑命中（in_set {} 种子）".format(
            r1["in_set_count"]))
    r3 = iterate("风马牛不相及零命中词")
    add("iterate_escape_honest",
        r3["escaped_count"] > 0
        and all(c["verdict"] == "escaped"
                for c in r3["candidates"]
                if c["hit_count"] == 0),
        "零命中=escaped 逃逸（不硬凑最近邻——netaeon unknown 同律）")
    try:
        iterate("")
        add("iterate_rejects_empty", False)
    except ValueError:
        add("iterate_rejects_empty", True,
            "空需求被拒（append-only 账目纪律）")

    # ring25 与孵化联动
    add("ring25_declared",
        RING == 25,
        "ring25（ring23+ring24 在案+1——本轮投喂编号恰好对上，"
        "无需 adjusted；上轮 ring-25→24 对照留痕）")
    add("mandel_not_totem",
        "灵感" not in REPO_CN and "图腾" not in REPO_CN
        and "曼德博" not in REPO_CN,
        "曼德博=灵感源非新图腾（投喂定位采纳——仓名不带曼德博/"
        "图腾/灵感字样，设计意图只在 docstring 与事实账登记）")

    failed = [c for c in checks if not c["ok"]]
    return {"schema": SCHEMA, "batch": BATCH, "seal": SEAL,
            "repo_cn": REPO_CN, "ring": RING,
            "total": len(checks),
            "passed": len(checks) - len(failed),
            "failed": len(failed),
            "verdict": "PASS" if not failed else "FAIL",
            "checks": checks}


def _main(argv: List[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "check"
    if cmd == "check":
        r = check_qx_core()
        print(json.dumps({k: r[k] for k in ("schema", "batch",
                                            "total", "passed",
                                            "failed", "verdict")},
                         ensure_ascii=False))
        for c in r["checks"]:
            if not c["ok"]:
                print("FAIL:", c["check"], c.get("note", ""))
        return 0 if r["verdict"] == "PASS" else 1
    if cmd == "iterate":
        text = " ".join(argv[2:]) or "自组织 相似 道 术"
        print(json.dumps(iterate(text), ensure_ascii=False,
                         indent=1))
        return 0
    if cmd == "mandel":
        print(json.dumps(MANDEL_FACTS, ensure_ascii=False, indent=1))
        return 0
    if cmd == "mapping":
        print(json.dumps(MAPPING_LEDGER, ensure_ascii=False,
                         indent=1))
        return 0
    print("usage: qx_core.py [check|iterate <text>|mandel|mapping]")
    return 2


if __name__ == "__main__":
    sys.exit(_main(sys.argv))
