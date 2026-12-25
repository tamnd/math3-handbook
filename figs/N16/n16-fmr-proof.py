"""N16, Chapter 11, fig:fmr-proof. The steps of the proof as a graph, with the chapters of this volume that each uses.

A drawing without data. The program asserts that no two boxes meet, that the arrows have no cycle, and that each step
leads to the theorem of Szemerédi.
"""

from mhb.figlib import FULL, figure, tint

# name: (center x, center y, half width, first line, second line)
BOX = {
    "one": (1.55, 6.0, 1.45, "1 The trivial", "σ-algebra"),
    "chain": (4.95, 6.0, 1.45, "2 Chains", "Chapters 4, 10"),
    "wm": (8.35, 6.0, 1.45, "3 Weakly mixing", "Chapters 3, 4, 10"),
    "compact": (11.75, 6.0, 1.45, "4 Compact", "Chapters 2, 10"),
    "dich": (15.15, 6.0, 1.45, "5 One of the two", "Chapter 10"),
    "ergodic": (2.55, 3.4, 2.3, "Ergodic systems are enough", "Chapters 1, 10"),
    "zorn": (8.35, 3.4, 2.1, "6 A maximal", "SZ σ-algebra"),
    "corr": (2.55, 0.8, 2.3, "Correspondence", "Chapter 3"),
    "furst": (8.35, 0.8, 2.1, "Furstenberg's theorem", "multiple recurrence"),
    "szem": (14.15, 0.8, 2.1, "Szemerédi's theorem", "progressions"),
}
H = 0.75
ARROWS = [("one", "zorn"), ("chain", "zorn"), ("wm", "zorn"), ("compact", "zorn"), ("dich", "zorn"),
          ("ergodic", "furst"), ("zorn", "furst"), ("furst", "szem"), ("corr", "szem")]
names = list(BOX)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        p, q = BOX[a], BOX[b]
        assert abs(p[0] - q[0]) > p[2] + q[2] or abs(p[1] - q[1]) > 2 * H, (a, b)
NEXT = dict(ARROWS)
assert len(NEXT) == len(ARROWS)
for a in names:
    for _ in names:
        a = NEXT.get(a, a)
    assert a == "szem"

ALT = ("Ten boxes. The top row has the steps 1 to 5: the trivial σ-algebra, chains, weakly mixing extensions, "
       "compact extensions, and one of the two always happens. Arrows go from them down to step 6, a maximal SZ "
       "σ-algebra. This box and the box on ergodic systems lead to Furstenberg's theorem. That theorem and the "
       "correspondence lead to Szemerédi's theorem. Under most of the boxes stand the chapters that they use.")


@figure("n16-fmr-proof", size=(FULL * 0.95, 2.5), alt=ALT)
def proof(s):
    for n, (x, y, w, first, second) in BOX.items():
        main = n in ("furst", "szem")
        s.rounded_rect(x - w, y - H, x + w, y + H, 0.2, color="accent" if main else "ink", width=0.7,
                       fill=tint("accent", 0.86) if main else "white")
        note = second.startswith("Chapter")
        s.text((x, y + 0.32), first, size="scriptsize")
        s.text((x, y - 0.32), second, size="scriptsize", color="muted" if note else "ink")
    g = 0.1
    for i, a in enumerate(("one", "chain", "wm", "compact", "dich")):
        s.arrow((BOX[a][0], 6.0 - H - g), (8.35 + 0.85 * (i - 2), 3.4 + H + g), width=0.7)
    s.arrow((8.35, 3.4 - H - g), (8.35, 0.8 + H + g), width=0.7)
    s.arrow((BOX["ergodic"][0] + 2.3 + g, 3.0), (8.35 - 1.2, 0.8 + H + g), width=0.7)
    s.arrow((8.35 + 2.1 + g, 0.8), (14.15 - 2.1 - g, 0.8), width=0.7)
    # the correspondence goes below the theorem of Furstenberg
    s.polyline([(2.55, 0.8 - H - g), (2.55, -0.6), (14.15, -0.6), (14.15, 0.8 - H - g)], width=0.7, arrow="->")
