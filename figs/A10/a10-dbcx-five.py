"""A10, Chapter 9, fig:dbcx-five. The first page for the five lemma.

The program finds the places that are 0 by hypothesis and checks that no d_2 can change the column 3.
"""

from mhb.figlib import FULL, figure

EPI, MONO = {1, 2, 4}, {2, 4, 5}
ZERO = {(i, 0) for i in MONO} | {(i, 1) for i in EPI}
D2 = [((i, 1), (i + 2, 0)) for i in range(1, 4)]
for s, t in D2:
    if 3 in (s[0], t[0]):
        assert s in ZERO or t in ZERO                      # so d_2 = 0 at the column 3
assert (3, 0) not in ZERO and (3, 1) not in ZERO

ALT = ("Two rows with five boxes. The lower row has the kernels of a_1 to a_5, the upper row the cokernels. The boxes "
       "of the cokernels 1, 2, 4 and of the kernels 2, 4, 5 are filled and are 0. A dashed arrow goes from the "
       "cokernel 1 to the kernel 3, and one from the cokernel 3 to the kernel 5.")
DX, DY, W, H = 2.5, 1.9, 0.98, 0.42


@figure("a10-dbcx-five", size=(FULL, 1.95), alt=ALT)
def five(c):
    for i in range(1, 6):
        for q, name in enumerate((r"\ker", r"\operatorname{coker}")):
            x, y = i * DX, q * DY
            box = [(x - W, y - H), (x + W, y - H), (x + W, y + H), (x - W, y + H)]
            zero, main = (i, q) in ZERO, i == 3
            if zero:
                c.region(box, color="muted", k=0.75)
            c.polygon(box, color="accent" if main else "muted", width=1.2 if main else 0.6)
            c.label((x, y), f"{name} a_{i}" if not zero else f"{name} a_{i} = 0", pos="center", size="small")
        c.label((i * DX, -H - 0.1), str(i), pos="below", size="scriptsize", color="muted")
    for s, t in D2:
        if 3 in (s[0], t[0]):
            c.arrow((s[0] * DX + 0.5, s[1] * DY - H - 0.05), (t[0] * DX - 0.5, H + 0.05), dash="dashed", width=0.9,
                    label="d_2", pos="above", at=0.5)
    for q in range(2):
        c.label((DX - W - 0.15, q * DY), str(q), pos="left", size="scriptsize", color="muted")
