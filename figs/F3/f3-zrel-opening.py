"""F3, Chapter 2, fig:zrel-opening. The von Neumann natural 4 = {0, 1, 2, 3} drawn as nested boxes: the box of n
holds the boxes of 0, ..., n - 1 side by side, and the box of 0 holds nothing.

The program builds the naturals as frozensets with S(n) = n | {n}, checks that the members of n are exactly the
naturals below n, and lays out each box from the widths of its members.
"""

from mhb.figlib import FULL, figure, tint

NAT = [frozenset()]
for _ in range(4):
    NAT.append(NAT[-1] | {NAT[-1]})
assert all(NAT[n] == frozenset(NAT[:n]) for n in range(5))

PAD, HEAD, W0 = 0.12, 0.36, 0.42


def width(n):
    return W0 if n == 0 else sum(width(i) for i in range(n)) + (n + 1) * PAD


def height(n):
    return HEAD if n == 0 else HEAD + height(n - 1) + PAD


assert abs(width(4) - (W0 + width(1) + width(2) + width(3) + 5 * PAD)) < 1e-9

ALT = ("Nested boxes for the natural number 4. The outer box, labelled 4, holds four boxes side by side, labelled 0, 1, "
       "2 and 3. The box 3 holds boxes 0, 1 and 2; the box 2 holds boxes 0 and 1; the box 1 holds one box 0; each box "
       "0 is empty. The boxes are shaded darker the deeper they are nested.")


def box(c, n, x, y, depth):
    """Draw the box of n with its lower left corner at (x, y)."""
    w, h = width(n), height(n)
    c.rounded_rect(x, y, x + w, y + h, 0.06, color="accent" if n == 4 else "ink", width=0.6,
                   fill=tint("accent", 0.92 - 0.12 * depth))
    c.text((x + w / 2, y + h - HEAD / 2), str(n), size="footnotesize")
    xx = x + PAD
    for i in range(n):
        box(c, i, xx, y + PAD, depth + 1)
        xx += width(i) + PAD


@figure("f3-zrel-opening", size=(FULL * 0.85, 1.75), alt=ALT)
def opening(c):
    box(c, 4, 0.0, 0.0, 0)
