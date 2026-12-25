---
title: Projective spaces and Grassmannians
---

A point of the projective plane of @sec:smf-four-examples is a line. This section gives it, and the spaces of $k$-dimensional subspaces, smooth structures from their own coordinates.

## The real projective space

::: definition def:smf-real-projective-space (Real projective space)
The **real projective space** $\mathbb{R}P^n$ is the set of the lines through $0$ in $\mathbb{R}^{n+1}$. We write $[\mathbf{x}] = [x^1 : \dots : x^{n+1}]$ for the line through $\mathbf{x} \ne \mathbf{0}$, so that $[\mathbf{x}] = [\lambda\mathbf{x}]$ for each $\lambda \ne 0$. Its topology is that of the orbit space $S^n/\{ \pm 1 \}$ of G1, through the bijection $\{ \pm \mathbf{x} \} \mapsto [\mathbf{x}]$ for $\mathbf{x} \in S^n$.
:::

::: lean def:smf-real-projective-space
:::

The numbers $x^1, \dots, x^{n+1}$ are the homogeneous coordinates of the point $[\mathbf{x}]$. They are not coordinates in the sense of a chart, since all their nonzero multiples name the same point. Charts come from dividing by one of them. For $i = 1, \dots, n + 1$ let
$$ U_i = \{ [\mathbf{x}] : x^i \ne 0 \} , \qquad \varphi_i[\mathbf{x}] = \Big( \frac{x^1}{x^i}, \dots, \frac{x^{i-1}}{x^i}, \frac{x^{i+1}}{x^i}, \dots, \frac{x^{n+1}}{x^i} \Big) . $$ {#eq:smf-affine-chart}
The value does not depend on the choice of $\mathbf{x}$ on the line, since the factor $\lambda$ cancels. The point $\varphi_i[\mathbf{x}]$ records where the line meets the affine plane $x^i = 1$, as @fig:smf-projective shows for $n = 2$. These are the affine charts of $\mathbb{R}P^n$.

::: figure fig:smf-projective {fig=g4-smf-projective width=0.6}
The affine charts of $\mathbb{R}P^2$. A line $\ell$ through $0$ meets the planes $x = 1$, $y = 1$ and $z = 1$ in one point each, which give its coordinates in the three charts. The dashed line $\ell'$ lies in the plane $x = 0$. It misses the plane $x = 1$, so it is not in the domain $U_1$.
:::

::: theorem thm:smf-projective (The projective space is a manifold) {lean="none: Mathlib has the projective space of a vector space, but not its structure as a manifold"}
$\mathbb{R}P^n$ is a compact topological $n$-manifold, and the $n + 1$ affine charts form a smooth atlas of it. Their transition maps are
$$ \varphi_j \circ \varphi_i^{-1}(\mathbf{u}) = \varphi_j[\mathbf{v}] , \qquad \mathbf{v} = (u^1, \dots, u^{i-1}, 1, u^i, \dots, u^n) , $$
on the open set of the $\mathbf{u}$ with $v^j \ne 0$.
:::

::: proof
Let $\pi \colon S^n \to \mathbb{R}P^n$, $\pi(\mathbf{x}) = [\mathbf{x}]$, be the quotient map. It is open by @prop:spq-orbit-open, since $\mathbb{R}P^n$ is the orbit space of the group $\{ \pm 1 \}$.

*Compact, second countable, Hausdorff.* $\mathbb{R}P^n = \pi(S^n)$ is compact, as the continuous image of a compact space. The images of the sets of a countable basis of $S^n$ form a countable basis of $\mathbb{R}P^n$, since $\pi$ is open and continuous. Let $[\mathbf{x}] \ne [\mathbf{y}]$ with $\mathbf{x}, \mathbf{y} \in S^n$, so that $\mathbf{y} \ne \pm\mathbf{x}$. Let $2\varepsilon$ be the smallest of $\lVert \mathbf{x} - \mathbf{y} \rVert$ and $\lVert \mathbf{x} + \mathbf{y} \rVert$, and let $B_{\mathbf{x}}$ and $B_{\mathbf{y}}$ be the sets of points of $S^n$ at a distance less than $\varepsilon$ from $\mathbf{x}$ and from $\mathbf{y}$. Then $\pi(B_{\mathbf{x}})$ and $\pi(B_{\mathbf{y}})$ are open. They are disjoint: a common point would give $\mathbf{z} \in B_{\mathbf{x}}$ with $\mathbf{z}$ or $-\mathbf{z}$ in $B_{\mathbf{y}}$, and then $\lVert \mathbf{x} \mp \mathbf{y} \rVert < 2\varepsilon$.

*Charts.* The set $U_i$ is open, as the image of the open set $\{ x^i \ne 0 \}$ of $S^n$. The map $\varphi_i \circ \pi$ is continuous on this set. Since $\pi$ is open, continuous and onto, it is a quotient map, so $\varphi_i$ is continuous. The map $\mathbf{u} \mapsto \pi(\mathbf{v}/\lVert \mathbf{v} \rVert)$, with $\mathbf{v}$ as in the statement, is continuous from $\mathbb{R}^n$ to $U_i$. It is the inverse of $\varphi_i$: the line through $\mathbf{v}$ has the coordinate $1$ at the place $i$, and the other coordinates of $\mathbf{v}$ are $\mathbf{u}$. So $\varphi_i$ is a homeomorphism of $U_i$ onto $\mathbb{R}^n$. Each line has some coordinate $x^i \ne 0$, so the $U_i$ cover $\mathbb{R}P^n$.

*Transition maps.* The formula follows from $\varphi_i^{-1}(\mathbf{u}) = [\mathbf{v}]$. The point $[\mathbf{v}]$ lies in $U_j$ exactly when $v^j \ne 0$, an open condition. On this set $\varphi_j[\mathbf{v}]$ has the coordinates $v^k/v^j$, quotients of affine functions of $\mathbf{u}$ with a denominator that is not $0$. So the transition map is smooth.
:::

::: example ex:smf-rp2-transition (A transition map of $\mathbb{R}P^2$)
Write $[x : y : z]$ for the points of $\mathbb{R}P^2$. The chart $\varphi_3[x : y : z] = (x/z, y/z) = (s, t)$ and the chart $\varphi_1[x : y : z] = (y/x, z/x)$ have the transition map
$$ \varphi_1 \circ \varphi_3^{-1}(s, t) = \varphi_1[s : t : 1] = \Big( \frac{t}{s}, \frac{1}{s} \Big) , \qquad s \ne 0 , $$
as in @sec:smf-four-examples. Its Jacobian determinant is $1/s^3$. Unlike the stereographic transition of $S^2$, this determinant is positive for $s > 0$ and negative for $s < 0$. Chapter 9 shows that this sign change cannot be avoided, since $\mathbb{R}P^2$ is not orientable.
:::

For $n = 1$, the space $\mathbb{R}P^1$ has the two affine charts $[x : y] \mapsto y/x$ and $[x : y] \mapsto x/y$, with the transition map $s \mapsto 1/s$ on $s \ne 0$. These are the charts of a circle: the stereographic charts of $S^1$ have the transition map $u \mapsto 1/u$ too. G1 found the homeomorphism $\mathbb{R}P^1 \cong S^1$, and @exr:smf-rp1 makes it a diffeomorphism in the sense of Chapter 2.

## Grassmannians

A line through $0$ is a subspace of dimension $1$. The same ideas work for subspaces of each dimension.

::: definition def:smf-grassmannian (Grassmannian)
Let $0 < k < n$. The **Grassmannian** $\mathrm{Gr}(k, \mathbb{R}^n)$ is the set of the $k$-dimensional linear subspaces of $\mathbb{R}^n$.
:::

::: lean def:smf-grassmannian
:::

So $\mathrm{Gr}(1, \mathbb{R}^{n+1})$ is the set $\mathbb{R}P^n$. To find charts, fix a splitting $\mathbb{R}^n = P \oplus Q$ with $\dim P = k$ and $\dim Q = n - k$. Let $U_Q$ be the set of the $k$-dimensional subspaces $S$ with $S \cap Q = \{ \mathbf{0} \}$. Each such $S$ is the graph of exactly one linear map $A \colon P \to Q$:
$$ S = \{ \mathbf{p} + A\mathbf{p} : \mathbf{p} \in P \} . $$ {#eq:smf-grassmann-graph}
Indeed, the projection of $S$ onto $P$ along $Q$ is one to one, since its kernel is $S \cap Q = \{ \mathbf{0} \}$, so it is onto $P$ by the dimensions. The map $A$ sends $\mathbf{p}$ to the $Q$-part of the point of $S$ over $\mathbf{p}$. Conversely, the graph of each linear map $A \colon P \to Q$ lies in $U_Q$. Let $\varphi_{P,Q}(S) = A$, and identify the space of linear maps from $P$ to $Q$ with $\mathbb{R}^{k(n-k)}$ by bases of $P$ and $Q$.

In coordinates, choose $k$ of the $n$ indices, a set $I$, and let $P$ be spanned by the coordinate vectors $\mathbf{e}_i$ with $i \in I$ and $Q$ by the others. A subspace $S$ is the column space of an $n \times k$ matrix $X$ of rank $k$. Then $S \in U_Q$ exactly when the $k \times k$ matrix $X_I$ of the rows with indices in $I$ is invertible. The matrix $X X_I^{-1}$ spans $S$ too, and its rows with indices in $I$ form the identity matrix. Its other $n - k$ rows form the $(n - k) \times k$ matrix of $A$.

::: proposition prop:smf-grassmannian-dimension (The Grassmannian is a manifold of dimension $k(n - k)$) {lean="none: Mathlib has no smooth structure on the Grassmannian"}
The charts $(U_Q, \varphi_{P,Q})$, for all the splittings $\mathbb{R}^n = P \oplus Q$ with $\dim P = k$, satisfy the conditions of @thm:smf-chart-lemma. So $\mathrm{Gr}(k, \mathbb{R}^n)$ is a smooth manifold of dimension $k(n - k)$. For $k = 1$ it is $\mathbb{R}P^{n-1}$, with the same topology and the same smooth structure.
:::

::: proof
Condition 1 holds: $\varphi_{P,Q}$ is a bijection of $U_Q$ onto the whole space of linear maps $P \to Q$.

Conditions 2 and 3. Let $S \in U_Q$ be the graph of $A$, and let $\mathbb{R}^n = P' \oplus Q'$ be a second splitting, with the projections $\pi_{P'}$ and $\pi_{Q'}$. The map $L_A = \pi_{P'} \circ (\mathrm{id} + A) \colon P \to P'$ sends $\mathbf{p}$ to the $P'$-part of the point $\mathbf{p} + A\mathbf{p}$ of $S$. Its kernel is the set of the $\mathbf{p}$ with $\mathbf{p} + A\mathbf{p} \in Q'$, so $S \in U_{Q'}$ exactly when $L_A$ is invertible, that is, when $\det L_A \ne 0$ in bases. This is an open condition on $A$, as $\det L_A$ is a polynomial in the entries of $A$. On this set,
$$ \varphi_{P',Q'} \circ \varphi_{P,Q}^{-1}(A) = \pi_{Q'} \circ (\mathrm{id} + A) \circ L_A^{-1} , $$
since a point of $S$ with the $P'$-part $\mathbf{p}'$ is $(\mathrm{id} + A) L_A^{-1} \mathbf{p}'$. By Cramer's rule the entries of $L_A^{-1}$ are polynomials in the entries of $A$ divided by $\det L_A$. So the transition map is smooth.

Condition 4 holds: the $\binom{n}{k}$ coordinate charts already cover, since each $n \times k$ matrix of rank $k$ has an invertible $k \times k$ submatrix of rows.

Condition 5. Let $S, S'$ be $k$-dimensional subspaces. We choose a basis $\mathbf{q}_1, \dots, \mathbf{q}_{n-k}$ of a subspace $Q$ step by step. Before step $m$, the sums $S + \mathrm{span}(\mathbf{q}_1, \dots, \mathbf{q}_{m-1})$ and $S' + \mathrm{span}(\mathbf{q}_1, \dots, \mathbf{q}_{m-1})$ have dimension $k + m - 1 < n$. A real vector space is not the union of two proper subspaces (@exr:smf-two-subspaces), so some $\mathbf{q}_m$ lies in neither. At the end, $Q$ meets $S$ and $S'$ only in $\mathbf{0}$. With any $P$ complementary to $Q$, the one chart domain $U_Q$ contains $S$ and $S'$.

For $k = 1$ and $n + 1$ in place of $n$, the coordinate charts with $I = \{ i \}$ are the affine charts @eq:smf-affine-chart: the line through $\mathbf{x}$ with $x^i \ne 0$ is spanned by $\mathbf{x}/x^i$. They are homeomorphisms in the topology of @thm:smf-projective. The proof of @thm:smf-chart-lemma shows that a topology in which the domains of a covering family of charts are open, and the charts are homeomorphisms, is the topology of the lemma. So the two topologies agree, and so do the smooth structures.
:::

The smallest new example is $\mathrm{Gr}(2, \mathbb{R}^4)$, the planes through $0$ in $\mathbb{R}^4$, a manifold of dimension $2 \cdot 2 = 4$. The planes through $0$ in $\mathbb{R}^3$ give nothing new: a plane is fixed by its normal line, and $\mathrm{Gr}(2, \mathbb{R}^3)$ is $\mathbb{R}P^2$ again (@exr:smf-gr-dual). Each Grassmannian is compact (@exr:smf-gr-compact).

::: check chk:smf-projective
1. Find the coordinates of the line through $(2, -4, 2)$ in each of the three affine charts of $\mathbb{R}P^2$.
2. Which points of $\mathbb{R}P^2$ lie in none of the two charts $U_1$ and $U_2$?
3. Find the matrix of the chart $I = \{ 1, 2 \}$ of $\mathrm{Gr}(2, \mathbb{R}^4)$ at the plane spanned by $(1, 1, 0, 1)$ and $(0, 1, 1, 0)$.
:::
