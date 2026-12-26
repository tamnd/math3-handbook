"""F9, Chapter 8, fig:east-singular. The value at aleph_omega for growing values and for constant values below it."""

from mhb.figlib import FULL, figure

N, SHOWN = 14, 7
LEFT = [("fin", n + 2) for n in range(N)]           # 2^aleph_n = aleph_(n+2)
RIGHT = [("inf", 5)] * N                            # 2^aleph_n = aleph_(omega+5)


def at_omega(values):
    """The value at aleph_omega: the supremum of the values below, or its successor if the cofinality is too small."""
    if values[-1] != values[-2]:                    # the values grow for ever, and their supremum is aleph_omega
        return "inf", 1
    return values[-1]


assert at_omega(LEFT) == ("inf", 1) and at_omega(RIGHT) == ("inf", 5)

ALT = ("Two diagrams with the powers of aleph_0, aleph_1, aleph_2 and so on, and of aleph_omega on the right side. On the "
       "vertical axis the rows aleph_n come closer and closer to a dashed row for aleph_omega. Above it are the rows "
       "aleph_(omega+1) to aleph_(omega+5). On the left the dots start at aleph_2 and climb towards the dashed row, and "
       "the ring at aleph_omega is in the row aleph_(omega+1). On the right all dots and the ring are in the row "
       "aleph_(omega+5).")
TOP, DY, DX, END = 2.2, 0.36, 0.42, 3.7


def height(v):
    kind, k = v
    return TOP * (1 - 0.72 ** k) if kind == "fin" else TOP + DY * k


def panel(c, x0, values):
    c.segment((x0 - 0.3, 0), (x0 + END + 0.3, 0), width=0.5)
    c.segment((x0 - 0.3, 0), (x0 - 0.3, height(("inf", 5)) + 0.2), width=0.5)
    for v, name in [(("fin", 1), r"\aleph_1"), (("fin", 2), r"\aleph_2"), (("fin", 3), r"\aleph_3"),
                    (("inf", 0), r"\aleph_\omega"), (("inf", 1), r"\aleph_{\omega + 1}"),
                    (("inf", 5), r"\aleph_{\omega + 5}")]:
        c.segment((x0 - 0.3, height(v)), (x0 + END + 0.3, height(v)), color="muted" if v == ("inf", 0) else "light",
                  width=0.6 if v == ("inf", 0) else 0.4, dash="dashed" if v == ("inf", 0) else "solid")
        c.label((x0 - 0.3, height(v)), name, pos="left", size="scriptsize", gap=3)
    for k in (2, 3, 4):
        c.tick((x0 - 0.3, height(("inf", k))), direction=(1, 0))
    for n in range(SHOWN):
        c.point((x0 + n * DX, height(values[n])), r=2.0)
    for d in (0.35, 0.55, 0.75):
        c.point((x0 + (SHOWN - 1) * DX + d, height(values[-1]) if values is RIGHT else height(values[SHOWN + 1])), r=0.6)
    c.point((x0 + END, height(at_omega(values))), r=2.8, color="accent", hollow=True)
    for n, x in [(r"\aleph_0", 0), (r"\aleph_2", 2 * DX), (r"\aleph_4", 4 * DX), (r"\aleph_\omega", END)]:
        c.tick((x0 + x, 0))
        c.label((x0 + x, 0), n, pos="below", size="scriptsize", gap=4)


@figure("f9-east-singular", size=(FULL * 0.92, 2.4), alt=ALT)
def singular(c):
    panel(c, 0, LEFT)
    panel(c, 5.6, RIGHT)
