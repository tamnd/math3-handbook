---
title: Points and position vectors
---

A point has a place and a vector has none (@pit:vector-has-no-place). Yet the origin $O$ gives a way to pair them. Each point $A$ has exactly one vector that moves $O$ to $A$, the vector $\overrightarrow{OA}$, and each vector moves $O$ to exactly one point.

::: definition def:coord-position-vector (Position vector)
Let $O$ be the origin. The **position vector** of a point $A$ is the vector $\overrightarrow{OA}$. We name it with the small bold letter of the point: $\mathbf{a} = \overrightarrow{OA}$, $\mathbf{b} = \overrightarrow{OB}$, and so on.
:::

::: lean def:coord-position-vector
:::

The next proposition is the reason why points and vectors share the same pairs of numbers.

::: proposition prop:coord-position (The components of a position vector)
If the point $A$ has coordinates $(a_1, a_2)$, then its position vector is $\mathbf{a} = (a_1, a_2)$.
:::

::: proof
Let $A_1$ be the point $(a_1, 0)$ on the $x$-axis. The move from $O$ to $A_1$ is $a_1$ units along the $x$-axis, so $\overrightarrow{OA_1} = a_1\mathbf{e}_1$. The move from $A_1$ to $A$ is $a_2$ units in the direction of the $y$-axis, so $\overrightarrow{A_1A} = a_2\mathbf{e}_2$. By the triangle rule, $\mathbf{a} = \overrightarrow{OA_1} + \overrightarrow{A_1A} = a_1\mathbf{e}_1 + a_2\mathbf{e}_2$.
:::

::: lean prop:coord-position
:::

Now we can find the vector between any two points.

