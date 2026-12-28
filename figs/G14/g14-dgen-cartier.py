"""G14, Chapter 11, fig:dgen-cartier. The differential of k[z] in characteristic 3."""

from mhb.figlib import FULL, figure

P, TOP = 3, 9
ARROWS = [m for m in range(1, TOP + 1) if m % P]
KERNEL = [m for m in range(TOP + 1) if m not in ARROWS]                    # z^m with d(z^m) = 0
COKERNEL = [m for m in range(TOP) if m + 1 not in ARROWS]                   # z^m dz that is not hit
assert KERNEL == [0, 3, 6, 9] and COKERNEL == [2, 5, 8]
assert COKERNEL == [P * j + P - 1 for j in range(3)]

ALT = ("Two rows of dots. The upper row has the functions 1, z, ..., z^9, the lower row the forms dz, z dz, ..., z^8 dz, with "
       "z^(m-1) dz below z^m. Arrows go down from z^m for m = 1, 2, 4, 5, 7 and 8. The number at an arrow is m modulo 3. "
       "The dots of 1, z^3, z^6 and z^9 above and of z^2 dz, z^5 dz and z^8 dz below are filled and have no arrow.")


def power(m):
    return "1" if m == 0 else "z" if m == 1 else f"z^{m}"


@figure("g14-dgen-cartier", size=(FULL, 1.75), alt=ALT)
def cartier(c):
    for m in range(TOP + 1):
        c.point((m, 1.25), color="series1" if m in KERNEL else "muted", r=3.4, hollow=m not in KERNEL)
        c.label((m, 1.68), power(m), pos="center", size="footnotesize")
        if m:
            bad = m - 1 in COKERNEL
            c.point((m, 0), color="series1" if bad else "muted", r=3.4, hollow=not bad)
            c.label((m, -0.43), ("" if m == 1 else power(m - 1) + r"\,") + "dz", pos="center", size="footnotesize")
        if m in ARROWS:
            c.arrow((m, 1.08), (m, 0.17), color="ink", width=0.9)
            c.label((m + 0.06, 0.63), str(m % P), pos="right", size="scriptsize")
    c.text((-0.55, 1.25), "functions", pos="left", size="footnotesize")
    c.text((-0.55, 0), "forms", pos="left", size="footnotesize")
