"""C6, Chapter 1, fig:ltis-impulse. An input as a sum of shifted impulses, and the output of the recursion
y[n] = 0.7 y[n-1] + x[n] as the sum of the shifted responses.

The input is (1, 2, -1) at the times 0, 1, 2. The program checks that the recursion applied to the input gives the
sum of the three responses x[k] 0.7^(n-k)."""

from mhb.figlib import FULL, figure

from _ltis import Ax, recursion

X, A, N = [1, 2, -1], 0.7, 10
INPUTS = [[X[k] if n == k else 0 for n in range(N)] for k in range(3)]
OUTPUTS = [[X[k] * A ** (n - k) if n >= k else 0 for n in range(N)] for k in range(3)]
Y = recursion(A, 1.0, X + [0] * (N - 3))
assert all(abs(Y[n] - sum(o[n] for o in OUTPUTS)) < 1e-12 for n in range(N))
assert all(abs(recursion(A, 1.0, i)[n] - o[n]) < 1e-12 for i, o in zip(INPUTS, OUTPUTS) for n in range(N))

ALT = ("Two columns of plots with samples as dots on stems. On the left the input 1, 2, -1 is on top, and under it "
       "are the three impulses of height 1 at the time 0, 2 at the time 1 and -1 at the time 2. On the right each "
       "impulse has a response that starts at its time with its height and decays by the factor 0.7. The output on top "
       "is the sum: 1, 2.7, 0.89, then a slow decay.")
W, H, GAP, COL = 2.05, 0.62, 0.82, 2.75


@figure("c6-ltis-impulse", size=(FULL, 3.5), aspect="auto", alt=ALT)
def impulse(c):
    c.view(-0.35, COL + W + 0.35, -0.12, 4 * GAP + 0.1)
    names = [("x", "Tx"), (r"x[0]\,\delta", r"x[0]\,h"), (r"x[1]\,S\delta", r"x[1]\,Sh"), (r"x[2]\,S^2\delta", r"x[2]\,S^2h")]
    rows = [(X + [0] * (N - 3), Y, "ink")] + [(i, o, f"series{k + 1}") for k, (i, o) in enumerate(zip(INPUTS, OUTPUTS))]
    for r, ((left, right, color), pair) in enumerate(zip(rows, names)):
        low = (3 - r) * GAP
        for j, vals in enumerate((left, right)):
            last = r == 3
            ax = Ax(c, (-0.6, 9.4), (-1.1, 3), W, H, left=j * COL, low=low, bare=True, xlabel="n" if r == 0 else "",
                    xticks=[(0, ""), (5, "")])
            if last:
                for t in (0, 5):
                    c.label(ax(t, -1.2), str(t), pos="center", size="scriptsize")
            ax.stems(list(enumerate(vals)), color=color, r=1.5)
            c.label(ax(9.4, 2.1), pair[j], pos="left", color=color, size="footnotesize")
        c.arrow((W + 0.24, low + 0.27), (COL - 0.12, low + 0.27), color="muted")
