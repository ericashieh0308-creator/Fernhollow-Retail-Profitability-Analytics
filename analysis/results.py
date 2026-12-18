"""Read the corrected workbook's cached outputs, without recalculating Excel."""
from pathlib import Path
from statistics import mean
import openpyxl

root = Path(__file__).resolve().parents[1]
book = openpyxl.load_workbook(root / "Holiday_Simulation.xlsx", data_only=True, read_only=True)
customers = [139096, 50592, 64156]  # Presentation, slide 7
groups = list(book["Group checks"].values)[12:]
items = [r[1] for r in groups]
risk = [r[2] for r in groups]
expected = [n*p for n, p in zip(items, risk)]
item_share = [n/sum(items) for n in items]
return_share = [n/sum(expected) for n in expected]
trials = list(book["Trials"].values)[1:]
# Results order: baseline, blanket, reminder, CFO reminder, CFO blanket
columns = [13, 20, 16, 23, 26]
def averages(offset):
    return [mean(t[c+offset] for t in trials) for c in columns]

nc, revenue, rates = map(averages, range(3))
gain = [v-nc[0] for v in nc]
ceiling = rates[0] - book["Assumptions"]["B8"].value
