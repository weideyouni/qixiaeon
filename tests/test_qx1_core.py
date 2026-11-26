# -*- coding: utf-8 -*-
"""test_qx1_core.py · qixiaeon QX-V1 套件（真 unittest）

四组（启曦建仓批·逐点验收）：
  一、四真源种子集（11³/19/25/六步位真 import）
  二、曼德博事实+映射三分（done/designed/rejected）
  三、迭代骨架（确定性/in_set/escaped/空拒）
  四、账本只读+INC-004 联动+批总闸 28（全绿闭环）

R2 惯例：本套件锁当批精确值（28/15/6）。
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from qixiaeon import qx_core as qx       # noqa: E402
from qixiaeon import qx_ledger as ql     # noqa: E402

try:
    from netaeon import net_core
    from holoaeon import meridian_link
    from mirraeon import mirror_core
    from mirraeon import legion_dispatch
except ImportError:
    import net_core
    import meridian_link
    import mirror_core
    import legion_dispatch


class T1SeedSet(unittest.TestCase):
    """一、四真源种子集——指针登记零复制。"""

    def test_seed_grid_11c3(self):
        """S1 主球茎=11³（mirraeon 真源）。"""
        self.assertEqual(mirror_core.MIRROR_GRID, 11 ** 3)

    def test_seed_nodes_19(self):
        """S2 芽体网域=19 节点（netaeon 真源）。"""
        self.assertEqual(net_core.NODE_TOTAL, 19)

    def test_seed_mechs_25(self):
        """S3 迭代语义键=25 机制（holoaeon 真源）。"""
        self.assertEqual(
            len(meridian_link.KERNEL_MECHANISMS), 25)

    def test_seed_routing_six(self):
        """S4 派工分岔=六步位（mirraeon 真源）。"""
        self.assertEqual(
            len(legion_dispatch.STEP_ROUTING), 6)

    def test_seed_set_four_registered(self):
        """种子集 4 条全带 authority（AR-1）。"""
        self.assertEqual(len(qx.SEED_SET), 4)
        for s in qx.SEED_SET:
            self.assertTrue(s["authority"])


class T2FactsMapping(unittest.TestCase):
    """二、事实账+映射账——done/designed/rejected 三分。"""

    def test_mandel_facts_six_done(self):
        """六条事实全 done（数学公开口径——不做数值实验）。"""
        self.assertEqual(len(qx.MANDEL_FACTS), 6)
        for f in qx.MANDEL_FACTS:
            self.assertEqual(f["status"], "done")
            self.assertTrue(f["authority_source"])

    def test_mapping_seven(self):
        """映射账 7 条三分（done 5/designed 1/rejected 1）。"""
        self.assertEqual(len(qx.MAPPING_LEDGER), 7)
        counts = {}
        for e in qx.MAPPING_LEDGER:
            counts[e["status"]] = counts.get(e["status"], 0) + 1
        self.assertEqual(counts.get("done"), 5)
        self.assertEqual(counts.get("designed"), 1)
        self.assertEqual(counts.get("rejected"), 1)

    def test_mapping_done_have_authority(self):
        """done 映射全带 authority_source。"""
        for e in qx.MAPPING_LEDGER:
            if e["status"] == "done":
                self.assertTrue(e["authority_source"])

    def test_rejected_precedent_prqx1(self):
        """PR-QX1 危险类比拒收判例在册。"""
        self.assertEqual(
            len(qx.REJECTED_PRECEDENTS), 1)
        p = qx.REJECTED_PRECEDENTS[0]
        self.assertEqual(p["id"], "PR-QX1")
        self.assertIn("量纲", p["rule"])

    def test_no_or_true_in_source(self):
        """源码无 or True 恒真装饰（DF-001 病前置拔除）。"""
        for mod in (qx, ql):
            src = open(mod.__file__, encoding="utf-8").read()
            self.assertNotIn("or True", src)

    def test_ring25_no_adjustment_needed(self):
        """ring25 与投喂编号恰好对上（上轮对照留痕）。"""
        self.assertEqual(qx.RING, 25)


class T3Iterate(unittest.TestCase):
    """三、迭代骨架——确定性+逃逸判据。"""

    def test_iterate_deterministic(self):
        """同文同账（同需求两次展开一致）。"""
        t = "自组织 相似 聚类 道 术 器"
        r1, r2 = qx.iterate(t), qx.iterate(t)
        self.assertEqual(r1["demand_hash16"],
                         r2["demand_hash16"])
        self.assertEqual(r1["in_set_count"],
                         r2["in_set_count"])

    def test_iterate_in_set_live(self):
        """真跑命中（in_set 非空）。"""
        r = qx.iterate("自组织 相似 聚类 道 术 器")
        self.assertGreater(r["in_set_count"], 0)

    def test_iterate_escape_honest(self):
        """零命中=escaped 逃逸（不硬凑最近邻）。"""
        r = qx.iterate("风马牛不相及零命中词")
        self.assertGreater(r["escaped_count"], 0)
        for c in r["candidates"]:
            if c["hit_count"] == 0:
                self.assertEqual(c["verdict"], "escaped")

    def test_iterate_rejects_empty(self):
        """空需求被拒。"""
        with self.assertRaises(ValueError):
            qx.iterate("  ")

    def test_iterate_seed_coverage(self):
        """候选覆盖全部 4 种子（in_set+escaped=4）。"""
        r = qx.iterate("任意需求文本")
        self.assertEqual(
            r["in_set_count"] + r["escaped_count"], 4)


class T4LedgerBatch(unittest.TestCase):
    """四、账本只读+INC-004 联动+批总闸 28 全绿闭环。"""

    def test_check_does_not_write_ledger(self):
        """check_ledger 不写账（DF-002 修法承袭）。"""
        before = [dict(t) for t in ql.QX_LEDGER]
        ql.check_ledger()
        after = [dict(t) for t in ql.QX_LEDGER]
        self.assertEqual(before, after)

    def test_seed_backfilled_at_load(self):
        """种子实测值模块级回填（建仓真跑非 check 自写）。"""
        self.assertIsNotNone(
            ql.QX_LEDGER[0]["in_set_count"])

    def test_seed_account_matches_replay(self):
        """账实对账（重跑与账上一致）。"""
        r = qx.iterate(ql._SEED_TEXT)
        self.assertEqual(
            ql.QX_LEDGER[0]["in_set_count"],
            r["in_set_count"])

    def test_append_rejects_empty(self):
        """空需求入账被拒。"""
        with self.assertRaises(ValueError):
            ql.append_iterate("")

    def test_inc4_cross_repo_declared(self):
        """INC-004 跨仓联动账在册（处置权分离）。"""
        self.assertEqual(ql._INC4_LINK["inc"], "INC-004")
        self.assertEqual(ql._INC4_LINK["target_repo"],
                         "qicangaeon")

    def test_qx_core_gates_15(self):
        """核心闸 15/15。"""
        r = qx.check_qx_core()
        self.assertEqual((r["total"], r["failed"]), (15, 0))

    def test_ledger_gates_6(self):
        """账本闸 6/6。"""
        r = ql.check_ledger()
        self.assertEqual((r["total"], r["failed"]), (6, 0))

    def test_batch_28_all_pass(self):
        """批总闸 28/28（core 15+ledger 6+README 锁 7）。"""
        r = ql.check_batch()
        self.assertEqual(r["verdict"], "PASS")
        self.assertEqual((r["total"], r["passed"], r["failed"]),
                         (28, 28, 0))

    def test_readme_sync_locked(self):
        """README 锁全绿。"""
        r = ql.check_readme_sync()
        self.assertEqual(r["verdict"], "PASS")


if __name__ == "__main__":
    unittest.main(verbosity=2)
