---
title: Solutions
---

## Check yourself

::: answer chk:sprs-opening
1. $\lVert x \rVert_0 = 2$, and $\sigma_1(x) = 3$: we keep the entry $-4$.
2. The error depends only on the sizes of the entries, and a permutation does not change them.
3. $\frac{6}{2 \sqrt k} \le \frac12$ holds for $\sqrt k \ge 6$, so $36$ terms are enough.
:::

::: answer chk:sprs-approximation
1. Let $f = 1$ on $[0, \frac12)$ and $0$ on $[\frac12, 1)$. The constant term has the coefficient $\frac12$, and $\psi_{0,0}$ has the coefficient $\frac12$. All others are $0$, because $f$ is constant on their intervals.
2. The right side of @eq:sprs-fourier-jump is $0$. So $K \lVert f - f_K \rVert^2 \to 0$, and the error falls faster than $K^{-1/2}$.
3. The jump between the ends, from $3$ at $t = 1$ to $0$ at $t = 0$, with the height $3$.
:::

::: answer chk:sprs-denoising
1. The constant vector with the mean of $y$.
2. By $\lambda$, toward $0$.
3. The estimate of $\sigma$ becomes ten times as large, so $\lambda = 18.5$. The result is also multiplied by $10$.
4. The jumps give a few large coefficients on the finest level. Their squares enter the standard deviation and can make it much too large. The median counts only how many coefficients are large.
:::

::: answer chk:sprs-dictionary
1. $\mu = 1$, because $|\langle a, -a \rangle| = 1$, and the spark is $2$.
2. The spark promises uniqueness only for fewer than $\frac{m+1}{2}$ nonzero entries. For three vectors in the plane, in pairs not parallel, the spark is $3$. A vector $y$ that is parallel to none of them has three representations with $2$ nonzero entries.
3. $\frac12(1 + 10) = 5.5$, so up to $k = 5$.
4. No. The Welch bound is $\sqrt{\frac{90}{10 \cdot 99}} = 0.302$.
:::

::: answer chk:sprs-uncertainty
1. Then $\mu = 1$, and the theorem says $pq \ge 1$, which holds for every $y \ne 0$. The shared vector has $p = q = 1$.
2. At least $25$, since $\mu = \frac1{10}$ and $4p \ge 100$.
3. The equality $\sum_j |\beta_j|^2 = \lVert y \rVert^2$ at the end of @eq:sprs-uncertainty-step.
:::

::: answer chk:sprs-hardness
1. There are $\frac{N(N-1)}{2}$ sets of two columns, so their number grows by a factor of about $4$.
2. $x = (\frac12, \frac12, \frac12, \frac12)$, since each element lies in two of the triples.
3. Add the $3q$ equations. Each column has three ones, so $3 \sum_j x_j = 3q$ and $\sum_j x_j = q$.
:::

::: answer chk:sprs-greedy
1. The entries of largest size. The residual loses one coefficient in each step, so after $n$ steps we have a best approximation with $n$ terms.
2. It is $0$, because the projection on $\mathbb{K}^m$ is $y$ itself.
3. $\frac12(1 + 20) = 10.5$, so up to $10$.
:::

::: answer chk:sprs-basis-pursuit
1. The only representation, $x = A^* y$.
2. For all vectors with the support $S$ and the same signs as $x$. The sizes of the entries do not matter.
3. Suppose that $A_S h = 0$ with $h \ne 0$, and extend $h$ by zeros. For small $|t|$ the entries $x_j + t h_j$ with $j \in S$ have the signs of the $x_j$. So $\lVert x + th \rVert_1 = \lVert x \rVert_1 + t \sum_{j \in S} \operatorname{sign}(x_j) h_j$. For $t > 0$ or for $t < 0$ this is at most $\lVert x \rVert_1$, and $A(x + th) = Ax$. So $x$ is not the only solution.
:::

::: answer chk:sprs-learning
1. Without this condition we could multiply $D$ by a number and divide $X$ by it. Also the greedy choice compares the products $|\langle d_j, r \rangle|$, which makes sense only for columns of equal length.
2. $D$ has the columns $\frac{y_i}{\lVert y_i \rVert}$, and $X$ is diagonal with the entries $\lVert y_i \rVert$. The error is $0$.
3. Step 1. The greedy method need not find the best code with $k$ entries, so a new code can be worse than the old one.
:::

