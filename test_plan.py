import unittest
from plan import allocate, sample, SITES


class Planner(unittest.TestCase):
    def test_conservation(self):
        stock, orders = sample()
        rows, left = allocate(stock, orders)
        for row in rows:
            self.assertEqual(row[4], sum(row[5:8]) + row[-1])
        for (part, site), start in stock.items():
            used = sum(r[5 + SITES.index(site)] for r in rows if r[2] == part)
            self.assertEqual(start - used, left[part, site])
            self.assertGreaterEqual(start - used, 4)

    def test_priority_and_partial_transfer(self):
        stock = {("P", s): n for s, n in zip(SITES, [8, 5, 4])}
        rows, _ = allocate(stock, [("routine", 1, "P", "Hsinchu", 4),
                                   ("urgent", 2, "P", "Taichung", 6)])
        self.assertEqual(rows[0][5:], [4, 1, 0, 4, 1])
        self.assertEqual(rows[1][-1], 4)

    def test_local_first(self):
        stock = {("P", s): 9 for s in SITES}
        rows, _ = allocate(stock, [("urgent", 1, "P", "Tainan", 5)])
        self.assertEqual(rows[0][5:], [0, 0, 5, 0, 0])
