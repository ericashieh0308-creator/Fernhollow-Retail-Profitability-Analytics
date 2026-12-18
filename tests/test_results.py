import re
import unittest
import xml.etree.ElementTree as ET
from statistics import quantiles
from PIL import Image
from analysis import results as r


class Portfolio(unittest.TestCase):
    def test_segments(self):
        self.assertEqual(sum(r.customers), 253844)
        self.assertEqual(sum(r.items), 500000)
        self.assertEqual([round(x*100,2) for x in r.risk], [23.54,27.97,40.60])
        cells = list(r.book["Risk groups"].values)[1:]
        self.assertEqual(len(cells),47)
        for i, group in enumerate(r.groups):
            rows = [row for row in cells if row[1] == group[0]]
            self.assertEqual(sum(row[3] for row in rows),r.items[i])
            self.assertAlmostEqual(sum(row[4] for row in rows),r.expected[i])
        for series, target in [(r.item_share,22.9),(r.return_share,32.4)]:
            self.assertAlmostEqual(sum(series),1)
            self.assertEqual(round(100*series[2],1),target)
        self.assertAlmostEqual(sum(r.expected)/sum(r.items),r.rates[0])

    def test_paired_results(self):
        self.assertEqual([t[0] for t in r.trials],list(range(1,1001)))
        sheet = list(r.book["Results"].values)
        for row, values in [(1,r.nc),(2,r.revenue),(3,r.rates),(6,r.gain)]:
            for actual, saved in zip(values,sheet[row][1:]):
                self.assertAlmostEqual(actual,saved,places=5)
        self.assertEqual(list(map(round,r.gain)),[0,-1115039,334365,334365,-1577931])
        self.assertEqual(round((r.rates[0]-r.rates[2])*100,2),.99)
        self.assertEqual(round((r.revenue[1]-r.revenue[0]-r.gain[1])/1e6,2),5.24)

    def test_downside(self):
        self.assertEqual(sum(t[18]>r.ceiling for t in r.trials),24)
        self.assertEqual([sum(t[c]<t[13] for t in r.trials) for c in r.columns],
                         [0,1000,0,0,1000])
        self.assertTrue(all(t[16:19]==t[23:26] for t in r.trials))
        p5 = quantiles([t[16]-t[13] for t in r.trials],n=100,method="inclusive")[4]
        self.assertEqual(round(p5/1000),169)

    def test_links_and_exports(self):
        for path in r.root.rglob("*.md"):
            for link in re.findall(r'\]\(([^)]+)\)',path.read_text()):
                self.assertTrue((path.parent/link).is_file(),link)
        for name in "population risk shares policy rates stress strategy".split():
            base = r.root/"visualizations"/name
            ET.parse(base.with_suffix(".svg"))
            with Image.open(base.with_suffix(".png")) as image:
                image.verify()
