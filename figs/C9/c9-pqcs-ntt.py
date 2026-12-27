"""C9, Chapter 11, fig:pqcs-ntt. The butterflies of the number-theoretic transform for n = 8, q = 17.

The ring is Z_17[X]/(X^8 + 1) and psi = 3 has order 16 modulo 17. The program runs the three stages of the
transform on the input 1, 2, ..., 8 with the constants psi^BitRev3(k), k = 1, ..., 7, and asserts that the output
at place i is the value of the input polynomial at psi^(2 BitRev3(i) + 1), computed directly. It also asserts the
12 = (8/2) log2 8 products of the stages.
"""

from mhb.figlib import figure, style, tint

Q, PSI, N = 17, 3, 8
assert [e for e in range(1, 17) if pow(PSI, e, Q) == 1][0] == 16


def br(x, bits):
    return int(format(x, f"0{bits}b")[::-1], 2)


def stages(a):
    cols, consts, a, k, m, products = [a[:]], [], a[:], 1, N // 2, 0
    while m >= 1:
        row = []
        for start in range(0, N, 2 * m):
            c = pow(PSI, br(k, 3), Q)
            k += 1
            row.append((start, m, c))
            for j in range(start, start + m):
                t = c * a[j + m] % Q
                products += 1
                a[j], a[j + m] = (a[j] + t) % Q, (a[j] - t) % Q
        cols.append(a[:])
        consts.append(row)
        m //= 2
    return cols, consts, products


A = list(range(1, 9))
COLS, CONSTS, PRODUCTS = stages(A)
ROOTS = [pow(PSI, 2 * br(i, 3) + 1, Q) for i in range(N)]
assert COLS[-1] == [sum(c * pow(r, e, Q) for e, c in enumerate(A)) % Q for r in ROOTS]
assert PRODUCTS == 12 and COLS[-1] == [5, 0, 13, 8, 9, 11, 5, 8] and ROOTS == [3, 14, 5, 12, 10, 7, 11, 6]

ALT = ("Eight rows and four columns of dots. The left column holds the coefficients 1 to 8. Three stages of crossing "
       "lines join each column to the next: in the first stage each row is paired with the row four below it, in "
       "the second with the row two below, in the third with the next row. Each pair carries its constant: 13; then "
       "9 and 15; then 3, 5, 10 and 11. The right column holds 5, 0, 13, 8, 9, 11, 5, 8, the values of the "
       "polynomial at 3, 14, 5, 12, 10, 7, 11 and 6.")


@figure("c9-pqcs-ntt", size=(5.2, 2.7), aspect="auto", alt=ALT)
def ntt(c):
    c.view(-2.2, 13.8, -0.9, 8.1)
    xs = [0, 3.6, 7.2, 10.8]
    y = [7 - j for j in range(N)]
    for s, row in enumerate(CONSTS):
        for start, m, k in row:
            for j in range(start, start + m):
                top, bot = j, j + m
                c.segment((xs[s], y[top]), (xs[s + 1], y[top]), width=style.CTRL)
                c.segment((xs[s], y[bot]), (xs[s + 1], y[top]), width=style.CTRL, color=tint("accent", 0.2))
                c.segment((xs[s], y[top]), (xs[s + 1], y[bot]), width=style.CTRL)
                c.segment((xs[s], y[bot]), (xs[s + 1], y[bot]), width=style.CTRL, color=tint("accent", 0.2))
            mid = (y[start] + y[start + 2 * m - 1]) / 2
            c.label(((xs[s] + xs[s + 1]) / 2, mid), str(k), size="footnotesize", halo=True, pos="center",
                    color="accent")
    for s, col in enumerate(COLS):
        for j, v in enumerate(col):
            c.point((xs[s], y[j]), r=1.5)
            if s == 0:
                c.label((xs[s], y[j]), f"a_{j} = {v}", pos="left", size="footnotesize", gap=4)
            elif s == 3:
                c.label((xs[s], y[j]), f"{v} = a({ROOTS[j]})", pos="right", size="footnotesize", gap=4)
            else:
                c.label((xs[s], y[j]), str(v), pos="above", size="scriptsize", gap=1.5, halo=True)
