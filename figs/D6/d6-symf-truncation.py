"""D6, Chapter 2, fig:symf-truncation. The basis m_3, m_21, m_111 of Lambda^3 and its images in 3, 2 and 1 variables.

The program truncates each m_lambda with |lambda| = 3 to n variables by listing the rearrangements of lambda padded
to length n. It checks that the image is 0 exactly when lambda has more than n parts, and that the images of the
nonzero ones are linearly independent, so the map is injective on Lambda^3 for n >= 3 only.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style

BASIS = [(3,), (2, 1), (1, 1, 1)]


def truncate(lam, n):
    if len(lam) > n:
        return set()
    return set(permutations(lam + (0,) * (n - len(lam))))


for n in (1, 2, 3, 4):
    images = [truncate(lam, n) for lam in BASIS]
    for lam, im in zip(BASIS, images):
        assert (len(im) == 0) == (len(lam) > n)
    live = [im for im in images if im]
    assert all(not (a & b) for i, a in enumerate(live) for b in live[i + 1:])  # disjoint supports: independent
    assert (len(live) == 3) == (n >= 3)

ROWS = [(r"\Lambda^3", None), (r"\Lambda_3^3", 3), (r"\Lambda_2^3", 2), (r"\Lambda_1^3", 1)]
NAMES = [r"m_3", r"m_{21}", r"m_{111}"]
DX, DY = 1.25, 0.62

ALT = ("Four rows, from top to bottom: Lambda^3, then Lambda_3^3, Lambda_2^3 and Lambda_1^3, with downward arrows "
       "between them. Each row has three entries m_3, m_21, m_111. In the rows of three variables and above, all three "
       "are black. In two variables m_111 becomes a grey 0. In one variable m_21 and m_111 become grey zeros.")


@figure("d6-symf-truncation", size=(FULL * 0.8, 2.3), alt=ALT)
def trunc(c):
    for r, (name, n) in enumerate(ROWS):
        y = -r * DY
        c.label((-0.35, y), name, pos="left")
        for j, lam in enumerate(BASIS):
            alive = n is None or len(lam) <= n
            c.label((j * DX, y), NAMES[j] if alive else "0", pos="center", color="ink" if alive else "muted")
            if r > 0:
                c.arrow((j * DX, y + DY - 0.16), (j * DX, y + 0.16), color="muted", width=style.CONSTR)
        if r > 0:
            text = r"x_4 = x_5 = \cdots = 0" if r == 1 else rf"x_{n + 1} = 0"
            c.label((2 * DX + 0.45, y + DY / 2), text, pos="right", size="footnotesize", color="muted")
