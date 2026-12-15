"""F1, Chapter 7, fig:fibonacci-squares. Squares with sides 1, 1, 2, 3, 5, 8 fill a rectangle of 8 by 13.

Each new square is put on the long side of the rectangle built so far, so after the square of side F_n the
rectangle is F_n by F_{n+1}. The areas give F_1^2 + ... + F_n^2 = F_n F_{n+1}. The method: the program places the
squares in turn (right, top, left, bottom, ...), checks that they do not overlap and that their union is the
F_6 by F_7 = 8 by 13 rectangle, and checks the sum of the areas, 1 + 1 + 4 + 9 + 25 + 64 = 104 = 8 * 13.
"""

from mhb.figlib import figure

F = [0, 1]
while len(F) < 9:
    F.append(F[-1] + F[-2])
SIDES = F[1:7]                     # 1, 1, 2, 3, 5, 8
assert SIDES == [1, 1, 2, 3, 5, 8]

# the rectangle so far is [x0, x1] x [y0, y1]; put each square on the next side in the order right, top, left, bottom
x0, y0, x1, y1 = 0, 0, 1, 1
SQ = [(0, 0, 1)]
for k, s in enumerate(SIDES[1:]):
    side = k % 4
    if side == 0:
        SQ.append((x1, y0, s)); x1 += s
    elif side == 1:
        SQ.append((x0, y1, s)); y1 += s
    elif side == 2:
        SQ.append((x0 - s, y0, s)); x0 -= s
    else:
        SQ.append((x0, y0 - s, s)); y0 -= s
cells = [(x + i, y + j) for (x, y, s) in SQ for i in range(s) for j in range(s)]
assert len(cells) == len(set(cells)) == sum(s * s for s in SIDES) == F[6] * F[7] == 104
assert {(x1 - x0), (y1 - y0)} == {F[6], F[7]}
assert set(cells) == {(i, j) for i in range(x0, x1) for j in range(y0, y1)}

ALT = ("A rectangle 13 units wide and 8 units high, cut into squares with sides 1, 1, 2, 3, 5 and 8. The two squares "
       "of side 1 sit near the middle, and the larger squares wind around them; each square carries its side.")


@figure("f1-fibonacci-squares", size=(3.0, 1.9), alt=ALT)
def squares(c):
    for k, (x, y, s) in enumerate(SQ):
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill="accent!30" if k % 2 == 0 else None,
                  color="ink", width=0.7)
        c.label((x + s / 2, y + s / 2), str(s), pos="center", size="small" if s > 1 else "scriptsize")
