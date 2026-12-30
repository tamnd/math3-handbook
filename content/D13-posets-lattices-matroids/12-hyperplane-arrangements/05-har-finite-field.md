---
title: Points over a finite field
---

@sec:har-opening counted the points of $\mathbb{F}_p^2$ on no line of case 1 and found the characteristic polynomial at $t = p$. This section proves this for every arrangement over $\mathbb{Q}$ and every prime $p$ outside an explicit finite set. In this section $p$ is always a prime.

## Reduction modulo a prime

Let $\mathcal{A}$ be an arrangement in $\mathbb{Q}^n$. Multiply each equation by a common denominator of its coefficients. Then $a_H \in \mathbb{Z}^n$ and $b_H \in \mathbb{Z}$ for each $H \in \mathcal{A}$. Two equations can define one hyperplane: $x + y = 1$ and $2x + 2y = 2$ give the same line of $\mathbb{Q}^2$, and $\mathcal{A}$ contains this line once, with one chosen equation. Let $\bar{a}_H \in \mathbb{F}_p^n$ and $\bar{b}_H \in \mathbb{F}_p$ be the remainders modulo $p$. If $\bar{a}_H \neq 0$, put $H_p = \{ x \in \mathbb{F}_p^n : \bar{a}_H \cdot x = \bar{b}_H \}$.

Reduction can break the structure. The points $x = 0$ and $x = 3$ of $\mathbb{Q}$ are two parallel hyperplanes. Modulo $3$ both equations become $x = 0$, and the two hyperplanes become one. We need a test that detects such primes.

For $k \ge 1$, a $k \times k$ *minor* of a matrix is the determinant of a submatrix with $k$ rows and $k$ columns. The $0 \times 0$ minor is $1$.

