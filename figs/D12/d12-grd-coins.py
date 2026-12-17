"""D12, Chapter 7, fig:grd-coins. The greedy change against the fewest coins for the coins 1, 3, 4.

For each amount from 1 to 30 the program counts the coins that the greedy rule gives (take the largest coin that
fits, again and again) and the fewest coins by dynamic programming. It checks that greedy is never better, that it
is worse for 7 amounts, that 6 is the smallest one (4+1+1 against 3+3), and that for the coins 1, 5, 10, 25 the two
counts agree on every amount up to 100. The plot shows both counts; the amounts where greedy loses are marked.
"""

from mhb.figlib import FULL, figure, style

COINS = [1, 3, 4]
A = range(1, 31)


def greedy(coins, a):
    n = 0
    for x in sorted(coins, reverse=True):
        n += a // x
        a %= x
    return n


def fewest(coins, a):
    best = [0] + [10 ** 9] * a
    for t in range(1, a + 1):
        best[t] = 1 + min(best[t - x] for x in coins if x <= t)
    return best[a]


G = [greedy(COINS, a) for a in A]
O = [fewest(COINS, a) for a in A]
BAD = [a for a, g, o in zip(A, G, O) if g > o]
assert all(g >= o for g, o in zip(G, O))
assert len(BAD) == 7 and BAD[0] == 6, BAD
assert all(greedy([1, 5, 10, 25], a) == fewest([1, 5, 10, 25], a) for a in range(1, 101))
assert max(g - o for g, o in zip(G, O)) == 1

ALT = ("A plot of the number of coins against the amount from 1 to 30, for the coins 1, 3 and 4. Grey dots show the "
       "fewest coins and accent circles show the greedy count. They agree except at the amounts " +
       ", ".join(map(str, BAD)) + ", where greedy uses one coin more.")


@figure("d12-grd-coins", size=(FULL, 2.0), alt=ALT, aspect="auto")
def coins(c):
    c.axes(0, 31, 0, 9, xlabel=r"\text{amount}", ylabel=r"\text{coins}", xticks=[5, 10, 15, 20, 25, 30], yticks=[2, 4, 6, 8],
           grid=True)
    for a, g, o in zip(A, G, O):
        c.point((a, g), color="accent", hollow=True, r=2.6)
        c.point((a, o), color="muted", r=1.8)
        if g > o:
            c.segment((a, o), (a, g), color="accent", width=style.CTRL)
    c.point((2, 8.3), color="muted", r=1.8)
    c.text((2.6, 8.3), "fewest", pos="right", size="footnotesize")
    c.point((9, 8.3), color="accent", hollow=True, r=2.6)
    c.text((9.6, 8.3), "greedy", pos="right", size="footnotesize")
