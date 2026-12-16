"""A4, Chapter 10, fig:canf-dictionary. The dictionary between finite abelian groups and operators.

Five rows. Each row has a notion over Z on the left, its partner over F[x] on the right, and in the middle the
result of Chapter 9 that proves both. The method: the program checks every row on one example of each side, the
group G = Z/2 + Z/12 and the matrix B = I_2 + [[0, -1], [1, 0]] of ex:canf-rational, with the invariant factors 2, 12
and x - 1, x^3 - x^2 + x - 1.
"""

from math import gcd, lcm, prod

import numpy as np

from mhb.figlib import FULL, figure

# the group side: Z/2 + Z/12
D = [2, 12]
assert all(D[i + 1] % D[i] == 0 for i in range(len(D) - 1))
assert prod(D) == 24                                                  # the order
ELEMS = [(a, b) for a in range(2) for b in range(12)]
ORDERS = [lcm(2 // gcd(a, 2), 12 // gcd(b, 12)) for a, b in ELEMS]
assert max(ORDERS) == D[-1]                                           # the exponent is d_t
P2 = [e for e, o in zip(ELEMS, ORDERS) if 8 % o == 0]                 # the 2-part
P3 = [e for e, o in zip(ELEMS, ORDERS) if 3 % o == 0]                 # the 3-part
assert len(P2) * len(P3) == 24 and len(P2) == 8 and len(P3) == 3      # G = G_2 + G_3 = (Z/2 + Z/4) + Z/3

# the operator side: B with chi = (x - 1)^2 (x^2 + 1)
B = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])
I4 = np.eye(4, dtype=int)
assert [round(a) for a in np.poly(B)] == [1, -2, 2, -2, 1]           # chi = (x - 1)(x^3 - x^2 + x - 1)
assert not (B @ B @ B - B @ B + B - I4).any()                         # m_B = d_s kills B
assert (B - I4).any() and (B @ B + I4).any()
K1 = np.linalg.matrix_rank(B - I4)
K2 = np.linalg.matrix_rank(B @ B + I4)
assert (4 - K1) + (4 - K2) == 4                                       # V = ker(B - I) + ker(B^2 + I)

ROWS = [
    (r"G \cong \mathbb{Z}/(d_1) \oplus \dots \oplus \mathbb{Z}/(d_t)", r"\text{structure theorem}",
     r"A \sim C(d_1) \oplus \dots \oplus C(d_s)"),
    (r"G \cong \textstyle\bigoplus \mathbb{Z}/(p^e)", r"\text{elementary divisors}",
     r"A \sim \textstyle\bigoplus C(q^e)"),
    (r"G \cong H \iff \text{same } d_i", r"\text{uniqueness}", r"A \sim B \iff \text{same } d_i"),
    (r"\text{exponent of } G = d_t", r"\text{annihilator}", r"m_A = d_s"),
    (r"G = \textstyle\bigoplus_p G_p", r"\text{Chinese remainder}", r"V = \textstyle\bigoplus_q \ker q(A)^k"),
]

ALT = ("A table of five rows with two columns, headed Z and F[x], joined through a middle column. Row 1: G is a sum "
       "of Z mod d i, structure theorem, A is similar to a sum of companion matrices C of d i. Row 2: G is a sum of Z "
       "mod p to the e, elementary divisors, A is similar to a sum of C of q to the e. Row 3: G is isomorphic to H "
       "exactly when they have the same d i, uniqueness, A is similar to B exactly when they have the same d i. Row 4: "
       "the exponent of G is d t, annihilator, m A is d s. Row 5: G is the sum of its p-parts, Chinese remainder, V is "
       "the sum of the kernels of q(A) to the k.")

XL, XM, XR, DY = 0.0, 1.9, 3.8, 0.42


@figure("a4-canf-dictionary", size=(FULL, 2.4), alt=ALT)
def dictionary(c):
    c.label((XL, 0.05), r"\text{over } \mathbb{Z}", pos="above left", size="footnotesize", color="muted")
    c.label((XR, 0.05), r"\text{over } F[x]", pos="above right", size="footnotesize", color="muted")
    for i, (left, mid, right) in enumerate(ROWS):
        y = -(i + 0.5) * DY
        c.label((XL, y), left, pos="left", size="footnotesize")
        c.label((XM, y), mid, pos="center", size="footnotesize", color="accent")
        c.label((XR, y), right, pos="right", size="footnotesize")
        c.arrow((XM - 0.85, y), (XL + 0.08, y), color="muted", width=0.5)
        c.arrow((XM + 0.85, y), (XR - 0.08, y), color="muted", width=0.5)
