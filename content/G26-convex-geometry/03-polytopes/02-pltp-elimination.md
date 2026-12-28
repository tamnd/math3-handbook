---
title: Elimination
---

## Two kinds of polytopes

::: definition def:pltp-v-h (V-polytope and H-polytope) {lean="none: Mathlib has convexHull and no name for a finite intersection of half-spaces"}
A **V-polytope** in $\mathbb{R}^n$ is the convex hull $\operatorname{conv} V$ of a finite set $V \subseteq \mathbb{R}^n$. An *H-polyhedron* is a set
$$ P = \{ x \in \mathbb{R}^n : \langle a_i, x \rangle \le b_i \text{ for } i = 1, \dots, m \} $$
with $m \ge 0$, $a_i \in \mathbb{R}^n$ and $b_i \in \mathbb{R}$. In matrix form $P = \{ x : Ax \le b \}$, where the rows of $A$ are the $a_i$. An **H-polytope** is a bounded H-polyhedron.
:::

A polytope in the sense of Chapter 2 is a V-polytope, and from now on we use the word in this sense. A polyhedron is a set of solutions of finitely many linear inequalities, so it is an H-polyhedron.

The definition covers some small cases. With $V = \emptyset$ we get $\operatorname{conv} \emptyset = \emptyset$, and the row $\langle 0, x \rangle \le -1$ gives $\emptyset$ as an H-polytope. With $m = 0$ there is no inequality and $P = \mathbb{R}^n$, which is not bounded for $n \ge 1$. In $\mathbb{R}^0 = \{0\}$ each row reads $0 \le b_i$, so the H-polyhedra are $\emptyset$ and $\{0\}$, and these are also the V-polytopes. In $\mathbb{R}$ the H-polyhedra are $\emptyset$, the closed intervals, the closed half-lines and $\mathbb{R}$. A nonempty V-polytope in $\mathbb{R}$ is the interval $[\min V, \max V]$, as @exr:pltp-lean-interval proves in Lean.

An H-polyhedron is closed and convex, since each half-space is. A V-polytope is convex. It is compact, since it is the image of the compact simplex $\{ \lambda \in \mathbb{R}^k : \lambda_j \ge 0, \sum_j \lambda_j = 1 \}$ under the continuous map $\lambda \mapsto \sum_j \lambda_j v_j$, by @prop:cvxh-combinations.

## Fourier-Motzkin elimination

**Fourier-Motzkin elimination** removes one variable $t$ from a system of linear inequalities. Write each row as $\langle a_i, x \rangle + c_i t \le b_i$ with $x \in \mathbb{R}^n$ and $t \in \mathbb{R}$. The row gives an upper bound for $t$ if $c_i > 0$ and a lower bound if $c_i < 0$. If $c_i = 0$ the row does not contain $t$.

::: theorem thm:pltp-fourier-motzkin (Fourier-Motzkin elimination) {lean="none: Mathlib does not have Fourier-Motzkin elimination"}
Let $P \subseteq \mathbb{R}^n \times \mathbb{R}$ be the set of solutions of the rows $\langle a_i, x \rangle + c_i t \le b_i$, $i = 1, \dots, m$. Let $I_+$, $I_-$ and $I_0$ be the sets of $i$ with $c_i > 0$, $c_i < 0$ and $c_i = 0$, with $p$, $q$ and $r$ elements. Then the projection $\{ x : (x, t) \in P \text{ for some } t \}$ is the set of solutions of the rows
$$ \langle a_k, x \rangle \le b_k \ (k \in I_0) , \qquad \langle |c_j| a_i + c_i a_j , x \rangle \le |c_j| b_i + c_i b_j \ (i \in I_+, \ j \in I_-) . $$
These are $pq + r$ rows. If $p = 0$ or $q = 0$, only the $r$ rows with $k \in I_0$ remain. Each new row is the sum of $|c_j|$ times row $i$ and $c_i$ times row $j$, so it is a combination of the old rows with coefficients $\ge 0$ in which $t$ cancels.
:::

::: proof
Fix $x$. For $i \in I_+$ the row $i$ says $t \le U_i = (b_i - \langle a_i, x \rangle)/c_i$. For $j \in I_-$ we divide by $c_j < 0$, so the row $j$ says $t \ge L_j = (\langle a_j, x \rangle - b_j)/|c_j|$. So $(x, t) \in P$ if and only if the rows in $I_0$ hold and
$$ \max_{j \in I_-} L_j \le t \le \min_{i \in I_+} U_i , $$
where a maximum over the empty set is $-\infty$ and a minimum over the empty set is $+\infty$. Such a $t$ exists if and only if the rows in $I_0$ hold and $L_j \le U_i$ for all $i \in I_+$ and $j \in I_-$. If $p = 0$ or $q = 0$, there are no such pairs. For a pair, multiply $L_j \le U_i$ by $c_i |c_j| > 0$. It becomes $c_i (\langle a_j, x \rangle - b_j) \le |c_j| (b_i - \langle a_i, x \rangle)$, and this is the new row for the pair $(i, j)$.
:::

In @fig:pltp-elimination the variable $t$ has two lower bounds and two upper bounds. The four pairs give four rows for $x$, and two of them are redundant. Our program finds the same four rows.

::: figure fig:pltp-elimination {fig=g26-pltp-elimination width=0.7}
The region $P$ of the rows $t \ge 0$, $t \ge x - 1$, $t \le 3 - x$ and $t \le 1 + x/2$, with the corners $(-2, 0)$, $(1, 0)$, $(2, 1)$ and $(4/3, 5/3)$. The four pairs of a lower and an upper bound give $x \le 3$, $x \le 2$, $x \ge -2$ and $x \le 4$. The projection of $P$ onto the $x$-axis is the segment $[-2, 2]$, drawn below $P$.
:::

The theorem has a cost. With $p = q = m/2$ and $r = 0$ one step turns $m$ rows into $m^2/4$ rows, and each further step can square the number again. Many of the new rows are redundant, but the method does not see which.

## Linear images

The theorem applies to each variable, not only to the last one. So we may eliminate several variables, one after the other.

::: corollary cor:pltp-image (Images of H-polyhedra) {lean="none: Mathlib does not have Fourier-Motzkin elimination"}
Let $Q = \{ x \in \mathbb{R}^n : Ax \le b \}$ and let $M$ be a real $k \times n$ matrix. Then $MQ = \{ Mx : x \in Q \}$ is an H-polyhedron in $\mathbb{R}^k$.
:::

::: proof
The set $MQ$ is the projection onto the first $k$ coordinates of the H-polyhedron of all $(y, x) \in \mathbb{R}^k \times \mathbb{R}^n$ with $Ax \le b$, $y - Mx \le 0$ and $Mx - y \le 0$. Eliminate $x_n, \dots, x_1$ one at a time. After each step @thm:pltp-fourier-motzkin gives an H-polyhedron, and after $n$ steps it is $MQ$.
:::

::: check chk:pltp-elimination

1. Eliminate $t$ from $t \ge 0$, $t \le 1 - x$ and $t \le 1 + x$. What is the projection?
2. A system has $10$ rows. What is the largest number of rows that one step of elimination can give?
3. Is $\emptyset$ a V-polytope? Is it an H-polytope?
:::
