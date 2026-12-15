"""S9, Chapter 2, fig:eqr-cross. The test for a proportion, a : b = c : d exactly when a x d = b x c, for
2 : 3 = 4 : 6. (a) A rectangle of 2 by 6 squares; (b) a rectangle of 3 by 4 squares. Both have 12 squares."""

from mhb.figlib import FULL, figure
from mhb.figlib import tint

A, B, C, D = 2, 3, 4, 6
S = 0.42


def rect(c, w, h, fill):
    for i in range(w):
        for j in range(h):
            c.polygon([(i * S, j * S), ((i + 1) * S, j * S), ((i + 1) * S, (j + 1) * S), (i * S, (j + 1) * S)],
                      color="ink", width=0.5, fill=fill)
    c.label((w * S / 2, 0), str(w), pos="below", size="small", gap=3)
    c.label((0, h * S / 2), str(h), pos="left", size="small", gap=3)


@figure("s9-eqr-cross", size=(FULL, 1.6), panels=2, share=True, alt="A rectangle of 6 by 2 squares and a rectangle of 4 by 3 squares; both have 12 squares.")
def cross(a, b):
    assert A * D == B * C == 12
    rect(a, D, A, tint("accent", 0.78))
    a.caption = r"$2 \times 6 = 12$"
    rect(b, C, B, "white")
    b.caption = r"$3 \times 4 = 12$"
