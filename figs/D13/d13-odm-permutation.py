"""D13, Chapter 3, fig:odm-permutation. The divisors of 12 at the points (r1(x), r2(x)), where r1 and r2 are the places
in the realizer L1 = 1 3 2 6 4 12, L2 = 1 2 4 3 6 12. The script checks that the two lists form a realizer, that
comparable means up and to the right, and the permutation pi = 1 4 2 5 3 6."""

from mhb.figlib import figure

DIV = [1, 2, 3, 4, 6, 12]
L1 = [1, 3, 2, 6, 4, 12]
L2 = [1, 2, 4, 3, 6, 12]
R1 = {x: i + 1 for i, x in enumerate(L1)}
R2 = {x: i + 1 for i, x in enumerate(L2)}
for x in DIV:
    for y in DIV:
        if x != y:
            assert (y % x == 0) == (R1[x] < R1[y] and R2[x] < R2[y])
assert [R2[x] for x in L1] == [1, 4, 2, 5, 3, 6]
COVERS = [(x, y) for x in DIV for y in DIV
          if x != y and y % x == 0 and not any(z not in (x, y) and z % x == 0 and y % z == 0 for z in DIV)]
assert sorted(COVERS) == [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)]

ALT = ("A six by six grid of places. The horizontal axis is the place in L_1 and the vertical axis is the place in "
       "L_2. The divisors of 12 sit at 1 (1,1), 3 (2,4), 2 (3,2), 6 (4,5), 4 (5,3) and 12 (6,6). Lines join "
       "1 to 2, 1 to 3, 2 to 4, 2 to 6, 3 to 6, 4 to 12 and 6 to 12, and each line goes up and to the right.")


@figure("d13-odm-permutation", size=(2.9, 2.9), aspect="equal", alt=ALT)
def permutation(c):
    ticks = list(range(1, 7))
    c.axes(0, 6.6, 0, 6.6, xlabel="r_1", ylabel="r_2", xticks=ticks, xticklabels=[str(t) for t in ticks],
           yticks=ticks, yticklabels=[str(t) for t in ticks])
    for x, y in COVERS:
        c.segment((R1[x], R2[x]), (R1[y], R2[y]), color="ink", width=0.8)
    for x in DIV:
        c.point((R1[x], R2[x]), label=str(x), pos="right" if x != 12 else "left", r=2.6, color="accent",
                lcolor="ink")
