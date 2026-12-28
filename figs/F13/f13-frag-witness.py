"""F13, Chapter 8, fig:frag-witness. The derivation that powers of two exist, as a flow of numbers through boxes.
"""

from mhb.figlib import FULL, figure, tint


def h(x, v):
    """The function of the induction: x times the step v + v."""
    for _ in range(x):
        v = v + v
    return v


RUN = [h(x, 1) for x in range(6)]
assert RUN == [1, 2, 4, 8, 16, 32]

HI = 2.3
ALT = ("From the left to the right: a small box for the start with the sequent there is w with P of 0 and w. An "
       "arrow with the number 1 leads from it into a large box for the induction, with the sequent of line 4 at "
       "its top. Inside the large box is a smaller box for the step, which takes v in on the left and gives v "
       "plus v on the right. A thick arrow with right angles leads from its right side below it back to its left "
       "side, with the words x times. An arrow with 2 to the power x leaves the large box on the right. Below "
       "stand the numbers for x equal to 5: 1, 2, 4, 8, 16, 32.")


@figure("f13-frag-witness", size=(FULL, HI), alt=ALT)
def witness(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    y = 3.0
    c.rounded_rect(0.1, y - 0.4, 2.3, y + 0.4, 0.1, width=0.7, color="ink", fill="white")
    c.label((1.2, y), r"\exists w \, P(0, w)", pos="center", size="footnotesize")
    c.text((1.2, y + 0.65), "line 6", size="footnotesize", color="muted")
    x0, x1 = 3.7, W - 1.6
    c.rounded_rect(x0, 0.95, x1, H - 0.05, 0.12, width=0.8, color="ink", fill=tint("accent", 0.92))
    c.label(((x0 + x1) / 2, H - 0.4), r"\text{line 4: } \ \forall v \, \neg P(0, v), \ \exists w \, P(x, w)", pos="center", size="footnotesize")
    a, b = x0 + 1.55, x1 - 1.75
    c.rounded_rect(a, y - 0.42, b, y + 0.42, 0.1, width=0.7, color="ink", fill="white")
    c.label(((a + b) / 2, y), r"\forall v \, \neg P(y, v), \ \exists w \, P(S(y), w)", pos="center", size="footnotesize")
    c.text(((a + b) / 2, y + 0.65), "line 3, the step", size="footnotesize", color="muted")
    c.arrow((2.35, y), (a - 0.05, y), width=1.1, color="accent")
    c.label((3.0, y + 0.28), "1", pos="center", size="small", color="accent")
    c.label((a - 0.75, y + 0.28), "v", pos="center", size="small", color="accent")
    c.arrow((b + 0.05, y), (W - 0.3, y), width=1.1, color="accent")
    c.label((b + 0.85, y + 0.28), "v + v", pos="center", size="small", color="accent")
    c.label((W - 0.75, y + 0.32), "2^x", pos="center", size="small", color="accent")
    lo = y - 1.0
    c.path([(b + 0.5, y), (b + 0.5, lo), (a - 0.45, lo), (a - 0.45, y - 0.05)], color="accent", width=1.1, arrow="->")
    c.label(((a + b) / 2, lo - 0.27), r"x \text{ times}", pos="center", size="footnotesize", color="accent")
    c.label((W / 2, 0.4), r"x = 5 \colon \quad " + r" \; \rightarrow \; ".join(map(str, RUN)), pos="center", size="small")
