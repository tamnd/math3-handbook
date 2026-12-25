"""F9, Chapter 11, fig:dsdt-opening. The game with five bits, with the good moves of player I."""

from mhb.figlib import FULL, figure

# The horizontal step of each of the five moves, and the heights of the levels.
STEP = [0.8, 3.4, 0.7, 1.5, 0.6]
TOP = 5


def plays(p=()):
    """The plays in which I writes 1 first and then answers with opposite bits."""
    if len(p) == 5:
        return [p]
    if len(p) % 2:
        return plays(p + (0,)) + plays(p + (1,))
    return plays(p + ((1 - p[-1]) if p else 1,))


def place(p):
    return sum(STEP[i] * (1 if b else -1) for i, b in enumerate(p)), TOP - len(p)


PLAYS = plays()
assert len(PLAYS) == 4 and all(sum(p) == 3 for p in PLAYS)

ALT = ("A tree with the root at the top. One solid edge with the name 1 leads to the right. Then a dashed edge 0 to the "
       "left and a dashed edge 1 to the right follow, then one solid edge with the opposite bit, then again two dashed "
       "edges, and then one solid edge with the opposite bit. There are four ends, and below each of them is the "
       "number 3.")


@figure("f9-dsdt-opening", size=(FULL * 0.98, 2.7), alt=ALT)
def opening(c):
    done = set()
    for p in PLAYS:
        for n in range(1, 6):
            if p[:n] in done:
                continue
            done.add(p[:n])
            a, b = place(p[:n - 1]), place(p[:n])
            mine = n % 2 == 1
            c.segment(a, b, color="accent" if mine else "ink", width=1.5 if mine else 0.9,
                      dash="solid" if mine else "dashed")
            c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), str(p[n - 1]), pos="right" if p[n - 1] else "left",
                    size="footnotesize", color="accent" if mine else "ink", gap=12 if n == 2 else 5)
    for q in done | {()}:
        c.point(place(q), color="ink", r=1.9)
    for p in PLAYS:
        x, y = place(p)
        c.label((x, y), "3", pos="below", size="footnotesize", gap=5)
    for n in range(5):
        c.text((-6.6, TOP - n - 0.5), "I writes" if n % 2 == 0 else "II writes", size="scriptsize",
               color="accent" if n % 2 == 0 else "ink")
    c.text((-6.6, -0.32), "ones", size="scriptsize")
