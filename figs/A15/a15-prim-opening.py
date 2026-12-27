"""A15, Chapter 1, fig:prim-opening. The two shuffles of twelve cards, place before to place after.

The program checks that both shuffles are permutations and that the pictures show the same maps as the text."""

from mhb.figlib import FULL, figure

N, H, W = 12, 0.46, 3.4


def turn(t):
    return N - 1 - t


def interleave(t):
    return 2 * t if t < 6 else 2 * N - 1 - 2 * t


assert sorted(map(turn, range(N))) == sorted(map(interleave, range(N))) == list(range(N))
assert [interleave(t) for t in range(N)] == [0, 2, 4, 6, 8, 10, 11, 9, 7, 5, 3, 1]
assert all(interleave(t) % 2 == (t >= 6) for t in range(N)) and interleave(0) == 0

ALT = ("Two pictures, each with two columns of the places 0 to 11, before the shuffle on the left and after it on the right. "
       "Left picture: solid arrows from t to 11 minus t, which all cross in one point. Right picture: solid arrows from 0, 1, "
       "2, 3, 4, 5 to 0, 2, 4, 6, 8, 10, and dashed arrows from 6, 7, 8, 9, 10, 11 to 11, 9, 7, 5, 3, 1.")


def draw(c, f, lower):
    for t in range(N):
        c.point((0, -t * H), str(t), pos="left", size="scriptsize", r=1.4)
        c.point((W, -t * H), str(t), pos="right", size="scriptsize", r=1.4)
        low = lower and t >= 6
        c.arrow((0.1, -t * H - (f(t) - t) * H * 0.1 / W), (W - 0.12, -f(t) * H + (f(t) - t) * H * 0.12 / W),
                color="accent" if low else "ink", dash="dashed" if low else "solid", width=0.8)
    c.text((0, 0.45), "before", size="scriptsize")
    c.text((W, 0.45), "after", size="scriptsize")


@figure("a15-prim-opening", size=(FULL, 2.9), panels=2, alt=ALT)
def opening(a, b):
    draw(a, turn, False)
    a.caption = "turn the deck round"
    draw(b, interleave, True)
    b.caption = "turn the lower half round and interleave"
