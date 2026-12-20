"""T1, Chapter 10, fig:cheb-progressions. The primes below 1000 by their last digit.

Apart from 2 and 5, every prime ends in 1, 3, 7 or 9. Below 1000 the four classes hold 40, 42, 46 and 38 primes.
The dashed line is the even share 166/4 = 41.5. Dirichlet's theorem gives infinitely many primes in each class, and
the prime number theorem for progressions says that the shares tend to 1/4 each. The program counts the classes.
"""

from mhb.figlib import FULL, figure

PRIMES = [p for p in range(2, 1000) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
COUNT = {r: sum(1 for p in PRIMES if p % 10 == r) for r in (1, 3, 7, 9)}
assert COUNT == {1: 40, 3: 42, 7: 46, 9: 38} and len(PRIMES) == 168

ALT = ("Four bars, labelled by the classes 1, 3, 7 and 9 modulo 10, for the primes below 1000 in each class, of heights 40, 42, 46 and 38, around a dashed "
       "line at 41.5.")


@figure("t1-cheb-progressions", size=(FULL * 0.55, 1.9), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 4.6, 0, 50, xlabel="", ylabel="", xticks=(), yticks=[10, 20, 30, 40], over=0.3)
    for i, r in enumerate((1, 3, 7, 9), start=1):
        x = i
        c.region([(x - 0.3, 0), (x + 0.3, 0), (x + 0.3, COUNT[r]), (x - 0.3, COUNT[r])], color="series1", k=0.55,
                 edge="series1")
        c.label((x, COUNT[r]), str(COUNT[r]), pos="above", size="scriptsize", math=False, halo=True)
        c.label((x, 0), rf"\equiv {r}", pos="below", size="scriptsize")
    c.segment((0.5, 41.5), (4.5, 41.5), color="series2", width=0.6, dash="dashed")
    c.label((4.5, 41.5), "41.5", pos="right", size="scriptsize", math=False, color="series2")
