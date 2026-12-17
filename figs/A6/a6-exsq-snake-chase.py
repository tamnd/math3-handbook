"""A6, Chapter 2, fig:exsq-snake-chase. The construction of the connecting map delta of the snake lemma.

The rows A -> B -> C -> 0 and 0 -> A' -> B' -> C', the vertical maps a, b, c, the kernel of c on top and the cokernel
of a below. Step 1: take z in ker c. Step 2: choose b in B with g(b) = z, since g is onto. Step 3: g'(b(b)) = c(g b)
= c(z) = 0, so b(b) = f'(a') for one a' in A', since the bottom row is exact at B' and f' is injective. Step 4: delta(z)
is the class of a' in coker a. The program checks the four steps on the example of the text: multiplication by 2 on
0 -> Z -> Z -> Z/4 -> 0 with f = 4, where z = 2 gives b = 2, b(b) = 4 = f'(1) and delta(2) = 1 in Z/2.
"""

from mhb.figlib import FULL, figure

# the example: f = f' = 4, g = g' = reduction mod 4, a = b = c = 2
z = 2
assert (2 * z) % 4 == 0                  # step 1: z is in ker c
bb = z                                   # step 2: g(bb) = z
assert bb % 4 == z
img = 2 * bb                             # step 3: b(bb) lies in ker g' = 4Z
assert img % 4 == 0
ap = img // 4                            # a' with f'(a') = b(bb)
assert 4 * ap == img and ap % 2 == 1     # step 4: delta(z) = class of a' in Z/2, not 0

ALT = ("Two rows: A, B, C, 0 on top and 0, A prime, B prime, C prime below, with downward arrows a, b, c. Above C is "
       "ker c, and below A prime is coker a. Coloured elements and numbered circles mark the chase: 1, z in ker c, "
       "goes into C; 2, a dashed arrow lifts z back to b in B; 3, b goes down to b(b) in B prime, which goes to 0 in "
       "C prime, and a dashed arrow comes back from b(b) to a prime in A prime; 4, a prime goes down to its class "
       "delta of z in coker a.")

X = (0.0, 1.8, 3.6)
YK, YT, YBOT, YC = 2.6, 1.7, 0.6, -0.3
H = 0.3


def step(c, p, n):
    c.circle(p, 0.13, color="accent", width=0.6)
    c.label(p, str(n), pos="center", color="accent", size="scriptsize")


@figure("a6-exsq-snake-chase", size=(FULL, 2.4), alt=ALT)
def snake_chase(c):
    for x, n in zip(X, ("A", "B", "C")):
        c.label((x, YT), n, pos="center")
    for x, n in zip(X, ("A'", "B'", "C'")):
        c.label((x, YBOT), n, pos="center")
    c.label((X[2], YK), r"\ker c \ni z", pos="center", color="accent")
    c.label((X[0], YC), r"\operatorname{coker} a", pos="center")
    c.label((X[2] + 1.0, YT), "0", pos="center")
    c.label((X[0] - 1.0, YBOT), "0", pos="center")
    c.arrow((X[2] + H, YT), (X[2] + 1.0 - 0.15, YT), color="muted", width=0.6)
    c.arrow((X[0] - 1.0 + 0.15, YBOT), (X[0] - H, YBOT), color="muted", width=0.6)
    c.arrow((X[0] + H, YT), (X[1] - H, YT), color="muted", width=0.6, label="f", pos="below", at=0.5)
    c.arrow((X[1] + H, YT), (X[2] - H, YT), color="ink", width=0.6, label="g", pos="below", at=0.5)
    c.arrow((X[0] + H, YBOT), (X[1] - H, YBOT), color="ink", width=0.6, label="f'", pos="above", at=0.5)
    c.arrow((X[1] + H, YBOT), (X[2] - H, YBOT), color="ink", width=0.6, label="g'", pos="above", at=0.5)
    for x, m in zip(X, "abc"):
        c.arrow((x, YT - 0.2), (x, YBOT + 0.2), color="ink" if m != "a" else "muted", width=0.6, label=m,
                pos="left", at=0.5)
    c.arrow((X[2], YK - 0.2), (X[2], YT + 0.2), color="accent", width=0.6)
    c.arrow((X[0], YBOT - 0.2), (X[0], YC + 0.2), color="accent", width=0.6)
    # the elements
    c.label((X[2] + 0.15, YT + 0.3), "z", pos="right", color="accent", size="footnotesize")
    c.label((X[1] - 0.15, YT + 0.3), "b", pos="left", color="accent", size="footnotesize")
    c.label((X[1] + 0.1, YBOT - 0.3), "b(b)", pos="right", color="accent", size="footnotesize")
    c.label((X[2], YBOT - 0.35), "g'(b(b)) = 0", pos="center", color="accent", size="footnotesize")
    c.label((X[0] + 0.1, YBOT - 0.3), "a'", pos="right", color="accent", size="footnotesize")
    c.label((X[0] + 0.85, YC), r"\delta(z) = [a']", pos="right", color="accent", size="footnotesize")
    # the lifts, dashed and against the arrows
    c.path([(X[2] - 0.25, YT + 0.15), (2.7, YT + 0.5), (X[1] + 0.25, YT + 0.15)], color="accent", width=0.7,
           dash="dashed", arrow="->", smooth=True)
    c.path([(X[1] - 0.25, YBOT - 0.15), (0.9, YBOT - 0.5), (X[0] + 0.45, YBOT - 0.2)], color="accent",
           width=0.7, dash="dashed", arrow="->", smooth=True)
    step(c, (X[2] - 0.35, (YK + YT) / 2), 1)
    step(c, (2.7, YT + 0.75), 2)
    step(c, (X[1] + 0.4, (YT + YBOT) / 2), 3)
    step(c, (X[0] - 0.4, (YBOT + YC) / 2), 4)
