"""F5, Chapter 10, fig:ahier-post. Post's theorem, level by level.

For n = 0, 1, 2 the row shows a Pi_n relation, the sets c.e. in the n-th jump of the empty set obtained by one
unbounded exists in front, and the class Sigma_{n+1}. The arrow to the right is (1 => 2) of lem:ahier-post-step,
the arrow back is the use principle, (2 => 1). The jump of the next level is complete in its class. The program
checks with alg:ahier-classify that an exists in front of a prefix of level Pi_n gives level Sigma_{n+1}.
"""

from f5ahier import classify

from mhb.figlib import FULL, figure, tint

PI = {0: "", 1: "A", 2: "AE"}
for n, p in PI.items():
    assert classify(p) == (("Delta", 0) if n == 0 else ("Pi", n))
    assert classify("E" + p) == ("Sigma", n + 1)

ALT = ("Three rows, for n = 0, 1, 2. Each row has three boxes: Pi_n (decidable for n = 0), then c.e. in the "
       "n-th jump of the empty set, then Sigma_{n+1}. An arrow marked exists goes from the first box to the "
       "second, and a double arrow marked use joins the second and the third. Beside the third box: the "
       "(n+1)-th jump of the empty set is Sigma_{n+1}-complete.")

DY = 0.8


def jump(n):
    return r"\emptyset" + "'" * n


@figure("f5-ahier-post", size=(FULL * 0.9, 1.9), alt=ALT)
def post(c):
    c.view(-0.4, 12.2, -0.5, 2.3)
    for n in PI:
        y = n * DY
        boxes = [(-0.25, 1.9, rf"\Pi_{n}" if n else r"\text{decidable}"),
                 (3.4, 6.2, rf"\text{{c.e. in }} {jump(n)}"), (8.0, 9.2, rf"\Sigma_{n + 1}")]
        for x0, x1, t in boxes:
            c.rounded_rect(x0, y - 0.24, x1, y + 0.24, 0.1, color="ink", width=0.5,
                           fill=tint("accent", 0.88) if x0 > 7 else "white")
            c.label(((x0 + x1) / 2, y), t, pos="center", size="scriptsize")
        c.arrow((2.0, y), (3.3, y), width=0.5, label=r"\exists", pos="above", at=0.5)
        c.arrow((6.3, y + 0.08), (7.9, y + 0.08), width=0.5, both=True)
        c.label((7.1, y + 0.08), r"\text{use}", pos="above", size="scriptsize", color="muted")
        c.label((9.4, y), rf"{jump(n + 1)} \text{{ complete}}", pos="right", size="scriptsize", color="accent")
