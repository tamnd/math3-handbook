"""F7, Chapter 13, fig:tstr-werner. The two directions of Werner's theorem, as two interleaved ladders.

Part 1 of thm:tstr-werner gives a set model of CIC_{n+1} in ZFC_n (Theorem 16 of Werner's paper), and Werner's remark
after Theorem 19 and the anticipated Theorem 20 an encoding of ZFC_n in CIC_{n+2}. CIC_m has the m universes Type_1 to
Type_m of Werner's numbering. The conclusion of the paper draws the same two ladders. The program places each theory
at a height that respects both: CIC_m at 2(m - 1) and ZFC_n at 2n + 1, so each model arrow goes down from ZFC_n to
CIC_{n+1} and each encoding arrow goes down from CIC_{n+2} to ZFC_n. It checks both facts for every arrow drawn.
"""

from mhb.figlib import FULL, figure

ZFC = [0, 1, 2]
CIC = [1, 2, 3, 4]
MODELS = [(n, n + 1) for n in ZFC if n + 1 in CIC]        # ZFC_n gives a model of CIC_{n+1}
CODES = [(m, m - 2) for m in CIC if m - 2 in ZFC]         # CIC_m encodes ZFC_{m-2}


def hz(n):
    return 2 * n + 1


def hc(m):
    return 2 * (m - 1)


assert all(hz(n) > hc(m) for n, m in MODELS) and all(hc(m) > hz(n) for m, n in CODES)
assert MODELS == [(0, 1), (1, 2), (2, 3)] and CODES == [(2, 0), (3, 1), (4, 2)]

H = 2.6
U = 0.29
Y0 = 0.6
XL, XR = 1.1, 4.2
BW = 0.75
ALT = ("Two columns of boxes. Left, ZFC with 0, 1 and 2 inaccessibles; right, CIC 1 to CIC 4, with 1 to 4 "
       "universes. The boxes alternate in height: CIC 1, ZFC 0, CIC 2, ZFC 1, CIC 3, ZFC 2, CIC 4. Solid "
       "arrows go from each ZFC n down to CIC n + 1, marked set model. Dashed arrows go from each CIC n + 2 down to "
       "ZFC n, marked encoding.")


def y(h):
    return Y0 + U * h


@figure("f7-tstr-werner", size=(FULL, H), alt=ALT)
def werner(c):
    c.view(0, FULL, 0, H)
    for n in ZFC:
        c.rounded_rect(XL - BW / 2, y(hz(n)) - 0.12, XL + BW / 2, y(hz(n)) + 0.12, 0.05, color="ink", width=0.5)
        c.label((XL, y(hz(n))), rf"\mathsf{{ZFC}}_{n}", pos="center", size="scriptsize")
    for m in CIC:
        c.rounded_rect(XR - BW / 2, y(hc(m)) - 0.12, XR + BW / 2, y(hc(m)) + 0.12, 0.05, color="ink", width=0.5)
        c.label((XR, y(hc(m))), rf"\mathrm{{CIC}}_{m}", pos="center", size="scriptsize")
    for n, m in MODELS:
        c.arrow((XL + BW / 2 + 0.03, y(hz(n))), (XR - BW / 2 - 0.03, y(hc(m))), color="series1", width=0.6)
    for m, n in CODES:
        c.arrow((XR - BW / 2 - 0.03, y(hc(m))), (XL + BW / 2 + 0.03, y(hz(n))), color="series2", width=0.6,
                dash="dashed")
    c.segment((1.2, 0.15), (1.6, 0.15), color="series1", width=0.6)
    c.text((1.65, 0.15), "set model", pos="right", size="scriptsize", color="series1")
    c.segment((3.0, 0.15), (3.4, 0.15), color="series2", width=0.6, dash="dashed")
    c.text((3.45, 0.15), "encoding", pos="right", size="scriptsize", color="series2")
