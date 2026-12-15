"""D1, Chapter 7, fig:gf-convolution. The coefficients of a product of two series as sums along diagonals.

The cell in column i and row j holds the product a_i b_j. The coefficient c_n of x^n in A(x)B(x) is the sum of the
cells with i + j = n, which lie on one diagonal. The cells with i + j <= 5 are tinted, and the diagonal n = 4 is shaded darker. The method: the program computes the
product of 1 + 2x + 3x^2 + ... and 1 + x + x^2 + ... by the diagonal sums, and checks c_n = (n + 1)(n + 2)/2, the
coefficients of 1/(1 - x)^3.
"""

from mhb.figlib import WIDE, figure, style, tint

N = 6
a = [i + 1 for i in range(N)]
b = [1] * N
c = [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(N)]
assert c == [(n + 1) * (n + 2) // 2 for n in range(N)]

S = 0.42
ALT = ("A square grid of six by six cells. Column i and row j meet in a cell labelled a i b j. The cells with i plus j "
       "equal to 4 lie on a diagonal from the top left to the bottom right and are shaded. The cells below "
       "the diagonal i plus j equal to 5 are tinted. To the right, c 0 to c 5 are written as sums along the "
       "diagonals.")


@figure("d1-convolution", size=(WIDE, 2.6), alt=ALT)
def convolution(cv):
    for i in range(N):
        for j in range(N):
            x0, y0 = i * S, j * S
            on = i + j == 4
            cv.polygon([(x0, y0), (x0 + S, y0), (x0 + S, y0 + S), (x0, y0 + S)], color="muted", width=style.CTRL,
                       fill=tint("accent", 0.6) if on else ("white" if i + j > N - 1 else tint("accent", 0.93)))
            cv.label((x0 + S / 2, y0 + S / 2), rf"a_{i}b_{j}", pos="center", size="scriptsize")
    for i in range(N):
        cv.label((i * S + S / 2, -0.06), rf"a_{i}", pos="below", size="footnotesize")
        cv.label((-0.06, i * S + S / 2), rf"b_{i}", pos="left", size="footnotesize")
    for n in range(N):
        cv.label((N * S + 0.5, n * S + S / 2),
                 rf"c_{n} = {' + '.join(f'a_{i}b_{n - i}' for i in range(n + 1)) if n < 3 else f'a_0b_{n} + \\dots + a_{n}b_0'}",
                 pos="right", size="footnotesize", color="accent" if n == 4 else "ink")
