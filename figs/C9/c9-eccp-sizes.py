"""C9, Chapter 7, fig:eccp-sizes. Key sizes of RSA and of curves for the same security strength.

The numbers are copied from Table 2 of NIST SP 800-57 Part 1, Revision 5 (2020): for the strengths 80, 112, 128, 192
and 256 bits the table gives RSA moduli of k = 1024, 2048, 3072, 7680 and 15360 bits, and orders of curve groups of
f = 160-223, 224-255, 256-383, 384-511 and 512 or more bits. The program draws both on a logarithmic scale, the
curve sizes as ranges from their lower ends. It asserts that the lower end of each curve range is twice the strength.
"""

import math

from mhb.figlib import figure, style, tint

STRENGTH = [80, 112, 128, 192, 256]
RSA = [1024, 2048, 3072, 7680, 15360]
ECC = [(160, 223), (224, 255), (256, 383), (384, 511), (512, None)]
assert all(lo == 2 * s for s, (lo, _) in zip(STRENGTH, ECC))
assert len(STRENGTH) == len(RSA) == len(ECC) == 5

ALT = ("Two rows of points over the five security strengths 80, 112, 128, 192 and 256 bits, on a logarithmic scale "
       "of key size. The RSA modulus grows from 1024 to 2048, 3072, 7680 and 15360 bits. The size of a curve group "
       "grows from 160 to 224, 256, 384 and 512 bits, twice the strength, and a short bar at each of these points shows the range of sizes with this strength. At 128 bits the two sizes are 3072 and "
       "256 bits. Source: NIST SP 800-57 Part 1, Revision 5, Table 2.")


def Y(v):
    return math.log2(v)


@figure("c9-eccp-sizes", size=(4.4, 2.8), aspect="auto", alt=ALT)
def sizes(c):
    c.view(-1.3, 5.3, 5.3, 15.4)
    c.segment((-0.4, 6.6), (4.6, 6.6), width=style.AXIS)
    c.segment((-0.4, 6.6), (-0.4, 14.6), width=style.AXIS)
    for e in (7, 8, 9, 10, 11, 12, 13, 14):
        c.segment((-0.48, e), (-0.4, e), width=style.AXIS)
        c.label((-0.4, e), str(2 ** e), pos="left", size="scriptsize", gap=3)
    for i, s in enumerate(STRENGTH):
        c.label((i, 6.6), str(s), pos="below", size="scriptsize", gap=3)
    c.label((2.1, 5.55), "security strength in bits", size="scriptsize", pos="center", math=False)
    c.label((-0.4, 14.95), "key size in bits", size="scriptsize", pos="center", math=False)
    c.polyline([(i, Y(v)) for i, v in enumerate(RSA)], color="ink", width=style.CTRL)
    c.polyline([(i, Y(lo)) for i, (lo, _) in enumerate(ECC)], color="accent", width=style.CTRL)
    for i, (v, (lo, hi)) in enumerate(zip(RSA, ECC)):
        c.point((i, Y(v)), color="ink", r=1.6)
        c.label((i, Y(v)), str(v), pos="above left", size="scriptsize", gap=2)
        top = Y(hi) if hi else Y(lo) + 0.35
        c.segment((i, Y(lo)), (i, top), color=tint("accent", 0.4), width=2.2)
        c.point((i, Y(lo)), color="accent", r=1.6)
        c.label((i, Y(lo)), str(lo), pos="below right", size="scriptsize", gap=2)
    c.label((4.15, Y(15360)), "RSA", pos="right", size="scriptsize", math=False)
    c.label((4.15, Y(512)), "curve", pos="right", size="scriptsize", math=False)
