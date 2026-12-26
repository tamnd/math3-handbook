"""C9, Chapter 4, fig:hmsg-polynomials. Two message polynomials over the field with 1019 elements.

The program evaluates P_m(x) = 3x^3 + 141x^2 + 2x for m = (3, 141), and P_m'(x) + 912 = 500x^3 + 27x^2 + 2x + 912
for m' = (500, 27), at every x in F_1019. It asserts that the two agree at exactly the points 345, 490 and 664, that
this is at most the degree 3, and that the pads t - P_m(x) for the tag t = 993 of m' are 712, 1016 and 433.
"""

from mhb.figlib import figure, style

Q = 1019


def poly(m, x):
    """The message polynomial m_1 x^(s+1) + ... + m_s x^2 + s x, by Horner's rule."""
    y = 0
    for b in m:
        y = (y + b) * x % Q
    return (y + len(m)) * x % Q


A = [poly((3, 141), x) for x in range(Q)]
B = [(poly((500, 27), x) + 912) % Q for x in range(Q)]
ROOTS = [x for x in range(Q) if A[x] == B[x]]
assert ROOTS == [345, 490, 664] and len(ROOTS) <= 3
assert poly((3, 141), 345) == (886 - 712) % Q and poly((500, 27), 345) == (993 - 712) % Q
assert [(993 - poly((500, 27), x)) % Q for x in ROOTS] == [712, 1016, 433]

ALT = ("Two clouds of 1019 dots each over the square from 0 to 1018 in both directions: small blue dots for the "
       "values of P_m and larger orange dots for the values of the other polynomial plus 912. Both clouds look like "
       "noise. Three rings with a black dot inside mark the only points where a blue dot and an orange dot coincide, at x = 345, 490 and "
       "664.")


@figure("c9-hmsg-polynomials", size=(4.6, 3.0), aspect="auto", alt=ALT)
def polynomials(c):
    c.axes(0, 1060, 0, 1080, xlabel="x", ylabel="y", xticks=(250, 500, 750, 1000), yticks=(250, 500, 750, 1000),
           zero="0", over=0.0)
    c.scatter([(x, B[x]) for x in range(Q)], color="series2", r=1.5)
    c.scatter([(x, A[x]) for x in range(Q)], color="series1", r=0.8)
    for x, pos in zip(ROOTS, ("above", "above", "above")):
        c.point((x, A[x]), f"{x}", pos=pos, color="ink", hollow=True, r=4.5, size="footnotesize", halo=True)
        c.point((x, A[x]), color="ink", r=1.8)
