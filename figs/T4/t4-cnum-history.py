"""T4, Chapter 11, fig:cnum-history.

A time line of the congruent number problem, with the events spaced evenly rather than to scale: Fibonacci's
triangle of area 5 (1225), Fermat's proof that 1 is not congruent (printed 1670), Heegner's primes (1952),
Tunnell's criterion (1983), Monsky's completion of the prime cases (1990), Heath-Brown's averages (1993 and
1994), and Tian's theorem (2014).

The method: the program checks that the years increase and places the events at equal steps, with the words
above and below the line by turns.
"""

from mhb.figlib import FULL, figure

EVENTS = [
    ("1225", "Fibonacci", "5 is congruent"),
    ("1670", "Fermat", "1 is not"),
    ("1952", "Heegner", "primes 5, 7 mod 8"),
    ("1983", "Tunnell", "the criterion"),
    ("1990", "Monsky", "all prime cases"),
    ("1993, 1994", "Heath-Brown", "averages"),
    ("2014", "Tian", "any number of primes"),
]
YEARS = [int(e[0][:4]) for e in EVENTS]
assert YEARS == sorted(YEARS) and len(EVENTS) == 7

ALT = ("A horizontal time line with seven evenly spaced marks, not to scale. 1225: Fibonacci, 5 is congruent. "
       "1670: Fermat, 1 is not. 1952: Heegner, primes 5 and 7 mod 8. 1983: Tunnell, the criterion. 1990: Monsky, "
       "all prime cases. 1993 and 1994: Heath-Brown, averages. 2014: Tian, any number of primes.")

STEP = 1.9


@figure("t4-cnum-history", size=(FULL, 1.4), aspect="equal", alt=ALT)
def history(c):
    c.view(-1.0, 6 * STEP + 1.0, -1.25, 1.25)
    c.segment((-0.6, 0), (6 * STEP + 0.6, 0), color="muted", width=0.8)
    for i, (year, who, what) in enumerate(EVENTS):
        x = i * STEP
        c.point((x, 0), color="accent", r=2.0)
        s = 1 if i % 2 == 0 else -1
        c.text((x, 0.28 * s), year, pos="above" if s > 0 else "below", size="footnotesize")
        c.text((x, 0.72 * s), who, pos="above" if s > 0 else "below", size="footnotesize")
        c.text((x, 1.08 * s), what, pos="above" if s > 0 else "below", size="footnotesize", color="muted")