::: answer chk:sprs-link-d12
1. The matrix has the rows $(1,0,0)$, $(1,0,0)$, $(1,1,0)$, $(0,1,1)$, $(0,1,1)$, $(0,0,1)$. The vector is $\mathbf{1} \in \mathbb{R}^6$ and the number is $k = 2$. The answer is yes, with $x = (1, 0, 1)$.
2. The number $k = q$ grows with the input. For fixed $k$ a program can test all sets of at most $k$ columns, and there are at most $(N+1)^k$ of them.
3. The largest product is $\frac13$, so $\mu = \frac13$ and $\frac12(1 + 3) = 2$. The theorems apply to $k = 1$ only.
:::

## Solutions

::: solution exr:sprs-two-entries
Keep the entries of largest size: $(5, 0, 0, 3, 0)$. The error is $\sqrt{1 + 4} = \sqrt5 = 2.236$. The 1-norm is $11$, and the bound is $\frac{11}{2\sqrt2} = 3.889$.
:::

::: solution exr:sprs-soft
$S_1(c) = (2, 0, -1, 0.2)$. At $u = c$ the value is $\lVert c \rVert_1 = 6.7$. At the result it is $\frac12(1 + 0.25 + 1 + 1) + 3.2 = 4.825$. So it falls by $1.875$.
:::

::: solution exr:sprs-three-vectors
Each product is $\cos 120^\circ = -\frac12$, so $\mu = \frac12$. This is the Welch bound for $m = 2$, $N = 3$. No two of the vectors are parallel, and the three are dependent (their sum is $0$). So the spark is $3$, and $1 + \frac1\mu = 3$ is an equality too.
:::

::: solution exr:sprs-equality
The error is $\sqrt{k a^2} = a \sqrt k$, and the bound is $\frac{2ka}{2\sqrt k} = a \sqrt k$.

Now let there be equality for some $x \ne 0$. In the proof of @thm:sprs-stechkin we then have $\alpha = \beta > 0$, and each $c_j > 0$ with $j > k$ is equal to the mean $\frac\alpha k$ of $c_1, \dots, c_k$. Such a $j$ exists, so $c_k \ge c_{k+1} = \frac\alpha k$, and none of $c_1, \dots, c_k$ can be larger than their mean. So all nonzero entries have the same size $a$. Finally $\beta = \alpha = ka$ gives exactly $k$ nonzero entries after the first $k$. So equality holds only for these $x$ and for $x = 0$.
:::

::: solution exr:sprs-vandermonde
Three columns with distinct $t_i, t_j, t_l$ form a Vandermonde matrix with the determinant $(t_j - t_i)(t_l - t_i)(t_l - t_j) \ne 0$ (@prop:itp-vandermonde-det). So any three columns are independent, and four vectors in $\mathbb{R}^3$ are dependent. The spark is $4$. For the columns $(1, t_j, \dots, t_j^{m-1})$ with $N > m$ the same argument gives $m + 1$, the largest possible value.
:::

::: solution exr:sprs-sum
By $(p - q)^2 \ge 0$ we have $(p + q)^2 \ge 4pq \ge \frac{4}{\mu^2}$. Take the square root. Both are equalities if and only if $p = q = \frac1\mu$. If $p + q = \frac2\mu$, the chain gives $p = q$ and $pq = \frac1{\mu^2}$. The comb is an example.
:::

::: solution exr:sprs-two-steps
The products of $y$ with the columns are $2, 1, 4$ and $\frac13(4 + 1 + 8) = \frac{13}{3}$. The largest is the last, so $x^{(1)} = (0, 0, 0, \frac{13}3)$ and
$$ r_1 = (2, 1, 4) - \tfrac{13}{9} (2, 1, 2) = \tfrac19 (-8, -4, 10) . $$
The largest product of $r_1$ belongs to $a_3$. The least squares problem with $a_3$ and $a_4$ has the exact solution $y = 2 a_3 + 3 a_4$. So $r_2 = 0$ and $x^{(2)} = (0, 0, 2, 3)$.
:::

::: solution exr:sprs-lp
The unknown is $(u, v) \in \mathbb{R}^{2N}$, the cost vector is $(1, \dots, 1)$, the matrix is $(A \ -A)$ and the right side is $y$.

For a feasible $(u, v)$ the vector $x = u - v$ satisfies $Ax = y$ and $|x_j| \le u_j + v_j$, so $\lVert x \rVert_1$ is at most the cost. Conversely, for $Ax = y$ let $u_j = \max(x_j, 0)$ and $v_j = \max(-x_j, 0)$. This is feasible with the cost $\lVert x \rVert_1$. So the two problems have the same minimum. If $(u, v)$ is a solution, then $\lVert u - v \rVert_1$ is at most the minimum, so $u - v$ solves basis pursuit. If $x$ solves basis pursuit, the pair above solves the linear program.

