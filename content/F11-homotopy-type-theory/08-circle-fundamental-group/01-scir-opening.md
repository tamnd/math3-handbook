---
title: Count the turns
---

A tower has a spiral stair around a central post. You climb three full turns, then you go down five full turns, then you climb one turn. Where are you? You can count the turns, $3 - 5 + 1 = -1$, and you are one floor below the start. You can also look at the floor number on the wall. Both answers agree, and the floor number is easier to read.

Now look at the stair from above. Its shadow on the ground is a circle, and your walk casts a loop in that circle. The loop goes three times around in one direction, five times in the other and once more in the first. From the shadow alone you cannot tell how far you went. But if you lift the loop back to the stair, step by step, the floor where you stop tells you the net number of turns. @fig:scir-spiral shows the stair over its shadow.

Two loops in the circle that differ by a back and forth step, such as one turn forward and one back, end on the same floor. A loop that turns forward once never ends on the start floor. So the floors count the loops up to deformation, and they show that the loop of one turn is not a deformation of the constant loop.

This chapter does the same in type theory. The circle $S^1$ of Chapter 6 has a point $\mathrm{base}$ and a loop $\mathrm{loop}$. The stair is a family of types over $S^1$ with the integers as its fiber, and a trip along $\mathrm{loop}$ moves each floor up by one. Univalence lets us build this family, because a path in the universe is an equivalence, here the successor of $\mathbb{Z}$. To lift a loop is to transport along it, and the floor where the lift stops is the winding number.

The result is $(\mathrm{base} = \mathrm{base}) \simeq \mathbb{Z}$. It says more than the classical theorem, since it is about the paths themselves and not about classes of loops. In Chapter 6 we learned only that $\mathrm{loop} \neq \mathrm{refl}$. Now we get all of the loops: each one is a power $\mathrm{loop}^n$ of $\mathrm{loop}$ for exactly one integer $n$.

::: check chk:scir-opening

1. You climb two turns, go down two turns and climb one turn. On which floor do you stop?
2. Two walks end on the same floor. Do they cast the same loop in the shadow?
3. In the type theory of this volume, what path in the universe moves each floor up by one?
:::
