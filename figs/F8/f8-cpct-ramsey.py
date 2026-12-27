"""F8, Chapter 2, fig:cpct-ramsey. Three steps of the proof of Ramsey's theorem for the coloring by "divides".

The program builds the sets X_0, X_1, X_2, X_3 below 32. It checks that x_i divides no member of X_{i+1}, that the
sets get smaller, that the first members are 2, 3, 5, 7, and that a longer run gives exactly the primes below 200.
"""

from mhb.figlib import FULL, figure

LIMIT = 32


def run(limit, steps):
    rows = [list(range(2, limit))]
    for _ in range(steps):
        x = rows[-1][0]
        rows.append([n for n in rows[-1] if n % x])
    return rows


ROWS = run(LIMIT, 3)
assert [r[0] for r in ROWS] == [2, 3, 5, 7]
assert all(set(b) < set(a) and all(n % a[0] for n in b) for a, b in zip(ROWS, ROWS[1:]))
primes = [n for n in range(2, 200) if all(n % d for d in range(2, n))]
first, rest = [], list(range(2, 200))
while rest:
    first.append(rest[0])
    rest = [n for n in rest if n % rest[0]]
assert first == primes

ALT = ("Four rows of numbers. The first row has all numbers from 2 to 31, with a circle around 2. The second has the "
       "odd numbers from 3, with a circle around 3. The third has the numbers that neither 2 nor 3 divides, with a "
       "circle around 5. The fourth has 7, 11, 13, 17, 19, 23, 29, 31, with a circle around 7. Small dots mark the "
       "places of the removed numbers.")


@figure("f8-cpct-ramsey", size=(FULL * 0.95, 1.8), alt=ALT)
def ramsey(c):
    dy = 2.6
    for i, row in enumerate(ROWS):
        y = -dy * i
        c.label((0.9, y), f"X_{i}", pos="left", size="small", gap=2)
        for n in ROWS[0]:
            if n in row:
                own = n == row[0]
                if own:
                    c.circle((n, y), 0.62, color="accent", width=0.9)
                c.label((n, y), str(n), pos="center", size="scriptsize", color="accent" if own else "ink")
            else:
                c.point((n, y), r=0.6, color="light")
        c.label((LIMIT + 0.4, y), r"\cdots", pos="center", size="small")
