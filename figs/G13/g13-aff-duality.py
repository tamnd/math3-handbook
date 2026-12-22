"""G13, Chapter 2, fig:aff-duality. A square of rings and the square of their spectra with all arrows reversed.

The rings are Z, Z[i], F_5 and Z[i]/5 = F_5 x F_5. The program checks that 2 and 3 are the zeros of x^2 + 1 modulo 5.
"""

from mhb.figlib import FULL, figure

assert [r for r in range(5) if (r * r + 1) % 5 == 0] == [2, 3]
W, H = 2.7, 1.7
AT = {"Z": (0, H), "Zi": (W, H), "F5": (0, 0), "B": (W, 0)}
RING = {"Z": r"\mathbb{Z}", "Zi": r"\mathbb{Z}[i]", "F5": r"\mathbb{F}_5", "B": r"\mathbb{F}_5 \times \mathbb{F}_5"}
HALFW = {"Z": 0.25, "Zi": 0.45, "F5": 0.3, "B": 0.75}
HALFS = {"Z": 0.65, "Zi": 0.8, "F5": 0.65, "B": 1.15}
ARROWS = [("Z", "Zi"), ("Z", "F5"), ("Zi", "B"), ("F5", "B")]

ALT = ("Two squares. Left, four rings: Z at the top left, Z[i] at the top right, F_5 at the bottom left and F_5 x F_5 at the "
       "bottom right, with arrows from left to right and from top to bottom. Right, the spectra of the four rings at the "
       "same corners, with every arrow reversed, from right to left and from bottom to top.")


def ends(p, q, half):
    (x, y), (u, v) = AT[p], AT[q]
    if y == v:
        return (x + half[p], y), (u - half[q], y)
    return (x, y - 0.3), (x, v + 0.3)


@figure("g13-aff-duality", size=(FULL, 1.75), panels=2, alt=ALT)
def duality(a, b):
    for c, half, spec in ((a, HALFW, False), (b, HALFS, True)):
        for n, at in AT.items():
            c.label(at, r"\operatorname{Spec}" + (f"({RING[n]})" if n == "B" else RING[n]) if spec else RING[n],
                    pos="center", size="small", color="accent" if spec else "ink")
        for p, q in ARROWS:
            s, t = ends(p, q, half)
            c.arrow(*((t, s) if spec else (s, t)), width=0.8)
