"""F8, Chapter 11, fig:mcat-plan. The four steps of the proof of Morley's theorem.

Each step lists the statements that it uses. The program checks that no step uses a later step, that only the steps 1
and 3 use the hypothesis on one uncountable size, and that each arrow of the picture is a use in the list.
"""

from mhb.figlib import FULL, figure, tint

USES = {1: {"kappa"}, 2: {1}, 3: {"kappa", 1, 2}, 4: {1, 2, 3}}
STEP = {1: ("1. few types", r"$T$ is $\omega$-stable"),
        2: ("2. prime models", "a prime model over each set"),
        3: ("3. no two sizes", "no Vaughtian pair"),
        4: ("4. a dimension", r"one model in each size $\lambda > \aleph_0$")}
FROM = {1: "indiscernible sequences", 2: "rank and degree of a formula", 3: "homogeneous models",
        4: "strongly minimal sets"}
ARROWS = [("kappa", 1), (1, 2), (2, 3), (3, 4), ("kappa", 3)]

assert all(u == "kappa" or u < s for s, us in USES.items() for u in us)
assert [s for s in USES if "kappa" in USES[s]] == [1, 3]
assert all(a in USES[b] for a, b in ARROWS)

ALT = ("Five boxes in a column. The top box: one model of size kappa, for one uncountable kappa. Below it the four "
       "steps: few types, so T is omega-stable; prime models over each set; no two sizes, so no Vaughtian pair; a "
       "dimension, so one model in each uncountable size lambda. An arrow goes from each box to the next, and one "
       "from the top box to step 3. To the right of each step stands the tool from an earlier chapter: indiscernible "
       "sequences, rank and degree of a formula, homogeneous models, strongly minimal sets.")


@figure("f8-mcat-plan", size=(FULL * 0.95, 3.3), alt=ALT)
def plan(c):
    w, h, dy = 5.6, 0.42, 1.35
    top = {"kappa": 0, 1: 1, 2: 2, 3: 3, 4: 4}
    for key, k in top.items():
        y = -k * dy
        c.rounded_rect(0, y - h, w, y + h, 0.1, width=0.8, color="accent" if key == "kappa" else "ink",
                       fill=tint("accent", 0.85) if key == "kappa" else "white")
        if key == "kappa":
            c.text((w / 2, y), r"one model of size $\kappa$, for one $\kappa > \aleph_0$", pos="center",
                   size="footnotesize")
        else:
            c.text((0.15, y + 0.2), STEP[key][0], pos="right", size="footnotesize", color="accent")
            c.text((w - 0.15, y - 0.2), STEP[key][1], pos="left", size="footnotesize")
            c.text((w + 1.0, y), FROM[key], pos="right", size="footnotesize", color="muted")
            c.segment((w + 0.95, y), (w + 0.12, y), color="muted", width=0.6)
    for a, b in ARROWS:
        if top[b] == top[a] + 1:
            c.arrow((w / 2, -top[a] * dy - h), (w / 2, -top[b] * dy + h), width=0.8)
    y0, y3 = -top["kappa"] * dy, -top[3] * dy
    c.segment((0, y0), (-0.7, y0), width=0.8)
    c.segment((-0.7, y0), (-0.7, y3), width=0.8)
    c.arrow((-0.7, y3), (0, y3), width=0.8)
