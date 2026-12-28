"""F13, Chapter 11, fig:pdic-veblen. The values of the first three Veblen functions on one line each.
"""

from mhb.figlib import FULL, figure

Z = ()   # a code is a tuple of terms (index, argument), as in the package examples/F13/veblen


def cmp(x, y):
    for s, t in zip(x, y):
        if c := cmp_term(s, t):
            return c
    return (len(x) > len(y)) - (len(x) < len(y))


def cmp_term(s, t):
    c = cmp(s[0], t[0])
    return cmp(s[1], t[1]) if c == 0 else cmp(s[1], (t,)) if c < 0 else cmp((s,), t[1])


def phi(a, b):
    return b if len(b) == 1 and cmp(b[0][0], a) > 0 else ((a, b),)


def add(x, y):
    return tuple(t for t in x if cmp_term(t, y[0]) >= 0) + y if y else x


ONE = phi(Z, Z)
TWO = add(ONE, ONE)
W = phi(Z, ONE)


def val(a, b):
    return phi(a, b)


V0, V1 = phi(TWO, Z), phi(TWO, ONE)
E0, E1, EW = phi(ONE, Z), phi(ONE, ONE), phi(ONE, W)
NEXT = phi(ONE, add(V0, ONE))
S = r"{+}1"
NAME = {ONE: "1", W: r"\omega", E0: r"\varepsilon_0", phi(Z, add(E0, ONE)): r"\omega^{\varepsilon_0+1}", E1: r"\varepsilon_1", EW: r"\varepsilon_{\omega}",
        V0: r"\varphi_2(0)", phi(Z, add(V0, ONE)): r"\omega^{\varphi_2(0)+1}", NEXT: r"\varepsilon_{\varphi_2(0)+1}", V1: r"\varphi_2(1)"}
NAME_ARG = NAME | {Z: "0", add(E0, ONE): r"\varepsilon_0" + S, add(V0, ONE): r"\varphi_2(0)" + S}
LINE = list(NAME)
GAPS = [W, E1, EW, NEXT]   # dots after these
assert all(cmp(a, b) < 0 for a, b in zip(LINE, LINE[1:])) and all(len(a) == 1 for a in LINE)


def arg(k, a):
    """The argument b with phi_k(b) = a, or None if a is not a value of phi_k."""
    i, b = a[0]
    c = cmp(i, k)
    return b if c == 0 else a if c > 0 else None


ROWS = [[(a, arg(k, a)) for a in LINE if arg(k, a) is not None] for k in (Z, ONE, TWO)]
assert [len(r) for r in ROWS] == [10, 6, 2]
for k, r in zip((Z, ONE, TWO), ROWS):
    assert all(phi(k, b) == a for a, b in r)

HI = 2.35
ALT = ("Three horizontal lines, one below the other, with the values of the functions with the indices 0, 1 and 2, not to scale. The top line has ten points with their names above them: "
       "1, omega, epsilon zero, a power of omega, epsilon one, epsilon omega, the first value of the function with index 2, a power of omega, the next epsilon number, and the second value of the function with index 2. "
       "The middle line keeps six of them, all but 1, omega and the two powers. The bottom line keeps two. The points that the function of a line does not move are colored, and a dashed line goes from each of them down to the "
       "same ordinal on the next line. Below each point stands its argument in gray.")


@figure("f13-pdic-veblen", size=(FULL, HI), alt=ALT)
def veblen(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    x0, x1 = 1.15, w - 0.65
    slot, i = {}, 0
    for a in LINE:
        slot[a] = i
        i += 1.45 if a in GAPS else 1
    top = slot[LINE[-1]]
    at = {a: x0 + (x1 - x0) * s / top for a, s in slot.items()}
    ys = [h - 0.9, h - 2.95, h - 4.95]
    for k, (r, y) in enumerate(zip(ROWS, ys)):
        c.segment((x0 - 0.3, y), (x1 + 0.3, y), color="light", width=0.9)
        c.label((0.3, y), rf"\varphi_{k}", pos="center", size="normalsize")
        for a, b in r:
            fixed = a == b
            col = "accent" if fixed else "ink"
            if fixed and k < 2:
                c.segment((at[a], y - 0.12), (at[a], ys[k + 1] + 0.12), color="muted", width=0.6, dash="dashed")
            c.point((at[a], y), color=col)
            if k == 0:
                c.label((at[a], y + 0.45), NAME[a], pos="center", size="small", color=col)
            c.label((at[a], y - 0.42), NAME_ARG[b], pos="center", size="footnotesize", color="muted", halo=True)
