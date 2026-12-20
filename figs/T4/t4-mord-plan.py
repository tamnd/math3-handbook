"""T4, Chapter 4, fig:mord-plan.

The plan of the proof of Mordell's theorem as six boxes. Three properties of the naive height and the finiteness of
E(Q)/2E(Q) sit in the top row and feed the descent theorem in the middle, which gives Mordell's theorem at the bottom.
Each box names the section of the chapter that proves it: Section 4.2 for the finite sets of bounded height, 4.4 for
the two height lemmas, 4.5 and 4.6 for the weak Mordell theorem, 4.3 for the descent theorem and 4.1 for the statement.

The method: the program lays out the boxes from a list and checks that the arrows join the top row to the middle box
and the middle box to the bottom box.
"""

from mhb.figlib import FULL, figure, tint

TOP = [
    ("Finitely many points", "of bounded height", "Section 4.2"),
    (r"$h(P + Q) \leq 2h(P) + \kappa_Q$", "", "Section 4.4"),
    (r"$h(2P) \geq 4h(P) - \kappa$", "", "Section 4.4"),
    (r"$E(\mathbb{Q})/2E(\mathbb{Q})$ is finite", "", "Sections 4.5, 4.6"),
]
MID = ("The descent theorem", "Section 4.3")
BOT = ("Mordell's theorem", "Section 4.1")
W, H, GAP = 3.9, 1.25, 0.25
XS = [i * (W + GAP) for i in range(len(TOP))]
SPAN = XS[-1] + W
CX = SPAN / 2
ROWS = {"top": 4.2, "mid": 2.0, "bot": 0.0}
ARROWS = [((x + W / 2, ROWS["top"]), (CX, ROWS["mid"] + H)) for x in XS] + [((CX, ROWS["mid"]), (CX, ROWS["bot"] + H))]
assert len(ARROWS) == len(TOP) + 1 and all(p[1] > q[1] for p, q in ARROWS)

ALT = ("Six rounded boxes joined by arrows. Four boxes in the top row read: finitely many points of bounded height, "
       "Section 4.2; h(P + Q) at most 2h(P) + kappa_Q, Section 4.4; h(2P) at least 4h(P) - kappa, Section 4.4; and "
       "E(Q)/2E(Q) is finite, Sections 4.5 and 4.6. Arrows lead from all four down to a middle box, the descent "
       "theorem, Section 4.3, and one arrow leads from it down to the bottom box, Mordell's theorem, Section 4.1.")


def box(c, x, y, w, lines, tag, accent=False):
    col = "accent" if accent else "ink"
    c.rounded_rect(x, y, x + w, y + H, 0.15, color=col, width=0.6, fill=tint("accent", 0.88) if accent else "white")
    lines = [s for s in lines if s]
    for i, s in enumerate(lines):
        dy = 0.18 * (len(lines) - 1) - 0.36 * i
        c.text((x + w / 2, y + 0.78 + dy), s, pos="center", size="footnotesize")
    c.text((x + w / 2, y + 0.27), tag, pos="center", size="footnotesize", color="muted")


@figure("t4-mord-plan", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plan(c):
    c.view(-0.1, SPAN + 0.1, -0.1, ROWS["top"] + H + 0.1)
    for x, (l1, l2, tag) in zip(XS, TOP):
        box(c, x, ROWS["top"], W, [l1, l2], tag)
    box(c, CX - 2.6, ROWS["mid"], 5.2, [MID[0]], MID[1], accent=True)
    box(c, CX - 2.6, ROWS["bot"], 5.2, [BOT[0]], BOT[1], accent=True)
    for p, q in ARROWS:
        c.arrow((p[0], p[1] - 0.05), (q[0] + 0.25 * (p[0] - q[0]) / max(abs(p[0] - q[0]), 1), q[1] + 0.05),
                width=0.6)
