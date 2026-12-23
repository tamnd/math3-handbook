"""T5, Chapter 10, fig:lpos-reduction. The reduction of t^-6 + t^-4 + t^-1 + 1 over F_2, one term in each step."""

from mhb.figlib import FULL, figure

START = {-6, -4, -1, 0}


def steps(a):
    """Yield (terms, moved exponent or None). A term with an even negative exponent moves to half its exponent."""
    a = set(a)
    while True:
        even = [e for e in sorted(a) if e < 0 and e % 2 == 0]
        yield set(a), (even[0] if even else None)
        if not even:
            return
        a ^= {even[0], even[0] // 2}


ROWS = list(steps(START))
assert [sorted(a) for a, _ in ROWS] == [[-6, -4, -1, 0], [-4, -3, -1, 0], [-3, -2, -1, 0], [-3, 0]]
assert [m for _, m in ROWS] == [-6, -4, -2, None]

ALT = ("Four rows over the exponents -6 to 0. The first row has dots at -6, -4, -1 and 0. An arrow leads from -6 to -3 in "
       "the second row, then one from -4 to -2 in the third row, and then one from -2 to -1 in the last row. There it "
       "meets the term at -1, and an open circle shows that both cancel. The last row has dots at -3 and 0.")


@figure("t5-lpos-reduction", size=(FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-6.7, 0.7, -0.8, 4.0)
    for e in range(-6, 1):
        c.segment((e, 0.0), (e, 3.35), color="light", width=0.5)
        c.label((e, 3.75), "1" if e == 0 else rf"t^{{{e}}}", pos="center", size="footnotesize", color="muted", gap=0)
    for k, (terms, moved) in enumerate(ROWS):
        y = 3.0 - k
        if moved is not None:
            new = moved // 2
            c.arrow((moved + 0.09 * -moved / 2, y - 0.18), (new - 0.09 * -moved / 2, y - 0.82), color="accent")
            if new in terms:
                c.point((new, y - 1), color="accent", hollow=True, r=2.4)
        for e in terms:
            c.point((e, y), color="accent" if e == moved else "ink", r=2.4)
