---
title: Combinations of two vectors
---

On a city map with a street grid, you can reach every crossing with two kinds of steps: blocks east and blocks north. Some steps go back, west or south, and these count as negative. Two vectors that are not parallel play the same role in the whole plane. With sums and multiples of two such vectors you reach every point, and each point in exactly one way.

## Every vector from two directions

A sum $a\mathbf{u} + b\mathbf{v}$, with real numbers $a$ and $b$, is a [[linear-combination>]] of $\mathbf{u}$ and $\mathbf{v}$. @fig:combination-grid shows the slanted grid that the multiples of $\mathbf{u}$ and $\mathbf{v}$ make, and the vector $\mathbf{w} = 2\mathbf{u} + 1.5\mathbf{v}$ on it.

::: figure fig:combination-grid {fig=s23-combination-grid width=0.65}
Two vectors $\mathbf{u}$ and $\mathbf{v}$ that are not parallel make a slanted grid. The vector $\mathbf{w} = 2\mathbf{u} + 1.5\,\mathbf{v}$ is the diagonal of the parallelogram with sides $2\mathbf{u}$ and $1.5\,\mathbf{v}$.
:::

::: theorem thm:two-directions (Two directions are enough)
Let $\mathbf{u}$ and $\mathbf{v}$ be nonzero vectors that are not parallel. For every vector $\mathbf{w}$ there are real numbers $a$ and $b$ with
$$ \mathbf{w} = a\mathbf{u} + b\mathbf{v}, $$ {#eq:two-directions}
and these two numbers are unique.
:::

::: proof
The plan: to find $a$ and $b$, we draw the parallelogram of @fig:combination-grid backwards, from its diagonal. For the uniqueness, we show that two different pairs of numbers would make $\mathbf{u}$ and $\mathbf{v}$ parallel.

Draw the three vectors from one point $O$: $\mathbf{u} = \overrightarrow{OU}$, $\mathbf{v} = \overrightarrow{OV}$ and $\mathbf{w} = \overrightarrow{OW}$. Let $\ell$ be the line $OU$ and $m$ the line $OV$. These lines are not parallel, because $\mathbf{u}$ and $\mathbf{v}$ are not parallel. The line through $W$ parallel to $m$ therefore meets $\ell$ at one point $P$. Since $P$ is on $\ell$, @prop:collinear-points gives a number $a$ with $\overrightarrow{OP} = a\mathbf{u}$. The arrow from $P$ to $W$ lies on a line parallel to $m$, so its arrow from $O$ lies on $m$, and @prop:collinear-points gives a number $b$ with $\overrightarrow{PW} = b\mathbf{v}$ (with $b = 0$ if $P = W$). By the triangle rule, $\mathbf{w} = \overrightarrow{OP} + \overrightarrow{PW} = a\mathbf{u} + b\mathbf{v}$.

Now suppose that also $\mathbf{w} = a'\mathbf{u} + b'\mathbf{v}$. Subtract the two equations: $(a - a')\mathbf{u} = (b' - b)\mathbf{v}$. If $a \ne a'$, then $\mathbf{u} = \frac{b' - b}{a - a'}\mathbf{v}$, and $\mathbf{u}$ would be parallel to $\mathbf{v}$ (or zero), which is not the case. So $a = a'$. Then $(b' - b)\mathbf{v} = \mathbf{0}$, so its length $|b' - b| \, \lVert \mathbf{v} \rVert$ is $0$, and since $\lVert \mathbf{v} \rVert > 0$ we get $b = b'$.
:::

::: lean thm:two-directions
:::

The numbers $a$ and $b$ are the coordinates of $\mathbf{w}$ on the slanted grid. In the next chapter the two vectors are one step east and one step north, and the numbers become the [[component>|components]] of $\mathbf{w}$.

The uniqueness gives a method that we use often: if $a\mathbf{u} + b\mathbf{v} = c\mathbf{u} + d\mathbf{v}$ for two vectors $\mathbf{u}$ and $\mathbf{v}$ that are not parallel, then $a = c$ and $b = d$. You compare the numbers in front of $\mathbf{u}$, and the numbers in front of $\mathbf{v}$, as you compare the coefficients of two polynomials.

::: example ex:parallelogram-midpoint
Let $OACB$ be a parallelogram with $\overrightarrow{OA} = \mathbf{u}$ and $\overrightarrow{OB} = \mathbf{v}$, and let $M$ be the midpoint of $AC$. Then $\overrightarrow{AC} = \overrightarrow{OB} = \mathbf{v}$ and $\overrightarrow{AM} = \tfrac{1}{2}\mathbf{v}$, so
$$ \overrightarrow{OM} = \overrightarrow{OA} + \overrightarrow{AM} = \mathbf{u} + \tfrac{1}{2}\mathbf{v}. $$
In the same way, $\overrightarrow{BM} = \overrightarrow{BO} + \overrightarrow{OM} = -\mathbf{v} + \mathbf{u} + \tfrac{1}{2}\mathbf{v} = \mathbf{u} - \tfrac{1}{2}\mathbf{v}$.
:::

::: pitfall pit:parallel-directions-fail (Two parallel directions are not enough)
@thm:two-directions needs $\mathbf{u}$ and $\mathbf{v}$ not parallel. If $\mathbf{v} = 2\mathbf{u}$, every combination $a\mathbf{u} + b\mathbf{v} = (a + 2b)\mathbf{u}$ lies along one line, and a vector off that line is no combination at all. A vector on the line is a combination in many ways: $2\mathbf{u} = 2\mathbf{u} + 0\mathbf{v} = 0\mathbf{u} + 1\mathbf{v}$. Before you compare numbers, check that the two directions are not parallel.
:::

## Midpoints and the centre of a triangle

Choose a point $O$ as a fixed start. Then each point $A$ has one arrow from $O$, the vector $\overrightarrow{OA}$, and we can compute with points through their arrows.

::: proposition prop:midpoint-vector (Midpoint)
Let $A$ and $B$ be points with midpoint $M$, and let $O$ be any point. Then
$$ \overrightarrow{OM} = \tfrac{1}{2}\left(\overrightarrow{OA} + \overrightarrow{OB}\right). $$ {#eq:midpoint}
:::

::: proof
Since $M$ is the midpoint, $\overrightarrow{AM} = \overrightarrow{MB}$, and so $\overrightarrow{BM} = -\overrightarrow{AM}$. By the triangle rule, $\overrightarrow{OM} = \overrightarrow{OA} + \overrightarrow{AM}$ and $\overrightarrow{OM} = \overrightarrow{OB} + \overrightarrow{BM} = \overrightarrow{OB} - \overrightarrow{AM}$. Add the two equations: $2\overrightarrow{OM} = \overrightarrow{OA} + \overrightarrow{OB}$. Multiply by $\tfrac{1}{2}$.
:::

::: lean prop:midpoint-vector
:::

In a picture, @eq:midpoint says that $\overrightarrow{OM}$ is half the diagonal $\overrightarrow{OC}$ of the parallelogram that $\overrightarrow{OA}$ and $\overrightarrow{OB}$ span, because the diagonals of a parallelogram bisect each other (@fig:midpoint).

::: figure fig:midpoint {fig=s23-midpoint width=0.5}
The arrow from $O$ to the midpoint $M$ of $AB$ is half the diagonal $\overrightarrow{OC} = \overrightarrow{OA} + \overrightarrow{OB}$ of the parallelogram $OACB$.
:::

A [median]{.idx} of a triangle joins a vertex to the midpoint of the opposite side. You may have seen in geometry that the three medians meet at one point. With vectors, the proof is a short computation (@fig:centroid).

::: theorem thm:medians-meet (The medians meet)
Let $ABC$ be a triangle, and let $M_A$, $M_B$ and $M_C$ be the midpoints of $BC$, $CA$ and $AB$. Let $O$ be any point and let $G$ be the point with
$$ \overrightarrow{OG} = \tfrac{1}{3}\left(\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}\right). $$ {#eq:centroid}
Then $\overrightarrow{AG} = \tfrac{2}{3}\overrightarrow{AM_A}$, $\overrightarrow{BG} = \tfrac{2}{3}\overrightarrow{BM_B}$ and $\overrightarrow{CG} = \tfrac{2}{3}\overrightarrow{CM_C}$. So the three medians pass through $G$, and $G$ is two thirds of the way from each vertex to the opposite midpoint.
:::

::: proof
Write $\mathbf{a} = \overrightarrow{OA}$, $\mathbf{b} = \overrightarrow{OB}$ and $\mathbf{c} = \overrightarrow{OC}$. By @eq:midpoint, $\overrightarrow{OM_A} = \tfrac{1}{2}(\mathbf{b} + \mathbf{c})$. By @eq:difference,
$$ \overrightarrow{AM_A} = \tfrac{1}{2}(\mathbf{b} + \mathbf{c}) - \mathbf{a}, \qquad \overrightarrow{AG} = \tfrac{1}{3}(\mathbf{a} + \mathbf{b} + \mathbf{c}) - \mathbf{a} = \tfrac{1}{3}(\mathbf{b} + \mathbf{c}) - \tfrac{2}{3}\mathbf{a}. $$
The last vector is $\tfrac{2}{3}\left(\tfrac{1}{2}(\mathbf{b} + \mathbf{c}) - \mathbf{a}\right) = \tfrac{2}{3}\overrightarrow{AM_A}$. By @prop:collinear-points, $G$ lies on the line $AM_A$, two thirds of the way from $A$. The formula @eq:centroid does not change when we exchange the letters $A$, $B$ and $C$, so the same computation works for $B$ and for $C$.
:::

::: lean thm:medians-meet
:::

::: figure fig:centroid {fig=s23-centroid width=0.55}
The three medians of a triangle meet at the point $G$. On each median, $G$ is two thirds of the way from the vertex to the midpoint of the opposite side.
:::

The point $G$ of @fig:centroid is the [centroid]{.idx} of the triangle. A triangle cut from card balances on a pin at $G$. The proof shows one more fact: the point $G$ does not depend on the choice of $O$. It is the point two thirds of the way along the median $AM_A$, and this description does not mention $O$.

## The boat that lands opposite

We can now answer the question of the opening. The boat moves at 4 km/h in still water, and the river flows at 3 km/h. In which direction must the boat head to land straight opposite $P$?

::: example ex:river-heading
Let $\mathbf{c}$ be the move of the water in one hour, 3 km downstream. Let $\mathbf{h}$ be the move of the boat in still water in one hour, in the direction in which it heads, so $\lVert \mathbf{h} \rVert = 4$. In fact the boat moves by $\mathbf{h} + \mathbf{c}$, and this must point straight across. So $\mathbf{h} + \mathbf{c}$ is perpendicular to $\mathbf{c}$, and the three arrows $\mathbf{h}$, $\mathbf{c}$ and $\mathbf{h} + \mathbf{c}$ head to tail form a right triangle with hypotenuse $\mathbf{h}$ (@fig:river-upstream). By Pythagoras,
$$ \lVert \mathbf{h} + \mathbf{c} \rVert = \sqrt{4^2 - 3^2} = \sqrt{7} \approx 2.65. $$
The angle $\theta$ between $\mathbf{h}$ and the bank, upstream, has $\cos\theta = \tfrac{3}{4}$, so $\theta \approx 41.4^\circ$. The boat must head upstream at about $41^\circ$ to the bank. It then crosses at about 2.65 km/h, slower than the 5 km/h of @ex:boat-speed, but it lands opposite $P$.
:::

::: figure fig:river-upstream {fig=s23-river-upstream width=0.6}
To land straight across, the boat heads upstream. The heading $\mathbf{h}$ and the current $\mathbf{c}$ add to the move $\mathbf{h} + \mathbf{c}$ straight across, of length $\sqrt{7}$.
:::

If the current were faster than the boat, no heading would work: $\lVert \mathbf{c} \rVert > \lVert \mathbf{h} \rVert$ means that a right triangle with hypotenuse $\mathbf{h}$ and leg $\mathbf{c}$ does not exist. @exr:swimmer-drift asks what the best heading is then.

::: check chk:combinations
1. In @fig:combination-grid, write the vector from the end of $\mathbf{u}$ to the end of $\mathbf{w}$ as a combination of $\mathbf{u}$ and $\mathbf{v}$.
2. The vectors $\mathbf{u}$ and $\mathbf{v}$ are not parallel and $(a - 1)\mathbf{u} + 2\mathbf{v} = 3\mathbf{u} + b\mathbf{v}$. Find $a$ and $b$.
3. Let $A$, $B$ and $C$ have arrows $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{c}$ from $O$. Find $\overrightarrow{OM}$ for the midpoint $M$ of $BC$.
4. A boat moves at 5 km/h in still water on a river that flows at 3 km/h. How fast does it cross when it heads so that it lands opposite its start?
:::
