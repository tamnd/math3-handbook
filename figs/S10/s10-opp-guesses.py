"""S10, Chapter 2, fig:opp-guesses. A jar holds 50 beans. Four guesses and their errors (guess minus 50): Mai 46
(-4), Leo 53 (+3), Kim 49 (-1), Ben 52 (+2). The best guess has the error with the smallest absolute value."""

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line

U = 0.5
TRUE = 50
GUESSES = [("Mai", 46), ("Leo", 53), ("Kim", 49), ("Ben", 52)]


@figure("s10-opp-guesses", size=(FULL, 1.4), alt="A number line of errors from -5 to 5. Mai's error -4, Kim's error -1, Ben's error 2 and Leo's error 3 are marked. Kim is closest to 0.")
def guesses(c):
    X = signed_line(c, -5, 5, unit=U)
    errs = {n: g - TRUE for n, g in GUESSES}
    assert min(errs, key=lambda n: abs(errs[n])) == "Kim"
    for n, e in errs.items():
        dot(c, X, e, label=rf"\text{{{n}}}")
    c.text((X(5.7), 0), "error", pos="right", size="footnotesize")
