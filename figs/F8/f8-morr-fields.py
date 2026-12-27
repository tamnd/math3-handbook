"""F8, Chapter 10, fig:morr-fields. The steps of the proof that an infinite field with a rank is algebraically closed.

The program checks that the arrows go down or to the right, that they have no cycle, that each box is used for the last
one, and, for the fields with 7 and 9 elements, that x -> x^p - x has a kernel of p elements.
"""

from mhb.figlib import FULL, figure, tint

BOX = {  # name: (x, y, lines, enters the rank)
    "add": (0.0, 3, ["$(K, +)$ is connected"], True),
    "mul": (4.0, 3, [r"$K^\times$ is connected"], True),
    "as": (0.0, 2, [r"$x \mapsto x^p - x$ is onto"], True),
    "pow": (4.0, 2, [r"$x \mapsto x^n$ is onto"], True),
    "cp": (0.0, 1, ["no Galois extension", "of degree $p$"], False),
    "cq": (4.0, 1, ["no Galois extension", r"of prime degree $q \neq p$"], False),
    "end": (2.0, 0, ["$K$ is algebraically closed"], False),
}
EDGE = [("add", "mul"), ("add", "as"), ("mul", "pow"), ("as", "cp"), ("pow", "cq"), ("cp", "end"), ("cq", "end")]
for s, t in EDGE:
    assert BOX[t][1] < BOX[s][1] or (BOX[t][1] == BOX[s][1] and BOX[t][0] > BOX[s][0])
reach = {"end"}
for _ in BOX:
    reach |= {s for s, t in EDGE if t in reach}
assert reach == set(BOX)
assert sum(1 for x in range(7) if (x ** 7 - x) % 7 == 0) == 7


def cube_minus(z):  # F_9 = F_3[i]
    a, b = z
    re, im = a ** 3 - 3 * a * b * b, 3 * a * a * b - b ** 3
    return ((re - a) % 3, (im - b) % 3)


assert sum(1 for a in range(3) for b in range(3) if cube_minus((a, b)) == (0, 0)) == 3

ALT = ("A chart of seven boxes. The additive group is connected, with an arrow to the multiplicative group is "
       "connected. From these go arrows down to the two maps x to x^p - x and x to x^n, which are onto, then to no "
       "Galois extension of degree p and of prime degree q other than p, and then to one box: K is algebraically "
       "closed.")

W, H, DY = 3.0, 0.3, 1.0


@figure("f8-morr-fields", size=(FULL * 0.95, 3.0), alt=ALT)
def fields(c):
    for x, y, lines, rank in BOX.values():
        c.rounded_rect(x, y * DY - H, x + W, y * DY + H, 0.1, fill=tint("accent", 0.85) if rank else "white",
                       color="accent" if rank else "ink", width=0.8)
        for k, t in enumerate(lines):
            c.text((x + W / 2, y * DY + 0.13 * (len(lines) - 1) - 0.26 * k), t, size="footnotesize")
    for s, t in EDGE:
        (xs, ys, *_), (xt, yt, *_) = BOX[s], BOX[t]
        if ys == yt:
            c.arrow((xs + W, ys * DY), (xt, yt * DY), width=0.8)
            c.text((xs + W + 0.5, ys * DY), "degree 1", pos="above", size="scriptsize", gap=3)
        elif t == "end":
            d = -0.6 if xs < xt else 0.6
            c.arrow((xs + W / 2, ys * DY - H), (xt + W / 2 + d, yt * DY + H), width=0.8)
        else:
            c.arrow((xs + W / 2, ys * DY - H), (xt + W / 2, yt * DY + H), width=0.8)
