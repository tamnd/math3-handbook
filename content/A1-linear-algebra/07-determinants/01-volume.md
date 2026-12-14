---
title: Area and volume
---

Take two vectors $\mathbf{u} = (a, b)$ and $\mathbf{v} = (c, d)$ in the plane. They are two sides of a parallelogram, with one corner at the origin. What is its area? Chapter 1 has a way to find it. Put the vectors in space as $(a, b, 0)$ and $(c, d, 0)$. Their [[cross-product|cross product]] is $(0, 0, ad - bc)$, and by @prop:cross-orthogonal its length is the area. So
$$ \text{area} = |ad - bc| . $$ {#eq:area-two}
For $\mathbf{u} = (3, 1)$ and $\mathbf{v} = (1, 2)$ the area is $|3 \cdot 2 - 1 \cdot 1| = 5$. You can check this with a picture: the parallelogram lies in the rectangle $[0, 4] \times [0, 3]$ of area 12. The parts of the rectangle outside it are two triangles of area $\tfrac32$, two triangles of area 1 and two unit squares, which sum to 7.

## Signed area

The number $ad - bc$ carries more than the area. Its sign tells the order of the two sides. Turn $\mathbf{u}$ towards $\mathbf{v}$ by the angle less than $180^\circ$. If the turn is counterclockwise, as from $\mathbf{e}_1$ to $\mathbf{e}_2$, then $ad - bc > 0$. If the turn is clockwise, then $ad - bc < 0$. Exchange $\mathbf{u}$ and $\mathbf{v}$, and the number changes sign: $cb - da = -(ad - bc)$. @fig:signed-area shows one parallelogram with its two orders.

::: figure fig:signed-area {fig=a1-signed-area width=0.85}
One parallelogram with two signs. (a) From $\mathbf{u} = (3, 1)$ to $\mathbf{v} = (1, 2)$ the turn is counterclockwise, and the signed area is $3 \cdot 2 - 1 \cdot 1 = 5$. (b) From $\mathbf{v}$ to $\mathbf{u}$ the turn is clockwise, and the signed area is $1 \cdot 1 - 2 \cdot 3 = -5$.
:::

Why does the sign follow the turn? Turn both vectors by the same angle, so that $\mathbf{u}$ points along the positive $x$-axis. The turn does not change the number $ad - bc$. Its absolute value is the area, which a rotation keeps. And while the vectors turn, the number moves continuously, so it cannot jump from $5$ to $-5$ without passing through 0, which happens only for a flat parallelogram. After the turn, $\mathbf{u} = (a, 0)$ with $a > 0$, and $ad - bc = ad$. This is positive exactly when $d > 0$, that is, when $\mathbf{v}$ lies above the axis, so that the turn from $\mathbf{u}$ to $\mathbf{v}$ is counterclockwise. @sec:volume-scaling gives the exact form of this argument for every dimension.

We call $ad - bc$ the [signed area]{.idx} of the ordered pair $\mathbf{u}$, $\mathbf{v}$. The sign is not a defect. It is what makes the signed area behave well under addition, as the next section shows.

## Parallelepipeds

In space, three vectors make a box with slanted sides. In $\mathbb{R}^n$, $n$ vectors do the same.

::: definition def:parallelepiped (Parallelepiped)
Let $\mathbf{v}_1, \dots, \mathbf{v}_n$ be vectors in $\mathbb{R}^n$. The **parallelepiped** on $\mathbf{v}_1, \dots, \mathbf{v}_n$ is the set of the points
$$ t_1 \mathbf{v}_1 + t_2 \mathbf{v}_2 + \dots + t_n \mathbf{v}_n \quad \text{with } 0 \le t_i \le 1 \text{ for each } i . $$
The vectors $\mathbf{v}_i$ are its [edges]{.idx} at the origin.
:::

::: lean def:parallelepiped
:::

For $n = 2$ the parallelepiped is the parallelogram on two vectors, and for $n = 1$ it is the segment from 0 to $v_1$. For $\mathbf{e}_1, \dots, \mathbf{e}_n$ it is the [unit cube]{.idx}, the set of the points with all coordinates between 0 and 1. If one of the vectors is a combination of the others, the parallelepiped is flat: it lies in a smaller space, as a parallelogram with two parallel edges lies on a line.

In $\mathbb{R}^3$, Chapter 1 found the volume. The [[triple-product|triple product]] $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})$ is the volume of the parallelepiped on $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$, up to its sign, and @prop:triple-product gives it as a sum of six products of coordinates. @fig:parallelepiped shows an example. The sign is again an order: it is positive when $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ point as $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ do, in the order of the right-hand rule.