::: lemma lem:har-minors (Rank by minors) {lean="none: Mathlib has `Matrix.rank` and `Matrix.det` but not this statement in this form; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Over every field, the rank of a matrix $A$ is the largest $k$ such that $A$ has a nonzero $k \times k$ minor.
:::

::: proof
Let $\operatorname{rank} A = \rho$. Let a $k \times k$ submatrix $S$ have $\det S \neq 0$. By @thm:det-invertible, $S$ is invertible, so its columns are independent. The $k$ columns of $A$ that contain the columns of $S$ are then independent too, and $k \le \rho$ by @thm:row-rank-column-rank. Conversely, the row space of $A$ has dimension $\rho$, so some $\rho$ rows of $A$ are independent. They form a $\rho \times n$ matrix of rank $\rho$, which has $\rho$ independent columns. These columns form a $\rho \times \rho$ submatrix of rank $\rho$, which is invertible, and its determinant is not $0$.
:::

Let $A$ be a matrix with integer entries, and let $\bar{A}$ be its reduction modulo $p$. Each minor of $A$ is an integer. By the formula @thm:det-formula, a determinant is a sum of signed products of entries, so the minor of $\bar{A}$ is the remainder of the minor of $A$. Hence $\operatorname{rank} \bar{A} \le \operatorname{rank} A$, since each larger minor of $A$ is the integer $0$. If $p$ does not divide some nonzero minor of $A$ of size $\operatorname{rank} A$, then $\operatorname{rank} \bar{A} = \operatorname{rank} A$ by @lem:har-minors.

For each $\mathcal{B} \subseteq \mathcal{A}$ choose a nonzero minor $m_{\mathcal{B}}$ of $A_{\mathcal{B}}$ of size $\operatorname{rank} A_{\mathcal{B}}$, and a nonzero minor $m'_{\mathcal{B}}$ of $[A_{\mathcal{B}} \mid b_{\mathcal{B}}]$ of size $\operatorname{rank} [A_{\mathcal{B}} \mid b_{\mathcal{B}}]$. Put
$$ N = \prod_{\mathcal{B} \subseteq \mathcal{A}} m_{\mathcal{B}} \, m'_{\mathcal{B}} , $$ {#eq:har-bad-primes}
a nonzero integer. For the points $0$ and $3$ of $\mathbb{Q}$, the set of both has $[A_{\mathcal{B}} \mid b_{\mathcal{B}}] = \bigl[\begin{smallmatrix} 1 & 0 \\ 1 & 3 \end{smallmatrix}\bigr]$ with the minor $3$, and all other minors can be chosen as $1$. So $N = 3$.

::: theorem thm:har-finite-field (Counting points) {lean="none: Mathlib has `ZMod` and `Fintype.card` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{Q}^n$ with integer equations, let $N$ be as in @eq:har-bad-primes, and let $p$ be a prime that does not divide $N$.

1. Each $\bar{a}_H$ is not $0$, and $H \mapsto H_p$ is injective. So $\mathcal{A}_p = \{ H_p : H \in \mathcal{A} \}$ is an arrangement in $\mathbb{F}_p^n$.
2. For each $\mathcal{B} \subseteq \mathcal{A}$, let $\mathcal{B}_p = \{ H_p : H \in \mathcal{B} \}$. Then $\operatorname{rank} \mathcal{B}_p = \operatorname{rank} \mathcal{B}$. The set $\mathcal{B}_p$ is central exactly when $\mathcal{B}$ is central, and then $\dim \bigcap \mathcal{B}_p = \dim \bigcap \mathcal{B}$.
3. The number of points of $\mathbb{F}_p^n$ on no hyperplane of $\mathcal{A}_p$ is $\chi(\mathcal{A}, p)$.
:::

::: proof
*Part 1.* For $\mathcal{B} = \{H\}$ the minor $m_{\mathcal{B}}$ is a nonzero entry of $a_H$, and $p$ does not divide it, so $\bar{a}_H \neq 0$. Let $H \neq K$ in $\mathcal{A}$ and $\mathcal{B} = \{H, K\}$. Since $H \neq K$, the vector $(a_K, b_K)$ is not a multiple of $(a_H, b_H)$, so $[A_{\mathcal{B}} \mid b_{\mathcal{B}}]$ has the rank $2$. The prime $p$ does not divide $m'_{\mathcal{B}}$, so the reduction of this matrix has the rank $2$ too. So $(\bar{a}_K, \bar{b}_K)$ is not a multiple of $(\bar{a}_H, \bar{b}_H)$, and $H_p \neq K_p$ by @lem:har-same-hyperplane, part 1, over $\mathbb{F}_p$.

*Part 2.* The prime $p$ divides neither $m_{\mathcal{B}}$ nor $m'_{\mathcal{B}}$. So $A_{\mathcal{B}}$ and $[A_{\mathcal{B}} \mid b_{\mathcal{B}}]$ keep their ranks modulo $p$. By @cor:consistency over $\mathbb{Q}$ and over $\mathbb{F}_p$, $\mathcal{B}$ and $\mathcal{B}_p$ are both central or both not central. The dimensions agree by @eq:har-dim.

*Part 3.* Apply @prop:mob-inclusion-exclusion to the sets $H_p$ in $\mathbb{F}_p^n$:
$$ \Bigl\lvert \mathbb{F}_p^n \setminus \bigcup_{H \in \mathcal{A}} H_p \Bigr\rvert = \sum_{\mathcal{B} \subseteq \mathcal{A}} (-1)^{\lvert \mathcal{B} \rvert} \, \Bigl\lvert \bigcap \mathcal{B}_p \Bigr\rvert . $$
A nonempty affine subspace $v + V$ of $\mathbb{F}_p^n$ of dimension $d$ has $p^d$ points, since each vector of $V$ is a combination of a basis of $d$ vectors in exactly one way. By part 2, the right side is the sum of $(-1)^{\lvert \mathcal{B} \rvert} p^{\dim \bigcap \mathcal{B}}$ over the central sets $\mathcal{B}$. This is $\chi(\mathcal{A}, p)$ by @eq:har-whitney.
:::

By part 2 and @eq:har-whitney over $\mathbb{F}_p$, also $\chi(\mathcal{A}_p, t) = \chi(\mathcal{A}, t)$. Only finitely many primes divide $N$. A nonzero polynomial of degree $d$ has at most $d$ roots, so a polynomial is determined by its values at infinitely many primes. To compute $\chi(\mathcal{A}, t)$, one can therefore count the points off the hyperplanes for all large primes and find a polynomial in $p$ for the count. This is the **finite field method** [@athanasiadis1996].

::: example ex:har-four-lines (Four lines through a point)
Let $\mathcal{A}$ consist of the lines $x = 0$, $y = 0$, $x = y$ and $x = -y$ in $\mathbb{Q}^2$. Let $p$ be odd. A point is on no line when $x \neq 0$ and $y \notin \{0, x, -x\}$, and these three values are different. So the count is $(p - 1)(p - 3)$, and $\chi(\mathcal{A}, t) = (t - 1)(t - 3)$. For $p = 2$ the count is $0$, while $\chi(\mathcal{A}, 2) = -1$. Here $p = 2$ divides the minor $2$ of the lines $x = y$ and $x = -y$, which become one line modulo $2$.
:::

@fig:har-points shows the count of @sec:har-opening for $p = 7$.

::: figure fig:har-points {fig=d13-har-points width=0.5}
The $49$ points of $\mathbb{F}_7^2$, with $x$ to the right and $y$ upward, and the lines $x = 0$, $y = 0$ and $x + y = 1$ of case 1 of @sec:har-opening. The points on a line are hollow. The $31 = 7^2 - 3 \cdot 7 + 3$ filled points lie on no line.
:::

::: check chk:har-finite-field

1. Let $\mathcal{A}$ consist of the points $0$, $2$ and $6$ of $\mathbb{Q}$, with the equations $x = 0$, $x = 2$ and $x = 6$. Which primes divide $N$ for every choice of the minors? For which primes does the count differ from $\chi(\mathcal{A}, p)$?
2. Count the points of $\mathbb{F}_p^2$ on none of the lines $x = 0$, $y = 0$ and $x + y = 0$, for each prime $p$. Can the minors be chosen so that $N = 1$?
3. In @ex:har-four-lines, does @thm:har-finite-field apply to $p = 3$? Compare the count with $\chi(\mathcal{A}, 3)$.
:::
