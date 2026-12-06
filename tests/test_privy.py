"""privy 自测。"""

import unittest

from privy import split, add_decoys, Vault, aggregate, audit_report


class TestPrivy(unittest.TestCase):
    def setUp(self):
        self.raw = "物质=丙烯酸甲酯, 温度=180, 压力=2.5"
        self.result = split(self.raw, noise_ratio=0.05)

    def test_split_creates_shards(self):
        self.assertGreater(len(self.result.shards), 0)
        self.assertGreater(len(self.result.vault), 0)

    def test_decoy(self):
        shards = add_decoys(self.result.shards, n_decoys=2)
        self.assertEqual(len(shards), len(self.result.shards) + 2)
        self.assertTrue(any(s.is_decoy for s in shards))

    def test_aggregate_restore(self):
        vault = Vault(self.result.vault)
        agg = aggregate(["answer with alias"], vault, restore=True)
        self.assertTrue(agg.restored)
        self.assertGreater(agg.confidence, 0)

    def test_audit(self):
        r = audit_report(self.result)
        self.assertIn("n_secrets_redacted", r)
        self.assertGreater(r["n_secrets_redacted"], 0)


if __name__ == "__main__":
    unittest.main()