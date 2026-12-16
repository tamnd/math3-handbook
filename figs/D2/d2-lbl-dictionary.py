"""D2, Chapter 8, fig:lbl-dictionary. The unlabelled and the labelled dictionaries side by side.

The method: the program checks the two columns on the smallest class, one object of size 1 (B = x for the ordinary
series, A = x for the exponential series), up to size 6. In the unlabelled column the multisets and the cycles of one
atom number 1 for each size; the series exp(sum B(x^k)/k) and sum phi(k)/k log 1/(1 - B(x^k)) both give
1/(1 - x) there. In the labelled column the sets of atoms number 1 and the cycles of n atoms number (n - 1)!, the
coefficients of exp x and log 1/(1 - x). The terms with k = 1 of the unlabelled formulas are coloured in series1.
"""

from fractions import Fraction
from math import factorial

from mhb.figlib import FULL, figure, style

N = 6


def mul(a, b):
    return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(N + 1)]


def exp_series(a):
    # e = exp(a) with a[0] = 0, from n e_n = sum k a_k e_{n-k}
    e = [Fraction(1)] + [Fraction(0)] * N
    for n in range(1, N + 1):
        e[n] = sum(k * a[k] * e[n - k] for k in range(1, n + 1)) / n
    return e


def log_inv(a):
    # log 1/(1 - a) = sum a^j/j
    out, p = [Fraction(0)] * (N + 1), [Fraction(1)] + [Fraction(0)] * N
    for j in range(1, N + 1):
        p = mul(p, a)
        out = [o + q / j for o, q in zip(out, p)]
    return out


X = [Fraction(0), Fraction(1)] + [Fraction(0)] * (N - 1)
PHI = {1: 1, 2: 1, 3: 2, 4: 2, 5: 4, 6: 2}
mset = exp_series([Fraction(0)] + [Fraction(1, n) for n in range(1, N + 1)])
assert mset == [1] * (N + 1)
cyc = [sum(Fraction(PHI[k], k) * Fraction(1, n // k) for k in range(1, n + 1) if n % k == 0) for n in range(N + 1)]
assert cyc[1:] == [1] * N
assert [e * factorial(n) for n, e in enumerate(exp_series(X))] == [1] * (N + 1)
assert [v * factorial(n) for n, v in enumerate(log_inv(X))][1:] == [factorial(n - 1) for n in range(1, N + 1)]

C = r"\color{series1}"
ROWS = [
    ("sum", rf"{C} \mathcal{{A}} + \mathcal{{B}} \colon A(x) + B(x)", rf"{C} \mathcal{{A}} + \mathcal{{B}} \colon A(x) + B(x)"),
    ("product", rf"{C} \mathcal{{A}} \times \mathcal{{B}} \colon A(x) \, B(x)",
     rf"{C} \mathcal{{A}} \star \mathcal{{B}} \colon A(x) \, B(x)"),
    ("sequence", rf"{C} \operatorname{{SEQ}}(\mathcal{{B}}) \colon \frac{{1}}{{1 - B(x)}}",
     rf"{C} \operatorname{{SEQ}}(\mathcal{{A}}) \colon \frac{{1}}{{1 - A(x)}}"),
    ("set", r"\operatorname{MSET}(\mathcal{B}) \colon \exp \Bigl( {" + C + r" B(x)} + \sum_{k \ge 2} \frac{B(x^k)}{k} \Bigr)",
     rf"{C} \operatorname{{SET}}(\mathcal{{A}}) \colon \exp A(x)"),
    ("cycle", r"\operatorname{CYC}(\mathcal{B}) \colon {" + C + r" \log \frac{1}{1 - B(x)}} + \sum_{k \ge 2} "
     r"\frac{\varphi(k)}{k} \log \frac{1}{1 - B(x^k)}",
     rf"{C} \operatorname{{CYC}}(\mathcal{{A}}) \colon \log \frac{{1}}{{1 - A(x)}}"),
]

ALT = ("A table with five rows and three columns: the construction, its operation on ordinary generating functions "
       "for unlabelled classes, and its operation on exponential generating functions for labelled classes. The sum, "
       "the product and the sequence have the same operations in both columns. The multiset gives the exponential of "
       "B(x) plus the sum over k at least 2 of B(x^k)/k, and the labelled set gives exp A(x). The cycle gives log "
       "1/(1 - B(x)) plus a sum over k at least 2 with Euler's function, and the labelled cycle gives log 1/(1 - A(x)). "
       "The labelled operations and the terms with k = 1 are coloured.")

H = 0.95
XU, XL = 5.6, 11.6


@figure("d2-lbl-dictionary", size=(FULL, 2.3), alt=ALT)
def dictionary(c):
    c.text((0, 0.62), "construction", size="footnotesize", color="muted")
    c.text((XU, 0.62), "unlabelled, ordinary", size="footnotesize", color="muted")
    c.text((XL, 0.62), "labelled, exponential", size="footnotesize", color="muted")
    c.segment((-1.1, 0.3), (14.0, 0.3), color="ink", width=style.CTRL)
    for i, (name, unl, lab) in enumerate(ROWS):
        y = -i * H
        c.text((0, y), name, size="footnotesize")
        c.label((XU, y), unl, pos="center", size="footnotesize")
        c.label((XL, y), lab, pos="center", size="footnotesize")
