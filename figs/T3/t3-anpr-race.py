"""T3, Chapter 5, fig:anpr-race. The difference pi(x; 4, 3) - pi(x; 4, 1) for x up to one million.

The program checks that the class 1 leads for the first time at 26 861, that this lead ends at 26 863, that the next lead
starts at 616 841, and that the class 1 leads at 239 primes in all."""

from _anpt import primes
from mhb.figlib import FULL, figure

N, STEP = 10 ** 6, 2500
diff, lead, starts, cells = 0, 0, [], {}
for p in primes(N)[1:]:
    before, diff = diff, diff + (1 if p % 4 == 3 else -1)
    lead += diff < 0
    if diff < 0 <= before:
        starts.append(p)
    if p == 26863:
        assert diff == 0
    lo, hi, _ = cells.get(p // STEP, (before, before, 0))
    cells[p // STEP] = (min(lo, diff), max(hi, diff), diff)
assert starts[:2] == [26861, 616841] and lead == 239 and min(c[0] for c in cells.values()) < 0
LINE = [(0, 0)]
for k, (lo, hi, _) in sorted(cells.items()):
    pair = [lo, hi] if LINE[-1][1] <= (lo + hi) / 2 else [hi, lo]
    LINE += [((k + 0.3) * STEP / 1000, pair[0]), ((k + 0.7) * STEP / 1000, pair[1])]
TOP, LOW = max(y for _, y in LINE), min(y for _, y in LINE)
print(TOP, LOW, starts, diff)
ALT = ("A ragged curve over x from 0 to one million. It is above the axis nearly everywhere and reaches %d. At "
       "26 861, where a mark stands, it goes just below the axis. Later it goes down to %d in a short range that starts at the second mark, 616 841."
       % (TOP, LOW))


@figure("t3-anpr-race", size=(FULL * 0.95, 2.3), aspect="auto", alt=ALT)
def race(c):
    c.axes(0, 1000, -30, 160, xlabel="x", ylabel="", xticks=[200, 400, 600, 800, 1000],
           xticklabels=[rf"{k}\,000" for k in (200, 400, 600, 800)] + [r"1\,000\,000"], yticks=[0, 50, 100, 150],
           origin=(0, -30), over=12, zero="")
    c.construction((0, 0), (1000, 0))
    c.curve(LINE, color="accent", width=0.7)
    c.point((26.861, -1), color="ink", r=2.1)
    c.point((616.841, -1), color="ink", r=2.1)
    c.label((52, -1), r"26\,861", pos="below", size="footnotesize", gap=5)
    c.label((616.841, -1), r"616\,841", pos="below", size="footnotesize", gap=5)
