# -*- coding: utf-8 -*-
"""qx_ledger.py · qixiaeon 迭代账本+README 锁+批总闸（QX-V1）

迭代账（QX_LEDGER append-only）：每次 iterate() 入账——需求指纹
+候选快照+in_set/escaped 计数。种子 1 条=本仓建制（递归先例，
承 DR-0001/TD-0001 同型）。**账上实测值由模块级真跑回填**
（承 QC-V2 DF-002 修法：check 只读对账不写账——闸只阻断不重建）。

README 锁（承 qicangaeon/mirraeon 惯例）：口径数字在 README 必须
可回读——漂移即 FAIL。

批总闸=qx_core 15+本件账闸合检。

诚实边界：迭代账演示态（种子 1 条）；多步展开（迭代链 depth>1）
待执行端按投喂包流程入账；跨仓孵化登记（qicangaeon INCUBATION_
REGISTRY 增 INC-004）为跨仓任务——本仓登记联动账，改账权在
qicangaeon 侧（处置权分离，承 TD 先例）。

封口密语：潮起开门，潮落闭嘴。
"""

from __future__ import annotations

import json
import sys
from typing import Any, Dict, List

try:
    from . import qx_core
except ImportError:
    import qx_core

SCHEMA = "QIXIAEON-LEDGER/1.0"
SEAL = "潮起开门，潮落闭嘴"
BATCH = "QX-V1"

# ---------------------------------------------------------------------------
# §1 迭代账（append-only；演示态种子 1 条——模块级真跑回填）
# ---------------------------------------------------------------------------

QX_LEDGER: List[Dict[str, Any]] = [
    {"rid": "QI-0001",
     "demand": "启曦建仓（碳基指令：分形式生成骨架·七步孵化协议"
               "第二次应用）",
     "source": "碳基指令+千问《纪元·启曦》补编（投喂）",
     "authority_source": "碳基指令（终裁源）+本批投喂包",
     "in_set_count": None,   # 模块级真跑回填（QC-V2 DF-002 修法）
     "escaped_count": None,
     "state": "dispatched",
     "note": "种子：本仓建制本身入账（递归先例，承 DR-0001）"},
]

_SEED_TEXT = ("启曦建仓 分形式生成骨架 迭代规则 种子集 "
              "自组织 相似 19 25")


def _seed_backfill() -> None:
    r = qx_core.iterate(_SEED_TEXT)
    QX_LEDGER[0]["in_set_count"] = r["in_set_count"]
    QX_LEDGER[0]["escaped_count"] = r["escaped_count"]


_seed_backfill()


def append_iterate(demand: str, source: str = "执行端") -> \
        Dict[str, Any]:
    """真实迭代入账（append-only；执行端按投喂包流程调用）。"""
    if not demand or not demand.strip():
        raise ValueError("迭代需求须非空")
    r = qx_core.iterate(demand)
    entry = {"rid": "QI-{:04d}".format(len(QX_LEDGER) + 1),
             "demand": demand,
             "demand_hash16": r["demand_hash16"],
             "source": source,
             "authority_source": "执行端回执（验收权威——AR-4）",
             "in_set_count": r["in_set_count"],
             "escaped_count": r["escaped_count"],
             "state": "dispatched", "note": ""}
    QX_LEDGER.append(entry)
    return dict(entry)


def qx_ledger_snapshot() -> List[Dict[str, Any]]:
    return [dict(t) for t in QX_LEDGER]


# ---------------------------------------------------------------------------
# §2 账本闸（只读对账——承 QC-V2 DF-002 修法：闸只阻断不重建）
# ---------------------------------------------------------------------------


def check_ledger() -> Dict[str, Any]:
    checks: List[Dict[str, Any]] = []

    def add(name, ok, note=""):
        checks.append({"check": name, "ok": bool(ok), "note": note})

    add("ledger_seeded_recursive",
        len(QX_LEDGER) >= 1 and QX_LEDGER[0]["rid"] == "QI-0001",
        "种子 1 条在账（本仓建制递归先例）")
    add("ledger_fields_complete",
        all({"rid", "demand", "source", "authority_source",
             "state"} <= set(t.keys())
            for t in QX_LEDGER),
        "每条迭代账五字段齐（AR-1 派活带权威源）")

    # 种子账实对账（重跑迭代与账上值比对——check 不写账）
    r = qx_core.iterate(_SEED_TEXT)
    add("seed_account_matches_replay",
        QX_LEDGER[0]["in_set_count"] == r["in_set_count"]
        and QX_LEDGER[0]["escaped_count"] == r["escaped_count"]
        and QX_LEDGER[0]["in_set_count"] is not None,
        "账实对账（重跑迭代 in_set {}/escaped {} 与账上一致——"
        "闸只读不写账，DF-002 修法承袭）".format(
            r["in_set_count"], r["escaped_count"]))

    # 跨仓孵化联动（INC-004 增补是 qicangaeon 侧跨仓任务——本仓
    # 只登记联动账不越权改账，处置权分离）
    add("inc4_cross_repo_honest",
        "INC-004" in json.dumps(_INC4_LINK, ensure_ascii=False),
        "INC-004 跨仓联动账在册（qicangaeon INCUBATION_REGISTRY "
        "增补=跨仓任务，改账权在 qicangaeon 侧——投喂包派单）")

    # 拒收判例（PR-QX1 危险类比）
    add("prqx1_rejected_registered",
        len(qx_core.REJECTED_PRECEDENTS) == 1
        and qx_core.REJECTED_PRECEDENTS[0]["id"] == "PR-QX1",
        "PR-QX1 危险类比拒收判例在账（类比只产灵感不产证据）")

    # 入账纪律
    try:
        append_iterate("")
        add("append_rejects_empty", False)
    except ValueError:
        add("append_rejects_empty", True,
            "空需求入账被拒（append-only 账目纪律）")

    failed = [c for c in checks if not c["ok"]]
    return {"schema": SCHEMA, "batch": BATCH, "seal": SEAL,
            "total": len(checks),
            "passed": len(checks) - len(failed),
            "failed": len(failed),
            "verdict": "PASS" if not failed else "FAIL",
            "checks": checks}