If a linear program in standard form has a solution, it has one that is a basic feasible solution. By @prop:lpsx-bfs-extreme the columns of $(A \ -A)$ that belong to its positive entries are independent, so there are at most $m$ of them, and $x = u - v$ has at most $m$ nonzero entries.
:::

::: solution exr:sprs-risk-limit
By the proof of @thm:sprs-oracle, $R(\theta) = \mathbb{E}(w - b_\theta(w))^2$, where $b_\theta(w)$ is $\theta + w$ cut off at $\pm\lambda$. For each fixed $w$ and all $\theta \ge \lambda - w$ we have $b_\theta(w) = \lambda$. Also $(w - b_\theta(w))^2 \le (|w| + \lambda)^2$, which has a finite mean. By dominated convergence $R(\theta) \to \mathbb{E}(w - \lambda)^2 = 1 + \lambda^2$. So the bound @eq:sprs-risk-large cannot be improved. For $N = 1024$ the risk at $\theta = 8$ already agrees with the limit $14.8629$ to four decimals.
:::

::: solution exr:sprs-symmetry
Let $P$ be a matrix that permutes the columns and changes some of their signs. Then $P P^{\mathsf T} = I$, so $(DP)(P^{\mathsf T}X) = DX$. The columns of $DP$ have norm $1$, and the columns of $P^{\mathsf T} X$ have as many nonzero entries as those of $X$. So $(DP, P^{\mathsf T} X)$ is a solution. There are $2^N N!$ such matrices $P$. Two of them give the same $DP$ only if two columns of $D$ are equal or opposite. For $N = 8$ the number is $256 \cdot 40320 = 10\,321\,920$.
:::

::: solution exr:sprs-welch
Let $G = A^* A$. It is Hermitian with nonnegative eigenvalues, and its rank is at most $m$. Let $\lambda_1, \dots, \lambda_m \ge 0$ be its eigenvalues, without $N - m$ zeros. The trace of $G$ is the sum of the numbers $\langle a_i, a_i \rangle = 1$, so $\sum_l \lambda_l = N$. The trace of $G^2$ is $\sum_l \lambda_l^2$, and it is also $\sum_{i,j} |\langle a_i, a_j \rangle|^2$. By the Cauchy-Schwarz inequality
$$ N^2 = \Big( \sum_{l=1}^{m} \lambda_l \Big)^2 \le m \sum_{l=1}^{m} \lambda_l^2 = m \sum_{i,j} |\langle a_i, a_j \rangle|^2 \le m \big( N + N(N-1) \mu^2 \big) . $$
Solving for $\mu^2$ we get $\mu^2 \ge \frac{N^2/m - N}{N(N-1)} = \frac{N - m}{m(N-1)}$.

Equality holds if and only if both steps are equalities. The second one is an equality if and only if all products with $i \ne j$ have the size $\mu$. The first one is an equality if and only if all $\lambda_l$ are equal, so $\lambda_l = \frac Nm$. The matrix $AA^*$ has the same nonzero eigenvalues as $G$ and the size $m \times m$. So this means $AA^* = \frac Nm I$.
:::

::: solution exr:sprs-largest-noise
For $s \ge t > 0$ we have $1 \le \frac st$, so
$$ \mathbb{P}(w > t) = \frac{1}{\sqrt{2\pi}} \int_t^\infty e^{-s^2/2} \, ds \le \frac{1}{t\sqrt{2\pi}} \int_t^\infty s e^{-s^2/2} \, ds = \frac{1}{t \sqrt{2\pi}} e^{-t^2/2} . $$
With $t = \sqrt{2 \log N}$ we have $e^{-t^2/2} = \frac1N$. By the union bound (@thm:union-bound), applied to the $2N$ events $w_i > t$ and $-w_i > t$,
$$ \mathbb{P}\big( \max_i |w_i| > t \big) \le 2N \cdot \frac{1}{\sqrt{2 \log N} \sqrt{2\pi}} \cdot \frac1N = \frac{1}{\sqrt{\pi \log N}} . $$
:::

::: solution exr:sprs-certificate
Let $Az = y$. Since $|\langle a_j, \nu \rangle| \le 1$ for all $j$,
$$ \langle \nu, y \rangle = \sum_j z_j \langle a_j, \nu \rangle \le \sum_j |z_j| |\langle a_j, \nu \rangle| \le \lVert z \rVert_1 . $$
For $z = x$ only the indices $j \in S$ contribute, and $x_j \langle a_j, \nu \rangle = x_j \operatorname{sign}(x_j) = |x_j|$. So $\langle \nu, y \rangle = \lVert x \rVert_1$, and $x$ is a solution.

