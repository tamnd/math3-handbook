---
title: Solutions
---

## Check yourself

::: answer chk:majz-opening
1. $S_k(z)$ is $5, 10, 11, 12$. So $4 \le 5$, $8 \le 10$, $10 \le 11$ and $5 \le 7$, $10 \le 10$, $11 \le 12$, with the total $12$ each time. The list $z$ lies between $x$ and $y$: $x \prec z \prec y$.
2. The pair $(4, 2)$ in the places 2 and 3 becomes $(3, 3)$. We need $4t + 2(1 - t) = 3$, so $t = 1/2$.
3. $x_2 = \tfrac14 \cdot 7 + \tfrac34 \cdot 3 + 0 \cdot 2 + 0 \cdot 0 = 4$.
:::

::: answer chk:majz-order
1. Neither. $S_1$ gives $3 < 4$, but $S_2$ gives $6 > 5$.
2. The totals agree. The condition $S_1(t, 2 - t) = \max(t, 2 - t) \le 2$ holds exactly for $0 \le t \le 2$.
3. The $k$ largest entries of $-x$ are the negatives of the $k$ smallest entries of $x$. So $S_k(-x) = S_{n - k}(x) - S_n(x)$. Since $S_{n - k}(x) \le S_{n - k}(y)$ and $S_n(x) = S_n(y)$, we get $S_k(-x) \le S_k(-y)$, and the totals of $-x$ and $-y$ agree.
:::

::: answer chk:majz-transfers
1. $T = \begin{pmatrix} 1/2 & 0 & 1/2 \\ 0 & 1 & 0 \\ 1/2 & 0 & 1/2 \end{pmatrix}$, and $T(5, 3, 1) = (3, 3, 3)$.
2. Here $j = 1$ and $k = 2$, so $\delta = \min(2, 2) = 2$ and $t = 1 - 2/4 = 1/2$. The new list is $(2, 2, 0) = x$. The proof takes one step.
3. The product of $T_1 = \tfrac12(I + P_{12})$ and then $T_2 = \tfrac12(I + P_{23})$ is $T_2T_1 = \begin{pmatrix} 1/2 & 1/2 & 0 \\ 1/4 & 1/4 & 1/2 \\ 1/4 & 1/4 & 1/2 \end{pmatrix}$. A T-transform of size $3$ keeps one entry, so one of its rows is a row of $I$. No row of $T_2T_1$ is a row of $I$.
:::

::: answer chk:majz-birkhoff
1. No. For $S = \{1, 2, 3\}$ we have $N(S) = \{1, 2\}$, with $2 < 3$ elements. Each smaller $S$ satisfies the condition.
2. $\tfrac13 I + \tfrac23 \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
3. By @cor:majz-linear it is enough to test the two permutation matrices. The identity gives $1 + 5 = 6$, and the exchange gives $3 + 2 = 5$. The smallest value is $5$.
:::

::: answer chk:majz-hlp
1. At $c = 1$ the list $x$ gives $1 + 0 + 0 = 1$, and $y$ gives $2 + 0 + 1 = 3$. For $c = 1/2$ the list $(3, 3/2, -1/2)$ gives $5/2 + 1 + 1 = 9/2$, and $y$ gives $5/2 + 1/2 + 1/2 = 7/2$. So part 6 fails, and $(3, 3/2, -1/2) \not\prec y$.
2. $\varphi(t) = t$ gives $S_n(x) \le S_n(y)$, and $\varphi(t) = -t$ gives the reverse.
3. $\varphi(t) = -\log t$ has $\varphi''(t) = 1/t^2 > 0$, so it is convex on $(0, \infty)$ by @prop:convex-second-derivative. @cor:majz-convex-interval gives $-\sum_i \log x_i \le -\sum_i \log y_i$. Take the exponential of the reverse inequality.
:::

::: answer chk:majz-schur-convex
1. The function is symmetric, $\partial_i f = 2x_i$, and $(x_i - x_j)(2x_i - 2x_j) = 2(x_i - x_j)^2 \ge 0$. Take $J = \mathbb{R}$.
2. $(1/2, 1/4, 1/4) \prec (1/2, 1/3, 1/6)$, since $1/2 \le 1/2$ and $3/4 \le 5/6$. The entropy is Schur-concave, so $H(1/2, 1/4, 1/4) \ge H(1/2, 1/3, 1/6)$.
3. Yes. On lists with a fixed total, $(x_1 + x_2)^2$ is fixed, and $x_1^2 + x_2^2$ is Schur-convex by question 1. So $x_1x_2$ is Schur-concave on all of $\mathbb{R}^2$. For $n = 3$ the function $e_3$ shows that this fails for products of three entries.
:::

