"""T4, Chapter 7, fig:eccr-key-sizes.

Key sizes at equal security, from Table 2 of NIST SP 800-57 Part 1 Rev. 5 (barker2020). The horizontal axis is the
security level in bits, 80, 112, 128, 192 and 256. The vertical axis is the key size in bits on a logarithmic scale,
with ticks at the powers of 2 from 128 to 16384. One broken line joins the RSA moduli 1024, 2048, 3072, 7680 and
15360; the other joins the curve sizes 160, 224, 256, 384 and 512. Each point is labelled with its size.

The method: the program checks that each curve size is twice the security level, the cost of rho in about sqrt(n)
steps, and that the RSA sizes grow faster: their ratio to the curve sizes rises from 6.4 to 30.
"""

import math

from mhb.figlib import figure

SEC = [80, 112, 128, 192, 256]
RSA = [1024, 2048, 3072, 7680, 15360]
ECC = [160, 224, 256, 384, 512]
assert all(e == 2 * s for e, s in zip(ECC, SEC))
RATIO = [r / e for r, e in zip(RSA, ECC)]
assert RATIO[0] == 6.4 and RATIO[-1] == 30 and RATIO == sorted(RATIO)


def X(s):
    return (s - 64) / 24


def Y(b):
    return math.log2(b) - 7


ALT = ("A chart with the security level in bits across, 80, 112, 128, 192 and 256, and the key size in bits up, "
       "on a logarithmic scale from 128 to 16384. The upper broken line, RSA modulus, rises through 1024, 2048, "
       "3072, 7680 and 15360. The lower broken line, curve group, rises through 160, 224, 256, 384 and 512.")


@figure("t4-eccr-key-sizes", size=(4.6, 2.9), aspect=None, alt=ALT)
def key_sizes(c):
    c.view(-1.6, 9.6, -1.4, 7.9)
    c.segment((0, 0), (8.6, 0), color="muted", width=0.6)
    c.segment((0, 0), (0, 7.3), color="muted", width=0.6)
    for s in SEC:
        c.tick((X(s), 0), (0, 1))
        c.label((X(s), 0), str(s), pos="below", size="footnotesize")
    for k in range(8):
        c.tick((0, k), (1, 0))
        c.label((0, k), str(2 ** (k + 7)), pos="left", size="footnotesize")
        c.segment((0, k), (8.6, k), color="light", width=0.3)
    c.text((4.3, -1.05), "security level in bits", pos="center", size="footnotesize")
    for data, col, name, where in ((RSA, "accent", "RSA modulus", "above left"),
                                   (ECC, "ink", "curve group", "below right")):
        pts = [(X(s), Y(b)) for s, b in zip(SEC, data)]
        c.polyline(pts, color=col, width=0.9)
        for p, b in zip(pts, data):
            c.point(p, color=col, r=1.8)
            c.label(p, str(b), pos="left" if b == 160 else where, size="footnotesize", color=col)
        c.text((pts[-1][0] + 0.25, pts[-1][1]), name, pos="right", size="footnotesize", color=col)