::: theorem thm:coord-arrow (Head minus tail)
Let $A$ and $B$ be points with position vectors $\mathbf{a}$ and $\mathbf{b}$. Then
$$ \overrightarrow{AB} = \mathbf{b} - \mathbf{a}. $$ {#eq:coord-arrow}
In coordinates: if $A = (a_1, a_2)$ and $B = (b_1, b_2)$, then $\overrightarrow{AB} = (b_1 - a_1, b_2 - a_2)$.
:::

::: proof
By the triangle rule, $\overrightarrow{OA} + \overrightarrow{AB} = \overrightarrow{OB}$, that is $\mathbf{a} + \overrightarrow{AB} = \mathbf{b}$. Add $-\mathbf{a}$ to both sides. The coordinate form follows from @prop:coord-position and @prop:coord-rules.
:::

::: lean thm:coord-arrow
:::

This is the rule "end point minus start point", or [head minus tail]{.idx}. It is the same as @eq:difference of Chapter 1 with $O$ as the common point. @fig:coord-position draws it.

::: figure fig:coord-position {fig=s23-coord-position width=0.6}
The points $A = (1, 3)$ and $B = (5, 4)$ with their position vectors $\mathbf{a}$ and $\mathbf{b}$. The arrow from $A$ to $B$ is $\mathbf{b} - \mathbf{a} = (4, 1)$, because $\mathbf{a} + (\mathbf{b} - \mathbf{a}) = \mathbf{b}$.
:::

::: example ex:coord-fourth-vertex
The points $A = (1, 1)$, $B = (5, 2)$ and $C = (6, 5)$ are three vertices of a parallelogram $ABCD$. Find $D$.

In the parallelogram $ABCD$ the sides $AB$ and $DC$ are equal and point the same way, so $\overrightarrow{DC} = \overrightarrow{AB}$. By @eq:coord-arrow, $\mathbf{c} - \mathbf{d} = \mathbf{b} - \mathbf{a}$, so
$$ \mathbf{d} = \mathbf{a} + \mathbf{c} - \mathbf{b} = (1 + 6 - 5, \ 1 + 5 - 2) = (2, 4). $$
Check: $\overrightarrow{AD} = (1, 3)$ and $\overrightarrow{BC} = (1, 3)$, as a parallelogram needs.
:::

## A point and a vector with the same numbers

The pair $(3, 1)$ can name the point with coordinates 3 and 1. It can also name the vector $3\mathbf{e}_1 + \mathbf{e}_2$. These are different objects. The vector $(3, 1)$ has an arrow from each point of the plane, and only one of these arrows starts at $O$ and ends at the point $(3, 1)$ (@fig:coord-same-vector).

::: figure fig:coord-same-vector {fig=s23-coord-same-vector width=0.65}
Four arrows of the one vector $(3, 1)$. Only the arrow from $O$ ends at the point $(3, 1)$; it is the position vector of that point. The arrow from $(1, 2)$ ends at $(4, 3)$.
:::

::: pitfall pit:coord-point-or-vector (A point and a vector can have the same numbers)
The vector $(3, 1)$ is not "at" the point $(3, 1)$. If $A = (1, 2)$ and $\overrightarrow{AB} = (3, 1)$, then $B$ is the point $(4, 3)$, not the point $(3, 1)$. To pass from a point to a vector, use the position vector. To find the end of an arrow, add its vector to the position vector of its start: $\mathbf{b} = \mathbf{a} + \overrightarrow{AB}$.
:::

So we may add a vector to a point, by adding it to the position vector, and we may subtract two points, by @eq:coord-arrow. Adding two points makes no sense: the result depends on where we put $O$. The sum $\mathbf{a} + \mathbf{b}$ of two position vectors is a vector, but the point that it gives moves when we move the origin.

::: pitfall pit:coord-head-tail (The order in head minus tail)
$\overrightarrow{AB} = \mathbf{b} - \mathbf{a}$, the end point minus the start point. The order $\mathbf{a} - \mathbf{b}$ gives $\overrightarrow{BA}$, the opposite vector. Test with a small picture: from $A = (0, 0)$ to $B = (2, 0)$ the vector must point to the right, and $(2, 0) - (0, 0) = (2, 0)$ does.
:::

## Parallel vectors in components

In Chapter 1 two vectors are parallel when one is a multiple of the other (@def:parallel-vectors). With components there is a test that needs no guess of the multiple.

::: proposition prop:coord-parallel (A test for parallel vectors)
Let $\mathbf{u} = (u_1, u_2)$ and $\mathbf{v} = (v_1, v_2)$ be vectors that are not $\mathbf{0}$. Then $\mathbf{u}$ and $\mathbf{v}$ are parallel exactly when
$$ u_1 v_2 - u_2 v_1 = 0. $$ {#eq:coord-parallel}
:::

::: proof
If $\mathbf{v} = t\mathbf{u}$, then $v_1 = t u_1$ and $v_2 = t u_2$, so $u_1 v_2 - u_2 v_1 = t u_1 u_2 - t u_2 u_1 = 0$.

Now let $u_1 v_2 = u_2 v_1$. Since $\mathbf{u} \ne \mathbf{0}$, one of $u_1$ and $u_2$ is not 0. Say $u_1 \ne 0$, and put $t = v_1 / u_1$. Then $v_1 = t u_1$, and $v_2 = u_2 v_1 / u_1 = t u_2$. So $\mathbf{v} = t\mathbf{u}$. The case $u_2 \ne 0$ is the same with the roles of the components exchanged.
:::

::: lean prop:coord-parallel
:::

The number $u_1 v_2 - u_2 v_1$ comes back in A1 Linear Algebra as the determinant of the two vectors. @exr:coord-area shows that it measures an area.

::: example ex:coord-collinear
Do the points $A = (-1, 2)$, $B = (2, 3)$ and $C = (8, 5)$ lie on one line?

By @prop:collinear-points of Chapter 1 we test whether $\overrightarrow{AB}$ and $\overrightarrow{AC}$ are parallel. We have $\overrightarrow{AB} = (3, 1)$ and $\overrightarrow{AC} = (9, 3)$, and $3 \cdot 3 - 1 \cdot 9 = 0$. So the points lie on one line. In fact $\overrightarrow{AC} = 3\overrightarrow{AB}$.
:::

::: check chk:coord-position
1. Find $\overrightarrow{PQ}$ for $P = (2, -1)$ and $Q = (-3, 4)$.
2. The arrow of $(2, 5)$ starts at $(1, -1)$. Where does it end?
3. Are $(4, -6)$ and $(-6, 9)$ parallel?
:::
