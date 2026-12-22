"""F5, Chapter 10, fig:ahier-oracle. The run of NextIn on input 8 with the primes as oracle.

The tape shows 0, ..., 15 with the primes shaded. An arrow marks each question of the run with its answer. The
program runs NextIn as Run of oracle.go does, and checks the numbers of the text: questions about 8, 9, 10 and 11,
the answers no, no, no, yes, the output 11 and 44 steps.
"""

from f5ahier import NEXT_IN, is_prime, run_oracle
from f5kit import show

from mhb.figlib import FULL, figure, tint

HALTED, STEPS, OUT, QS = run_oracle(NEXT_IN, is_prime, 8)
assert HALTED and STEPS == 44 and OUT == 11
assert QS == [(8, False), (9, False), (10, False), (11, True)]
CELLS = range(16)
LISTING = [show(i) for i in NEXT_IN]
assert LISTING[0] == "ask(1, 5)" and LISTING[1] == "dec(1, 7)"

ALT = ("A row of 16 cells numbered 0 to 15; the cells of the primes 2, 3, 5, 7, 11 and 13 are shaded. Arrows from "
       "above point at 8, 9 and 10 with the answer no, and at 11 with the answer yes. On the left is the listing of "
       "NextIn. On the right: output 11 after 44 steps.")

CW = 0.55


@figure("f5-ahier-oracle", size=(FULL, 1.5), alt=ALT)
def oracle(c):
    c.view(-3.6, 11.4, -0.9, 1.9)
    for i, ins in enumerate(LISTING):
        c.label((-3.5, 1.7 - 0.42 * i), rf"{i + 1}\ \mathtt{{{ins}}}", pos="right", size="scriptsize")
    for x in CELLS:
        x0 = x * CW
        c.path([(x0, 0), (x0 + CW, 0), (x0 + CW, 0.5), (x0, 0.5)], closed=True, color="ink", width=0.4,
               fill=tint("accent", 0.8) if is_prime(x) else None)
        c.label((x0 + CW / 2, 0), str(x), pos="below", size="scriptsize", color="muted")
    for k, (x, ans) in enumerate(QS):
        cx, top = x * CW + CW / 2, 1.5 if k % 2 else 1.15   # staggered, so the Vietnamese answers do not touch
        c.arrow((cx, top), (cx, 0.58), width=0.5, color="accent" if ans else "ink")
        c.label((cx, top), r"\text{yes}" if ans else r"\text{no}", pos="above", size="scriptsize",
                color="accent" if ans else "ink")
    c.label((10.2, 0.9), rf"\text{{output }} {OUT}", pos="center", size="footnotesize")
    c.label((10.2, 0.4), rf"{STEPS} \text{{ steps}}", pos="center", size="footnotesize")
