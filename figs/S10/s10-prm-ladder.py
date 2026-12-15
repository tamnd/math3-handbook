"""S10, Chapter 7, fig:prm-ladder. The prime factorization of 360 by dividing by the smallest prime again and
again: 360, 180, 90, 45, 15, 5, 1, with the primes 2, 2, 2, 3, 3, 5 on the left."""

from math import prod

from mhb.figlib import HALF, figure, tint

H = 0.36


def smallest_prime(m):
    d = 2
    while m % d:
        d += 1
    return d


@figure("s10-prm-ladder", size=(HALF, 2.8), alt="A ladder of divisions. On the right, the numbers 360, 180, 90, 45, 15, 5 and 1 go down. On the left of each number, except 1, is the smallest prime that divides it: 2, 2, 2, 3, 3 and 5. The primes are shaded.")
def ladder(c):
    m, y, used = 360, 0.0, []
    while m > 1:
        p = smallest_prime(m)
        c.rounded_rect(-0.2, y - 0.15, 0.2, y + 0.15, r=0.05, color="accent", width=0.5, fill=tint("accent", 0.75))
        c.label((0, y), str(p), pos="center", size="small")
        c.label((0.75, y), str(m), pos="center", size="small")
        c.path([(0.35, y + H / 2), (0.35, y - H / 2), (1.2, y - H / 2)], color="ink", width=0.6)
        used.append(p)
        m //= p
        y -= H
    c.label((0.75, y), "1", pos="center", size="small")
    assert used == [2, 2, 2, 3, 3, 5] and prod(used) == 360
