"""A6, Chapter 2, fig:exsq-snake-example. The snake lemma for multiplication by 2 on 0 -> Z -> Z -> Z/4 -> 0.

Both rows are 0 -> Z -> Z -> Z/4 -> 0, with f = multiplication by 4 and g = reduction modulo 4, and the three vertical
maps are multiplication by 2. The kernels are 0, 0 and {0, 2}; the cokernels are Z/2, Z/2 and Z/4 / 2(Z/4), each of
order 2. The program computes them on Z/4 and on windows of Z, and the maps between them: delta(2) = 1, the map
coker a -> coker b induced by 4 is 0, and coker b -> coker c is an isomorphism. So the six terms read
0 -> 0 -> Z/2 -> Z/2 -> Z/2 -> Z/2 -> 0, exact at each place.
"""

from mhb.figlib import FULL, figure

N = 4
KER_C = [x for x in range(N) if (2 * x) % N == 0]
assert KER_C == [0, 2]
IM_C = sorted({(2 * x) % N for x in range(N)})
assert IM_C == [0, 2] and N // len(IM_C) == 2              # coker c has order 2
# coker a = coker b = Z / 2Z; the kernels of a and b on Z are 0
assert all(2 * n != 0 for n in range(-50, 51) if n != 0)
# delta(2): lift 2 to b = 2 in Z, b(b) = 4 = f'(1), class of 1 in Z/2
lift = 2
a_prime = (2 * lift) // 4
assert 4 * a_prime == 2 * lift and a_prime % 2 == 1
delta = {0: 0, 2: a_prime % 2}
assert sorted(delta.values()) == [0, 1]                     # delta is an isomorphism Z/2 -> Z/2
coker_ab = {r: (4 * r) % 2 for r in (0, 1)}                  # induced by f' = 4
assert set(coker_ab.values()) == {0}
coker_bc = {r: r % 2 for r in (0, 1)}                        # Z/2Z -> (Z/4)/(2): 1 -> class of 1
assert sorted(coker_bc.values()) == [0, 1]

ALT = ("The diagram of the snake lemma with numbers. Both middle rows read 0, Z, Z, Z/4, 0, with the maps 4 and "
       "mod 4, and the three downward arrows are labelled 2. The top row of kernels is 0, 0 and {0, 2}. The bottom "
       "row of cokernels is Z/2, Z/2, Z/2, with the arrow from the first to the second labelled 0 and the arrow "
       "from the second to the third labelled isomorphic. A snake arrow delta, marked 2 goes to 1, runs from {0, 2} "
       "to the first Z/2.")

X = (0.0, 1.9, 3.8)
Y = {"ker": 3.0, "top": 2.0, "bot": 1.0, "coker": 0.0}
KER = ("0", "0", r"\{0, 2\}")
COKER = (r"\mathbb{Z}/2", r"\mathbb{Z}/2", r"\mathbb{Z}/2")
H = 0.32


def harrow(c, x0, x1, y, label=None, color="ink", h0=H, h1=H, pos="above"):
    c.arrow((x0 + h0, y), (x1 - h1, y), color=color, width=0.6, label=label, pos=pos, at=0.5)


@figure("a6-exsq-snake-example", size=(FULL, 2.6), alt=ALT)
def snake_example(c):
    for row in ("top", "bot"):
        for x, n in zip(X, (r"\mathbb{Z}", r"\mathbb{Z}", r"\mathbb{Z}/4")):
            c.label((x, Y[row]), n, pos="center")
        c.label((X[0] - 1.1, Y[row]), "0", pos="center")
        c.label((X[2] + 1.1, Y[row]), "0", pos="center")
        harrow(c, X[0] - 1.1, X[0], Y[row], h0=0.15, h1=0.25)
        harrow(c, X[2], X[2] + 1.1, Y[row], h0=0.4, h1=0.15)
        harrow(c, X[0], X[1], Y[row], "4", h0=0.25, h1=0.25)
        harrow(c, X[1], X[2], Y[row], r"\operatorname{mod}\, 4", h0=0.25, h1=0.4)
    for x in X:
        c.arrow((x, Y["top"] - 0.2), (x, Y["bot"] + 0.2), width=0.6, label="2", pos="right", at=0.5)
        c.arrow((x, Y["ker"] - 0.2), (x, Y["top"] + 0.2), color="muted", width=0.6)
        c.arrow((x, Y["bot"] - 0.2), (x, Y["coker"] + 0.2), color="muted", width=0.6)
    for x, n in zip(X, KER):
        c.label((x, Y["ker"]), n, pos="center", color="accent")
    for x, n in zip(X, COKER):
        c.label((x, Y["coker"]), n, pos="center", color="accent")
    harrow(c, X[0], X[1], Y["ker"], color="accent", h0=0.2, h1=0.2)
    harrow(c, X[1], X[2], Y["ker"], color="accent", h0=0.2, h1=0.5)
    harrow(c, X[0], X[1], Y["coker"], "0", color="accent", h0=0.4, h1=0.4)
    harrow(c, X[1], X[2], Y["coker"], r"\cong", color="accent", h0=0.4, h1=0.4)
    snake = [(X[2] + 0.55, Y["ker"]), (X[2] + 1.6, 2.75), (X[2] + 1.55, 1.78), (X[1], 1.74), (X[0] - 1.6, 1.7),
             (X[0] - 1.65, 0.3), (X[0] - 0.5, Y["coker"])]
    c.path(snake, color="accent", width=1.0, arrow="->", smooth=True)
    c.label((X[2] + 1.62, 2.2), r"\delta: 2 \mapsto 1", pos="right", color="accent", size="footnotesize")
