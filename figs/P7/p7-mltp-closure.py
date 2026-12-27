"""P7, Chapter 9, fig:mltp-closure. The closure of Bonferroni's rule for three hypotheses with the p-values 0.01, 0.03 and
0.04 and the level 0.05. Each box is a set I of hypotheses. A tinted box is rejected by its own test, min p <= 0.05/|I|.
"""

from mhb.figlib import FULL, figure

P = {1: 0.01, 2: 0.03, 3: 0.04}
SETS = {(1, 2, 3): (3, 2), (1, 2): (0, 1), (1, 3): (3, 1), (2, 3): (6, 1), (1,): (0, 0), (2,): (3, 0), (3,): (6, 0)}
REJECT = {s: min(P[i] for i in s) <= 0.05 / len(s) + 1e-12 for s in SETS}
assert [s for s in SETS if not REJECT[s]] == [(2, 3)]
KEEP = [i for i in P if all(REJECT[s] for s in SETS if i in s)]
assert KEEP == [1]
CUT = {1: "0.05", 2: "0.025", 3: "0.0167"}
W, H = 1.12, 0.27

ALT = ("Seven boxes in three rows. The top box is the set of the hypotheses 1, 2, 3. The middle row has the three pairs and the bottom "
       "row the three single hypotheses. Lines join each set to its subsets with one element fewer. "
       "All boxes are tinted except the pair 2, 3, where 0.03 is larger than 0.025.")


@figure("p7-mltp-closure", size=(FULL, 2.5), aspect="auto", alt=ALT)
def closure(c):
    for s, (x, y) in SETS.items():
        for t, (u, v) in SETS.items():
            if set(t) < set(s) and len(t) == len(s) - 1:
                c.construction((x, y - H), (u, v + H))
    for s, (x, y) in SETS.items():
        box = [(x - W, y - H), (x + W, y - H), (x + W, y + H), (x - W, y + H)]
        if REJECT[s]:
            c.region(box, k=0.8)
        c.polygon(box, color="accent" if REJECT[s] else "ink", width=0.8, dash="solid" if REJECT[s] else "dashed")
        c.label((x, y + 0.12), "\\{" + ", ".join(map(str, s)) + "\\}", pos="center", size="small")
        least = f"{min(P[i] for i in s):.2f}"
        c.label((x, y - 0.12), least + ("\\le " if REJECT[s] else " > ") + CUT[len(s)], pos="center", size="footnotesize")
