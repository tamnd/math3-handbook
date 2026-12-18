"""A5, Chapter 8, fig:kumm-opening. Cardano's formula for x^3 - 15x - 4.

Left: the graph of f = x^3 - 15x - 4, with its three real roots -2 - sqrt 3, -2 + sqrt 3 and 4. Right: the cube roots
of 2 + 11i and of 2 - 11i. With u = 2 + i, the cube roots of 2 + 11i are u, omega u and omega^2 u, and those of
2 - 11i are their conjugates. Cardano pairs each cube root with the one whose product with it is -p/3 = 5, which is
its conjugate, and the sum of a pair is twice its real part. The program checks u^3 = 2 + 11i, the products and that
the three sums are the three roots.
"""

import cmath
import math

from mhb.figlib import FULL, figure

U = 2 + 1j
W = cmath.exp(2j * math.pi / 3)
assert abs(U ** 3 - (2 + 11j)) < 1e-12
CUBE = [U, W * U, W * W * U]
ROOTS = [4, -2 - math.sqrt(3), -2 + math.sqrt(3)]
for z, r in zip(CUBE, ROOTS):
    assert abs(z * z.conjugate() - 5) < 1e-12           # uv = -p/3 = 5 with v = conj(u)
    assert abs((z + z.conjugate()) - r) < 1e-12           # the sum of the pair is a root
    assert abs(r ** 3 - 15 * r - 4) < 1e-9


def f(x):
    return x ** 3 - 15 * x - 4


NAMES = [r"u", r"\omega u", r"\omega^2 u"]
CONJ = [r"\bar u", r"\overline{\omega u}", r"\overline{\omega^2 u}"]
POS = ["right", "above left", "below left"]
CPOS = ["right", "below left", "above left"]

ALT = ("Two panels. Left: the graph of x cubed minus 15 x minus 4, an S-shaped curve that crosses the x-axis three "
       "times, at about minus 3.73, minus 0.27 and 4. Right: the complex plane with a dashed circle of radius root 5. "
       "Three filled dots u = 2 + i, omega u and omega squared u form an equilateral triangle; three hollow dots "
       "are their mirror images in the real axis. A dashed vertical line joins each dot to its mirror image.")


@figure("a5-kumm-opening", size=(FULL, 2.5), panels=2, share=False, ratios=(1.15, 1), alt=ALT)
def opening(a, b):
    a.axes(-4.6, 4.8, -3.2, 3.6, xlabel="x", ylabel="y", xticks=(-2, 2), yticks=(), zero="")
    a.function(lambda x: f(x) / 10, -4.4, 4.62, n=300, ymax=3.6)
    for r in ROOTS:
        a.point((r, 0), color="accent", r=2.2)
    # Ticks at -4, 0 and 4 would sit under the roots and the curve; label the root 4 where the curve leaves room.
    a.label((4, 0), "4", pos="above left", size="footnotesize")
    a.label((1.4, -2.9), r"y = (x^3 - 15x - 4)/10", pos="right", size="footnotesize")
    a.caption = r"three real roots"

    b.axes(-2.7, 2.7, -2.6, 3.1, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(),
           zero="")
    b.circle((0, 0), math.sqrt(5), color="muted", width=0.5, dash="dashed")
    for z, nm, cn, p, q in zip(CUBE, NAMES, CONJ, POS, CPOS):
        b.helper((z.real, z.imag), (z.real, -z.imag))
        b.point((z.real, z.imag), nm, pos=p, color="accent", r=2.4, lcolor="ink", size="footnotesize")
        b.point((z.real, -z.imag), cn, pos=q, color="accent", hollow=True, r=2.4, lcolor="ink",
                size="footnotesize")
    b.caption = r"cube roots of $2 \pm 11i$"
