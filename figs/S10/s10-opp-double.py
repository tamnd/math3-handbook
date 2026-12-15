"""S10, Chapter 2, fig:opp-double. The opposite of the opposite: 3 goes to -3 over the line, and -3 comes back to
3 under the line. So -(-3) = 3."""

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line
from s10kit_opp import arch

U = 0.5
A = 3


@figure("s10-opp-double", size=(FULL, 1.9), alt="A number line from -5 to 5. An arrow over the line goes from 3 to -3, marked the opposite of 3. An arrow under the line goes from -3 back to 3, marked the opposite of -3.")
def double(c):
    X = signed_line(c, -5, 5, unit=U)
    dot(c, X, A)
    dot(c, X, -A)
    arch(c, X, A, -A, up=True, label=r"-3 \text{ is the opposite of } 3", rise=0.7)
    arch(c, X, -A, A, y=-0.45, up=False, label=r"-(-3) = 3", rise=0.55, dash="dashed")
    assert -(-A) == A
