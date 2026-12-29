---
title: The size of the numbers
---

The system $x_1 = 2$ and $x_{i + 1} = 2 x_i$ for $i < n$ has the only solution $x_i = 2^i$. The data are small integers, but $x_n = 2^n$ needs $n + 1$ binary digits. How large can the numbers in a vertex be, measured by the size of the data? And how small can a nonzero entry be? This section gives both bounds. The ellipsoid method of @sec:lpcx-ellipsoid needs them.

## Bit size

::: definition def:lpcx-bit-size (Bit size) {lean="none: an encoding length of rational matrices is not in Mathlib"}
For a rational number $r = p/q$ in lowest terms with $q \ge 1$, put
$$ \operatorname{size}(r) = 1 + \lceil \log_2(\lvert p \rvert + 1) \rceil + \lceil \log_2(q + 1) \rceil . $$
For $A \in \mathbb{Q}^{m \times n}$ and $b \in \mathbb{Q}^m$, put $\operatorname{size}(A) = m n + \sum_{i, j} \operatorname{size}(a_{i j})$ and $\operatorname{size}(b) = m + \sum_i \operatorname{size}(b_i)$. The **bit size of a linear program** with the data $A$, $b$ and $c$ is $\operatorname{size}(A) + \operatorname{size}(b) + \operatorname{size}(c)$, and that of the system $A x \le b$ is $L = \operatorname{size}(A) + \operatorname{size}(b)$.
:::

The first $1$ stores the sign. So $\operatorname{size}(0) = 2$, $\operatorname{size}(\pm 1) = 3$, $\operatorname{size}(2) = 4$ and $\operatorname{size}(\frac12) = 4$. Each entry has size at least $2$. Put
$$ L_0 = \sum_{i, j} (\operatorname{size}(a_{i j}) - 1) + \sum_i (\operatorname{size}(b_i) - 1) = L - 2 m (n + 1) . $$
Let $\sigma_i$ be the part of this sum that comes from row $i$ of $[A \ b]$, so $\sum_i \sigma_i = L_0$ and $\sigma_i \ge n + 1$.

