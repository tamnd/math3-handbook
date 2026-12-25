---
title: Counting lattice points
---

How many points of a lattice lie in a large body? The first guess is the volume divided by the covolume. In @sec:geon-first-uses this showed that some point exists. Now we need the number of points and a bound for the error.

## Bodies with a tame boundary

The error comes from the boundary, so the boundary must not be too wild. For $x \in \mathbb{R}^n$ let $\lVert x \rVert$ be the Euclidean length.

::: definition def:dzet-lipschitz-boundary (Lipschitz boundary)
A bounded set $D \subset \mathbb{R}^n$ has a **Lipschitz boundary** if finitely many maps $\varphi_1, \dots, \varphi_J \colon [0,1]^{n-1} \to \mathbb{R}^n$ have images that together contain the boundary $\partial D$. The maps must be Lipschitz maps: there is a constant $L$ with $\lVert \varphi_j(x) - \varphi_j(y) \rVert \leq L\lVert x - y \rVert$ for all $j$ and all $x, y$.
:::

::: lean def:dzet-lipschitz-boundary
:::

For $n = 1$ the cube $[0,1]^0$ is one point, and the condition says that $\partial D$ is finite. A disc has a Lipschitz boundary with $J = 1$ and $\varphi_1(x) = (\cos 2\pi x, \sin 2\pi x)$. So does each polygon, with one map for each side.

Such a set has a volume in the sense of @sec:geon-minkowski. To see this, divide $[0,1]^{n-1}$ into $k^{n-1}$ cubes of side $1/k$. For $n \geq 2$ the image of a small cube has diameter at most $L\sqrt{n-1}/k$, so it lies in a cube of side $2L\sqrt{n}/k$. Together these cubes have the volume $Jk^{n-1}(2L\sqrt n/k)^n$, which tends to $0$ for $k \to \infty$. So $\partial D$ has content zero, and $D$ is Jordan measurable (N2, @def:jordan-measurable). For $n = 1$ the boundary is finite, and the same holds.

## The count

For $t > 0$ let $tD = \{ tx : x \in D \}$.

::: theorem thm:dzet-lattice-count (Lattice points in a large body) {lean="none: Mathlib has the limit, but not the error term"}
Let $D \subset \mathbb{R}^n$ be a bounded set with a Lipschitz boundary, and let $\Lambda$ be a lattice in $\mathbb{R}^n$. Then there is a constant $C$ such that for all real $t \geq 1$
$$ \left\lvert \#(\Lambda \cap tD) - \frac{v(D)}{\operatorname{covol}(\Lambda)}\,t^n \right\rvert \leq C\,t^{n-1} . $$
:::

::: proof
*A reduction.* Let $\Lambda = B\mathbb{Z}^n$ with an invertible matrix $B$. The map $B^{-1}$ takes $\Lambda \cap tD$ to $\mathbb{Z}^n \cap tB^{-1}D$. The set $B^{-1}D$ has a Lipschitz boundary with the maps $B^{-1}\varphi_j$, and its volume is $v(D)/\lvert\det B\rvert = v(D)/\operatorname{covol}(\Lambda)$. So we may assume that $\Lambda = \mathbb{Z}^n$.

*Cells.* For $z \in \mathbb{Z}^n$ let $W_z = z + [0,1)^n$. These cells are disjoint and fill $\mathbb{R}^n$. Let $N_1$ be the number of cells inside $tD$, and let $N_2$ be the number of cells that meet $tD$. A cell inside $tD$ has its corner $z$ in $tD$, and a point $z \in tD$ lies in a cell that meets $tD$. So the number of lattice points in $tD$ lies between $N_1$ and $N_2$. The volume $v(tD) = v(D)t^n$ lies between $N_1$ and $N_2$ too. Hence the two numbers differ by at most $N_2 - N_1$.

*Cells on the boundary.* The number $N_2 - N_1$ counts the cells that meet $tD$ and are not contained in $tD$. Such a cell has a point in $tD$ and a point outside. The segment between them lies in the cell, since the cell is convex, and it contains a point of the boundary of $tD$. So the cell meets $t\,\partial D$, and it meets the image of some map $t\varphi_j$.

*How many cells meet the boundary.* Let $k = \lfloor t \rfloor$, so $k \geq 1$ and $t/k \leq 2$. Divide $[0,1]^{n-1}$ into $k^{n-1}$ cubes of side $1/k$. The image of a small cube under $t\varphi_j$ has diameter at most
$$ tL\,\frac{\sqrt{n-1}}{k} \leq 2L\sqrt{n-1} = \delta . $$
In a set of diameter at most $\delta$, each coordinate takes values in an interval of length $\delta$. The integer parts of these values are at most $\delta + 2$ different integers. So the set meets at most $(\delta + 2)^n$ cells. Therefore
$$ N_2 - N_1 \leq J \cdot k^{n-1} \cdot (\delta + 2)^n \leq J(\delta + 2)^n\,t^{n-1} , $$
and $C = J(\delta + 2)^n$ does not depend on $t$.
:::

@fig:dzet-count shows the proof. The theorem has no condition on the position of $0$, and $D$ need not be convex. For small $t$ the bound can fail: if $0 \in D$, then $0 \in tD$ for all $t$, but for $n \geq 2$ the right side tends to $0$.

::: figure fig:dzet-count {fig=t2-dzet-count width=0.6}
An ellipse with center $0$ and the points of $\mathbb{Z}^2$ inside it. The shaded cells meet the curve. All other cells are inside or outside, and they make no error. When the body grows by the factor $t$, the number of shaded cells grows like $t$, and the area grows like $t^2$.
:::

::: example ex:dzet-discs (Points in a disc)
Let $D$ be the unit disc and $\Lambda = \mathbb{Z}^2$. The number of points $(x, y)$ with $x^2 + y^2 \leq t^2$ and the area $\pi t^2$ are

| $t$ | $5$ | $10$ | $20$ | $100$ |
| --- | --- | --- | --- | --- |
| points | $81$ | $317$ | $1257$ | $31417$ |
| $\pi t^2$ | $78.5\ldots$ | $314.1\ldots$ | $1256.6\ldots$ | $31415.9\ldots$ |

The differences are much smaller than the bound $Ct$. How small one can prove them to be is a famous open question, the circle problem of Gauss. For us the exponent $n - 1 < n$ is enough. @exr:dzet-disc finds a constant for the disc by hand.
:::

The hypothesis on the boundary cannot be dropped. The set $D$ of the rational numbers in $[0,1]$ is bounded, and it has no volume. For an integer $t$ there are $t + 1$ integers in $tD$, but for irrational $t$ there is only the integer $0$.

::: check chk:dzet-counting
1. Count the points of $\mathbb{Z}^2$ in the square $[0, t]^2$ for real $t \geq 1$, and find a constant $C$ for @thm:dzet-lattice-count.
2. Which main term does the theorem give for the points of the lattice $\Lambda = \{ (x, y) \in \mathbb{Z}^2 : x \equiv y \pmod 2 \}$ in the disc of radius $t$?
3. Where does the proof use $t \geq 1$?
:::
