---
title: Orthonormal bases
---

Write $\mathbf{v} = (1, 2, 3)$ in the basis $\mathbf{u}_1 = (1, 1, 1)$, $\mathbf{u}_2 = (1, -1, 0)$, $\mathbf{u}_3 = (1, 1, -2)$ of $\mathbb{R}^3$. In Chapter 5 this meant solving a $3 \times 3$ system for the coordinates. But these three vectors are orthogonal to each other: $\mathbf{u}_1 \cdot \mathbf{u}_2 = 0$, $\mathbf{u}_1 \cdot \mathbf{u}_3 = 0$ and $\mathbf{u}_2 \cdot \mathbf{u}_3 = 0$. Take the dot product of $\mathbf{v} = c_1\mathbf{u}_1 + c_2\mathbf{u}_2 + c_3\mathbf{u}_3$ with $\mathbf{u}_1$. Two of the three terms on the right are 0, and what is left is $\mathbf{v} \cdot \mathbf{u}_1 = c_1 \, \mathbf{u}_1 \cdot \mathbf{u}_1$, so $c_1 = 6/3 = 2$. In the same way $c_2 = -1/2$ and $c_3 = -3/6 = -1/2$. Check: $2(1, 1, 1) - \tfrac12(1, -1, 0) - \tfrac12(1, 1, -2) = (1, 2, 3)$. Each coordinate comes from one dot product, with no system to solve.

## Orthogonal and orthonormal lists

::: definition def:orthogonal-set (Orthogonal set)
A list $\mathbf{u}_1, \dots, \mathbf{u}_k$ of vectors of an inner product space is an **orthogonal set** when $\langle \mathbf{u}_i, \mathbf{u}_j \rangle = 0$ for all $i \neq j$.
:::

::: lean def:orthogonal-set
:::

