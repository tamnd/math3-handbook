---
title: Jacobians
---

A linear map $L$ of $\mathbb{R}^n$ into itself multiplies the measure of every measurable set by $|\det L|$ (@thm:cvar-linear). If the dimensions of domain and target differ, $L$ has no determinant. But one of the products $L^{\mathsf T} L$ and $L L^{\mathsf T}$ has the right order.

::: definition def:arco-jacobian (Jacobian)
Let $L \colon \mathbb{R}^m \to \mathbb{R}^N$ be linear. Its *Jacobian* is
$$ J_L = \sqrt{\det L^{\mathsf T} L} \quad \text{if } m \le N , \qquad J_L = \sqrt{\det L L^{\mathsf T}} \quad \text{if } m \ge N . $$ {#eq:arco-jacobian}
Let $f$ be a Lipschitz map from an open subset of $\mathbb{R}^m$ to $\mathbb{R}^N$. The **Jacobian of a Lipschitz map** is the function $Jf(x) = J_{Df(x)}$ at the points where $f$ is differentiable. At the other points we put $Jf(x) = 0$.
:::

Both matrices are symmetric with eigenvalues $\ge 0$, so the roots exist. For $m = N$ both formulas give $|\det L|$, the absolute value of the [[jacobian-determinant]] if $L = Df(x)$. By Rademacher's theorem (@thm:lipf-rademacher) the points with the arbitrary value $0$ form a set of measure $0$. No integral over a subset of the domain sees this choice. The function $Jf$ is a Borel function by @lem:lipf-borel.

Let $p = \min(m, N)$. If $f$ has the constant $L$, then the eigenvalues of the matrix in @eq:arco-jacobian for $Df(x)$ are at most $|Df(x)|^2 \le L^2$. So
$$ 0 \le Jf \le L^p . $$ {#eq:arco-jacobian-bound}
Also $J_L > 0$ if and only if the linear map $L$ has the largest possible rank $p$.

## Squares of minors

Let $m \le N$. The formula of Cauchy and Binet (@cor:wedge-cauchy-binet) with $L^{\mathsf T}$ and $L$ gives
$$ J_L^2 = \sum_S (\det L_S)^2 , $$ {#eq:arco-minors}
where $S$ runs over the $m$-element subsets of the $N$ rows, and $L_S$ is the square matrix of these rows. For $m \ge N$ the same holds with the $N$-element subsets of the columns, because $J_L = J_{L^{\mathsf T}}$.

::: example ex:arco-parallelogram (Three shadows of one parallelogram)
Let $L(s, t) = s(1, 0, 1) + t(0, 2, 1)$. The image of the unit square is the parallelogram with the sides $(1, 0, 1)$ and $(0, 2, 1)$ in @fig:arco-jacobian. Its [[jacobian-matrix|matrix]] and its Gram matrix are
$$ L = \begin{pmatrix} 1 & 0 \\ 0 & 2 \\ 1 & 1 \end{pmatrix} , \qquad L^{\mathsf T} L = \begin{pmatrix} 2 & 1 \\ 1 & 5 \end{pmatrix} , \qquad J_L = \sqrt{10 - 1} = 3 . $$
The minors for the rows $\{1, 2\}$, $\{1, 3\}$ and $\{2, 3\}$ are $2$, $1$ and $-2$, and $4 + 1 + 4 = 9$. A minor is, up to its sign, the area of the projection of the parallelogram onto a coordinate plane. So @eq:arco-minors is a theorem of Pythagoras for areas.
:::

::: figure fig:arco-jacobian {fig=n20-arco-jacobian width=0.95}
(a) The unit square. (b) Its image under the map $L$ of @ex:arco-parallelogram, a parallelogram of area $J_L = 3$. The gray parallelogram on the floor is the projection onto the plane of the first two coordinates. It has the area $2$, one of the three minors.
:::

Four cases occur again and again.

- *Curves*, $m = 1$: $Jf = |f'|$, the speed.
- *Functions*, $N = 1$: $Jf = |Df|$, the length of the gradient.
- *Graphs*: for $f(x) = (x, u(x))$ with $u \colon \mathbb{R}^m \to \mathbb{R}$ the minors are $1$ and, up to signs, the partial derivatives $\partial_i u$. So $Jf = \sqrt{1 + |Du|^2}$.
- *Surfaces in space*, $m = 2$ and $N = 3$: $Jf = \sqrt{|a|^2 |b|^2 - (a \cdot b)^2}$ with $a = \partial_s f$ and $b = \partial_t f$. This is the length of $a \times b$.

::: example ex:arco-plane-maps (Two maps of the plane)
For $f(r, \theta) = (r \cos \theta, r \sin \theta)$ with $r > 0$ the columns of $Df$ are orthogonal, with the lengths $1$ and $r$. So $Jf = r$.

For $f(z) = z^2$ the derivative at $z$ is multiplication by $2z$, a rotation and a stretching by $2|z|$. So $Jf(z) = 4|z|^2$. On the unit disc
$$ \int_D Jf = \int_0^{2\pi} \! \int_0^1 4 r^2 \cdot r \, dr \, d\theta = 2 \pi . $$
This is twice the area of the image, as we found in @sec:arco-opening.
:::

## The Jacobian measures the image

::: proposition prop:arco-linear (The image under a linear map)
Let $1 \le m \le N$ and let $L \colon \mathbb{R}^m \to \mathbb{R}^N$ be linear. Let $S$ be the positive square root of $L^{\mathsf T} L$. Then $|Lv| = |Sv|$ for all $v$, and $J_L = \det S$. For every set $A \subset \mathbb{R}^m$
$$ \mathcal{H}^m(L(A)) = J_L \, |A| . $$ {#eq:arco-linear}
:::

::: proof
The square root exists by @thm:spec-square-root, and $|Sv|^2 = \langle v, L^{\mathsf T} L v \rangle = |Lv|^2$. Since $\det S \ge 0$ and $(\det S)^2 = \det L^{\mathsf T} L$, we get $J_L = \det S$.

*The map $L$ is injective.* Then $S$ is invertible, and $|L S^{-1} w| = |w|$ for all $w \in \mathbb{R}^m$. So $L S^{-1}$ is a linear isometry of $\mathbb{R}^m$ onto the image of $L$. It maps $S(A)$ onto $L(A)$. An isometry does not change Hausdorff measure (@prop:haus-lipschitz), so $\mathcal{H}^m(L(A)) = \mathcal{H}^m(S(A)) = |S(A)|$ by @thm:hcov-lebesgue. For measurable $A$ this is $\det S \, |A|$ by @thm:cvar-linear. For any other set the outer measure is the infimum of $|U|$ over the open sets $U \supset A$, and the open sets that contain $S(A)$ are the sets $S(U)$. So the formula holds for all $A$.

*The map $L$ is not injective.* Then $J_L = 0$, and $L(A)$ lies in a linear subspace of dimension $m - 1$. This is an isometric copy of $\mathbb{R}^{m-1}$, a countable union of sets with finite measure $\mathcal{H}^{m-1}$. By @thm:haus-jump its measure $\mathcal{H}^m$ is $0$.
:::

The square root $S$ explains the name of $J_L$. Its eigenvalues are the lengths of the half axes of the ellipsoid that is the image of the unit ball under $L$. They are the [[singular-value|singular values]] of $L$, and $J_L$ is their product.

For $m \ge N$ the Jacobian compares other quantities. Let $\ker L$ be the kernel of a linear map $L$ of $\mathbb{R}^n$ onto $\mathbb{R}^k$. On the orthogonal complement of $\ker L$ the map $L$ is a bijection onto $\mathbb{R}^k$, and $J_L$ is the factor by which it multiplies volume of dimension $k$. We prove this in @lem:arco-split.

::: check chk:arco-jacobian
1. What is $J_L$ for a linear map $L \colon \mathbb{R}^2 \to \mathbb{R}^3$ of rank $1$? What is $\mathcal{H}^2(L(\mathbb{R}^2))$?
2. Let $L \colon \mathbb{R}^3 \to \mathbb{R}$, $L(x) = a \cdot x$. Compute $J_L$ from @eq:arco-jacobian and from the minors.
3. How does $J_L$ change if you multiply $L \colon \mathbb{R}^m \to \mathbb{R}^N$ by a number $c > 0$?
:::