Let $z$ be another solution. Then all the steps above are equalities for $z$. If $z_j \ne 0$ for some $j \notin S$, the last step is strict, because $|\langle a_j, \nu \rangle| < 1$. So $z$ has its support in $S$, and $A_S z_S = y = A_S x_S$. The columns of $A_S$ are independent, so $z = x$.

For the example take the columns $a_1 = (1, 0)$, $a_2 = (0, 1)$, $a_3 = (0, -1)$ and $x = (1, 1, 0)$. The vector $\nu = (1, 1)$ has the products $1, 1, -1$. For $y = (1, 1) = a_1 + a_2 = a_1 - a_3$ the vectors $(1, 1, 0)$ and $(1, 0, -1)$ are both solutions, with the 1-norm $2$.
:::

::: solution exr:sprs-greedy-fails
1. The products of $y = (1, 1, 0)$ with the columns are $1, 1, \frac43, -\frac13$, so the first choice is $a_3$. Then $r_1 = y - \frac49(2, 2, 1) = \frac19(1, 1, -4)$, with the products $\frac19, \frac19, 0, \frac{7}{27}$. The second choice is $a_4$. The residual $r_2$ is orthogonal to $a_3$ and $a_4$, so it is a multiple of $(-2, 5, -6)$, and the third choice is $a_2$. The three columns are independent, and $y = \frac35 a_2 + \frac65 a_3 + \frac35 a_4$. So the method returns $(0, \frac35, \frac65, \frac35)$ with three nonzero entries. It does not find $(1, 1, 0, 0)$.
2. We need $\nu_1 = \nu_2 = 1$. Then $\langle a_3, \nu \rangle = \frac13(4 + \nu_3)$ and $\langle a_4, \nu \rangle = \frac13(-1 - 2\nu_3)$. For $\nu_3 = -\frac32$ these are $\frac56$ and $\frac23$. So $\nu = (1, 1, -\frac32)$ is a dual certificate, and by @prop:sprs-dual-certificate basis pursuit returns $(1, 1, 0, 0)$. The 1-norm is $2$, and that of the greedy result is $\frac{12}5$.
:::

::: solution exr:sprs-exact-recovery
Let $\rho = \max_{j \notin S} \lVert A_S^+ a_j \rVert_1 < 1$.

1. Let $r \ne 0$ be a residual in the span of $A_S$. The matrix $A_S A_S^+$ is the orthogonal projection on this span, so $r = (A_S A_S^+)^* r = (A_S^+)^* A_S^* r$. For $j \notin S$ it follows that $\langle a_j, r \rangle = \langle A_S^+ a_j, A_S^* r \rangle$, so
$$ |\langle a_j, r \rangle| \le \lVert A_S^+ a_j \rVert_1 \max_{i \in S} |\langle a_i, r \rangle| \le \rho \max_{i \in S} |\langle a_i, r \rangle| . $$
The maximum is positive, because $r \ne 0$ is in the span. So the method chooses an index of $S$, and the next residual is in the span again. The chosen indices are different. Since the columns of $A_S$ are independent, $y$ has only one representation with support in $S$, and all $|S|$ entries of $x_S$ are nonzero. So the residual is not $0$ before all indices of $S$ are chosen, and after $|S|$ steps the result is $x$.
2. Let $Az = Ax$ and $z \ne x$. Then $z_j \ne 0$ for some $j \notin S$, since the columns of $A_S$ are independent. We have $x_S = A_S^+ A z = \sum_j z_j A_S^+ a_j$. For $j \in S$ the vector $A_S^+ a_j$ is a unit vector with the 1-norm $1$, and for $j \notin S$ the 1-norm is at most $\rho < 1$. So $\lVert x \rVert_1 \le \sum_j |z_j| \lVert A_S^+ a_j \rVert_1 < \lVert z \rVert_1$.
3. Let $k = |S|$ and $A_S^* A_S = I + H$. The diagonal of $H$ is $0$ and its other entries are at most $\mu$ in size. So $\lVert Hc \rVert_1 \le (k-1)\mu \lVert c \rVert_1$, and $\lVert (I + H) c \rVert_1 \ge (1 - (k-1)\mu) \lVert c \rVert_1$. Here $(k-1)\mu < 1$, so $I + H$ is invertible and the columns of $A_S$ are independent. For $j \notin S$, $\lVert A_S^* a_j \rVert_1 \le k\mu$, so
$$ \lVert A_S^+ a_j \rVert_1 = \lVert (I + H)^{-1} A_S^* a_j \rVert_1 \le \frac{k\mu}{1 - (k-1)\mu} . $$
This is less than $1$ if and only if $(2k-1)\mu < 1$.
:::

