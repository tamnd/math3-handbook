"""N7, Chapter 9, fig:fred-weak-norm. The unit vectors e_n of l^2 and their images under D = diag(1/n).

e_n tends weakly to 0, since <e_n, y> = y_n tends to 0 for each y in l^2, and ||e_n|| = 1. The diagonal operator D
with the entries 1/n is compact, and D e_n = e_n / n tends to 0 in norm. The left panel draws e_2, e_5 and e_10 as
single bars on the places 1 to 12, the right panel draws D e_2, D e_5 and D e_10 in the same colours, and grey dots
at the heights ||D e_n|| = 1/n. The program checks these values.
"""

from mhb.figlib import FULL, figure

NS = (2, 5, 10)
KMAX = 12


def e(n):
    return [1.0 if k == n else 0.0 for k in range(1, KMAX + 1)]


def diag(x):
    return [t / k for k, t in enumerate(x, start=1)]


for n in range(1, KMAX + 1):
    assert abs(sum(t * t for t in e(n)) - 1) < 1e-15
    assert abs(sum(t * t for t in diag(e(n))) ** 0.5 - 1 / n) < 1e-15

ALT = ("Two panels over the places k = 1 to 12. Left: three bars of height 1 at the places 2, 5 and 10, for the unit "
       "vectors e_2, e_5 and e_10. Right: the images under D, bars at the same places with the heights 1/2, 1/5 and "
       "1/10, in the same colours, and grey dots at the heights 1/n for n = 1 to 12, the norms of D e_n, which fall "
       "to 0.")


def frame(c):
    c.axes(0, KMAX + 0.8, 0, 1.2, xlabel="k", ylabel="", xticks=[1, 4, 8, 12], yticks=[0.5, 1], over=0.3, zero="")


@figure("n7-fred-weak-norm", size=(FULL, 2.0), panels=2, share=True, aspect="auto", alt=ALT)
def weak_norm(left, right):
    frame(left)
    frame(right)
    for n in range(1, KMAX + 1):
        right.point((n, 1 / n), r=1.2, color="muted")
    for i, n in enumerate(NS):
        col = f"series{i + 1}"
        for c, h, lab in ((left, 1.0, f"e_{{{n}}}"), (right, 1 / n, f"D e_{{{n}}}")):
            c.segment((n, 0), (n, h), color=col, width=2.4)
            c.label((n, h), lab, pos="above", size="scriptsize", color=col, gap=2)
    left.caption = r"$\lVert e_n \rVert = 1$, and $e_n \rightharpoonup 0$"
    right.caption = r"$\lVert D e_n \rVert = 1/n \to 0$"