::: definition def:orthonormal (Orthonormal list and orthonormal basis)
A list $\mathbf{q}_1, \dots, \mathbf{q}_k$ is **orthonormal** when it is an orthogonal set of unit vectors:
$$ \langle \mathbf{q}_i, \mathbf{q}_j \rangle = \begin{cases} 1 & \text{if } i = j, \\ 0 & \text{if } i \neq j. \end{cases} $$ {#eq:orth-orthonormal}
An **orthonormal basis** of an inner product space $V$ is an orthonormal list that is a [[basis]] of $V$.
:::

::: lean def:orthonormal
:::

We use the letter $\mathbf{q}$ for the vectors of an orthonormal list. An orthogonal set can hold the zero vector, but an orthonormal list cannot, since each of its vectors has length 1. If $\mathbf{u}_1, \dots, \mathbf{u}_k$ is an orthogonal set of nonzero vectors, then $\mathbf{u}_1 / \lVert \mathbf{u}_1 \rVert, \dots, \mathbf{u}_k / \lVert \mathbf{u}_k \rVert$ is orthonormal: dividing by a positive number keeps the inner products 0 and makes the lengths 1.

::: example ex:orth-orthonormal-lists (Orthonormal lists)
1. The [[standard-basis|standard basis]] $\mathbf{e}_1, \dots, \mathbf{e}_n$ of $\mathbb{R}^n$ is an orthonormal basis.
2. The vectors $\mathbf{q}_1 = (\tfrac35, \tfrac45)$ and $\mathbf{q}_2 = (-\tfrac45, \tfrac35)$ form an orthonormal basis of $\mathbb{R}^2$. They are the standard basis turned by the angle $\theta$ with $\cos\theta = \tfrac35$.
3. The vectors $(1, 1, 1)/\sqrt3$, $(1, -1, 0)/\sqrt2$ and $(1, 1, -2)/\sqrt6$ are the vectors of the opening example scaled to length 1. They form an orthonormal basis of $\mathbb{R}^3$.
4. In the space of continuous functions on $[-\pi, \pi]$ with $\langle f, g \rangle = \int_{-\pi}^{\pi} f g \, dx$, the functions $1, \cos x, \sin x, \cos 2x, \sin 2x, \dots$ form an orthogonal set. For example $\int_{-\pi}^{\pi} \sin x \cos x \, dx = \tfrac12 \int_{-\pi}^{\pi} \sin 2x \, dx = 0$. Chapter 11 uses this set to approximate functions.
5. The list $(1, 0)$, $(1, 1)$ is a basis of $\mathbb{R}^2$ but not an orthogonal set, since $(1, 0) \cdot (1, 1) = 1$.
:::

## Orthogonal sets are independent

::: theorem thm:orthogonal-independent (Orthogonal sets are independent)
An orthogonal set $\mathbf{u}_1, \dots, \mathbf{u}_k$ of nonzero vectors is [[linear-independence|linearly independent]]. In particular, every orthonormal list is linearly independent, and an orthonormal list of $n$ vectors in a space of [[dimension]] $n$ is an orthonormal basis.
:::

::: proof
Let $c_1\mathbf{u}_1 + \dots + c_k\mathbf{u}_k = \mathbf{0}$. Take the inner product of both sides with $\mathbf{u}_j$. By linearity,
$$ c_1 \langle \mathbf{u}_1, \mathbf{u}_j \rangle + \dots + c_k \langle \mathbf{u}_k, \mathbf{u}_j \rangle = \langle \mathbf{0}, \mathbf{u}_j \rangle = 0 . $$
Each term with $i \neq j$ is 0, so $c_j \langle \mathbf{u}_j, \mathbf{u}_j \rangle = 0$. Since $\mathbf{u}_j \neq \mathbf{0}$, positivity gives $\langle \mathbf{u}_j, \mathbf{u}_j \rangle > 0$, and so $c_j = 0$. This holds for each $j$. The last part follows from @cor:n-vectors-basis: $n$ independent vectors in a space of dimension $n$ form a basis.
:::

::: lean thm:orthogonal-independent
:::

The theorem tells you, for example, that the functions $1, \cos x, \sin x, \dots, \cos nx, \sin nx$ are independent, a fact that is not easy to see from their graphs.

## Coordinates by inner products

The computation of the opening works in every inner product space.

::: proposition prop:orth-coordinates (Coordinates in an orthogonal basis)
Let $\mathbf{u}_1, \dots, \mathbf{u}_n$ be an orthogonal basis of $V$ made of nonzero vectors. Then each $\mathbf{v}$ in $V$ is
$$ \mathbf{v} = \frac{\langle \mathbf{v}, \mathbf{u}_1 \rangle}{\langle \mathbf{u}_1, \mathbf{u}_1 \rangle}\mathbf{u}_1 + \dots + \frac{\langle \mathbf{v}, \mathbf{u}_n \rangle}{\langle \mathbf{u}_n, \mathbf{u}_n \rangle}\mathbf{u}_n . $$
If the basis $\mathbf{q}_1, \dots, \mathbf{q}_n$ is orthonormal, the formula becomes
$$ \mathbf{v} = \langle \mathbf{v}, \mathbf{q}_1 \rangle \mathbf{q}_1 + \dots + \langle \mathbf{v}, \mathbf{q}_n \rangle \mathbf{q}_n . $$ {#eq:orth-coordinates}
:::

::: proof
Since the $\mathbf{u}_i$ form a basis, $\mathbf{v} = c_1\mathbf{u}_1 + \dots + c_n\mathbf{u}_n$ for some numbers $c_i$. The inner product with $\mathbf{u}_j$ gives $\langle \mathbf{v}, \mathbf{u}_j \rangle = c_j \langle \mathbf{u}_j, \mathbf{u}_j \rangle$, as in the proof of @thm:orthogonal-independent. Divide by $\langle \mathbf{u}_j, \mathbf{u}_j \rangle > 0$. For an orthonormal basis each $\langle \mathbf{q}_j, \mathbf{q}_j \rangle$ is 1.
:::

::: lean prop:orth-coordinates
:::

So the $j$-th [[coordinate-vector|coordinate]] of $\mathbf{v}$ in an orthonormal basis is $\langle \mathbf{v}, \mathbf{q}_j \rangle$, the length of the shadow of $\mathbf{v}$ on the line of $\mathbf{q}_j$, with a sign. @fig:orthonormal-coordinates shows this in the plane.

::: figure fig:orthonormal-coordinates {fig=a1-orthonormal-coordinates width=0.6}
The vector $\mathbf{v} = (2, 1)$ in the orthonormal basis $\mathbf{q}_1 = (\tfrac35, \tfrac45)$, $\mathbf{q}_2 = (-\tfrac45, \tfrac35)$. The dashed lines drop from $\mathbf{v}$ to the two lines at right angles, at $\langle \mathbf{v}, \mathbf{q}_1 \rangle \mathbf{q}_1 = 2\mathbf{q}_1$ and $\langle \mathbf{v}, \mathbf{q}_2 \rangle \mathbf{q}_2 = -\mathbf{q}_2$.
:::

Here $\mathbf{v} \cdot \mathbf{q}_1 = \tfrac65 + \tfrac45 = 2$ and $\mathbf{v} \cdot \mathbf{q}_2 = -\tfrac85 + \tfrac35 = -1$, so $\mathbf{v} = 2\mathbf{q}_1 - \mathbf{q}_2$. Check: $2(\tfrac35, \tfrac45) - (-\tfrac45, \tfrac35) = (2, 1)$.

In an orthonormal basis, inner products and lengths are computed from the coordinates by the dot product, whatever the space.

::: proposition prop:orth-parseval (Lengths from coordinates)
Let $\mathbf{q}_1, \dots, \mathbf{q}_n$ be an orthonormal basis of $V$, and let $\mathbf{v} = \sum a_i\mathbf{q}_i$ and $\mathbf{w} = \sum b_i\mathbf{q}_i$. Then
$$ \langle \mathbf{v}, \mathbf{w} \rangle = a_1 b_1 + \dots + a_n b_n \quad\text{and}\quad \lVert \mathbf{v} \rVert^2 = a_1^2 + \dots + a_n^2 . $$ {#eq:orth-parseval}
:::

::: proof
Expand by linearity in each slot: $\langle \mathbf{v}, \mathbf{w} \rangle = \sum_i \sum_j a_i b_j \langle \mathbf{q}_i, \mathbf{q}_j \rangle$. By @eq:orth-orthonormal only the terms with $i = j$ are left, and each of them is $a_i b_i$. Put $\mathbf{w} = \mathbf{v}$ for the second formula.
:::

::: lean prop:orth-parseval
:::

For $\mathbf{v} = (2, 1)$ above, $\lVert \mathbf{v} \rVert^2 = 2^2 + (-1)^2 = 5$, which is also $2^2 + 1^2$ in the standard basis. The formula @eq:orth-parseval is Pythagoras with $n$ orthogonal sides. It is false in a basis that is not orthonormal: in the basis $(1, 0)$, $(1, 1)$ the vector $(0, 1)$ has the coordinates $-1$ and $1$, and $(-1)^2 + 1^2 = 2 \neq 1$.

## Matrices with orthonormal columns

Put the vectors $\mathbf{q}_1, \dots, \mathbf{q}_k$ of $\mathbb{R}^m$ as the columns of an $m \times k$ matrix $Q$. The entry $(i, j)$ of $Q^{\mathsf T}Q$ is the row $i$ of $Q^{\mathsf T}$ times the column $j$ of $Q$, which is $\mathbf{q}_i \cdot \mathbf{q}_j$. So
$$ \text{the columns of } Q \text{ are orthonormal} \quad\text{exactly when}\quad Q^{\mathsf T}Q = I_k . $$ {#eq:orth-qtq}
This is @eq:orth-orthonormal for all pairs at once. If $k = m$, the coordinates of a vector $\mathbf{v}$ in the basis of the columns are $\mathbf{c} = (\mathbf{q}_1 \cdot \mathbf{v}, \dots, \mathbf{q}_m \cdot \mathbf{v}) = Q^{\mathsf T}\mathbf{v}$. In Chapter 5 the coordinates were $\mathbf{c} = Q^{-1}\mathbf{v}$, so the inverse of such a $Q$ is its [[transpose]]. @sec:orthogonal-matrices studies these matrices.

::: example ex:orth-coordinates-matrix (Coordinates by one matrix product)
Let $Q$ have the columns $(1, 1, 1)/\sqrt3$, $(1, -1, 0)/\sqrt2$ and $(1, 1, -2)/\sqrt6$, and let $\mathbf{v} = (1, 2, 3)$. Then
$$ Q^{\mathsf T}\mathbf{v} = \left( \frac{6}{\sqrt3}, \frac{-1}{\sqrt2}, \frac{-3}{\sqrt6} \right) = \left( 2\sqrt3, -\frac{\sqrt2}{2}, -\frac{\sqrt6}{2} \right) . $$
These are the coordinates in the orthonormal basis. They differ from the opening numbers $2, -\tfrac12, -\tfrac12$ by the factors $\sqrt3$, $\sqrt2$, $\sqrt6$, the lengths of the vectors before scaling. The sum of their squares is $12 + \tfrac12 + \tfrac32 = 14 = \lVert \mathbf{v} \rVert^2$, as @prop:orth-parseval says.
:::

::: pitfall pit:orth-formula-needs-orthogonal
The formula $c_j = \langle \mathbf{v}, \mathbf{u}_j \rangle / \langle \mathbf{u}_j, \mathbf{u}_j \rangle$ is only for orthogonal bases. In the basis $\mathbf{u}_1 = (1, 0)$, $\mathbf{u}_2 = (1, 1)$ it gives for $\mathbf{v} = (0, 1)$ the numbers $0$ and $\tfrac12$, and $0\mathbf{u}_1 + \tfrac12\mathbf{u}_2 = (\tfrac12, \tfrac12) \neq \mathbf{v}$. The true coordinates are $-1$ and $1$. If the basis is not orthogonal, solve the system, or make the basis orthogonal first by @sec:gram-schmidt.
:::

::: check chk:orthonormal-bases
1. Show that $(1, 2, 2)/3$, $(2, 1, -2)/3$ and $(2, -2, 1)/3$ form an orthonormal basis of $\mathbb{R}^3$, and find the coordinates of $(3, 0, 3)$ in it.
2. For which numbers $a$ and $b$ is $(a, b)$ a unit vector orthogonal to $(\tfrac35, \tfrac45)$?
3. A $4 \times 2$ matrix $Q$ has $Q^{\mathsf T}Q = I_2$. What is $\lVert Q\mathbf{x} \rVert$ for $\mathbf{x} = (3, 4)$?
:::
