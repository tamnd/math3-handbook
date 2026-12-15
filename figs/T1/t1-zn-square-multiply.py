"""T1, Chapter 1, fig:zn-square-multiply. Computing 3^45 modulo 101 from the binary digits of 45.

The six digits of 45 = (101101)_2 sit in boxes from the left. Under each digit is the step it causes: the first digit
starts with 3^1; each later digit squares (S), and a digit 1 also multiplies by 3 (M). Below are the exponent after
the step, which is the number formed by the digits read so far, and the power of 3 modulo 101. The last power is
3^45 = 32. The program computes the steps and checks the exponents, the powers and the count of 5 squarings and 3
multiplications.
"""

from mhb.figlib import FULL, figure

A, E, N = 3, 45, 101
BITS = [int(b) for b in bin(E)[2:]]
assert BITS == [1, 0, 1, 1, 0, 1]
STEPS, exps, vals = [], [], []
e, r = 1, A % N
STEPS.append("start")
exps.append(e)
vals.append(r)
sq = mul = 0
for b in BITS[1:]:
    e, r, sq = 2 * e, r * r % N, sq + 1
    op = "S"
    if b:
        e, r, mul = e + 1, r * A % N, mul + 1
        op = "S, M"
    STEPS.append(op)
    exps.append(e)
    vals.append(r)
assert exps == [1, 2, 5, 11, 22, 45] and vals[-1] == pow(A, E, N) == 32
assert (sq, mul) == (5, 3) and vals == [3, 9, 41, 94, 49, 32]

ALT = ("Six boxes hold the binary digits 1, 0, 1, 1, 0, 1 of 45. Under them are the steps start, S, S M, S M, S, "
       "S M; the exponents 1, 2, 5, 11, 22, 45; and the powers of 3 modulo 101: 3, 9, 41, 94, 49, 32.")


@figure("t1-zn-square-multiply", size=(FULL, 1.9), alt=ALT)
def steps(c):
    dx, w = 1.6, 0.6
    rows = [("digit", 1.9), ("step", 1.15), ("exponent", 0.6), (r"power mod $101$", 0.05)]
    for name, y in rows:
        c.text((-1.2, y), name, pos="center", size="footnotesize")
    for i, b in enumerate(BITS):
        x = i * dx
        c.rounded_rect(x - w / 2, 1.9 - w / 2, x + w / 2, 1.9 + w / 2, 0.06,
                       color="series1" if b else "muted", width=0.8)
        c.label((x, 1.9), str(b), pos="center", size="small")
        c.text((x, 1.15), STEPS[i], pos="center", size="footnotesize", color="series1" if "M" in STEPS[i] else "ink")
        c.label((x, 0.6), str(exps[i]), pos="center", size="footnotesize")
        c.label((x, 0.05), str(vals[i]), pos="center", size="footnotesize", color="series2" if i == 5 else "ink")
        if i < len(BITS) - 1:
            c.arrow((x + 0.35, 0.6), (x + dx - 0.35, 0.6), color="muted", width=0.5)
