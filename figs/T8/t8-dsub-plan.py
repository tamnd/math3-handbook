"""T8, Chapter 9, fig:dsub-plan. The proof of the subspace theorem as a diagram.

Solid boxes are proved in the chapter, dashed boxes are stated. An arrow goes from a result to a result that uses it.
The program checks that the arrows go from left to right and that each box is the end or the start of an arrow.
"""

from mhb.figlib import figure, tint

# name: (column, row, first line, second line, proved)
BOX = {
    "hoeffding": (0, 1, "Hoeffding", "stated", False),
    "heights": (0, 0, "heights, dichotomy", "Section 9.5", True),
    "roth": (0, -1, "Roth's lemma", "Section 9.6", True),
    "poly": (1, 1, "auxiliary polynomial", "Section 9.4", True),
    "penultimate": (1, 0, "penultimate minimum", "Section 9.7", True),
    "davenport": (1, -1, "Davenport, duality", "Sections 9.3, 9.7", True),
    "compound": (2, 1, "compound bodies", "Section 9.8", False),
    "three": (2, 0, "parametric, n = 3", "Section 9.7", True),
    "theorem3": (3, 0, "theorem, n = 3", "Section 9.3", True),
    "theorem4": (3, 1, "theorem, n ≥ 4", "stated", False),
}
EDGES = [("hoeffding", "poly"), ("poly", "penultimate"), ("heights", "penultimate"), ("roth", "penultimate"),
         ("penultimate", "three"), ("davenport", "three"), ("three", "theorem3"), ("penultimate", "compound"),
         ("compound", "theorem4")]
assert all(BOX[a][0] < BOX[b][0] or (BOX[a][0] == BOX[b][0] and BOX[a][1] > BOX[b][1]) for a, b in EDGES)
assert {x for e in EDGES for x in e} == set(BOX)
assert [k for k, v in BOX.items() if not v[4]] == ["hoeffding", "compound", "theorem4"]

COLX = [0.0, 14.5, 29.0, 42.5]
WIDTH = [12.5, 12.5, 11.5, 10.5]
ROWY = {1: 7.0, 0: 0.0, -1: -7.0}
HALF_H = 2.5


def frame(name):
    col, row, _, _, _ = BOX[name]
    x0, y = COLX[col], ROWY[row]
    return x0, y - HALF_H, x0 + WIDTH[col], y + HALF_H


def anchor(name, side):
    x0, y0, x1, y1 = frame(name)
    return {"right": (x1, (y0 + y1) / 2), "left": (x0, (y0 + y1) / 2), "top": ((x0 + x1) / 2, y1),
            "bottom": ((x0 + x1) / 2, y0)}[side]


ALT = ("A diagram of ten boxes in four columns, joined by arrows. Hoeffding's inequality, dashed, leads to the auxiliary "
       "polynomial, which leads down to the penultimate minimum. Heights and the dichotomy, and Roth's lemma, lead to "
       "the penultimate minimum too. The penultimate minimum and Davenport's lemma with duality lead to the parametric "
       "theorem for n = 3, and that to the theorem for n = 3. From the penultimate minimum a path through compound "
       "bodies, dashed, leads to the theorem for n at least 4, dashed.")


@figure("t8-dsub-plan", size=(5.3, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.5, 53.5, -10.0, 10.0)
    for name, (col, row, top, low, proved) in BOX.items():
        x0, y0, x1, y1 = frame(name)
        fill = tint("accent", 0.85) if name in ("theorem3", "theorem4") else "white"
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink" if proved else "muted",
                  width=0.7, dash="solid" if proved else "dashed")
        cx = (x0 + x1) / 2
        if "n = 3" in top or "n ≥ 4" in top:
            word, n = top.split(", ")
            c.label((cx, (y0 + y1) / 2 + 0.9), r"\text{" + word + r",\ }" + n.replace("≥", r"\geq"), pos="center",
                    size="footnotesize")
        else:
            c.text((cx, (y0 + y1) / 2 + 0.9), top, size="footnotesize")
        c.text((cx, (y0 + y1) / 2 - 1.1), low, size="scriptsize", color="muted")
    for a, b in EDGES:
        ca, ra = BOX[a][0], BOX[a][1]
        cb, rb = BOX[b][0], BOX[b][1]
        if ca == cb:
            p, q = anchor(a, "bottom"), anchor(b, "top")
        else:
            p, q = anchor(a, "right"), anchor(b, "left")
            if ra != rb:
                p = (p[0], p[1] + 1.2 * (rb - ra))
        dashed = not (BOX[a][4] and BOX[b][4])
        dx, dy = q[0] - p[0], q[1] - p[1]
        d = (dx * dx + dy * dy) ** 0.5
        p = (p[0] + 0.15 * dx / d, p[1] + 0.15 * dy / d)
        q = (q[0] - 0.3 * dx / d, q[1] - 0.3 * dy / d)
        c.arrow(p, q, color="muted" if dashed else "ink", width=0.7, dash="dashed" if dashed else "solid")
