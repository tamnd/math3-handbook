"""A10, Chapter 5, fig:exto-balance. The double complex P_p (x) Q_q with its two edges, and the staircase for i = 1.

The program builds the staircase by its rule and checks that it starts and ends in total degree 1.
"""

from mhb.figlib import FULL, figure

N = 3
steps, at = [], (1, -1)                       # (p, q); q = -1 is the edge P_p (x) N, p = -1 the edge M (x) Q_q
while at[0] >= 0:
    up = (at[0], at[1] + 1)                   # lift through the exact column
    down = (at[0] - 1, at[1] + 1)             # and map along the row
    steps += [(up, at), (up, down)]
    at = down
assert at == (-1, 1) and len(steps) == 4
WALK = set(steps)

ALT = ("A grid of three rows and three columns with the groups P p tensor Q q. Arrows go to the right and down. A "
       "fourth column on the right has the groups M tensor Q q, and a fourth row below has the groups P p tensor N. "
       "Four colored arrows form a staircase from P1 tensor N through P1 tensor Q0, P0 tensor Q0 and P0 tensor Q1 to"
       " M tensor Q1.")
DX, DY = 1.55, 0.8


def xy(p, q):
    return (N - 1 - p) * DX, q * DY


def name(p, q):
    return ("M" if p < 0 else f"P_{p}") + r" \otimes " + ("N" if q < 0 else f"Q_{q}")


@figure("a10-exto-balance", size=(FULL, 2.9), alt=ALT)
def balance(c):
    ends = {v for s in WALK for v in s}
    for p in range(-1, N):
        for q in range(-1, N):
            if p < 0 and q < 0:
                continue
            x, y = xy(p, q)
            c.label((x, y), name(p, q), pos="center", size="small",
                    color="accent" if (p, q) in ends else "muted" if min(p, q) < 0 else "ink")
            for r, s in ((p - 1, q), (p, q - 1)):
                if min(r, s) < -1 or r < 0 and s < 0:
                    continue
                on = ((p, q), (r, s)) in WALK
                kw = {"color": "accent" if on else "muted", "width": 1.1 if on else 0.7}
                if s == q:
                    c.arrow((x + 0.44, y), (x + DX - 0.44, y), **kw)
                else:
                    c.arrow((x, y - 0.17), (x, y - DY + 0.17), **kw)
    for q in range(-1, N):
        x, y = xy(N - 1, q)
        c.arrow((x - 0.95, y), (x - 0.44, y), color="muted", width=0.7, dash="dashed")
    for p in range(-1, N):
        x, y = xy(p, N - 1)
        c.arrow((x, y + 0.6), (x, y + 0.17), color="muted", width=0.7, dash="dashed")
