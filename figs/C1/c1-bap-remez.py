"""C1, Chapter 4, fig:bap-remez. Three steps of the Remez algorithm for sqrt(x + 1) of degree 4 on [-1, 1].

The run starts from the 6 Chebyshev extreme points. In each panel the curve is the error f - p of the step, the
dashed lines are at +-|E|, the levelled error of the step, and the dots are the reference points of the step. The
program checks the numbers of Section 4.4: |E| = 0.0224, 0.04808, 0.04904 and max error 0.0798, 0.05407, 0.04907
in steps 1, 2 and 3, and the final E_4 = 0.049059.
"""

import numpy as np

from _bap import clenshaw, remez
from mhb.figlib import FULL, figure, style


def f(x):
    return np.sqrt(np.maximum(np.asarray(x, float) + 1, 0))


H = []
C, E, MX, REF = remez(f, 4, rel=1e-12, history=H)
X = np.linspace(-1, 1, 4001)
ERRS = [f(X) - clenshaw(c, X) for c, _, _ in H[:3]]
LEV = [abs(e) for _, e, _ in H[:3]]
MAX = [float(np.abs(e).max()) for e in ERRS]
assert np.allclose(LEV, [0.0224, 0.04808, 0.04904], atol=5e-5)
assert np.allclose(MAX, [0.0798, 0.05407, 0.04907], atol=5e-5) and abs(MX - 0.049059) < 1e-6

ALT = ("Three plots side by side over x from -1 to 1, each of an error curve with six dots and two dashed lines. "
       "(a) Step 1: the dots lie on the dashed lines at plus and minus 0.022, but the curve swings out to -0.08 near "
       "x = -1. (b) Step 2: the dashed lines are at 0.048 and the curve passes them only a little. (c) Step 3: the "
       "curve touches the dashed lines at 0.049 at six points, so it equioscillates to the eye.")


@figure("c1-bap-remez", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def remez_steps(a, b, c):
    for k, ax in enumerate((a, b, c)):
        ax.axes(-1, 1, -0.09, 0.09, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[-0.05, 0, 0.05],
                origin=(-1, -0.09), zero="", over=0.06, grid=True)
        for y in (LEV[k], -LEV[k]):
            ax.segment((-1, y), (1, y), color="muted", width=style.CONSTR, dash="dashed")
        ax.curve([(float(t), float(e)) for t, e in zip(X[::10], ERRS[k][::10])], color="accent", width=style.CURVE)
        ref = H[k][2]
        ev = f(ref) - clenshaw(H[k][0], ref)
        for x, e in zip(ref, ev):
            ax.point((float(x), float(e)), r=1.4)
        ax.caption = f"step {k + 1}"
