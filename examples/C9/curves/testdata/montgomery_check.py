# Check of the generic case in the proof of prop:eccp-montgomery-form
# (C9, Section 7.2). Run with: python3 montgomery_check.py (needs sympy).
#
# P1 = (x1, y1) and P2 = (x2, y2) lie on x^2 + y^2 = 1 + d x^2 y^2.
# We remove d with the equation of P1, so the equation of P2 becomes H = 0.
# For each identity we write the difference as one fraction and divide its
# numerator by H. A zero remainder means the numerator is a multiple of H,
# so the difference is 0 at every pair of points where it is defined.
from sympy import symbols, fraction, together, expand, reduced, simplify

x1, y1, x2, y2 = symbols("x1 y1 x2 y2")
d = (x1**2 + y1**2 - 1) / (x1**2 * y1**2)
A = 2 * (1 + d) / (1 - d)
B = 4 / (1 - d)


def psi(x, y):
    u = (1 + y) / (1 - y)
    return u, u / x


def edwards_sum(xa, ya, xb, yb):
    e = d * xa * xb * ya * yb
    return (xa * yb + ya * xb) / (1 + e), (ya * yb - xa * xb) / (1 - e)


H = expand(x1**2 * y1**2 * (x2**2 + y2**2 - 1) - (x1**2 + y1**2 - 1) * x2**2 * y2**2)

# Generic sum: u1 != u2, chord of the Montgomery curve B v^2 = u^3 + A u^2 + u.
u1, v1 = psi(x1, y1)
u2, v2 = psi(x2, y2)
lam = (v2 - v1) / (u2 - u1)
u3 = B * lam**2 - A - u1 - u2
v3 = lam * (u1 - u3) - v1
X3, Y3 = edwards_sum(x1, y1, x2, y2)
U3, V3 = psi(X3, Y3)
for name, expr in [("u of sum", u3 - U3), ("v of sum", v3 - V3),
                   ("sum on curve", X3**2 + Y3**2 - 1 - d * X3**2 * Y3**2)]:
    num, _ = fraction(together(expr))
    _, r = reduced(expand(num), [H], x1, x2, y1, y2, order="lex")
    print(name, "numerator is a multiple of H:", r == 0)
    assert r == 0

# Doubling: tangent slope; here only P1 occurs, and the difference is 0
# as a rational function once d is removed.
lam = (3 * u1**2 + 2 * A * u1 + 1) / (2 * B * v1)
u3 = B * lam**2 - A - 2 * u1
v3 = lam * (u1 - u3) - v1
X3, Y3 = edwards_sum(x1, y1, x1, y1)
U3, V3 = psi(X3, Y3)
for name, expr in [("u of double", u3 - U3), ("v of double", v3 - V3)]:
    z = simplify(expr)
    print(name, "difference is 0:", z == 0)
    assert z == 0
