---
title: Finite-dimensional normed spaces
---

On spaces of functions, two norms can give different convergent sequences, and a linear map can fail to be continuous. On $\mathbb{R}^n$ neither can happen. This section proves the reason, compactness of the sphere, and shows that compactness of the unit ball holds exactly in finite dimension.

A list $e_1, \dots, e_n$ of vectors of $V$ is a [basis]{.idx} of $V$ when each $x \in V$ is a sum $x = c_1 e_1 + \dots + c_n e_n$ with exactly one list of real numbers $c_1, \dots, c_n$, the coordinates of $x$. A vector space with a finite basis is a finite-dimensional space, and all its bases have the same number $n$ of vectors, its [dimension]{.idx}. The coordinates turn $V$ into $\mathbb{R}^n$: the map $c \mapsto \sum c_k e_k$ is a linear bijection from $\mathbb{R}^n$ onto $V$. The spaces $\ell^1$ and $C[0, 1]$ are not finite-dimensional. For example, the functions $1, x, x^2, \dots$ of $C[0, 1]$ are linearly independent: a sum $\sum_{k \le n} c_k x^k$ is the zero function only when all $c_k$ are $0$.

::: proposition prop:nsp-norms-equivalent (Norms in finite dimension)
On a finite-dimensional vector space, each two norms are equivalent.
:::

