"""N16, Chapter 12, fig:flr-definitions. The four statements of the theorem on amenable groups as a circle of four
steps, with the tool of each step. A drawing without data. The program asserts that the arrows make one circle and
that no two boxes meet.
"""

from mhb.figlib import FULL, figure, tint

# number: (center x, center y, first line, second line)
BOX = {
    1: (2.6, 4.2, "1 Følner sequence", r"$|gF_n \triangle F_n| / |F_n| \to 0$"),
    3: (11.4, 4.2, "3 Invariant mean", r"$m(L_s\varphi) = m(\varphi)$"),
    4: (11.4, 0.8, "4 Reiter's condition", r"$\|s \cdot p - p\|_1 \le \varepsilon$ for $s \in K$"),
    2: (2.6, 0.8, "2 Finite sets", r"$|sF \triangle F| \le \varepsilon |F|$ for $s \in K$"),
}
W, H = 2.6, 0.8
STEP = {1: 3, 3: 4, 4: 2, 2: 1}
seen, k = [], 1
for _ in range(4):
    seen.append(k)
    k = STEP[k]
assert k == 1 and sorted(seen) == [1, 2, 3, 4]
KEYS = list(BOX)
for i, a in enumerate(KEYS):
    for b in KEYS[i + 1:]:
        assert abs(BOX[a][0] - BOX[b][0]) > 2 * W or abs(BOX[a][1] - BOX[b][1]) > 2 * H

ALT = ("Four boxes at the corners of a rectangle. An arrow from the Følner sequence to the invariant mean has the "
       "label Banach limit. An arrow from the mean to Reiter's condition has the label separation. An arrow from "
       "there to the finite sets has the label: the sets where p is larger than t. An arrow from the finite sets "
       "back to the Følner sequence has the label larger and larger K.")


@figure("n16-flr-definitions", size=(FULL * 0.95, 2.1), aspect="auto", alt=ALT)
def definitions(s):
    for n, (x, y, first, second) in BOX.items():
        s.rounded_rect(x - W, y - H, x + W, y + H, 0.2, width=0.7, color="accent" if n == 1 else "ink",
                       fill=tint("accent", 0.86) if n == 1 else "white")
        s.text((x, y + 0.36), first, size="footnotesize")
        s.text((x, y - 0.34), second, size="scriptsize")
    g = 0.12
    s.arrow((2.6 + W + g, 4.2), (11.4 - W - g, 4.2), width=0.8)
    s.text((7.0, 4.32), "Banach limit", pos="above", size="scriptsize")
    s.arrow((11.4, 4.2 - H - g), (11.4, 0.8 + H + g), width=0.8)
    s.text((11.55, 2.5), "separation", pos="right", size="scriptsize")
    s.arrow((11.4 - W - g, 0.8), (2.6 + W + g, 0.8), width=0.8)
    s.text((7.0, 0.92), r"the sets $\{p > t\}$", pos="above", size="scriptsize")
    s.arrow((2.6, 0.8 + H + g), (2.6, 4.2 - H - g), width=0.8)
    s.text((2.75, 2.5), "larger and larger $K$", pos="right", size="scriptsize")