::: solution exr:sprs-donoho-elad
1. Let $Az = Ax$, $h = z - x \ne 0$, and let $S$ be a set of $k$ indices that contains $\operatorname{supp} x$. As in the proof of @lem:sprs-null-vector, $|h_i| \le \sum_{j \ne i} |g_{ij}| |h_j|$. We add this over $i \in S$ and exchange the sums. An index $j \in S$ gets the factor $\sum_{i \in S, i \ne j} |g_{ij}| \le M(k-1)$, and $j \notin S$ gets the factor $\sum_{i \in S} |g_{ij}| \le M(k)$. Let $s = \sum_{j \in S} |h_j|$ and $t = \sum_{j \notin S} |h_j|$. Then
$$ s \le M(k-1) s + M(k) t , \quad \text{so} \quad (1 - M(k-1)) s \le M(k) t . $$
By the assumption $M(k) < 1 - M(k-1)$. If $t = 0$, then $s = 0$ and $h = 0$, which is excluded. So $t > 0$ and $s < t$. As in @eq:sprs-bp-step, $\lVert z \rVert_1 \ge \lVert x \rVert_1 + t - s > \lVert x \rVert_1$.
2. Each number $|g_{ij}|$ is at most $\mu$, so $M(k) + M(k-1) \le (2k-1)\mu$. This is less than $1$ for $k < \frac12(1 + \frac1\mu)$. The same argument with $k = \lVert x \rVert_0$ gives the theorem.
3. The condition is $M(k) < \frac12$. Since $M(k-1) \le M(k)$, the sum $M(k) + M(k-1)$ is less than $1$.
:::

::: solution exr:sprs-compute
The test `TestRecovery` in `examples/C6/sparse/sparse_test.go` runs the experiment, and with `SPARSE_ALL=1` it prints all shares. The table shows how many of the $50$ vectors each method finds.

| $k$ | greedy, sizes $1$ to $2$ | basis pursuit, sizes $1$ to $2$ | greedy, falling sizes | basis pursuit, falling sizes |
| --- | --- | --- | --- | --- |
| $9$ | $50$ | $50$ | $50$ | $50$ |
| $12$ | $49$ | $50$ | $50$ | $50$ |
| $15$ | $46$ | $50$ | $50$ | $50$ |
| $17$ | $33$ | $50$ | $50$ | $50$ |
| $18$ | $34$ | $50$ | $50$ | $49$ |
| $19$ | $22$ | $50$ | $50$ | $49$ |
| $20$ | $23$ | $50$ | $50$ | $46$ |
| $21$ | $17$ | $47$ | $50$ | $43$ |
| $22$ | $8$ | $45$ | $50$ | $41$ |
| $23$ | $5$ | $43$ | $50$ | $38$ |
| $24$ | $5$ | $32$ | $50$ | $29$ |
| $25$ | $0$ | $26$ | $50$ | $31$ |
| $26$ | $1$ | $23$ | $50$ | $24$ |
| $28$ | $0$ | $10$ | $50$ | $13$ |
| $30$ | $0$ | $5$ | $50$ | $12$ |

For the sizes between $1$ and $2$ both methods find all vectors up to $k = 9$. The share of the greedy method falls below one half at $k = 19$, and that of basis pursuit at $k = 26$.

With the sizes $1, \frac45, (\frac45)^2, \dots$ the order is reversed. The greedy method finds all vectors up to $k = 30$, and basis pursuit falls below one half at $k = 26$. The largest entry stands out in each step, so the greedy choice is easy. Basis pursuit depends only on the support and the signs of $x$, not on the sizes (see @prop:sprs-dual-certificate).
:::

::: solution exr:sprs-lean
Mathlib has the inequality for finite sums over a set as `sq_sum_le_card_mul_sum_sq`.

```lean
import Mathlib

example (n : ℕ) (x : Fin n → ℝ) :
    (∑ i, x i) ^ 2 ≤ n * ∑ i, x i ^ 2 := by
  simpa using sq_sum_le_card_mul_sum_sq (s := Finset.univ) (f := x)
```

The code was checked with Lean 4.36.0 and Mathlib.

It is the Cauchy-Schwarz inequality with a vector of ones. We use it in @eq:sprs-uncertainty-step for the $q$ numbers $|\beta_j|$, and in the proof of the Welch bound for the $m$ eigenvalues.
:::
