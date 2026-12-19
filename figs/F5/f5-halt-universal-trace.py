"""F5, Chapter 6, fig:halt-universal-trace. The rounds of the universal program on Add with the input 1, 1.

Each row is one round of alg:halt-universal (f5halt.universal_trace): the instruction number l, the number c that it
fetches from the number of Add, the instruction that c codes, G before the instruction, and the registers R_0, R_1,
R_2 read off G. The program checks the rounds against a direct run of Add: the configurations agree, the run takes 8
steps, and the ninth round fetches 0 with G = 4, so the output is 2.
"""

from f5kit import ADD, instr_of, show, table, trace
from f5halt import PRIMES, code, exponent, universal_trace

from mhb.figlib import FULL, figure, tint

ROWS = universal_trace(code(ADD), 1, 1)
RUN = trace(ADD, 1, 1)
assert len(RUN) - 1 == 8 and len(ROWS) == 9 and ROWS[-1][1:] == (0, 4)
for (l, cc, g), (l2, regs) in zip(ROWS, RUN):
    assert l == l2 and [exponent(g, p) for p in PRIMES[:4]] == list(regs)

ALT = ("A table of nine rounds with the columns round, l, c, instruction, G, R_0, R_1, R_2. The rounds are: 1, 1, 40, "
       "dec(1, 4), 15, 0 1 1; 2, 2, 1, inc(0), 5, 0 0 1; 3, 3, 24, dec(3, 1), 10, 1 0 1; 4, 1, 40, dec(1, 4), 10, "
       "1 0 1; 5, 4, 106, dec(2, 7), 10, 1 0 1; 6, 5, 1, inc(0), 2, 1 0 0; 7, 6, 66, dec(3, 4), 4, 2 0 0; 8, 4, 106, "
       "dec(2, 7), 4, 2 0 0; 9, 7, 0, halt, 4, 2 0 0.")


@figure("f5-halt-universal-trace", size=(FULL, 2.6), alt=ALT)
def universal_trace_fig(c):
    head = [r"\text{round}", r"\ell", "c", r"\text{instruction}", "G", "R_0", "R_1", "R_2"]
    rows = [head]
    for t, (l, cc, g) in enumerate(ROWS, 1):
        ins = r"\mathrm{" + show(instr_of(cc)).replace(", ", r",\,") + "}"
        rows.append([str(t), str(l), str(cc), ins, str(g)] + [str(exponent(g, p)) for p in PRIMES[:3]])
    c.view(-0.05, 5.65, -3.05, 0.05)
    table(c, 0.0, 0.0, [0.75, 0.5, 0.6, 1.4, 0.6, 0.6, 0.6, 0.6], 0.3, rows,
          shade=lambda i, j: tint("accent", 0.88) if i == len(rows) - 1 else None)
