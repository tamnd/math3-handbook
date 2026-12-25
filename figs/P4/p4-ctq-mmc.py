"""P4, Chapter 6, fig:ctq-mmc. The stationary law of the M/M/3 queue for three loads.

The offered loads are 1.5, 2 and 2.7, so rho = 0.5, 2/3 and 0.9. The program computes pi(0), ..., pi(15) and the
probability C(3, a) that all servers are busy, in two ways, and checks that they agree and that C(3, 2) = 4/9.
"""

from _ctq import bar, erlang_c, queue_law
from mhb.figlib import FULL, figure

LOADS, C, N = (1.5, 2.0, 2.7), 3, 16
LAWS = [queue_law(a, C, N) for a in LOADS]
WAIT = [erlang_c(C, a) for a in LOADS]
assert all(abs(1 - sum(p[:C]) - w) < 1e-12 for p, w in zip(LAWS, WAIT))
assert abs(WAIT[1] - 4 / 9) < 1e-12 and [f"{w:.2f}" for w in WAIT] == ["0.24", "0.44", "0.82"]

if __name__ == "__main__":
    print("C(3, a):", ", ".join(f"{w:.4f}" for w in WAIT))

ALT = ("Three bar charts of the probabilities of 0 to 15 customers. (a) The bars fall fast, and the dark bars from 3 on "
       "have the total 0.24. (b) The bars for 1 and 2 are the highest, and the dark bars have the total 0.44. (c) The "
       "bars are low. They rise up to 2 and then fall slowly, and the dark bars have the total 0.82.")


@figure("p4-ctq-mmc", size=(FULL, 1.9), panels=3, share=True, aspect="auto", alt=ALT)
def mmc(*panels):
    for p, law, w, name in zip(panels, LAWS, WAIT, (r"$\rho = 0.5$", r"$\rho = \frac23$", r"$\rho = 0.9$")):
        p.axes(-0.7, N, 0, 0.36, xlabel="k", ylabel=r"\pi(k)", xticks=[0, 3, 6, 9, 12, 15], yticks=[0.1, 0.2, 0.3],
               over=0.02, origin=(-0.7, 0), zero="")
        for k, v in enumerate(law):
            bar(p, k - 0.4, k + 0.4, v, "series1", k=0.2 if k >= C else 0.8)
        p.label((9.5, 0.2), rf"C = {w:.2f}", pos="center", size="footnotesize")
        p.caption = name
