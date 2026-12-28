"""F13, Chapter 11, fig:pdic-opening. The function "omega to the power" on some ordinals up to the third epsilon number.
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


def eps(b):
    return phi(ONE, b)


def pw(a):
    return phi(Z, a)


ROW = [(Z, "0"), (ONE, "1"), (W, r"\omega"), (pw(W), r"\omega^{\omega}"), (pw(pw(W)), r"\omega^{\omega^{\omega}}"), None]
for k in (Z, ONE):
    n, e = len(k), eps(k)
    s = add(e, ONE)
    ROW += [(e, rf"\varepsilon_{n}"), (s, rf"\varepsilon_{n}{{+}}1"), (pw(s), rf"\omega^{{\varepsilon_{n}+1}}"), None]
ROW += [(eps(TWO), r"\varepsilon_2")]
KNOWN = [r for r in ROW if r]
assert all(cmp(a, b) < 0 for (a, _), (b, _) in zip(KNOWN, KNOWN[1:]))
FIXED = [t for a, t in KNOWN if pw(a) == a]
assert FIXED == [r"\varepsilon_0", r"\varepsilon_1", r"\varepsilon_2"]

HI = 1.8
ALT = ("Two horizontal lines, one above the other, with the same ordinals from left to right, not to scale: 0, 1, omega, two towers of powers of omega, then dots, "
       "the first epsilon number, its successor, the power of omega with this exponent, dots, the second epsilon number, its successor and its power, dots, and the third "
       "epsilon number. Gray arrows lead from the lower line up to the right, from each ordinal to the power of omega with it as exponent. The arrows from a tower and from the "
       "powers end at dots. At the three epsilon numbers the arrows are colored and stand upright.")


@figure("f13-pdic-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    x0, x1, lo, hi = 0.75, w - 0.35, 0.8, h - 0.8
    dx = (x1 - x0) / (len(ROW) - 1)
    at = {r[0]: x0 + dx * i for i, r in enumerate(ROW) if r}
    for y, up in ((lo, -1), (hi, 1)):
        for i in range(len(ROW) - 1):
            c.segment((x0 + dx * i, y), (x0 + dx * (i + 1), y), color="muted", width=0.5, dash="dotted" if None in (ROW[i], ROW[i + 1]) else "solid")
        for a, t in KNOWN:
            col = "accent" if t in FIXED else "ink"
            c.point((at[a], y), color=col)
            c.label((at[a], y + up * 0.42), t, pos="center", size="small", color=col)
        for i, r in enumerate(ROW):
            if r is None:
                c.label((x0 + dx * i, y + up * 0.42), r"\cdots", pos="center", size="small", color="muted")
    for i, r in enumerate(ROW):
        if r is None:
            continue
        x = at[r[0]]
        if r[1] in FIXED:
            c.arrow((x, lo + 0.12), (x, hi - 0.12), color="accent", width=1.4)
            continue
        end = at.get(pw(r[0]), x0 + dx * (i + 1))   # the powers that are not in the list lie in the dots
        assert end > x
        d = ((end - x) ** 2 + (hi - lo) ** 2) ** 0.5
        ux, uy = (end - x) / d, (hi - lo) / d
        c.arrow((x + 0.12 * ux, lo + 0.12 * uy), (end - 0.12 * ux, hi - 0.12 * uy), color="muted", width=0.7)
    c.text((0.2, hi), r"$\omega^{\alpha}$", size="small", color="muted")
    c.text((0.2, lo), r"$\alpha$", size="small", color="muted")
