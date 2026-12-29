---
title: The point with the shortest roads
---

Three towns lie at $A = (0, 0)$, $B = (4, 0)$ and $C = (0, 3)$. We want to build a depot at a point $x$ of the plane and roads from $x$ to each town. The cost is the total length
$$ f(x) = \lVert x - A \rVert + \lVert x - B \rVert + \lVert x - C \rVert . $$ {#eq:cprg-towns-cost}
The function $f$ is convex and has a minimum, but it is not differentiable at the towns. So the rule $\nabla f(x) = 0$ does not apply everywhere.

## A linear cost and three cones

Give each road a new variable $t_i$ with $t_i \ge \lVert x - a_i \rVert$, where $a_1 = A$, $a_2 = B$ and $a_3 = C$. Then the problem is
$$ \text{minimize } t_1 + t_2 + t_3 \quad \text{subject to} \quad (x - a_i, t_i) \in \mathbb{L}^3 , \quad i = 1, 2, 3 . $$ {#eq:cprg-towns-primal}
Here $\mathbb{L}^3$ is the Lorentz cone of the pairs $(y, t) \in \mathbb{R}^2 \times \mathbb{R}$ with $\lVert y \rVert \le t$. The cost is now linear, the constraints are affine maps into a cone, and no function has a corner.

## Lower bounds from unit vectors

Take three vectors $v_1, v_2, v_3$ in the plane with $\lVert v_i \rVert \le 1$. The Cauchy-Schwarz inequality gives $\lVert x - a_i \rVert \ge \langle v_i, a_i - x \rangle$. Add the three inequalities:
$$ f(x) \ge \sum_{i=1}^3 \langle v_i, a_i \rangle - \Big\langle \sum_{i=1}^3 v_i , x \Big\rangle . $$
If $v_1 + v_2 + v_3 = 0$, the right side does not depend on $x$. So each such triple gives a lower bound for the minimum, and we get the dual problem
$$ \text{maximize } \sum_{i=1}^3 \langle v_i, a_i \rangle \quad \text{subject to} \quad \lVert v_i \rVert \le 1 , \quad v_1 + v_2 + v_3 = 0 . $$ {#eq:cprg-towns-dual}
This is the weak duality of the pair, and @sec:cprg-cones proves it for every conic program.

## The exact answer

Put $s = (25 + 12 \sqrt3)^{1/2} \approx 6.766433$ and
$$ v_1 = \tfrac1s \big( -2 - \tfrac32 \sqrt3 , \, -\tfrac32 - 2 \sqrt3 \big) , \quad v_2 = \tfrac1s \big( 4 + \tfrac32 \sqrt3 , \, -\tfrac32 \big) , \quad v_3 = \tfrac1s \big( -2 , \, 3 + 2 \sqrt3 \big) . $$
Each $v_i$ has $s^2 \lVert v_i \rVert^2 = 25 + 12 \sqrt3$, so it is a unit vector. The sum of the three vectors is $0$. The dual value is
$$ \sum_{i=1}^3 \langle v_i, a_i \rangle = \frac{4 (4 + \frac32 \sqrt3) + 3 (3 + 2 \sqrt3)}{s} = \frac{25 + 12 \sqrt3}{s} = s . $$
So no depot costs less than $s$.

Now take the point
$$ x^* = \Big( \frac{162 - 16 \sqrt3}{193} , \, \frac{384 - 138 \sqrt3}{193} \Big) \approx (0.695789, 0.751176) . $$
For each $i$ the vector $a_i - x^*$ is a positive multiple of $v_i$. For $i = 2$, $a_2 - x^* = \frac{1}{193} (610 + 16 \sqrt3, \, 138 \sqrt3 - 384)$ and $v_2$ is parallel to $(8 + 3 \sqrt3, -3)$. The first entries are both positive, and the determinant of the two vectors is
$$ -3 (610 + 16 \sqrt3) - (138 \sqrt3 - 384)(8 + 3 \sqrt3) = (-1830 - 48 \sqrt3) - (-1830 - 48 \sqrt3) = 0 . $$
Then Cauchy-Schwarz holds with equality, $\lVert a_i - x^* \rVert = \langle v_i, a_i - x^* \rangle$, and
$$ f(x^*) = \sum_{i=1}^3 \langle v_i, a_i \rangle - \Big\langle \sum_{i=1}^3 v_i , x^* \Big\rangle = s . $$
The primal and the dual value are equal, so $x^*$ is a minimizer and the triple $(v_i)$ proves it (@fig:cprg-towns). The three roads have the lengths $1.02391$, $3.38852$ and $2.35400$.

::: figure fig:cprg-towns {fig=c17-cprg-towns width=0.7}
The towns $A$, $B$, $C$ and the best depot $x^*$. The arrows, drawn at $0.6$ of their length, are the unit vectors $v_1, v_2, v_3$ of the dual certificate. They point from $x^*$ to the towns, their sum is $0$, and each two meet at the angle $120^\circ$.
:::

Three unit vectors with sum $0$ make equal angles of $120^\circ$, so the roads leave $x^*$ at these angles. This is the classical description of the Fermat point. There is also a construction with a ruler: turn $B$ about $A$ by $60^\circ$, away from $C$, to the point $P = (2, -2 \sqrt3)$. Then $\lVert C - P \rVert^2 = 4 + (3 + 2 \sqrt3)^2 = 25 + 12 \sqrt3$, the square of the value.

## A program

The function `SolveTowns` uses the iteration of Weiszfeld: the new point is the average of the towns with the weights $1/\lVert x - a_i \rVert$. Then it forms the unit vectors $v_i = (a_i - x)/\lVert a_i - x \rVert$ and the dual value $\sum \langle v_i, a_i \rangle$. The tests check that the primal value, the dual value and $s$ agree to $10^{-12}$, and that the computed point agrees with $x^*$.

Which other problems have a linear cost and constraints in a cone? The next sections answer this for three families of cones.

::: check chk:cprg-opening
(a) Show that $a_3 - x^*$ is a positive multiple of $v_3$. (b) Suppose that $v_1 + v_2 + v_3 = w \ne 0$. Show that the right side of the bound tends to $-\infty$ along a line of points $x$. (c) For two towns $a_1 \ne a_2$, find a dual pair $v_1, v_2$ with the value $\lVert a_1 - a_2 \rVert$.
:::
