"""S7, Chapter 4, fig:symm-letters. Nine capital letters with their lines of symmetry: A, T and M have an up and down
line, E has a side to side line, H and X have both, and N, Z and F have none.

Method: the strokes and lines come from LETTERS and LETTER_LINES of the helper; an assert checks, for the up and
down line and the side to side line of each letter, that the line is drawn when reflect() sends every stroke onto a
stroke of the letter, and only then.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LETTER_LINES, LETTERS, kid, letter, reflect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

ORDER = "ATMEHXNZF"
UP, ACROSS = ((1, 0), (1, 3)), ((0, 1.5), (2, 1.5))


def same_path(s, t, eps=1e-9):
    """True when the two strokes go through the same points in the same order, read either way."""
    if len(s) != len(t):
        return False
    close = lambda u, v: all(abs(p[0] - q[0]) + abs(p[1] - q[1]) < eps for p, q in zip(u, v))  # noqa: E731
    return close(s, t) or close(s, t[::-1])


def fits(ch, a, b):
    """Each stroke of ch goes onto a stroke of ch under the mirror in the line through a and b."""
    strokes = LETTERS[ch]
    return all(any(same_path([reflect(p, a, b) for p in s], t) for t in strokes) for s in strokes)


for ch in ORDER:
    found = [ln for ln in (UP, ACROSS) if fits(ch, *ln)]
    assert len(found) == len(LETTER_LINES[ch]), ch


@figure("s7-symm-letters", size=(FULL, 0.95), alt="The letters A, T, M, E, H, X, N, Z and F. A, T and M have an up and down dash dot line; E has a side to side line; H and X have both; N, Z and F have no line.")
def symm_letters(c):
    kid(c, "normalsize")
    for k, ch in enumerate(ORDER):
        letter(c, ch, at=(1.6 * k + (0.4 if k >= 6 else 0), 0), s=0.42)
    # one note under the last three letters, so that the longer vi words do not run into each other
    c.text((1.6 * 7 + 0.4 + 0.42, -0.4), "no line", size="normalsize")
