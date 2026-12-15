"""S21, Chapter 3, fig:cmb-stars. Three shares of 7 equal apples among 3 children, each drawn as a row of 7 stars
and 2 bars, with the share on the right."""

from mhb.figlib import FULL, figure

SHARES = [(2, 4, 1), (7, 0, 0), (0, 3, 4)]


def row(share):
    """The row of stars and bars of a share, as a string of * and |."""
    return "|".join("*" * x for x in share)


@figure("s21-cmb-stars", size=(FULL * 0.75, 1.2), alt="Three rows of nine symbols. The first row is two stars, a bar, four stars, a bar and one star, with the share 2, 4, 1. The second row is seven stars and two bars at the end, with the share 7, 0, 0. The third row is a bar, three stars, a bar and four stars, with the share 0, 3, 4.")
def stars(c):
    for i, share in enumerate(SHARES):
        r = row(share)
        assert len(r) == 9 and r.count("|") == 2 and sum(share) == 7
        assert tuple(len(part) for part in r.split("|")) == share
        y = -0.4 * i
        for j, ch in enumerate(r):
            x = 0.32 * j
            if ch == "*":
                c.label((x, y), r"\bigstar", pos="center", size="small")
            else:
                c.path([(x, y - 0.15), (x, y + 0.15)], color="accent", width=1.4)
        c.label((3.5, y), r"(%d, %d, %d)" % share, pos="center", size="small")
