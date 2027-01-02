"""C23, Chapter 5, fig:epst-sellke. Sellke's construction for ex:epst-sellke-six: n = 6 susceptible people, one
infected person, lambda/n = 0.25, infectious times 1.2, 0.8, 2.0, 0.5, 0.9 in the order of infection, and the
ordered thresholds 0.12, 0.25, 0.61, 1.05, 1.60, 2.30.

After k infections the pressure is A_k(infinity) = 0.25 (I_1 + ... + I_{k+1}). The epidemic stops at the first k with
Q_(k+1) > A_k(infinity). The program checks that this k is T = 4, and the five pressures of the example.
"""

from mhb.figlib import FULL, figure

RATE = 0.25
TIMES = [1.2, 0.8, 2.0, 0.5, 0.9]
Q = [0.12, 0.25, 0.61, 1.05, 1.60, 2.30]
A = [RATE * sum(TIMES[: k + 1]) for k in range(5)]
assert all(abs(a - b) < 1e-12 for a, b in zip(A, [0.3, 0.5, 1.0, 1.125, 1.35]))
T = next(k for k in range(6) if Q[k] > A[k])
assert T == 4 and all(Q[k] <= A[k] for k in range(T))

ALT = ("The horizontal axis counts the infected people k from 0 to 5. Filled dots mark the thresholds Q_(k+1) at "
       "0.12, 0.25, 0.61, 1.05 and 1.60, and an increasing staircase marks the final "
       "pressure after k infections at 0.30, 0.50, 1.00, "
       "1.125 and 1.35. For k = 0 to 3 each dot lies below the staircase. At k = 4 the dot 1.60 lies above the "
       "staircase 1.35, so the epidemic ends with 4 infected people.")


@figure("c23-epst-sellke", size=(0.7 * FULL, 2.4), aspect="auto", alt=ALT)
def sellke(c):
    c.axes(0, 5.2, 0, 1.8, xlabel="k", ylabel="", xticks=[0, 1, 2, 3, 4, 5], yticks=[0.5, 1, 1.5], over=0.1,
           zero="")
    for k, a in enumerate(A):
        c.segment((k, a), (k + 1, a), color="series1", width=1.2)
        if k + 1 < len(A):
            c.segment((k + 1, a), (k + 1, A[k + 1]), color="series1", width=1.2)
    for k in range(5):
        c.point((k + 0.5, Q[k]), color="ink" if k < T else "series2", r=2.2)
    c.label((5, A[4]), "A_k(\\infty)", pos="right", size="footnotesize", color="series1")
    c.label((0.5, Q[0]), "Q_{(1)}", pos="right", size="footnotesize")
    c.label((4.5, Q[4]), "Q_{(5)} > A_4(\\infty)", pos="above", size="footnotesize", color="series2")
