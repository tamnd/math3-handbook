"""T1, Chapter 5, fig:arf-mobius. The Möbius function mu(n) for n <= 100.

Each n has a tick up for mu(n) = 1, down for mu(n) = -1, and a small dot on the axis for mu(n) = 0. There are 61
squarefree numbers up to 100 (31 with mu = 1 and 30 with mu = -1), and 39 with mu = 0. The running sum, the Mertens
function M(n), is drawn as a line; it stays between -4 and 2 here. The program computes mu by factoring and checks the
counts and the range of M.
"""

from mhb.figlib import FULL, figure


def mu(n):
    r, d = 1, 2
    while d * d <= n:
        if n % d == 0:
            n //= d
            if n % d == 0:
                return 0
            r = -r
        d += 1
    return -r if n > 1 else r


N = 100
MU = [0] + [mu(n) for n in range(1, N + 1)]
assert MU.count(1) == 31 and MU[1:].count(-1) == 30 and MU[1:].count(0) == 39
M, s = [0], 0
for n in range(1, N + 1):
    s += MU[n]
    M.append(s)
assert min(M[1:]) == -4 and max(M[1:]) == 2

ALT = ("For n from 1 to 100, a short blue tick up where mu(n) is 1, a teal tick down where it is -1, and a small "
       "grey dot on the axis where it is 0. An orange line shows the running sum M(n), which wanders between -4 "
       "and 2.")


@figure("t1-arf-mobius", size=(FULL, 1.6), alt=ALT, aspect="auto")
def ticks(c):
    c.axes(0, N + 4, -4.3, 2.4, xlabel="n", ylabel="", xticks=[1, 20, 40, 60, 80, 100], yticks=[-4, -2, 2],
           over=0.3, zero="")
    for n in range(1, N + 1):
        if MU[n] == 0:
            c.point((n, 0), color="muted", r=0.6)
        else:
            c.segment((n, 0), (n, MU[n]), color="series1" if MU[n] == 1 else "series3", width=1.0)
    c.path([(n, M[n]) for n in range(1, N + 1)], color="series2", width=0.9)
    c.label((N, M[N]), "M(n)", pos="right", size="scriptsize", color="series2")