::: answer chk:majz-weak
1. Here $a = (3, 1, 0)$ and $S_3(y) = 8$. For $1 \le t \le 3$ we have $h(t) = 3 + 2t$, so $t^* = 5/2$ and $u = (3, 5/2, 5/2)$. Indeed $3 \le 4$, $11/2 \le 6$ and $8 = 8$.
2. $1 \le 2$ and $2 \le 2$, so $(1, 1) \prec_w (2, 0)$. But the products of two entries give $1 > 0$.
3. The entries are $\ge 0$, the row sums are $1$ and $1/3$, and the column sums are $1/2$ and $5/6$. Then $Sy = (9/2, 2)$, and with $y^\downarrow = (6, 3)$ we get $9/2 \le 6$ and $13/2 \le 9$.
:::

::: answer chk:majz-muirhead
1. $M_{(1,1,0)} = 2(xy + yz + zx)$ and $M_{(2,0,0)} = 2(x^2 + y^2 + z^2)$. Since $(1, 1, 0) \prec (2, 0, 0)$, we get $xy + yz + zx \le x^2 + y^2 + z^2$ for positive $x, y, z$.
2. $S_1$ gives $4 > 3$ and $S_2$ gives $5 < 6$, so neither list majorizes the other, and the "only if" part of @thm:majz-muirhead applies in both directions. For example, $M_{(4,1,1)} - M_{(3,3,0)}$ is $16038$ at $(10, 1, 1)$ and $-1603800$ at $(10, 10, 1)$.
3. $(2, 2, 0) \prec (3, 1, 0)$, since $2 \le 3$, $4 \le 4$ and the totals are $4$. So $M_{(2,2,0)} \le M_{(3,1,0)}$, that is $2(x^2y^2 + y^2z^2 + z^2x^2) \le x^3y + x^3z + y^3x + y^3z + z^3x + z^3y$.
:::

## Exercises

::: solution exr:majz-order-five
The partial sums $S_1, S_2$ are $4, 8$ for $a$; $6, 10$ for $b$; $6, 12$ for $c$; $8, 10$ for $d$; and $7, 12$ for $e$. All totals are $12$. So $a$ is majorized by all the others, $b \prec c$, $b \prec d$, $b \prec e$ and $c \prec e$. The list $d$ is not comparable with $c$ ($8 > 6$ but $10 < 12$), and not with $e$ ($8 > 7$ but $10 < 12$). These are the only pairs that are not comparable.
:::

::: solution exr:majz-transfer-three
Only the place $1$ has $y_j > x_j$, so $j = 1$. The place $2$ agrees, and $y_3 = 1 < 3$, so $k = 3$. Then $\delta = \min(2, 2) = 2$ and $t = 1 - 2/4 = 1/2$. One T-transform $T = \tfrac12 I + \tfrac12 P_{13}$, the matrix of the first answer to @chk:majz-transfers, gives $T(5, 3, 1) = (3, 3, 3)$.
:::

::: solution exr:majz-birkhoff-three
The rows and the columns have the sum $1$, and the entries are $\ge 0$. Write $P_\sigma$ for the permutation matrix with the entries $1$ at the places $(i, \sigma(i))$. The permutation $1 \mapsto 2$, $2 \mapsto 3$, $3 \mapsto 1$ meets the entries $2/3, 2/3, 1/3$, so the first step takes $\theta = 1/3$. The rest has the entries $1/3$ at $(1, 1)$, $(1, 2)$, $(2, 1)$, $(2, 3)$, $(3, 2)$ and $(3, 3)$. The permutation $1 \mapsto 1$, $2 \mapsto 3$, $3 \mapsto 2$ takes $\theta = 1/3$, and the rest is $\tfrac13$ times the matrix of $1 \mapsto 2$, $2 \mapsto 1$, $3 \mapsto 3$. So $D$ is the average of these three permutation matrices, each with the weight $1/3$.
:::