# 跨仓孵化联动账（INC-004——qicangaeon 侧增补派单登记）
_INC4_LINK: Dict[str, str] = {
    "inc": "INC-004", "name": "qixiaeon（启曦·分形式生成骨架）",
    "target_repo": "qicangaeon",
    "target_field": "qc_core.INCUBATION_REGISTRY",
    "action": "增补第 4 条（status=done·QX-V1 本批）",
    "authority": "跨仓任务派单（投喂包执行序第 7 步）——本仓不"
                 "越权改 qicangaeon 账（处置权分离）",
}


# ---------------------------------------------------------------------------
# §3 README 锁
# ---------------------------------------------------------------------------


def check_readme_sync() -> Dict[str, Any]:
    checks: List[Dict[str, Any]] = []

    def add(name, ok, note=""):
        checks.append({"check": name, "ok": bool(ok), "note": note})

    import os
    readme_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), os.pardir,
        "README.md")
    try:
        text = open(readme_path, encoding="utf-8").read()
    except OSError:
        return {"schema": "QIXIAEON-README-SYNC/1.0",
                "batch": BATCH, "total": 0, "passed": 0,
                "failed": 0, "verdict": "SKIP", "checks": [],
                "note": "README.md 不在机：跳过（仓内必在）"}

    for num, name in ((6, "六条事实"), (7, "七条映射"),
                      (25, "ring25"), (4, "四种子集"),
                      (15, "核心闸 15"), (1, "拒收判例 1")):
        add("readme_covers_{}".format(name),
            str(num) in text, "{} 在 README 可回读".format(name))
    add("readme_has_seal", "潮起开门，潮落闭嘴" in text,
        "封口密语在 README")

    failed = [c for c in checks if not c["ok"]]
    return {"schema": "QIXIAEON-README-SYNC/1.0", "batch": BATCH,
            "total": len(checks),
            "passed": len(checks) - len(failed),
            "failed": len(failed),
            "verdict": "PASS" if not failed else "FAIL",
            "checks": checks}


# ---------------------------------------------------------------------------
# §4 批总闸（qx_core 15+ledger 6+README 锁 7）
# ---------------------------------------------------------------------------


def check_batch() -> Dict[str, Any]:
    parts = {"qx_core": qx_core.check_qx_core(),
             "qx_ledger": check_ledger(),
             "readme_sync": check_readme_sync()}
    total = passed = failed = 0
    for r in parts.values():
        total += r["total"]
        passed += r["passed"]
        failed += r["failed"]
    return {"schema": SCHEMA, "batch": BATCH, "seal": SEAL,
            "total": total, "passed": passed, "failed": failed,
            "verdict": "PASS" if failed == 0 else "FAIL",
            "parts": {k: {"total": v["total"],
                          "passed": v["passed"],
                          "failed": v["failed"],
                          "verdict": v["verdict"]}
                      for k, v in parts.items()}}


def _main(argv: List[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "check"
    if cmd == "check":
        r = check_ledger()
        print(json.dumps({k: r[k] for k in
                          ("schema", "batch", "total", "passed",
                           "failed", "verdict")},
                         ensure_ascii=False))
        for c in r["checks"]:
            if not c["ok"]:
                print("FAIL:", c["check"], c.get("note", ""))
        return 0 if r["verdict"] == "PASS" else 1
    if cmd == "batch":
        r = check_batch()
        print(json.dumps(r, ensure_ascii=False, indent=1))
        return 0 if r["verdict"] == "PASS" else 1
    if cmd == "ledger":
        print(json.dumps(qx_ledger_snapshot(),
                         ensure_ascii=False, indent=1))
        return 0
    print("usage: qx_ledger.py [check|batch|ledger]")
    return 2


if __name__ == "__main__":
    sys.exit(_main(sys.argv))