::: proof
Fix a basis $e_1, \dots, e_n$ of $V$, and let $\lVert x \rVert_1 = \sum_k |c_k|$ for $x = \sum_k c_k e_k$. This is a norm on $V$. Equivalence of norms is an equivalence relation, so it is enough to show that each norm $\lVert \cdot \rVert$ on $V$ is equivalent to $\lVert \cdot \rVert_1$. Let $B = \max_k \lVert e_k \rVert$. The triangle inequality gives
$$ \lVert x \rVert \le \sum_k |c_k| \, \lVert e_k \rVert \le B \lVert x \rVert_1 . $$
For the other bound let $\varphi(c) = \lVert \sum_k c_k e_k \rVert$ for $c \in \mathbb{R}^n$. By the same inequality and @prop:nsp-norm-metric, $|\varphi(c) - \varphi(c')| \le B \sum_k |c_k - c_k'|$. So $\varphi$ is continuous on $\mathbb{R}^n$ with the norm $\lVert \cdot \rVert_1$. The sphere $S = \{ c \in \mathbb{R}^n : \sum_k |c_k| = 1 \}$ is closed and bounded, and the norms $\lVert \cdot \rVert_1$ and $\lVert \cdot \rVert_2$ of $\mathbb{R}^n$ are equivalent. So $S$ is compact by @thm:cpt-heine-borel. By @thm:mcont-extreme-value, $\varphi$ has a minimum $a$ on $S$ at some point $c$. Then $a > 0$, since $\sum_k c_k e_k \ne 0$ for $c \ne 0$. For $x \ne 0$ the vector $x/\lVert x \rVert_1$ has coordinates in $S$, so $\lVert x \rVert \ge a \lVert x \rVert_1$.
:::

::: corollary cor:nsp-finite-dim (Consequences)
Let $V$ be a finite-dimensional normed space.

1. The space $V$ is complete.
2. Each finite-dimensional subspace of a normed space $W$ is a closed set of $W$.
3. Each linear map from $V$ to a normed space is bounded.
4. A subset of $V$ is compact exactly when it is closed and bounded.
:::

::: proof
Let $\Phi(c) = \sum_k c_k e_k$ for a basis of $V$. By @prop:nsp-norms-equivalent there are $a, b > 0$ with $a \lVert c \rVert_1 \le \lVert \Phi(c) \rVert \le b \lVert c \rVert_1$. So $\Phi$ and its inverse are Lipschitz maps. They send Cauchy sequences to Cauchy sequences, convergent sequences to convergent sequences, and bounded sets to bounded sets. Part 1 follows from the completeness of $\mathbb{R}^n$ (@prop:cmpl-rm-complete). Part 2 follows from part 1 and @thm:cmpl-closed-subspace. For part 3, let $T$ be linear. Then
$$ \lVert Tx \rVert \le \sum_k |c_k| \, \lVert Te_k \rVert \le \Big( \max_k \lVert Te_k \rVert \Big) \lVert x \rVert_1 \le \frac{\max_k \lVert Te_k \rVert}{a} \lVert x \rVert . $$
For part 4, let $A \subseteq V$ be closed and bounded. Its preimage under $\Phi$ is closed and bounded in $\mathbb{R}^n$, so it is compact by @thm:cpt-heine-borel. Its image $A$ under $\Phi$ is compact by @thm:mcont-compact-image. Compact sets are closed and bounded in each metric space, by @prop:cpt-closed-bounded.
:::

::: lean cor:nsp-finite-dim
:::

## Riesz's lemma

In infinite dimension part 4 fails. In $\ell^2$ the unit vectors $e_k$ have $d_2(e_j, e_k) = \sqrt 2$ for $j \ne k$, and so the closed unit ball is not compact (@prop:cpt-l2-ball). That proof uses the right angles between the $e_k$. A general normed space has no angles, and the next lemma replaces them.

::: theorem thm:nsp-riesz-lemma (Riesz's lemma)
Let $V$ be a normed space, let $Y$ be a closed subspace with $Y \ne V$, and let $0 < \theta < 1$. Then there is an $x \in V$ with $\lVert x \rVert = 1$ and $\lVert x - y \rVert \ge \theta$ for all $y \in Y$.
:::

::: proof
Take $v \in V$ outside $Y$, and let $d = \inf_{y \in Y} \lVert v - y \rVert$ be its distance from $Y$. Then $d > 0$: otherwise points of $Y$ come arbitrarily close to $v$, and $v$ lies in the closure of $Y$, which is $Y$. Since $d/\theta > d$, there is a $y_0 \in Y$ with $\lVert v - y_0 \rVert \le d/\theta$. Let $x = (v - y_0)/\lVert v - y_0 \rVert$, so $\lVert x \rVert = 1$. For $y \in Y$ the vector $y' = y_0 + \lVert v - y_0 \rVert \, y$ lies in $Y$, and
$$ \lVert x - y \rVert = \frac{\lVert v - y' \rVert}{\lVert v - y_0 \rVert} \ge \frac{d}{d/\theta} = \theta . $$
:::

::: lean thm:nsp-riesz-lemma
:::

@fig:nsp-riesz-lemma shows the proof in the plane with the norm $\lVert \cdot \rVert_\infty$, where the unit sphere is a square.

::: figure fig:nsp-riesz-lemma {fig=n3-nsp-riesz-lemma width=0.55}
The proof of Riesz's lemma in $\mathbb{R}^2$ with the max norm, for a line $Y$ and $\theta = 0.6$. The shaded band holds the points at a distance less than $\theta$ from $Y$. The point $y_0 \in Y$ satisfies $\lVert v - y_0 \rVert \le d/\theta$, and the unit vector $x$ in the direction of $v - y_0$ lies on the square, outside the band.
:::

::: corollary cor:nsp-compact-ball (The compact unit ball)
The closed unit ball $\{ x \in V : \lVert x \rVert \le 1 \}$ of a normed space $V$ is compact exactly when $V$ is finite-dimensional.
:::

::: proof
If $V$ is finite-dimensional, the ball is closed and bounded, and it is compact by @cor:nsp-finite-dim. Let $V$ be infinite-dimensional. Take any $x_1$ with $\lVert x_1 \rVert = 1$. Suppose that $x_1, \dots, x_n$ are chosen. Their sums with real coefficients form a finite-dimensional subspace $Y_n$, which is closed by @cor:nsp-finite-dim, and $Y_n \ne V$. Riesz's lemma with $\theta = \tfrac12$ gives $x_{n+1}$ with $\lVert x_{n+1} \rVert = 1$ and $\lVert x_{n+1} - y \rVert \ge \tfrac12$ for all $y \in Y_n$, in particular for $y = x_1, \dots, x_n$. The sequence $(x_n)$ in the unit ball has $\lVert x_n - x_m \rVert \ge \tfrac12$ for $m \ne n$, so no subsequence is a Cauchy sequence, and none converges. By @thm:cpt-sequential-equivalence the ball is not compact.
:::

::: lean cor:nsp-compact-ball
:::

So the closed bounded sets of $C[0, 1]$, $\ell^1$ and $c_0$ need not be compact, and a continuous function on such a set may have no maximum. Chapter 10 describes the compact sets of $C(K)$: by the Arzelà-Ascoli theorem, they are the closed, bounded and equicontinuous sets.

::: check chk:nsp-finite-dim
1. Find the best constants $a$ and $b$ with $a \lVert x \rVert_1 \le \lVert x \rVert_\infty \le b \lVert x \rVert_1$ on $\mathbb{R}^3$.
2. Let $V$ be the polynomials of degree at most $2$ on $[0, 1]$. Is the map $p \mapsto p'$ bounded on $V$ with the sup norm?
3. In $\ell^\infty$, let $Y$ be the subspace of the sequences with $x_1 = 0$. Find a unit vector $x$ with $\lVert x - y \rVert_\infty \ge 1$ for all $y \in Y$.
:::

## Norms on R^n and matrices {#sec:nsp-link-n2 link=N2,A1}

This chapter repeats N2, Chapter 1, for general spaces. N2 defines a [[norm]] on $\mathbb{R}^n$ (@def:rn-norm) and equivalent norms (@def:equivalent-norms). It proves that all norms on $\mathbb{R}^n$ are equivalent (@thm:norms-equivalent) with the Bolzano-Weierstrass theorem, coordinate by coordinate. @prop:nsp-norms-equivalent carries this to each finite-dimensional space, with the compactness of a sphere in place of sequences. The [[operator-norm]] of a matrix (@def:operator-norm), the bound $\lVert Ax \rVert \le \lVert A \rVert \, \lVert x \rVert$ (@prop:operator-norm-bound) and the continuity of linear maps of $\mathbb{R}^n$ (@prop:linear-maps-continuous) are the case $V = \mathbb{R}^n$ of @def:nsp-operator-norm and @cor:nsp-finite-dim. N2 uses them for the derivative of a map of $\mathbb{R}^n$, and Chapter 11 of this volume uses $L(V, W)$ for the derivative of a map between Banach spaces.

The vector spaces of this chapter are the [[vector-space]] of A1 (@def:vector-space), with the field $\mathbb{R}$. A1 defines subspaces (@def:subspace), bases (@def:basis) and the dimension (@def:dimension), and proves that all bases of a finite-dimensional space have the same size. The [[linear-map]] of A1 (@def:linear-map) is the linear map of @sec:nsp-operators. A1 works with all linear maps. In infinite dimension the bounded ones are the useful class, because only they are continuous.