::: solution exr:majz-entropy-max
Write $p^\downarrow = (m, b, 1 - m - b)$. The conditions $m \ge b \ge 1 - m - b \ge 0$ say $(1 - m)/2 \le b \le \min(m, 1 - m)$. All these vectors have $S_1 = m$ and $S_3 = 1$, and $S_2 = m + b$. So $p \prec q$ exactly when the middle entry of $p$ is at most that of $q$. The entropy is Schur-concave by @sec:majz-schur-convex. So its largest value is at $(m, (1 - m)/2, (1 - m)/2)$, which is majorized by all the others. Its smallest value is at the vector with the largest $b$: at $(m, 1 - m, 0)$ when $m \ge 1/2$, and at $(m, m, 1 - 2m)$ when $1/3 \le m < 1/2$.
:::

::: solution exr:majz-antisymmetric
The two relations give $S_k(x) = S_k(y)$ for all $k$. So $x^\downarrow_k = S_k(x) - S_{k - 1}(x) = y^\downarrow_k$ for each $k$. Both $x$ and $y$ are permutations of the same list $x^\downarrow = y^\downarrow$.
:::

::: solution exr:majz-variance
Expand: $f(x) = \sum_i x_i^2 - n\bar x^2$. Let $x \prec y$. Then $\bar x = \bar y$, and $\sum_i x_i^2 \le \sum_i y_i^2$ by part 5 of @thm:majz-hlp with the convex function $\varphi(t) = t^2$. So $f(x) \le f(y)$.
:::

::: solution exr:majz-sum-sorted
By @eq:majz-max-form, $S_k(x + y) = \max_I \sum_{i \in I} (x_i + y_i) \le \max_I \sum_{i \in I} x_i + \max_I \sum_{i \in I} y_i = S_k(x) + S_k(y)$. The list $x^\downarrow + y^\downarrow$ is decreasing, so $S_k(x^\downarrow + y^\downarrow) = \sum_{i \le k} (x^\downarrow_i + y^\downarrow_i) = S_k(x) + S_k(y)$. The totals of the two lists are equal.
:::

::: solution exr:majz-difference
Let $R$ be a permutation matrix with $x = Rx^\downarrow$. Then $x - y = R(x^\downarrow - R^{-1}y)$. By @prop:majz-order a list and its permutations majorize the same lists, so we may take $x = a$ decreasing, and we must show $a - b \prec a - c$ for any list $c$ with $c^\downarrow = b$.

Let $c$ be not decreasing. Then $c_i < c_{i + 1}$ for some $i$. Let $c'$ be $c$ with these two entries exchanged. At the places $i$ and $i + 1$, the list $a - c$ has the entries $a_i - c_i$ and $a_{i + 1} - c_{i + 1}$, and $a - c'$ has $a_i - c_{i + 1}$ and $a_{i + 1} - c_i$. Since $a_i \ge a_{i + 1}$ and $c_i < c_{i + 1}$, both new entries lie between $a_{i + 1} - c_{i + 1}$ and $a_i - c_i$, and the sum of the pair does not change. So the new pair is $t$ times the old pair plus $1 - t$ times the old pair in the other order, for some $t \in [0, 1]$. Hence $a - c' = T(a - c)$ for a T-transform $T$, and $a - c' \prec a - c$ by @thm:majz-doubly-stochastic. The exchange lowers by one the number of pairs $p < q$ with $c_p < c_q$. After finitely many exchanges the list is $b$, and transitivity gives $a - b \prec a - c$.
:::

::: solution exr:majz-hull
By part 4 of @thm:majz-hlp, the convex hull is the set of all $x \prec y$. By @eq:majz-max-form, $S_k(x) \le S_k(y)$ holds exactly when $\sum_{i \in I} x_i \le S_k(y)$ for all $I$ with $k$ elements. Together with the equal totals, these are the given inequalities. There are $2^n - 1$ of them and one equation.
:::

::: solution exr:majz-esym
The products in $e_k(x)$ that contain $x_i$ are $x_i$ times the products of $k - 1$ other entries, and the other products do not contain $x_i$. So $\partial_i e_k(x) = e_{k - 1}(x^{(i)})$. Split $e_{k - 1}(x^{(i)})$ by the products that contain $x_j$: it is $x_je_{k - 2}(x^{(ij)}) + e_{k - 1}(x^{(ij)})$, where $e_{k - 1}$ of a list with fewer than $k - 1$ entries is $0$. In the same way $\partial_j e_k(x) = x_ie_{k - 2}(x^{(ij)}) + e_{k - 1}(x^{(ij)})$. Subtract.

