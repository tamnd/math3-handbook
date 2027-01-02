"""A17, Chapter 8, fig:mmon-proof. The steps of the proof of Loewner's theorem, with their sections.

Eight boxes in two columns. The left column holds the results on matrices: the operator Jensen inequality
(thm:mmon-jensen), the concavity of operator monotone functions with the function t/f(t) (thm:mmon-concave,
prop:mmon-transpose), Loewner's and Kraus's tests (thm:mmon-loewner-matrix, prop:mmon-kraus) and, at the bottom, the
Krein-Milman lemma and the selection of integrators (lem:mmon-extreme-hull, lem:mmon-selection). The right column
holds the set K: its compactness and smooth members (thm:mmon-compact, lem:mmon-smooth), the splitting
(lem:mmon-quotient), the extreme points (thm:mmon-extreme) and Loewner's theorem (thm:mmon-loewner). Each arrow means
"is used to prove"; the list USES below was read from the proofs of the chapter. The program checks that every box is
the end of a path from a box without incoming arrows to the last box, that no two arrows cross and that no arrow
passes through a box other than its two ends.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

W, H = 4.3, 0.78
XL, XR = 0.2, 5.7
ROWS = [4.5, 3.3, 2.1, 0.9]
BOX = {
    "jensen": (XL, ROWS[0], ["8.4 the operator Jensen inequality"]),
    "concave": (XL, ROWS[1], ["8.4 monotone gives concave;", r"$t/f(t)$ is monotone"]),
    "tests": (XL, ROWS[2], ["8.3 Loewner's test and Kraus's test"]),
    "hull": (XL, ROWS[3], [r"8.7 Krein and Milman in $\ell^2$;", "selection of integrators"]),
    "compact": (XR, ROWS[0], [r"8.5 $\mathcal{K}$ is compact;", "smooth members"]),
    "split": (XR, ROWS[1], [r"8.6 the splitting $f = (1 - k) + tk$"]),
    "extreme": (XR, ROWS[2], [r"8.6 the extreme points $g_\lambda$"]),
    "loewner": (XR, ROWS[3], ["8.7 Loewner's theorem"]),
}
USES = [("jensen", "concave"), ("concave", "compact"), ("concave", "split"), ("tests", "split"),
        ("compact", "split"), ("split", "extreme"), ("extreme", "loewner"), ("hull", "loewner"),
        ("compact", "loewner")]


def rect(k):
    x, y, _ = BOX[k]
    return x, y - H / 2, x + W, y + H / 2


def side(k, where, t=0.5):
    x0, y0, x1, y1 = rect(k)
    return {"right": (x1, y0 + t * (y1 - y0)), "left": (x0, y0 + t * (y1 - y0)),
            "bottom": (x0 + t * (x1 - x0), y0), "top": (x0 + t * (x1 - x0), y1)}[where]


GO = 11.0   # the x of the detour on the right
PATHS = {
    ("jensen", "concave"): [side("jensen", "bottom"), side("concave", "top")],
    ("concave", "compact"): [side("concave", "right", 0.75), side("compact", "left", 0.3)],
    ("concave", "split"): [side("concave", "right", 0.4), side("split", "left", 0.4)],
    ("tests", "split"): [side("tests", "right", 0.6), side("split", "left", 0.15)],
    ("compact", "split"): [side("compact", "bottom"), side("split", "top")],
    ("split", "extreme"): [side("split", "bottom"), side("extreme", "top")],
    ("extreme", "loewner"): [side("extreme", "bottom"), side("loewner", "top")],
    ("hull", "loewner"): [side("hull", "right"), side("loewner", "left")],
    ("compact", "loewner"): [side("compact", "right"), (GO, ROWS[0]), (GO, ROWS[3]), side("loewner", "right")],
}
assert set(PATHS) == set(USES)

# every box reaches Loewner's theorem
reach = {"loewner"}
for _ in BOX:
    reach |= {a for a, b in USES if b in reach}
assert reach == set(BOX)


def segs(pts):
    return list(zip(pts[:-1], pts[1:]))


def cross(p, q, r, s):
    p, q, r, s = map(np.asarray, (p, q, r, s))
    d = lambda a, b, c: np.sign((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))
    return d(p, q, r) * d(p, q, s) < 0 and d(r, s, p) * d(r, s, q) < 0


keys = list(PATHS)
for i, e in enumerate(keys):
    for g in keys[i + 1:]:
        for s1 in segs(PATHS[e]):
            for s2 in segs(PATHS[g]):
                assert not cross(*s1, *s2), (e, g)
for (a, b), pts in PATHS.items():
    for k in BOX:
        if k in (a, b):
            continue
        x0, y0, x1, y1 = rect(k)
        for p, q in segs(pts):
            for s in np.linspace(0, 1, 200):
                x, y = np.asarray(p) + s * (np.asarray(q) - np.asarray(p))
                assert not (x0 - 0.05 < x < x1 + 0.05 and y0 - 0.05 < y < y1 + 0.05), (a, b, k)

ALT = ("Eight boxes in two columns, joined by arrows. Left column, from the top: 8.4 the operator Jensen inequality; "
       "8.4 monotone gives concave, t/f(t) is monotone; 8.3 Loewner's test and Kraus's test; 8.7 Krein and Milman in "
       "l2, selection of integrators. Right column, from the top: 8.5 K is compact, smooth members; 8.6 the "
       "splitting f = (1 - k) + tk; 8.6 the extreme points g lambda; 8.7 Loewner's theorem, shaded. Arrows go from "
       "Jensen down to concave; from concave to the compactness and to the splitting; from the tests up to the "
       "splitting; down the right column from the compactness to the splitting, to the extreme points and to "
       "Loewner's theorem; from Krein and Milman across to Loewner's theorem; and from the compactness along the "
       "right edge down to Loewner's theorem.")


@figure("a17-mmon-proof", size=(FULL, 2.6), alt=ALT)
def proof(c):
    c.view(0, GO + 0.2, 0.3, 5.1)
    for k, (x, y, lines) in BOX.items():
        x0, y0, x1, y1 = rect(k)
        last = k == "loewner"
        c.rounded_rect(x0, y0, x1, y1, 0.15, color="accent" if last else "ink", width=0.6,
                       fill=tint("accent", 0.88) if last else "white")
        for i, words in enumerate(lines):
            c.text((x + W / 2, y + 0.17 * (len(lines) - 1) - 0.34 * i), words, size="footnotesize")
    for (a, b), pts in PATHS.items():
        c.path(pts, color="ink", width=0.6, arrow="->")
