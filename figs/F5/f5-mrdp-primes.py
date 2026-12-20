"""F5, Chapter 13, fig:mrdp-primes. The 14 equations of Jones, Sato, Wada and Wiens (jones1976).

The equations are written once, as Python expressions in the unknowns a, ..., z; the program prints them in TeX
and also expands them as polynomials. It checks that there are 14 equations in 26 unknowns, that the polynomial
(k + 2)(1 - alpha_1^2 - ... - alpha_14^2) has degree 25, and which equations have the Pell form D y^2 + 1 - x^2:
those are built by pell_form, and they are 4 to 8 and 10. Those equations are drawn in the accent colour.
"""
import re
import string

from mhb.figlib import FULL, figure, tint


class Poly:
    """A polynomial with integer coefficients in the unknowns a, ..., z: a dict from exponent tuples to
    coefficients."""

    def __init__(self, terms):
        self.t = {m: v for m, v in terms.items() if v}

    @staticmethod
    def of(x):
        return x if isinstance(x, Poly) else Poly({(0,) * 26: x})

    def __add__(self, o):
        o, t = Poly.of(o), dict(self.t)
        for m, v in o.t.items():
            t[m] = t.get(m, 0) + v
        return Poly(t)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -v for m, v in self.t.items()})

    def __sub__(self, o):
        return self + -Poly.of(o)

    def __rsub__(self, o):
        return Poly.of(o) - self

    def __mul__(self, o):
        o, t = Poly.of(o), {}
        for m1, v1 in self.t.items():
            for m2, v2 in o.t.items():
                m = tuple(i + j for i, j in zip(m1, m2))
                t[m] = t.get(m, 0) + v1 * v2
        return Poly(t)

    __rmul__ = __mul__

    def __pow__(self, k):
        out = Poly.of(1)
        for _ in range(k):
            out = out * self
        return out

    def degree(self):
        return max(sum(m) for m in self.t)

    def unknowns(self):
        return {string.ascii_lowercase[i] for m in self.t for i, e in enumerate(m) if e}


VARS = {ch: Poly({tuple(int(i == k) for i in range(26)): 1}) for k, ch in enumerate(string.ascii_lowercase)}


def top_level_sum(s):
    depth = 0
    for k, ch in enumerate(s):
        depth += {"(": 1, ")": -1}.get(ch, 0)
        if depth == 0 and k > 0 and ch in "+-":
            return True
    return False


def par(s):
    return f"({s})" if top_level_sum(s) else s


def base(s):
    return s if re.fullmatch(r"[a-z0-9]+", s) else f"({s})"


FORMS = set()


def pell_form(D, y, x):
    """The equation D y^2 + 1 - x^2 = 0, as an expression, noted in FORMS."""
    e = f"{par(D)}*{base(y)}**2 + 1 - {base(x)}**2"
    FORMS.add(e)
    return e


EQS = [
    "w*z + h + j - q",
    "(g*k + 2*g + k + 1)*(h + j) + h - z",
    "2*n + p + q + z - e",
    pell_form("16*(k + 1)**3*(k + 2)", "n + 1", "f"),
    pell_form("e**3*(e + 2)", "a + 1", "o"),
    pell_form("a**2 - 1", "y", "x"),
    pell_form("a**2 - 1", "4*r*y**2", "u"),
    pell_form("(a + u**2*(u**2 - a))**2 - 1", "n + 4*d*y", "x + c*u"),
    "n + l + v - y",
    pell_form("a**2 - 1", "l", "m"),
    "a*i + k + 1 - l - i",
    "p + l*(a - n - 1) + b*(2*a*n + 2*a - n**2 - 2*n - 2) - m",
    "q + y*(a - p - 1) + s*(2*a*p + 2*a - p**2 - 2*p - 2) - x",
    "z + p*l*(a - p) + t*(2*a*p - p**2 - 1) - p*m",
]
PELL = [i + 1 for i, e in enumerate(EQS) if e in FORMS]
ALPHA = [eval(e, {}, VARS) for e in EQS]
POLY = (VARS["k"] + 2) * (1 - sum((a ** 2 for a in ALPHA), Poly.of(0)))
assert len(EQS) == 14
assert set().union(*(a.unknowns() for a in ALPHA)) == set(string.ascii_lowercase)
assert POLY.degree() == 25
assert PELL == [4, 5, 6, 7, 8, 10]
DEG = [a.degree() for a in ALPHA]
assert max(DEG) == 12 and DEG.index(12) == 7 and DEG.count(12) == 1


def tex(e):
    return e.replace("**", "^").replace("*", "")


ALT = ("Fourteen numbered polynomial equations in two columns, each of the form expression = 0 in unknowns from a to "
       "z. Equations 4 to 8 and 10, in colour, have the form D y squared plus 1 minus x squared, the Pell form; "
       "the longest, equation 8, has degree 12.")

DY = 0.42


@figure("f5-mrdp-primes", size=(FULL, 1.8), alt=ALT)
def primes(c):
    c.view(-0.2, 10.6, -3.0, 0.3)
    for i, e in enumerate(EQS):
        col, row = divmod(i, 7)
        x, y = 0.05 + 5.4 * col, -row * DY
        color = "accent" if i + 1 in PELL else "ink"
        c.label((x, y), f"{i + 1}.", pos="left", size="scriptsize", color="muted")
        c.label((x, y), tex(e) + " = 0", pos="right", size="scriptsize", color=color)
    c.path([(5.2, 0.15), (5.2, -2.75)], color=tint("muted", 0.5), width=0.3)