On $J^n$ with $J = (0, \infty)$ the number $e_{k - 2}(x^{(ij)})$ is $\ge 0$. So $(x_i - x_j)(\partial_i(-e_k) - \partial_j(-e_k)) = (x_i - x_j)^2 e_{k - 2}(x^{(ij)}) \ge 0$. The polynomial $-e_k$ is symmetric and differentiable, so @thm:majz-schur-ostrowski shows that $-e_k$ is Schur-convex on $(0, \infty)^n$. Now let $x \prec y$ in $[0, \infty)^n$ and $\varepsilon > 0$. By part 4 of @prop:majz-order, $x + \varepsilon\mathbf{1} \prec y + \varepsilon\mathbf{1}$, and both lists are positive. So $e_k(x + \varepsilon\mathbf{1}) \ge e_k(y + \varepsilon\mathbf{1})$. Both sides are polynomials in $\varepsilon$, and $\varepsilon \to 0$ gives $e_k(x) \ge e_k(y)$. For $k \le 1$ the function $e_k$ is constant on the lists with a given total.
:::

::: solution exr:majz-caratheodory
1. Let $V$ be this space, and let $A \in V$ have the upper left block $B = (a_{ij})_{i, j < n}$. The sums of the first $n - 1$ rows give $a_{in} = -\sum_{j < n} a_{ij}$, the sums of the first $n - 1$ columns give $a_{nj} = -\sum_{i < n} a_{ij}$, and the last row gives $a_{nn} = \sum_{i, j < n} a_{ij}$. Conversely, these formulas make a matrix in $V$ from each $B$, and the last column then has the sum $0$ too. So $A \mapsto B$ is a linear bijection from $V$ to the space of $(n - 1) \times (n - 1)$ matrices, and $\dim V = (n - 1)^2$.
2. The $m - 1$ matrices $P_k - P_1$ with $k \ge 2$ lie in $V$, and $m - 1 > (n - 1)^2$. So they are linearly dependent: $\sum_{k \ge 2} \mu_k(P_k - P_1) = 0$ with some $\mu_k \ne 0$. Put $\lambda_k = \mu_k$ for $k \ge 2$ and $\lambda_1 = -\sum_{k \ge 2} \mu_k$. Since $\sum_k \lambda_k = 0$ and not all $\lambda_k$ are $0$, some $\lambda_k$ is positive. Let $\alpha$ be the least of the numbers $\theta_k/\lambda_k$ with $\lambda_k > 0$, reached at $k_0$. Then $D = \sum_k (\theta_k - \alpha\lambda_k)P_k$. The new weights are $\ge 0$, their sum is $1$, and the weight at $k_0$ is $0$. Repeat this step until $m \le (n - 1)^2 + 1$.
:::

::: solution exr:majz-substochastic
Let the row sums be $r_i$ and the column sums $c_j$. Then $\sum_i r_i = \sum_j c_j$. If some $r_i < 1$, then $\sum_j c_j < n$, so some $c_j < 1$. Add $\delta = \min(1 - r_i, 1 - c_j) > 0$ to the entry $(i, j)$. The new matrix is doubly substochastic and $\ge S$, and the row $i$ or the column $j$ now has the sum $1$. A row or a column with the sum $1$ keeps it. So after at most $2n - 1$ steps all row sums are $1$. Then the column sums are at most $1$ with the total $n$, so they are all $1$.
:::

::: solution exr:majz-regular
Use induction on $k$. Part 1 of @thm:majz-birkhoff gives a permutation $\sigma$ with $m_{i\sigma(i)} > 0$, so $m_{i\sigma(i)} \ge 1$, since the entries are integers. Let $P$ be its permutation matrix. Then $M - P$ has entries in $\{0, 1, 2, \dots\}$, and all its row and column sums are $k - 1$. If $k = 1$, then $M - P = 0$. Otherwise the induction writes $M - P$ as a sum of $k - 1$ permutation matrices.
:::

