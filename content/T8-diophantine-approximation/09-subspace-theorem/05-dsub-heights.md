---
title: Heights of planes
---

Roth's lemma for hyperplanes needs the hyperplanes $S(Q)$ of @lem:dsub-vanishing to have large heights. This section shows that they do, or that $S(Q)$ does not move.

## The height of a rational subspace

For a subspace $S$ of $\mathbb{Q}^n$ the points of $S \cap \mathbb{Z}^n$ form a lattice in $S \otimes \mathbb{R}$. Its covolume is the *height* $H(S)$. A hyperplane $S$ has a *primitive normal* $N \in \mathbb{Z}^n$: the entries of $N$ have no common factor, and $S = \{x : N \cdot x = 0\}$. The minors of the row $N$ are its entries, and their gcd is $1$. So @prop:dsie-kernel-lattice gives
$$ H(S) = \lvert N\rvert_2 . $$ {#eq:dsub-height}
For independent $v_1, \dots, v_{n-1} \in \mathbb{R}^n$ the *cross product* $v_1 \times \dots \times v_{n-1}$ is the vector with $y \cdot (v_1 \times \dots \times v_{n-1}) = \det(y, v_1, \dots, v_{n-1})$ for all $y$. Its entries are the minors of order $n - 1$ of the matrix with the columns $v_j$, up to sign. Its length is the $(n - 1)$-volume of the parallelepiped of the $v_j$. If the $v_j$ are integer vectors in $S$, the cross product is $k$ times $\pm N$, where $k$ is the index of their lattice in $S \cap \mathbb{Z}^n$.

::: example ex:dsub-height (A plane in space)
Let $S$ be the plane $3x - 5y + 2z = 0$, so $H(S) = \sqrt{38} = 6.164\ldots$. The points $(5, 3, 0)$ and $(2, 0, -3)$ lie in it, and $(5, 3, 0) \times (2, 0, -3) = (-9, 15, -6) = -3\,(3, -5, 2)$. So they span a sublattice of index $3$. The points $(1, 1, 1)$ and $(5, 3, 0)$ give $(-3, 5, -2)$, so they are a basis of $S \cap \mathbb{Z}^3$.
:::

@fig:dsub-height shows the plane with a cell of its lattice.

::: figure fig:dsub-height {fig=t8-dsub-height width=0.8}
The plane $3x - 5y + 2z = 0$ with its integer points near $0$. The shaded parallelogram of $(1, 1, 1)$ and $(5, 3, 0)$ is a cell of area $\sqrt{38}$, and the parallelogram of $(5, 3, 0)$ and $(2, 0, -3)$ has three times this area. The normal $(3, -5, 2)$ is drawn as an arrow.
:::

## The dichotomy

Let the forms be as in @sec:dsub-index, with $\lvert c_i\rvert \leq 1$. For $Q$ with $\lambda_{n-1}(Q) \leq Q^{-\delta}$ let $v_1, \dots, v_{n-1}$ attain the first $n - 1$ minima of $\Pi_c(Q)$, let $S(Q)$ be their span, and $N(Q)$ its primitive normal.

The cross product connects $N(Q)$ with the dual forms $L^*_i$ of @sec:dsub-parametric. For every invertible matrix $M$ we have $Mv_1 \times \dots \times Mv_{n-1} = (\det M)\,M^{-\mathsf T}(v_1 \times \dots \times v_{n-1})$, as both sides have the product $\det M\det(M^{-1}y, v_1, \dots)$ with $y$. The entry $i$ of the left side is a minor of the matrix $(L_l(v_j))$ without the row $l = i$. Since $\lvert L_l(v_j)\rvert \leq \lambda_jQ^{c_l}$ and $\sum_{l\neq i}c_l = -c_i$,
$$ \lvert L^*_i(N(Q))\rvert \leq \frac{(n-1)!}{\lvert D\rvert}\,\lambda_1\cdots\lambda_{n-1}\,Q^{-c_i} \leq C_1Q^{-c_i-\eta} , \qquad \eta = (n - 1)\delta . $$ {#eq:dsub-normal}
Let $I = \{i : c_i \geq -\eta/2\}$. It is not empty, since some $c_i \geq 0$. For $i \in I$ the bound is $C_1Q^{-\eta/2}$. Let $V(I)$ be the subspace of $\mathbb{Q}^n$ spanned by the integer points $y$ with $L^*_i(y) = 0$ for all $i \in I$. It depends on the forms, $c$ and $\delta$, but not on $Q$.

::: proposition prop:dsub-dichotomy (Fixed plane or large height) {lean="none: Mathlib has no successive minima of a lattice"}
Let $\mathcal{Q}$ be an unbounded set of numbers $Q \geq 1$ with $\lambda_{n-1}(Q) \leq Q^{-\delta}$, and $\gamma = \eta/(2d)$.

1. If $V(I) \neq 0$, then $V(I)$ is a line, and $S(Q) = V(I)^\perp$ for all large $Q \in \mathcal{Q}$.
2. If $V(I) = 0$, then $H(S(Q)) \geq Q^\gamma$ for all large $Q \in \mathcal{Q}$.

In both cases $H(S(Q)) \leq Q^n$ for all large $Q \in \mathcal{Q}$.
:::

::: proof
*Part 1.* Let $y_1, \dots, y_k$ be integer points that span $V(I)$. Then $y_l \cdot v_j = \sum_{i\notin I}L^*_i(y_l)L_i(v_j)$, and for $i \notin I$ we have $\lvert L_i(v_j)\rvert \leq Q^{c_i-\delta} < Q^{-\eta/2}$. So $\lvert y_l \cdot v_j\rvert < 1$ for large $Q$, and this integer is $0$. Thus $V(I)$ is orthogonal to $S(Q)$, so it lies in the line $\mathbb{Q}N(Q)$. Hence $V(I) = \mathbb{Q}N(Q)$ and $S(Q) = V(I)^\perp$.

*Part 2.* Since $V(I) = 0$, some $i \in I$ has $L^*_i(N(Q)) \neq 0$. The entries of $M^{-\mathsf T}$ lie in $K$. As in the proof of @prop:dsub-reduction, Liouville's inequality gives $\lvert L^*_i(N)\rvert \geq c_2\lvert N\rvert^{-(d-1)}$. With @eq:dsub-normal, $\lvert N(Q)\rvert^{d-1} \geq (c_2/C_1)Q^{\eta/2}$. For $d = 1$ the left side is $1$, so case 2 cannot occur. For $d \geq 2$ it gives $\lvert N(Q)\rvert_2 \geq Q^{\eta/(2d)}$ for large $Q$.

*Upper bound.* We have $\lvert v_j\rvert \leq AQ$, since $\lambda_j \leq 1$ and $\lvert c_i\rvert \leq 1$. The length of $N(Q)$ is at most that of $v_1 \times \dots \times v_{n-1}$, which is at most $\prod\lvert v_j\rvert_2 \leq (\sqrt n\,AQ)^{n-1}$.
:::

For $n = 2$ the hyperplanes are lines through good approximations (@exr:dsub-dichotomy-lines).

::: check chk:dsub-heights
1. Find the primitive normal and the height of the plane spanned by $(1, 2, 0)$ and $(0, 1, 2)$.
2. Why is $I$ not empty?
3. In part 1 of the proof, where is $\lambda_{n-1}(Q) \leq Q^{-\delta}$ used?
:::