For $r = p/q$, $(\lvert p \rvert + q) \le (\lvert p \rvert + 1) q < (\lvert p \rvert + 1)(q + 1) \le 2^{\operatorname{size}(r) - 1}$. Multiply row $i$ of $[A \ b]$ by the product $q_i$ of the denominators in it. This gives an integer row $[a_i'^{\mathsf T} \ b_i']$, and the system $A' x \le b'$ has the same solutions. If the row holds $p_k/q_k$ for $k = 1, \dots, n + 1$, then the sum of the absolute values of its new entries is $\sum_k \lvert p_k \rvert \prod_{l \ne k} q_l < \prod_k (\lvert p_k \rvert + q_k)$, so
$$ \lVert [a_i'^{\mathsf T} \ b_i'] \rVert_1 < 2^{\sigma_i} , \qquad q_i < 2^{\sigma_i} . $$ {#eq:lpcx-row-bound}
A square matrix $D$ has $\lvert \det D \rvert \le \prod_i \lVert d_i \rVert_1$ over its rows $d_i$: expand the determinant into products of one entry from each row. So each square submatrix $D$ of $[A' \ b']$ with at least one row has
$$ \lvert \det D \rvert < 2^{L_0} . $$ {#eq:lpcx-det-bound}

::: lemma lem:lpcx-vertex-bits (Sizes of vertices) {lean="none: an encoding length of rational matrices is not in Mathlib"}
Let $A x \le b$ be a rational system and $P = \{ x : A x \le b \}$.

1. Each vertex $v$ of $P$ is $v = \alpha/\beta$ with an integer vector $\alpha$ and an integer $\beta \ne 0$ that satisfy $\lvert \alpha_j \rvert < 2^{L_0}$ and $\lvert \beta \rvert < 2^{L_0}$. So each entry $v_j$ is $0$ or satisfies $2^{-L_0} < \lvert v_j \rvert < 2^{L_0}$.
2. If $P \ne \emptyset$, then $P$ has a point of the form in (1).
:::

::: proof
(1) By @prop:lpcx-faces, $I(v)$ holds $n$ independent rows $J$, and $A'_J v = b'_J$. By Cramer's rule, $v_j = \det D_j / \det A'_J$, where $D_j$ is $A'_J$ with the column $j$ replaced by $b'_J$. Both are square submatrices of $[A' \ b']$ up to the order of the columns, so @eq:lpcx-det-bound applies. A nonzero integer has absolute value at least $1$, which gives the bounds for $v_j$.

(2) Let $r = \operatorname{rank} A$. If $r = 0$, then $A = 0$, $b \ge 0$, and $x = 0$ works. Otherwise choose $r$ independent columns $K$ of $A$, and let $A_{\cdot K}$ be the matrix of these columns. For $x \in P$, $A x$ lies in the column space of $A$, which is that of $A_{\cdot K}$. So $A x = A_{\cdot K} z$ for some $z$, and $Q = \{ z \in \mathbb{R}^K : A_{\cdot K} z \le b \}$ is not empty. A line in $Q$ would have a direction $e \ne 0$ with $A_{\cdot K} e = 0$, which the independence excludes. So $Q$ has a vertex $z$ by @prop:cvxs-pointed. The system of $Q$ has fewer entries, so its number $L_0$ is at most that of $A x \le b$, and (1) applies to $z$. Put $x_K = z$ and $x_j = 0$ for $j \notin K$. Then $A x = A_{\cdot K} z \le b$.
:::

::: example ex:lpcx-powers (A system with an entry $2^n$)
Write $x_1 = 2$ and $2 x_i - x_{i + 1} = 0$ as pairs of inequalities. The $2n$ rows have entries $0$, $\pm 1$ and $\pm 2$. Each row has $\sigma_i = n + 4$, so $L_0 = 2n(n + 4)$, and the solution $x_i = 2^i$ satisfies (1). The size of $x_n$ grows linearly in $n$, so the digits of a vertex are not bounded by a constant times the digits of one entry of the data. The test `TestPowerOfTwo` finds this vertex for $n = 10$ with exact integers.
:::

## Relaxing the system

Write $\mathbf{1}$ for the vector of ones and $B(z, r)$ for the closed ball.

::: lemma lem:lpcx-relaxation (Relaxation) {lean="none: an encoding length of rational matrices is not in Mathlib"}
Let $A x \le b$ be rational with bit size $L$, and put $\varepsilon = 2^{-2L}$ and $P_\varepsilon = \{ x : A x \le b + \varepsilon \mathbf{1} \}$.

1. If $A x \le b$ has a solution, then $P_\varepsilon$ contains a ball $B(\bar x, 2^{-3L})$ that lies in $B(0, 2^L)$.
2. If $A x \le b$ has no solution, then $A x \le b + \varepsilon \mathbf{1}$ has no solution.
:::

::: proof
(1) Let $\bar x$ be the point of part (2) of @lem:lpcx-vertex-bits, and $r = 2^{-3L}$. Since $q_i \ge 1$, @eq:lpcx-row-bound gives $\lVert a_i \rVert \le \lVert a_i \rVert_1 \le \lVert a_i' \rVert_1 < 2^{\sigma_i} \le 2^{L}$. For $\lVert z - \bar x \rVert \le r$ this gives $a_i^{\mathsf T} z \le b_i + \lVert a_i \rVert r < b_i + 2^{-2L}$. Also $\lVert \bar x \rVert + r \le \sqrt n \, 2^{L_0} + 1 \le (\sqrt n + 1) 2^{L_0}$, and $\sqrt n + 1 \le 2^{2(n + 1)} \le 2^{L - L_0}$. So the ball lies in $B(0, 2^L)$.

(2) The integer system $A' x \le b'$ has no solution. By @cor:cvxs-farkas-inequalities the polyhedron $U = \{ u \ge 0 : A'^{\mathsf T} u = 0, \ b'^{\mathsf T} u = -1 \}$ is not empty. It lies in the orthant, so it has no line, and it has a vertex $u$ by @prop:cvxs-pointed. This is a standard system with the matrix $M = \bigl[\begin{smallmatrix} A'^{\mathsf T} \\ b'^{\mathsf T} \end{smallmatrix}\bigr]$, and deleting dependent equations is no loss. So by @prop:lpsx-bfs-extreme the columns of $M$ at the positive entries of $u$ are independent. There are at most $n + 1$ of them. By Cramer's rule each positive $u_i$ is a quotient whose denominator is a nonzero integer. Its numerator has a column with one entry $-1$ and zeros, so it is $\pm 1$ times the determinant of a square submatrix of $[A' \ b']^{\mathsf T}$, or $\pm 1$. So $0 \le u_i \le 2^{L_0}$. Now let $A x \le b + \varepsilon \mathbf{1}$. Then $A' x \le b' + \varepsilon q$, where $q_i < 2^{L_0}$ by @eq:lpcx-row-bound. Multiply by $u \ge 0$:
$$ 0 = u^{\mathsf T} A' x \le -1 + \varepsilon \sum_i u_i q_i \le -1 + 2^{-2L} (n + 1) 2^{2 L_0} < 0 , $$
since $2L - 2L_0 = 4m(n + 1) > \log_2(n + 1)$. This is a contradiction.
:::

The number $\varepsilon$ must depend on the data. The system $x \le 0$ and $-x \le -2^{-k}$ has no solution. With $\varepsilon \ge 2^{-k-1}$ the relaxed system has the solution $x = 2^{-k-1}$. Here $\operatorname{size}(2^{-k}) = k + 3$, so $L \ge k$, and $\varepsilon = 2^{-2L}$ is below $2^{-k-1}$.

::: check chk:lpcx-bits
1. Compute $\operatorname{size}(-3/4)$ and $\operatorname{size}(8)$.
2. For the one row $2 x_1 + 3 x_2 \le 5$, find $L$, $L_0$ and $\sigma_1$.
3. In part (2) of the proof of @lem:lpcx-relaxation, why can we take $b'^{\mathsf T} u = -1$ and not only $b'^{\mathsf T} u < 0$?
:::
