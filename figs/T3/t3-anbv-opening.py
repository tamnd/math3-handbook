"""T3, Chapter 11, fig:anbv-opening. The largest error over the classes for x = 10^6 and each q <= 300.

The program checks the sums 875.5 and 4612.3 up to 10 and 100, and that 90 is the last q with a dot below its mark."""

from _anbv import errors, primes_with_ones
from mhb.figlib import FULL, figure

TOP, HIGH = 300, 180
PHI, E, _ = errors(primes_with_ones(10 ** 6), TOP)
assert abs(sum(E[:10]) - 875.5) < 0.1 and abs(sum(E[:100]) - 4612.3) < 0.1
assert max(q for q in range(1, TOP + 1) if E[q - 1] < 1000 / PHI[q - 1]) == 90
assert max(E) < HIGH
ALT = ("Dots for q from 1 to 300. They lie between %d and %d at the left and fall to between %d and %d at the right, with a "
       "wide spread. Small dashes fall much faster, from above the picture to between 3 and 16, and for q above 90 they all "
       "lie below the dots." % (min(E[:30]), max(E[:30]), min(E[-60:]), max(E[-60:])))
assert 1000 / max(PHI[-60:]) > 3 and 1000 / min(PHI[-60:]) < 16
print(max(E), E[:12], min(E[-60:]), max(E[-60:]), 1000 / min(PHI[-60:]))


@figure("t3-anbv-opening", size=(FULL, 2.8), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 300, 0, HIGH, xlabel="q", ylabel="", xticks=[50, 100, 150, 200, 250, 300], yticks=[50, 100, 150], origin=(0, 0),
           over=8, zero="0")
    for q in range(1, TOP + 1):
        m = 1000 / PHI[q - 1]
        if m < HIGH:
            c.segment((q - 0.9, m), (q + 0.9, m), color="series2", width=0.8)
        c.point((q, E[q - 1]), color="series1", r=1.0)
    c.label((200, 110), r"\text{dots: the largest error}", pos="right", size="footnotesize", color="series1", gap=0)
    c.label((200, 95), r"\text{dashes: } \sqrt{x}/\varphi(q)", pos="right", size="footnotesize", color="series2", gap=0)
