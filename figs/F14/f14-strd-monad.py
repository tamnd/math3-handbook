"""F14, Chapter 3, fig:strd-monad. The unit, the product and the associative law of the monad R L of an adjunction.

The category D is shaded; it lies between a strand R and the strand L that follows it. The program checks that the two
counits of the associative law join a strand L with the next strand R, and that two strands R, L remain.
"""

from mhb.figlib import FULL, figure

from _strings14 import down, frame, shade, strand, turn


def join(word, i):
    """The word after a counit has joined the strands i and i + 1."""
    assert word[i:i + 2] == "LR"
    return word[:i] + word[i + 2:]


assert join("RLRL", 1) == "RL"
assert join(join("RLRLRL", 3), 1) == join(join("RLRLRL", 1), 1) == "RL"

TOP = 2.6
ALT = ("Four pictures with a shaded region. First, the unit: an arc, open below, with the ends R and L and the shaded "
       "region inside. Second, the product: four strands R, L, R, L come from above, the two in the middle are joined by "
       "a turn, and the outer two go down. Third and fourth, with an equality sign between them: six strands R, L, R, L, "
       "R, L come from above, the strands 2 and 3 are joined, and the strands 4 and 5 are joined. In the third picture "
       "the turn on the right is higher, and in the fourth picture the turn on the left is higher.")


@figure("f14-strd-monad", size=(FULL, 1.75), alt=ALT)
def monad(a):
    def name(x, y, tex, pos):
        a.label((x, y), tex, pos=pos, size="footnotesize")

    def product(x0, gap, depths):
        """Strands R L ... R L from above at x0 + gap / 2 + i gap, with a turn of the given depth at each inner pair."""
        n = 2 * len(depths) + 2
        xs = [x0 + (i + 0.5) * gap for i in range(n)]
        m, bend = x0 + n * gap / 2, min(depths) - 0.1      # below bend the outer strands come together
        first = [(xs[0], TOP)] + down([(xs[0], bend), (m - 0.4, 0.0)])
        last = [(xs[-1], TOP)] + down([(xs[-1], bend), (m + 0.4, 0.0)])
        turns = []
        for k, y in enumerate(depths):
            l, r = xs[2 * k + 1], xs[2 * k + 2]
            turns.append([(l, TOP)] + turn(l, r, y, -0.3) + [(r, TOP)])
        shade(a, first + last[::-1] + [p for t in reversed(turns) for p in reversed(t)])
        for s in [first, last] + turns:
            strand(a, s)
        frame(a, x0, 0.0, x0 + n * gap, TOP)
        for i, x in enumerate(xs):
            name(x, TOP, "RL"[i % 2], "above")
        name(m - 0.4, 0.0, "R", "below")
        name(m + 0.4, 0.0, "L", "below")
        return m

    arc = [(0.35, 0.0)] + turn(0.35, 1.15, 1.2, 0.5) + [(1.15, 0.0)]
    shade(a, arc)
    strand(a, arc)
    frame(a, 0.0, 0.0, 1.5, TOP)
    name(0.35, 0.0, "R", "below")
    name(1.15, 0.0, "L", "below")
    m = product(2.2, 0.55, (1.5,))
    b = product(5.1, 0.5, (1.1, 1.95))
    d = product(8.9, 0.5, (1.95, 1.1))
    a.label((8.5, TOP / 2), "=", pos="center", size="small")
    for x, tex in ((0.75, r"\eta"), (m, r"\mu"), (b, r"\mu \circ T \mu"), (d, r"\mu \circ \mu T")):
        a.label((x, -0.95), tex, pos="center", size="small")
