"""F10, Chapter 9, fig:cotp-between. The chain of monos that kills the continuum hypothesis in the Cohen topos.

In the Cohen topos for B = P(P(N)), the constant sheaf of N maps by a mono into the constant sheaf of P(N), that one
into the constant sheaf of B, and that one by the generic map g into the power object P N-hat. Section 9.6 shows that
no epi runs from N-hat onto the image X of the second object, and none from X times N-hat onto the image of g. The
program records the external sizes as beth numbers, beth_0 < beth_1 < beth_2, checks that the chain is drawn from left to right
in the order of these sizes with boxes that do not overlap, and checks that the two missing epis go from a smaller
external size to a larger one.
"""

from mhb.figlib import FULL, figure

NODES = [("\\hat{\\mathbb{N}}", 0), ("\\widehat{P(\\mathbb{N})}", 1), ("\\hat{B}", 2), ("P\\hat{\\mathbb{N}}", None)]
XS = [0.6, 3.0, 5.4, 7.8]
HALF = 0.62
SIZES = [s for _, s in NODES if s is not None]
assert SIZES == sorted(SIZES) and len(set(SIZES)) == len(SIZES)
assert all(XS[i] + HALF < XS[i + 1] - HALF for i in range(len(XS) - 1))
NO_EPI = [(0, 1), (1, 2)]  # (source size, target size) of the two epis that do not exist
assert all(a < b for a, b in NO_EPI)
EXTERNAL = ["\\beth_0", "\\beth_1", "\\beth_2", ""]

ALT = ("Four rounded boxes in a row, joined by arrows with tails that mark monos: N hat, then the constant sheaf of "
       "P of N, then B hat, then the power object of N hat, the last arrow labelled g. Above the first three boxes "
       "are their external sizes beth 0, beth 1 and beth 2. Two dashed arrows below the row, each crossed out, say "
       "that there is no epi from N hat onto the second box and none from the second box onto the third.")


@figure("f10-cotp-between", size=(FULL * 0.9, 1.5), aspect="auto", alt=ALT)
def between(c):
    c.view(-0.2, 8.6, -1.2, 0.75)
    for (name, _), x, ext in zip(NODES, XS, EXTERNAL):
        c.rounded_rect(x - HALF, -0.3, x + HALF, 0.3, 0.12, color="ink", width=0.7)
        c.label((x, 0.0), name, pos="center", size="small")
        if ext:
            c.label((x, 0.3), ext, pos="above", size="scriptsize", color="muted")
    for i in range(3):
        a, b = XS[i] + HALF + 0.05, XS[i + 1] - HALF - 0.05
        c.arrow((a, 0.0), (b, 0.0), color="ink", label="g" if i == 2 else None, pos="above", at=0.5)
        c.segment((a, -0.07), (a, 0.07), color="ink", width=0.7)
    for i, j in NO_EPI:
        a, e = XS[i] + 0.12, XS[j] - 0.12
        ts = [k / 40 for k in range(41)]
        pts = [(a + (e - a) * t, -0.32 - 1.6 * t * (1 - t) * 0.6) for t in ts]
        c.path(pts, color="accent", dash="dashed", arrow="->")
        m = (a + e) / 2
        c.segment((m - 0.08, -0.72), (m + 0.08, -0.48), color="accent", width=1.2)
        c.text((m, -0.75), "no epi", pos="below", size="scriptsize", color="accent")
