"""G6, Chapter 6, fig:rroc-pairing. The residues of v^(-n) omega at infinity on y^2 = x^5 - 1, for n = 1 to 5.

With x = 1/u, y = v/u^3 and v^2 = u - u^6 the program computes u as a power series in v with integer coefficients, then
dx/y = -u u'/v dv and x dx/y = -u'/v dv, and reads off the coefficients of v^(n - 1). It also checks that x, x^2 and y
have the principal parts v^-2, v^-4 and v^-5.
"""

from mhb.figlib import FULL, figure

N = 14


def mul(a, b):
    c = [0] * N
    for i, s in enumerate(a):
        for j, t in enumerate(b):
            if s and t and i + j < N:
                c[i + j] += s * t
    return c


def power(a, k):
    r = [1] + [0] * (N - 1)
    for _ in range(k):
        r = mul(r, a)
    return r


def inverse(a):
    assert a[0] == 1
    r = [1] + [0] * (N - 1)
    for n in range(1, N):
        r[n] = -sum(a[k] * r[n - k] for k in range(1, n + 1))
    return r


V2 = [0, 0, 1] + [0] * (N - 3)
u = V2
for _ in range(4):                                   # u = v^2 + u^6
    u = [s + t for s, t in zip(V2, power(u, 6))]
assert u == [s + t for s, t in zip(V2, power(u, 6))] and u[2] == 1 and u[12] == 1 and u[3:12] == [0] * 9
du = [(k + 1) * u[k + 1] for k in range(N - 1)] + [0]
xdx = [-t for t in du[1:]] + [0]                     # x dx/y = -u'/v dv
dxy = mul(u, xdx)                                    # dx/y = u times this
RES = {"dx": [dxy[n - 1] for n in range(1, 6)], "xdx": [xdx[n - 1] for n in range(1, 6)]}
assert RES == {"dx": [0, 0, -2, 0, 0], "xdx": [-2, 0, 0, 0, 0]}
# x = v^-2 w with w = v^2/u, and y = v/u^3 = v^-5 w^3
w = inverse(u[2:] + [0, 0])
assert w[:5] == [1, 0, 0, 0, 0] and power(w, 2)[:4] == [1, 0, 0, 0] and power(w, 3)[:5] == [1, 0, 0, 0, 0]
FUNC = ["", "x", "", "x^2", "y"]

ALT = ("A table. The columns are v to the minus 1 to v to the minus 5. The row of dx/y has minus 2 in the column v to the "
       "minus 3 and 0 elsewhere. The row of x dx/y has minus 2 in the column v to the minus 1 and 0 elsewhere. The last "
       "row has the functions x, x squared and y in the columns 2, 4 and 5, and the word none in the columns 1 and 3.")


@figure("g6-rroc-pairing", size=(FULL * 0.8, 1.45), aspect="auto", alt=ALT)
def plot(c):
    for n in range(1, 6):
        if FUNC[n - 1] == "":
            c.region([(n - 0.5, 0.5), (n + 0.5, 0.5), (n + 0.5, 4.5), (n - 0.5, 4.5)], color="accent", k=0.88)
    for y in (3.5, 1.5):
        c.segment((-1.1, y), (5.5, y), color="ink", width=0.6)
    c.segment((0.5, 0.5), (0.5, 4.5), color="ink", width=0.6)
    for y, name, row in ((3, r"dx/y", RES["dx"]), (2, r"x \, dx/y", RES["xdx"])):
        c.label((-0.3, y), name, pos="center", size="footnotesize")
        for n, r in enumerate(row, 1):
            c.label((n, y), str(r), pos="center", size="footnotesize", color="accent" if r else "ink")
    c.text((-0.3, 1), "function", pos="center", size="footnotesize")
    for n in range(1, 6):
        c.label((n, 4), f"v^{{-{n}}}", pos="center", size="footnotesize")
        if FUNC[n - 1]:
            c.label((n, 1), FUNC[n - 1], pos="center", size="footnotesize")
        else:
            c.text((n, 1), "none", pos="center", size="footnotesize")
