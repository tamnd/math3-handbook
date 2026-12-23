"""T3, Chapter 10, fig:anls-sieve. The integers from 1 to 105 without the multiples of 3, 5 and 7.

The program checks that 48 integers stay, and that the bound 154 * 12/23 of the sieve is larger."""

from mhb.figlib import FULL, figure

KIND = {n: next((p for p in (3, 5, 7) if n % p == 0), 0) for n in range(1, 106)}
COUNT = {k: sum(v == k for v in KIND.values()) for k in (0, 3, 5, 7)}
assert COUNT == {0: 48, 3: 35, 5: 14, 7: 8} and 48 < (105 + 49) / (1 + 1 / 2 + 1 / 4 + 1 / 6)
ALT = ("Seven rows of 15 cells with the integers from 1 to 105. In 48 cells the number stays, on a tinted ground. The other cells "
       "have a mark: a line in each of the 35 multiples of 3, a cross in 14 other multiples of 5, and a ring in 8 "
       "other multiples of 7. The multiples of 3 and of 5 fill whole columns.")


@figure("t3-anls-sieve", size=(FULL * 0.9, 2.4), alt=ALT)
def cells(c):
    for n, kind in KIND.items():
        x, y, h = (n - 1) % 15, -((n - 1) // 15), 0.46
        box = [(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)]
        if kind == 0:
            c.region(box, k=0.75)
            c.label((x, y), str(n), pos="center", size="footnotesize")
            continue
        c.polygon(box, color="light", width=0.4)
        d = 0.24
        if kind == 7:
            c.circle((x, y), d, color="ink", width=0.8)
        else:
            c.segment((x - d, y - d), (x + d, y + d), width=0.8)
            if kind == 5:
                c.segment((x - d, y + d), (x + d, y - d), width=0.8)