::: solution exr:majz-karamata
1. Let $p_1 < \dots < p_m$ be the distinct entries of $x$ and $y$, and let $\psi$ be the function of the hint. So $\psi(p_l) = \varphi(p_l)$, $\psi$ is linear on each $[p_l, p_{l + 1}]$, and outside $[p_1, p_m]$ it continues the first and the last segment. If $m = 1$, take $\psi$ constant. Otherwise let $s_l$ be the slope of $\varphi$ on $[p_l, p_{l + 1}]$. By @lem:mvt-three-chords for $p_l < p_{l + 1} < p_{l + 2}$, we get $s_l \le s_{l + 1}$. Let $L_l$ be the line through the segment on $[p_l, p_{l + 1}]$. Let $t$ lie in this segment, and let $l' > l$. Between $t$ and $p_{l'}$ the slopes of $\psi$ are at most $s_{l'}$, so $\psi(p_{l'}) - \psi(t) \le s_{l'}(p_{l'} - t)$, that is $\psi(t) \ge L_{l'}(t)$. In the same way $\psi(t) \ge L_{l'}(t)$ for $l' < l$, since the slopes between $p_{l' + 1}$ and $t$ are at least $s_{l'}$. Outside $[p_1, p_m]$ the same argument works. So $\psi = \max_l L_l$, and a maximum of lines is convex.
2. The entries of $x$ and $y$ are among the points $p_l$, where $\psi = \varphi$. Part 5 of @thm:majz-hlp for $\psi$ gives $\sum_i \varphi(x_i) = \sum_i \psi(x_i) \le \sum_i \psi(y_i) = \sum_i \varphi(y_i)$.
3. The functions $t$ and $-t$ are convex on $I$, so the totals agree. For $1 \le k \le n - 1$ the number $c = y^\downarrow_k$ lies in $I$, and $|t - c|$ is convex on $I$. The proof of "6 implies 1" in @thm:majz-hlp now gives $S_k(x) \le S_k(y)$.
:::

::: solution exr:majz-degree
1. The set of $i$ with $d_i \ge j + 1$ lies in the set with $d_i \ge j$, so $d^*$ is decreasing. The sum $\sum_{j \le k} d^*_j$ counts the pairs $(i, j)$ with $j \le k$ and $j \le d_i$. For a fixed $i$ there are $\min(d_i, k)$ such $j$.
2. Let $T = \{1, \dots, k\}$. Let $e(T)$ be the number of edges inside $T$, and $e(T, T')$ the number of edges from $T$ to its complement $T'$. Then $S_k(d) = \sum_{i \in T} d_i = 2e(T) + e(T, T')$. A vertex $i \in T$ has at most $\min(d_i, k - 1)$ neighbors in $T$, so $2e(T) \le \sum_{i \le k} \min(d_i, k - 1)$. A vertex $i \notin T$ has at most $\min(d_i, k)$ neighbors in $T$, so $e(T, T') \le \sum_{i > k} \min(d_i, k)$.
3. With $\min(d_i, k - 1) \le \min(d_i, k)$ and part 1, $S_k(d) \le \sum_i \min(d_i, k) = S_k(d^*)$. For $k = n$, each $d_i \le n - 1$, so $\sum_j d^*_j = \sum_i \min(d_i, n) = \sum_i d_i$. So $d \prec d^*$. For the path with the edges $\{1, 2\}$ and $\{2, 3\}$, $d = (2, 1, 1)$ and $d^* = (3, 1, 0)$.
:::

::: solution exr:majz-lean-t-transform
Mathlib has the set `doublyStochastic ℝ (Fin n)`, the test `mem_doublyStochastic_iff_sum`, its convexity `convex_doublyStochastic`, and the fact `permMatrix_mem_doublyStochastic`. The following proof writes out the first fact and then uses convexity for the second one.

```lean
import Mathlib.Analysis.Convex.DoublyStochasticMatrix

open Matrix

theorem permMatrix_doublyStochastic' {n : ℕ} (σ : Equiv.Perm (Fin n)) :
    σ.permMatrix ℝ ∈ doublyStochastic ℝ (Fin n) := by
  rw [mem_doublyStochastic_iff_sum]
  refine ⟨fun i j => ?_, fun i => ?_, fun j => ?_⟩
  · simp only [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply]
    split_ifs <;> norm_num
  · simp [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply]
  · simp [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply, Equiv.toPEquiv_apply,
      ← Equiv.eq_symm_apply]

theorem tTransform_doublyStochastic {n : ℕ} (τ : Equiv.Perm (Fin n)) (t : ℝ)
    (h0 : 0 ≤ t) (h1 : t ≤ 1) :
    t • (1 : Matrix (Fin n) (Fin n) ℝ) + (1 - t) • τ.permMatrix ℝ
      ∈ doublyStochastic ℝ (Fin n) :=
  convex_doublyStochastic (Submonoid.one_mem _) (permMatrix_doublyStochastic' τ) h0
    (by linarith) (by ring)
```

The identity lies in the set because the set is a submonoid. This proof was checked with Lean 4 and Mathlib on our test machine.
:::
