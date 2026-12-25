"""F9, Chapter 11, fig:dsdt-open-game. The ranks of the positions in an open game."""

from mhb.figlib import FULL, figure, tint

ROWS = 4


def chain(n):
    """The ranks along the play in which I needs n ones and writes them, from the position of I after the number n."""
    out = [2 * n - 1 if n else 0]
    while out[-1] > 0:
        out.append(out[-1] - 1)
    return out


assert [chain(n)[0] for n in range(5)] == [0, 1, 3, 5, 7] and all(len(chain(n)) == max(2 * n, 1) for n in range(5))
R = 0.3

ALT = ("From the left: a circle with the rank omega plus 1, then a square with the rank omega. From the square edges go "
       "to the starts of four rows. The row for 0 is a circle with the rank 0. The row for 1 is a circle 1 and a square "
       "0. The row for 2 has the ranks 3, 2, 1, 0, and the row for 3 has the ranks 5, 4, 3, 2, 1, 0, where circles and "
       "squares alternate. Dots below show that the rows go on.")


@figure("f9-dsdt-open-game", size=(FULL * 0.95, 2.4), alt=ALT)
def open_game(c):
    def node(p, name, mine, size="footnotesize"):
        fill = tint("accent", 0.82) if mine else "white"
        if mine:
            c.circle(p, R * (1.45 if len(name) > 6 else 1), color="accent", width=1.0, fill=fill)
        else:
            c.polygon([(p[0] - R, p[1] - R), (p[0] + R, p[1] - R), (p[0] + R, p[1] + R), (p[0] - R, p[1] + R)],
                      color="ink", width=1.0, fill=fill)
        c.label(p, name, pos="center", size=size)

    root, name = (0.0, -1.5), (1.7, -1.5)
    c.arrow((root[0] + R * 1.55, root[1]), (name[0] - R * 1.1, name[1]), color="ink", width=0.8)
    for n in range(ROWS):
        y, ranks = -1.0 * n, chain(n)
        c.segment((name[0] + R * 1.05, name[1]), (3.9 - R * 1.1, y), color="muted", width=0.8)
        c.label(((name[0] + 3 * 3.9) / 4 - 0.1, (name[1] + 3 * y) / 4), str(n),
                pos="above left" if n == 0 else "above", size="scriptsize", gap=2)
        for i, r in enumerate(ranks):
            x = 3.9 + 1.15 * i
            if i:
                c.arrow((x - 1.15 + R * 1.1, y), (x - R * 1.1, y), color="ink", width=0.8)
            node((x, y), str(r), i % 2 == 0)
    c.segment((name[0] + R * 1.05, name[1] - 0.1), (3.6, -3.75), color="muted", width=0.8)
    c.label((3.9, -3.85), r"\vdots", pos="center", size="footnotesize")
    node(root, r"\omega + 1", True, "scriptsize")
    node(name, r"\omega", False)
    c.text((8.0, 0.0), "circle: I has the move", size="scriptsize", color="accent")
    c.text((8.0, -0.5), "square: II has the move", size="scriptsize")
