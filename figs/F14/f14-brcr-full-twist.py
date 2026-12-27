"""F14, Chapter 5, fig:brcr-full-twist. The full twist on three strands.

The program checks that each pair of strands crosses twice, once with each strand in front, that the braid commutes with
s_1 and s_2, and that in each step s_1 s_2 the strand from the right place lies behind.
"""

from mhb.figlib import WIDE, figure, style

from _braids14 import artin, braid, run

TWIST = [1, 2] * 3
rows, pairs = run(TWIST, 3)
assert rows[-1] == [1, 2, 3] and sorted(pairs) == [(i, j) for i in (1, 2, 3) for j in (1, 2, 3) if i != j]
assert all(artin(TWIST + [i], 3) == artin([i] + TWIST, 3) for i in (1, 2))
for k in (0, 2, 4):
    assert pairs[k][1] == pairs[k + 1][1] == rows[k][2] == rows[k + 2][0]

ALT = ("A braid with three strands and six crossings, read from top to bottom. Two thin lines divide it into three equal "
       "steps with the name s1 s2. In each step the strand on the right goes to the left behind the two others. After "
       "the three steps the three strands are again in the order of the start.")


@figure("f14-brcr-full-twist", size=(WIDE, 2.9), alt=ALT)
def full_twist(a):
    dy, tail = 0.72, 0.2
    end = braid(a, TWIST, 3, dx=1.2, dy=dy, tail=tail, colors=("accent", "ink", "muted"), above=("1", "2", "3"),
                below=("1", "2", "3"))
    for k in range(3):
        a.label((3.1, -tail - (2 * k + 1) * dy), "s_1 s_2", pos="center", size="small")
        if k:
            a.segment((-0.4, -tail - 2 * k * dy), (3.6, -tail - 2 * k * dy), color="muted", width=style.CONSTR, dash="dashed")
