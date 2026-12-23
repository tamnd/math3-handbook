---
title: What a map looks like in general
---

Which singular points can a map have after a small push? With the jet theorem the answer is a count of dimensions, and it starts with matrices.

## Matrices of a given rank

The symmetric $2 \times 2$ matrices with the rows $(a, b)$ and $(b, d)$ form a space of dimension $3$. Those of rank at most $1$ satisfy $ad = b^2$. This is a cone, as @fig:trnv-rank shows. A curve in general position crosses the cone at single points, and it misses the zero matrix.

::: figure fig:trnv-rank {fig=g9-trnv-rank width=0.8}
The cone $ad = b^2$ in the space of the symmetric $2 \times 2$ matrices. Its points without the tip are the matrices of rank $1$, a surface. The tip is the zero matrix. The solid curve through the tip can be pushed off it: the dashed curve is the pushed one, and it passes in front of the tip. The other curve crosses the cone at an angle, and it still crosses the cone after a small push.
:::

The picture shows symmetric matrices only. All $2 \times 2$ matrices form a space of dimension $4$. There the matrices of rank $1$ have dimension $3$, and the zero matrix has codimension $4$.

::: proposition prop:trnv-rank (Matrices of rank i) {lean="none: Mathlib has no statement that the matrices of a given rank form a manifold"}
Let $0 \leq i \leq \min(m, n)$. The $n \times m$ matrices of rank $i$ form a submanifold of $\mathbb{R}^{nm}$ of codimension $(m - i)(n - i)$. The 1-jets $(x, y, L)$ with $\operatorname{rank} L = i$ form a submanifold $L_i(M, N)$ of $J^1(M, N)$ of the same codimension.
:::

