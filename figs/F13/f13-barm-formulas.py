"""F13, Chapter 9, fig:barm-formulas. The classes of bounded formulas beside the levels of the polynomial hierarchy.
"""

from mhb.figlib import FULL, figure, tint

LEVELS = 3
NODES = [("S", 0)] + [(k, i) for i in range(1, LEVELS) for k in "SP"]   # S is Sigma, P is Pi; level 0 has one class
EDGES = [(a, b) for a in NODES for b in NODES if b[1] == a[1] + 1]
assert len(NODES) == 5 and len(EDGES) == 6

LEFT = {("S", 0): r"\Sigma^b_0 = \Pi^b_0", ("S", 1): r"\Sigma^b_1", ("P", 1): r"\Pi^b_1", ("S", 2): r"\Sigma^b_2", ("P", 2): r"\Pi^b_2"}
RIGHT = {("S", 0): r"\mathrm{P}", ("S", 1): r"\Sigma_1^p = \mathrm{NP}", ("P", 1): r"\Pi_1^p = \mathrm{coNP}",
         ("S", 2): r"\Sigma_2^p", ("P", 2): r"\Pi_2^p"}

HI = 2.6
ALT = ("Two diagrams of the same form side by side, with the title formulas on the left and sets on the right. Each has one box in the lowest row and two "
       "boxes in each of the two rows above it, and dots at the top. On the left: Sigma b zero, which is Pi b zero, then Sigma b one and Pi b one, then "
       "Sigma b two and Pi b two. On the right: P, then NP and coNP, then Sigma p two and Pi p two. Lines go up from each box to both boxes "
       "of the next row. In each row a dark arrow with the word define goes from the left diagram to the right one.")


@figure("f13-barm-formulas", size=(FULL, HI), alt=ALT)
def formulas(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    ys = [0.4, 2.3, 4.2]
    mids, off = (2.75, W - 2.75), 1.45
    c.text((mids[0], H - 0.7), "formulas", size="footnotesize", color="muted")
    c.text((mids[1], H - 0.7), "sets", size="footnotesize", color="muted")
    for mid, names in zip(mids, (LEFT, RIGHT)):
        def at(node):
            k, i = node
            return mid + (0 if i == 0 else -off if k == "S" else off), ys[i]
        for a, b in EDGES:
            (x, y), (u, v) = at(a), at(b)
            c.segment((x + (0.12 if u > x else -0.12 if u < x else 0), y + 0.34), (u, v - 0.34), color="muted", width=0.7)
        for node in NODES:
            x, y = at(node)
            w = 1.2
            c.rounded_rect(x - w, y - 0.32, x + w, y + 0.32, 0.1, width=0.7, color="ink",
                           fill="white" if mid == mids[0] else tint("accent", 0.88))
            c.label((x, y), names[node], pos="center", size="small")
        for s in (-off, off):
            c.label((mid + s, ys[2] + 0.75), r"\vdots", pos="center", size="small", color="muted")
    for i, y in enumerate(ys):
        d = 1.3 if i == 0 else off + 1.3
        c.arrow((mids[0] + d, y), (mids[1] - d, y), width=1.1, color="accent")
        c.text((W / 2, y + 0.24), "define", size="footnotesize", color="accent")
