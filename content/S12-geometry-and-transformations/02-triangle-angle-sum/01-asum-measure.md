---
title: Measure, tear and doubt
---

In S7 you met the fact that the angles of a triangle add up to $180^\circ$ (@prop:prot-triangle-sum). You found it in three ways. In this section we ask how much each way tells us.

## Three ways from S7

First, you measured. Lan, Ben and Kim measured the angles of three triangles and got the sums $178^\circ$, $181^\circ$ and $180^\circ$. Second, you tore the three corners off a paper triangle and put them side by side. They filled a straight angle (@fig:prot-tear). Third, you drew a line through one corner parallel to the opposite side and saw two Z shapes (@fig:prot-parallel).

The first two ways are tests. A test can show that a statement is false, but it cannot show that a statement is true for every triangle.

- A protractor reads to about one degree. So three measured angles can be off by three degrees together. A sum of $181^\circ$ does not tell us if the true sum is $180^\circ$ or $181^\circ$.
- There are more triangles than anyone can draw. Each new test gives one more triangle, never all of them.
- Torn corners never fit exactly, and the eye cannot see a gap of half a degree.

::: example ex:asum-measure-error (A measurement that says nothing)
Ben draws a triangle and measures $47^\circ$, $71^\circ$ and $63^\circ$. The sum is $181^\circ$. Can he say that the angles of his triangle add up to $181^\circ$?

No. Each reading can be off by up to one degree in either direction. So the true sum is somewhere from $178^\circ$ to $184^\circ$. His measurement agrees with $180^\circ$, and with $181^\circ$ too. A measurement can never decide between two numbers this close.
:::

## A triangle with three right angles

Is a picture a proof? Here is a reason to doubt it. The surface of the Earth is close to a ball. On a ball, the shortest path between two points goes along a great circle, such as the equator or a line of longitude. These great circles are the straight lines of the ball.

A plane starts at the North Pole $N$ and flies south along a line of longitude to the point $A$ on the equator, as in @fig:asum-ball. There it turns through a right angle and flies east along the equator, a quarter of the way round the Earth, to $B$. At $B$ it turns again through a right angle, and it flies north back to $N$. The path is a triangle with three straight sides. Its angles at $A$ and $B$ are right angles. The two lines of longitude meet at $N$ at a quarter turn, so the angle at $N$ is $90^\circ$ too.

::: figure fig:asum-ball {fig=s12-asum-ball width=0.45}
A triangle on a ball. Its sides are two lines of longitude and a quarter of the equator. All three angles are right angles, so its angles add up to $270^\circ$.
:::

The angles of this triangle add up to $3 \times 90^\circ = 270^\circ$. A small triangle on the ball, such as a triangle drawn on a football field, has an angle sum only a little more than $180^\circ$. No measurement on the field can see the difference. So the angle sum of $180^\circ$ is not a fact about every surface. It is a fact about the flat plane, and its proof must use a fact that is true in the plane and false on a ball.

Chapter 1 gave such a fact. On a ball, every two great circles meet, so no two lines are parallel. In the plane, there is exactly one parallel to a line through a point (@thm:apl-one-parallel), and parallel lines make equal alternate angles (@thm:apl-alternate). The proof in the next section uses these two facts.

## What the reason from S7 took for granted

The third way from S7 was a reason, not a test. But it took three facts for granted.

1. There is a line through $C$ parallel to $AB$.
2. The two angles in the corners of a Z on parallel lines are equal. In S7 you saw this when you turned a paper Z half a turn.
3. At $C$, the three angles lie side by side and fill a straight angle.

Chapter 1 proved the first fact as @thm:apl-one-parallel and the second fact as @thm:apl-alternate, both from the basic fact of parallel lines. The third fact is a fact about the positions of the points, and we read it from the figure. In this book we accept such facts about position when the figure shows them. S16 Euclidean Geometry proves them from axioms.

::: check chk:asum-measure
1. Lan measures the angles of a triangle as $62^\circ$, $59^\circ$ and $61^\circ$. She says: "The sum is $182^\circ$, so this triangle is an exception." What do you tell her?
2. Kim tears the corners off 50 paper triangles, and each time they fit on a straight line. Does this prove the angle sum of a triangle? Say why.
3. A triangle on a ball has two right angles. Is its third angle $0^\circ$? Use @fig:asum-ball.
:::