::: proof
Let $A_0$ have rank $i$. After a permutation of rows and columns its upper left $i \times i$ block is invertible. For $A$ near $A_0$ write $A$ in blocks, with $P$ of size $i \times i$. The first matrix below is invertible, so $A$ has the same rank as the product
$$ \begin{pmatrix} I & 0 \\ -RP^{-1} & I \end{pmatrix} \begin{pmatrix} P & Q \\ R & S \end{pmatrix} = \begin{pmatrix} P & Q \\ 0 & S - RP^{-1}Q \end{pmatrix} . $$ {#eq:trnv-block}
Since $P$ is invertible, the rank is $i$ exactly if $S - RP^{-1}Q = 0$. The map $A \mapsto S - RP^{-1}Q$ to the matrices of size $(n - i) \times (m - i)$ is a submersion, since we can change $S$ freely. So the claim follows from @thm:sie-regular-level-set. In charts the condition on $(x, y, L)$ is a condition on the matrix of $L$ only, and a change of charts multiplies this matrix by invertible ones.
:::

## Immersions and critical points

::: corollary cor:trnv-generic (Immersions and functions in general position) {lean="none: Mathlib has no topology on the smooth maps between manifolds that sees derivatives"}
Let $M$ be a compact manifold of dimension $m$ without boundary.

1. If $n \geq 2m$, then the immersions $M \to N$ are open in the $C^1$ topology, and there are immersions near each smooth map in every distance $d_q$.
2. The functions $f \colon M \to \mathbb{R}$ whose [[hessian-matrix|Hessian]] is invertible at each critical point are open in the $C^2$ topology, and there are such functions near each smooth function in every distance $d_q$. Such a function has finitely many critical points.
:::

::: proof
1. The set is open by @thm:trnv-stability. For $i = m - k$ with $k \geq 1$ the codimension of $L_i(M, N)$ is $k(n - m + k) \geq k(m + k) \geq m + 1$. This is more than $\dim M$. So a map $g$ with $j^1 g \pitchfork L_i(M, N)$ for all $i < m$ has no point of rank less than $m$. By @thm:trnv-jet such maps are near each map.

2. For $N = \mathbb{R}$ the set $L_0(M, \mathbb{R})$ is closed and has codimension $m$. In a chart, $j^1 f(x) \in L_0(M, \mathbb{R})$ means $\nabla f(x) = \mathbf{0}$, and $j^1 f$ is transverse to $L_0(M, \mathbb{R})$ there exactly if the derivative of $x \mapsto \nabla f(x)$ is onto. This derivative is the Hessian. So both claims are cases of @thm:trnv-jet. By @thm:trnv-preimage-boundary the critical points form a compact submanifold of dimension $0$, which is a finite set.
:::

The function $f = xy$ of @sec:trnv-opening has the Hessian with the rows $(0, 1)$ and $(1, 0)$. So $j^1 f \pitchfork L_0$, and this is why its critical point stays.

The bound $n \geq 2m$ is sharp for $m = 2$. The map $w(x, y) = (x, xy, y^2)$ has $m = 2$ and $n = 3$. Its derivative has the columns $(1, y, 0)$ and $(0, x, 2y)$, so its rank is $1$ at $\mathbf{0}$ only. In @eq:trnv-block we have $S - RP^{-1}Q = (x, 2y)$, which has an invertible derivative. So $j^1 w \pitchfork L_1$ at $\mathbf{0}$, and each map near $w$ has such a point near $\mathbf{0}$.

## Surfaces: folds and cusps

Let $M$ and $N$ be surfaces. The codimension of $L_0(M, N)$ is $4$, so a map in general position has no point of rank $0$. The codimension of $L_1(M, N)$ is $1$. So the points of rank $1$ form a curve $S(f)$ in $M$. At each point $p$ of it, $\ker df_p$ is a line. It can be tangent to $S(f)$ or not. @fig:trnv-fold-cusp shows both cases.

::: definition def:trnv-fold-cusp (Folds and cusps) {lean="none: a definition of this chapter; Mathlib has no singularity theory of smooth maps"}
Let $f \colon M \to N$ be a smooth map of surfaces, and let $p \in M$ with $\operatorname{rank} df_p = 1$ and $j^1 f \pitchfork L_1(M, N)$ at $p$. Near $p$ the set $S(f)$ of the points of rank $1$ is a curve.

- If $\ker df_p$ is not tangent to $S(f)$, then $p$ is a **fold point**.
- If $\ker df_p$ is tangent to $S(f)$, then the restriction $f|_{S(f)}$ has the velocity $\mathbf{0}$ at $p$. If its second derivative at $p$ is not $\mathbf{0}$, then $p$ is a **cusp point**. Since the velocity is $\mathbf{0}$, this condition does not depend on the parameter of $S(f)$ or on the chart of $N$.
:::

A component of $f$ with a nonzero derivative at $p$ can serve as a coordinate $x$, so there are charts with $p = \mathbf{0}$ and $f(x, y) = (x, g(x, y))$, $g(\mathbf{0}) = 0$. In them the definition is a condition on $g$ at $\mathbf{0}$. The set $S(f)$ is $\{ g_y = 0 \}$, the kernel is the $y$-direction, and transversality means that $g_{xy}$ and $g_{yy}$ are not both $0$. A fold point has $g_{yy} \neq 0$. If $g_{yy} = 0$, then $S(f)$ is a curve $x = x(y)$ with $x'(0) = 0$ and $x''(0) = -g_{yyy}/g_{xy}$. The second derivative of $f|_{S(f)}$ is $x''(0) \cdot (1, g_x)$. So $p$ is a cusp point exactly if $g_y = g_{yy} = 0$, $g_{xy} \neq 0$ and $g_{yyy} \neq 0$.

::: figure fig:trnv-fold-cusp {fig=g9-trnv-fold-cusp width=1.0}
The two kinds of singular points of maps between surfaces in general position. (a) A fold: the surface $Y = y^2$ and its projection along the $y$-direction. A point above the image line has two preimages, and a point below it has none. (b) The curve $S(f)$ of the map $f(x, y) = (x, y^3 - xy)$. (c) The image of $S(f)$, with the number of preimages on each side.
:::

::: example ex:trnv-cusp (The cusp)
Let $f(x, y) = (x, y^3 - xy)$, shown in @fig:trnv-fold-cusp (b) and (c). Then $g_y = 3y^2 - x$, so $S(f)$ is the parabola $x = 3y^2$. We have $g_{yy} = 6y$, $g_{xy} = -1$ and $g_{yyy} = 6$. Since $g_{xy} \neq 0$, the jet $j^1 f$ is transverse to the set of the jets of rank $1$ at each point of $S(f)$. So $\mathbf{0}$ is a cusp point, and all other points of $S(f)$ are fold points. On $S(f)$ the map is $y \mapsto (3y^2, -2y^3)$, whose image is the curve $4X^3 = 27Y^2$ with a cusp. The preimages of $(X, Y)$ are the roots of $y^3 - Xy - Y$. There are three for $4X^3 > 27Y^2$ and one for $4X^3 < 27Y^2$.
:::

Do folds and cusps suffice? Call a smooth map $f$ stable if each map near $f$ in the $C^\infty$ topology has the form $\psi \circ f \circ \varphi$ with diffeomorphisms $\varphi$ of $M$ and $\psi$ of $N$.

::: theorem thm:trnv-whitney-surfaces (Whitney's theorem on maps of surfaces) {lean="none: Mathlib has no singularity theory of smooth maps"}
Let $M$ and $N$ be surfaces without boundary, with $M$ compact.

1. The maps $M \to N$ whose points of rank less than $2$ are all fold or cusp points form an open and dense set in the $C^\infty$ topology.
2. Near a fold point there are coordinates in which the map is $(x, y^2)$. Near a cusp point there are coordinates in which it is $(x, y^3 - xy)$.
3. Each stable map $M \to N$ has only fold and cusp points as its points of rank less than $2$.
:::

*Statement 1* is only cited here. Whitney proved it for maps of the plane [@whitney1955], and [@golubitsky1973, Chapter VI] treats surfaces.

*The fold form in statement 2* has a short proof. Take $f(x, y) = (x, g(x, y))$ as above with $g_y = 0$ and $g_{yy} \neq 0$ at $\mathbf{0}$. By the implicit function theorem the solutions of $g_y = 0$ near $\mathbf{0}$ are the points with $y = y_0(x)$, for a smooth function $y_0$. Let $a(x) = g(x, y_0(x))$. Taylor's formula in $y$ at the point $y_0(x)$ gives
$$ g(x, y) = a(x) \pm (y - y_0(x))^2 \, k(x, y) $$
with a smooth $k > 0$ and the sign of $g_{yy}(\mathbf{0})$. In the source take the coordinates $x' = x$ and $y' = (y - y_0(x)) \sqrt{k(x, y)}$, with $\partial y'/\partial y > 0$ at $\mathbf{0}$. In the target take $X' = X$ and $Y' = \pm(Y - a(X))$ with the same sign. Then $f$ is the map $(x', y'^2)$.

*The cusp form in statement 2* follows from a theorem on division that we cite, by the computation of @exr:trnv-cusp-form.

*Statement 3* follows from statement 1. A stable $f$ is $\psi \circ g \circ \varphi$ with a map $g$ near it that has only folds and cusps, and diffeomorphisms keep these points.

::: check chk:trnv-generic
1. What is the codimension of the $3 \times 3$ matrices of rank $1$? Does a map $M^3 \to N^3$ in general position have points of rank $1$?
2. Is $\mathbf{0}$ a fold point, a cusp point or neither for $(x, y^2 + xy)$, for $(x, y^4 + xy)$ and for $(x, y^3)$?
3. The projection of the unit sphere to the $(x, y)$-plane has rank $1$ on the equator. Which kind of points are these?
:::
