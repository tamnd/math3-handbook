"""S20, Chapter 7, fig:rcs-pond (01-rcs-rules.md).

The masses a_n = 1500 - 1000 * 0.8^(n-1) for n = 1 to 15, in units of 100 kg on the vertical axis. They follow
a_(n+1) = 0.8 a_n + 300 from a_1 = 500. A dashed line marks the fixed point 1500.
"""
from mhb.figlib import FULL, figure

a = [500.0]
for _ in range(14):
    a.append(0.8 * a[-1] + 300)
assert all(abs(a[n - 1] - (1500 - 1000 * 0.8 ** (n - 1))) < 1e-9 for n in range(1, 16))
assert [round(x) for x in a[:4]] == [500, 700, 860, 988] and a[-1] < 1500
U = 100.0


@figure("s20-rcs-pond", size=(FULL * 0.75, 1.8), aspect="auto", alt="Axes with n from 0 to 15 and the mass in kilograms from 0 to 1600. Fifteen dots rise from 500 at n = 1 towards a dashed horizontal line at 1500. The dots come closer to the line at each step and never reach it.")
def pond(c):
    c.axes(0, 15.4, 0, 16.5, xlabel="n", ylabel=r"a_n", xticks=[1, 5, 10, 15],
           yticks=[5, 10, 15], yticklabels=["500", "1000", "1500"])
    c.segment((0, 15), (15.4, 15), color="muted", dash="dashed")
    for n in range(1, 16):
        c.point((n, a[n - 1] / U), color="accent", r=2.2)
