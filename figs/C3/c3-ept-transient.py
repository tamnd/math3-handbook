"""C3, Chapter 6, fig:ept-transient. (a) A with rows (0.9, 5) and (0, 0.8), with rho(A) = 0.9. The norms ||A^k||_2
rise from 1 to 13.48 at k = 6 and then decay like 0.9^k; ||A^100|| = 0.0013. The program finds the Kreiss constant
K(A) = 8.61 on circles |z| = r > 1 and checks K(A) <= max_k ||A^k|| <= e n K(A) = 46.8 for n = 2. (b) B = A - I, with
spectral abscissa -0.1. The norm ||e^{tB}||_2 starts with the slope omega(B) = 2.35, the numerical abscissa, rises
to 12.5 at t = 6.9 and then decays like e^{-0.1 t}. The exponential is exact: its corner entry is
50 (e^{-0.1 t} - e^{-0.2 t})."""

import math

import numpy as np

from _ept import kreiss
from mhb.figlib import WIDE, figure

A = np.array([[0.9, 5], [0, 0.8]])
NK = [np.linalg.norm(np.linalg.matrix_power(A, k), 2) for k in range(61)]
K = int(np.argmax(NK))
assert K == 6 and abs(NK[6] - 13.48) < 0.005
assert abs(np.linalg.norm(np.linalg.matrix_power(A, 100), 2) - 0.0013) < 5e-5
assert abs(NK[60] - 0.09) < 0.005
KREISS, _ = kreiss(A)
assert abs(KREISS - 8.61) < 0.005 and KREISS <= NK[6] <= math.e * 2 * KREISS and abs(math.e * 2 * KREISS - 46.8) < 0.05
B = A - np.eye(2)
OMEGA = np.linalg.eigvalsh((B + B.T) / 2).max()
assert abs(OMEGA - 2.35) < 0.005


def expB(t):
    return np.array([[math.exp(-0.1 * t), 50 * (math.exp(-0.1 * t) - math.exp(-0.2 * t))], [0, math.exp(-0.2 * t)]])


TS = np.linspace(0, 60, 601)
NE = [np.linalg.norm(expB(t), 2) for t in TS]
I = int(np.argmax(NE))
assert abs(NE[I] - 12.5) < 0.05 and abs(TS[I] - 6.9) < 0.15
assert abs((np.linalg.norm(expB(1e-6), 2) - 1) / 1e-6 - OMEGA) < 1e-3

ALT = ("Two panels. (a) Accent dots of the norm of A^k for k from 0 to 60: they climb from 1 to 13.5 at k = 6 and "
       "then fall to 0.09 at k = 60. A grey dashed curve 0.9^k falls from 1. A dashed horizontal line at 8.61 marks "
       "the Kreiss constant. (b) The accent curve of the norm of e^{tB} for t from 0 to 60 rises from 1 with the "
       "steep slope 2.35, shown as a short black line. It peaks at 12.5 near t = 7 and decays.")


@figure("c3-ept-transient", size=(WIDE, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def transient(a, b):
    a.axes(0, 62, 0, 15, xlabel="k", ylabel=r"\lVert A^k \rVert", xticks=[0, 20, 40, 60], yticks=[5, 10],
           origin=(0, 0), zero="0", grid=True, over=1)
    a.polyline([(k, 0.9 ** k) for k in range(61)], color="muted", width=0.7, dash="dashed")
    a.segment((0, KREISS), (60, KREISS), color="muted", width=0.6, dash="dashed")
    a.label((60, KREISS), r"K(A)", pos="above left", size="scriptsize")
    for k, v in enumerate(NK):
        a.point((k, v), r=0.8, color="accent")
    b.axes(0, 62, 0, 15, xlabel="t", ylabel=r"\lVert e^{tB} \rVert", xticks=[0, 20, 40, 60], yticks=[5, 10],
           origin=(0, 0), zero="0", grid=True, over=1)
    b.polyline([(t, v) for t, v in zip(TS, NE)], color="accent", width=1.0)
    b.segment((0, 1), (4, 1 + 4 * OMEGA), color="ink", width=0.7)
    b.label((4, 1 + 4 * OMEGA), r"\text{slope } \omega(B)", pos="right", size="scriptsize")
