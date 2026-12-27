"""P7, Chapter 7, fig:dnkc-reflections. A path with 24 steps that touches 3 and later -3, and its two mirror images. The
program finds the times of the touches and checks the heights at the ends, 6 and 12.
"""

from mhb.figlib import FULL, figure

K = 3
STEPS = "UUDUUDDUDDDDUDDUDUUDUUDU"
PATH = [0]
for s in STEPS:
    PATH.append(PATH[-1] + (1 if s == "U" else -1))
assert len(STEPS) == 24 and PATH[-1] == 0
ONE = PATH.index(K)
TWO = PATH.index(-K, ONE)
assert max(PATH) == K and min(PATH) == -K and -K not in PATH[:ONE]
SECOND = [z if i <= ONE else 2 * K - z for i, z in enumerate(PATH)]
THIRD = [z if i <= TWO else 6 * K - z for i, z in enumerate(SECOND)]
assert SECOND[TWO] == 3 * K and SECOND[-1] == 2 * K and THIRD[-1] == 4 * K
assert SECOND.index(3 * K) == TWO

ALT = ("A thick path starts at 0, touches the line at k, then the line at -k, and ends at 0. A thin path leaves it at the first "
       "touch as its mirror image, rises to the line at 3k and ends at 2k. A dashed path leaves the thin one there as its mirror "
       "image and ends at 4k.")


@figure("p7-dnkc-reflections", size=(FULL * 0.95, 2.5), aspect="auto", alt=ALT)
def reflections(c):
    for y in (K, -K, 3 * K):
        c.construction((0, y), (24.6, y))
    c.axes(0, 24, -4, 12, xlabel="", ylabel="", xticks=[], yticks=[-K, K, 2 * K, 3 * K, 4 * K],
           yticklabels=["-k", "k", "2k", "3k", "4k"], over=0.8, zero="")
    c.curve([(i, z) for i, z in enumerate(PATH)], width=1.6)
    c.curve([(i, SECOND[i]) for i in range(ONE, 25)], color="ink", width=0.7)
    c.curve([(i, THIRD[i]) for i in range(TWO, 25)], color="ink", width=0.9, dash="dashed")
    c.point((ONE, K), r=1.7)
    c.point((TWO, 3 * K), r=1.7)
    c.point((TWO, -K), r=1.7)
