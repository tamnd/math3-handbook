"""The data of S13 Chapter 3, and a marker for a centre: a vertical line from the scale up to a short text."""

POCKET = [5, 10, 10, 10, 15, 15, 20, 20, 25, 120]
GOALS = {0: 3, 1: 6, 2: 5, 3: 4, 4: 2}
ODD = [12, 15, 9, 20, 14, 11, 18]
EVEN = ODD + [25]
SHIFT = [2, 3, 3, 4, 6]
WALK = [6, 7, 7, 8, 8, 8, 9, 9, 10]
WALK_BAD = [6, 7, 7, 8, 8, 8, 9, 9, 46]


def centre_mark(c, X, v, top: float, words: str, pos: str = "above", y: float = 0.0, dash: str | None = "dashed",
                color: str = "accent", size: str = "scriptsize"):
    """A line at the value v from the scale at height y up to `top`, with the words at its top end."""
    c.path([(X(v), y), (X(v), y + top)], color=color, width=1.0, dash=dash)
    c.text((X(v), y + top), words, pos=pos, size=size, gap=1.5)
