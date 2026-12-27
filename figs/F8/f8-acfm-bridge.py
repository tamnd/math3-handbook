"""F8, Chapter 5, fig:acfm-bridge. The fields of characteristic p on a line of primes, their ultraproduct, and C.

The program lists the primes that the picture draws and checks an example of a sentence that holds for all p > N: the
sentence 2 != 0 and 3 != 0 holds in characteristic p exactly when p is not 2 or 3, so here N = 3. The set of the primes
above N is cofinite in the set of the primes, so each nonprincipal ultrafilter contains it.
"""

from mhb.figlib import FULL, figure, tint

PRIMES = [p for p in range(2, 30) if all(p % d for d in range(2, p))]
assert PRIMES[:7] == [2, 3, 5, 7, 11, 13, 17]
SHOWN = PRIMES[:7]
N = 3
HOLDS = [p for p in SHOWN if 2 % p != 0 and 3 % p != 0]
assert HOLDS == [p for p in SHOWN if p > N]

ALT = ("A row of seven small circles, the fields of characteristic 2, 3, 5, 7, 11, 13 and 17, then dots. The circles "
       "from 5 on are filled and under a brace labeled p > N. An arrow goes to a box with the ultraproduct over U, "
       "and an arrow with the sign of isomorphism goes from the box to a large circle C.")


@figure("f8-acfm-bridge", size=(FULL * 0.95, 1.9), alt=ALT)
def bridge(c):
    xs = [0.9 * k for k in range(len(SHOWN))]
    for x, p in zip(xs, SHOWN):
        filled = p in HOLDS
        c.circle((x, 0), 0.24, color="accent", width=0.8, fill=tint("accent", 0.7) if filled else "white")
        c.label((x, 0.24), str(p), pos="above", size="footnotesize")
    c.label((xs[-1] + 0.75, 0), r"\cdots", pos="center")
    c.brace((xs[-1] + 0.3, -0.4), (xs[2] - 0.3, -0.4), "p > N", size="footnotesize", color="accent")
    c.text((xs[0], -0.55), "the fields", size="footnotesize")
    c.label((xs[0], -0.95), r"\overline{\mathbb{F}_p}", size="footnotesize")
    bx = xs[-1] + 1.4
    c.arrow((xs[-1] + 1.0, 0), (bx, 0), color="accent", width=0.8)
    c.rounded_rect(bx, -0.4, bx + 2.0, 0.4, 0.12, color="accent", width=0.8, fill=tint("accent", 0.88))
    c.label((bx + 1.0, 0), r"\prod \overline{\mathbb{F}_p} / U", pos="center", size="small")
    c.arrow((bx + 2.0, 0), (bx + 2.6, 0), color="ink", width=0.8, label=r"\cong", pos="above", at=0.5)
    c.circle((bx + 3.15, 0), 0.5, color="ink", width=0.9, fill=tint("accent", 0.8))
    c.label((bx + 3.15, 0), r"\mathbb{C}", pos="center")
