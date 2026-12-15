"""S20, Chapter 1, fig:npt-timeline (notes.md).

The growth of the collection of sequences of N. J. A. Sloane, from the OEIS wiki page "Welcome": cards from 1964,
a book of 2372 sequences in 1973, a book of 5487 sequences in 1995, on the Internet from 1996, and more than
400 000 sequences in 2026. The events are placed on a time line by year.
"""
from mhb.figlib import FULL, figure

EVENTS = [
    (1964, "1964", "file cards"),
    (1973, "1973", "book, 2372"),
    (1995, "1995", "book, 5487"),
    (1996, "1996", "on the Internet"),
    (2026, "2026", "over 400\\,000"),
]
years = [e[0] for e in EVENTS]
assert years == sorted(years) and years[0] == 1964 and years[-1] == 2026
S = 0.1                       # one year is 0.1 units


@figure("s20-npt-timeline", size=(FULL * 0.9, 1.0), aspect="equal", alt="A time line from 1960 to 2030. Marks at 1964, file cards; 1973, a book with 2372 sequences; 1995, a book with 5487 sequences; 1996, the collection goes on the Internet; 2026, more than 400 000 sequences.")
def timeline(c):
    c.path([(1960 * S, 0), (2030 * S, 0)], color="ink", arrow="->")
    for i, (y, yl, what) in enumerate(EVENTS):
        c.point((y * S, 0), color="accent", r=2.2)
        if y == 1995:
            c.text((y * S, 0), f"{yl}: {what}", pos="below left", size="scriptsize", color="accent")
        elif y == 1996:
            c.text((y * S, 0), f"{yl}: {what}", pos="above right", size="scriptsize", color="accent")
        else:
            c.label((y * S, 0), yl, pos="below", size="scriptsize")
            c.text((y * S, 0), what, pos="above", size="scriptsize", color="accent")