::: figure fig:parallelepiped {fig=a1-parallelepiped width=0.5}
The parallelepiped on $\mathbf{u} = (2, 0, 0)$, $\mathbf{v} = (1, 2, 0)$ and $\mathbf{w} = (0.5, 0.5, 1.5)$. The base on $\mathbf{u}$ and $\mathbf{v}$ has area 4, the height of $\mathbf{w}$ over the base is 1.5, and the volume is $4 \cdot 1.5 = 6$, the triple product $\mathbf{u} \cdot (\mathbf{v} \times \mathbf{w})$.
:::

::: example ex:area-triangle (The area of a triangle)
Find the area of the triangle with the corners $P = (1, 1)$, $Q = (4, 2)$ and $R = (2, 5)$. Two sides from $P$ are $\overrightarrow{PQ} = (3, 1)$ and $\overrightarrow{PR} = (1, 4)$. The parallelogram on them has the signed area $3 \cdot 4 - 1 \cdot 1 = 11$, and the triangle is half of it. The area is $\tfrac{11}{2}$. The sign is positive, so the corners $P$, $Q$, $R$ follow each other counterclockwise.
:::

## Three properties of volume

We want a signed volume for $n$ vectors in $\mathbb{R}^n$, for each $n$. Formulas such as $ad - bc$ do not show how to go further, so we look for properties instead. Write $D(\mathbf{u}, \mathbf{v}) = ad - bc$ for the signed area. Three properties stand out.

First, the unit square has area 1: $D(\mathbf{e}_1, \mathbf{e}_2) = 1$.

Second, if we stretch one edge by a number $t$, the area is multiplied by $t$: $D(t\mathbf{u}, \mathbf{v}) = t\, D(\mathbf{u}, \mathbf{v})$. For $t > 0$ the base grows by $t$ and the height stays the same. For $t < 0$ the edge also turns over, and the sign changes. The same holds in the second edge.

Third, if the two edges are equal, the parallelogram is flat: $D(\mathbf{u}, \mathbf{u}) = 0$.

A fourth property follows from these and one more rule of the next section, but you can also see it directly. Add a multiple of one edge to the other. The parallelogram changes its shape, but not its area: $D(\mathbf{u}, \mathbf{v} + t\mathbf{u}) = D(\mathbf{u}, \mathbf{v})$. The new parallelogram has the same base $\mathbf{u}$, and the tip of $\mathbf{v} + t\mathbf{u}$ lies on the line through the tip of $\mathbf{v}$ parallel to $\mathbf{u}$, so the height is the same too. @fig:shear-preserves-area shows this [shear]{.idx}. In coordinates, $a(d + tb) - b(c + ta) = ad - bc$.

::: figure fig:shear-preserves-area {fig=a1-shear-preserves-area width=0.6}
A shear keeps the area. The parallelograms on $\mathbf{u}$, $\mathbf{v}$ and on $\mathbf{u}$, $\mathbf{v} + t\mathbf{u}$ have the same base $\mathbf{u}$ and the same height 2, because the tips of $\mathbf{v}$ and $\mathbf{v} + t\mathbf{u}$ lie on one line parallel to $\mathbf{u}$. Both have area 6.
:::

Adding a multiple of one row to another row is the main step of elimination. So the signed area is a number that elimination does not change, and this is the reason why the determinant can be computed by elimination (@sec:by-elimination). In the next section we write the edges as the rows of a matrix and take the properties as the definition of the determinant, in every size.

::: pitfall pit:triangle-half
The determinant gives the area of the parallelogram, not of the triangle. A triangle with two sides $\mathbf{u}$ and $\mathbf{v}$ has half of that area. In space, the tetrahedron on $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ has one sixth of the volume of the parallelepiped.
:::

::: pitfall pit:sign-order
The signed area depends on the order of the edges. Before you compare two signed areas, check that you took the edges in the same order. For an area, take the absolute value.
:::

::: check chk:volume
1. Find the signed area of the parallelogram on $(2, 5)$ and $(1, 3)$, and on $(1, 3)$ and $(2, 5)$.
2. Show that $D(\mathbf{u}, 3\mathbf{u}) = 0$ for each $\mathbf{u}$ in the plane, and describe the parallelogram.
3. Find the volume of the parallelepiped on $(1, 0, 0)$, $(0, 2, 0)$ and $(1, 1, 3)$.
:::
