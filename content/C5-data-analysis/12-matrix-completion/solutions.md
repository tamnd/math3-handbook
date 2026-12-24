---
title: Solutions
---

## Check yourself

::: answer chk:mcp-opening
1. $115008 - 57646 = 57362$ entries are hidden. The observed entries of such a pixel are all 0, so its column mean is 0, and the hidden entries get the right value 0.
2. $5 (1797 + 64 - 5) = 9280$.
3. Users choose the films that they rate, and they choose films that they expect to like. So the chance that an entry is observed depends on its value.
:::

::: answer chk:mcp-nuclear
1. $\operatorname{diag}(3, -4)$ has the singular values 4 and 3, so the nuclear norm is 7. The matrix of ones is $2 u u^{\mathsf T}$ with $u = (1, 1) / \sqrt2$, so it has the singular values 2 and 0, and the nuclear norm 2.
2. Here $U_r = V_r = e_1$, and $W$ must vanish outside entry $(2, 2)$. So $e_1 e_1^{\mathsf T} + t \, e_2 e_2^{\mathsf T}$ with $0 < |t| \le 1$ works, for example the identity.
3. $Z = x x^{\mathsf T}$ with $x = (1, 2)$, so $\lVert Z \rVert_* = \lVert x \rVert^2 = 5$. The factors $U = V = x$ give $\frac12 (5 + 5) = 5$.
:::

::: answer chk:mcp-svt
1. $\mathcal{D}_1(A) = \operatorname{diag}(2, 0)$ and $H_1(A) = \operatorname{diag}(3, 0)$.
2. For $\lambda \ge \sigma_1 = \lVert A \rVert_2$.
3. The proof writes $(A - Z) / \lambda$ as $U_0 V_0^{\mathsf T} + W$ with $W$ orthogonal to both spaces of $Z$. The second set says at once that such a matrix is a subgradient. With the first set we would still have to show $\lVert U_0 V_0^{\mathsf T} + W \rVert_2 \le 1$.
:::

::: answer chk:mcp-problem
1. The projection is $\frac12 (e_1 + e_2)(e_1 + e_2)^{\mathsf T}$, so $\lVert P_{\mathcal U} e_1 \rVert^2 = \lVert P_{\mathcal U} e_2 \rVert^2 = \frac12$ and the other two are 0. The coherence is $\frac41 \cdot \frac12 = 2$.
2. By the union bound it is at most $100 \cdot 0.95^{100} \approx 0.59$.
3. The matrix $x e_1^{\mathsf T}$ with $x = (1, \dots, 1)$ has a column space of coherence 1, but its row space is the span of $e_1$, with the largest coherence. All its nonzero entries lie in column 1. If no sample falls in column 1, it looks like 0, as in part 1 of @prop:mcp-unrecoverable. Transposing exchanges the two spaces, so both need the condition.
:::

::: answer chk:mcp-soft-impute
1. The step from $Z = 0$ is $\mathcal{D}_\lambda(P_\Omega(Y))$. All singular values of $P_\Omega(Y)$ are at most $\lambda$, so the step gives 0.
2. The series of the nonnegative terms $\lVert Z_{k+1} - Z_k \rVert_F^2$ converges, so its terms tend to 0.
3. As $\lambda \to 0$ the penalty vanishes, and the solutions fit the samples exactly. The hidden entries are fixed only by the low rank. The digits are not of low rank, so the fit of least nuclear norm does not reproduce them.
:::

::: answer chk:mcp-als
1. $V_i$ has no rows, so $u_i = (\lambda I)^{-1} 0 = 0$.
2. With $Z = U V^{\mathsf T}$, @eq:mcp-variational gives $\lVert U V^{\mathsf T} \rVert_* \le \frac12 (\lVert U \rVert_F^2 + \lVert V \rVert_F^2)$. Multiply by $\lambda$ and add $\frac12 \lVert P_\Omega(Y - U V^{\mathsf T}) \rVert_F^2$.
3. $(1797 + 64) \cdot 16 = 29776$, about a quarter of the entries.
:::

::: answer chk:mcp-beyond
1. Both pairs have $L_0 + S_0 = e_1 e_1^{\mathsf T}$, and both have a low rank part and a sparse part. The matrix $M$ is the same, so no method can tell them apart.
2. It sets the entry of $S$ to 0.
3. $0.1 \cdot 900 = 90$ are expected, and 86 occur.
:::

## Exercises

::: solution exr:mcp-two-by-two
$\sigma_1^2 + \sigma_2^2 = \operatorname{tr}(A^{\mathsf T} A) = \lVert A \rVert_F^2$ and $\sigma_1^2 \sigma_2^2 = \det(A^{\mathsf T} A) = (\det A)^2$, so $\sigma_1 \sigma_2 = |\det A|$. Then $(\sigma_1 + \sigma_2)^2 = \lVert A \rVert_F^2 + 2 |\det A|$. For the given matrix $\lVert A \rVert_F^2 = 30$ and $\det A = -2$, so $\lVert A \rVert_* = \sqrt{34} \approx 5.831$.
:::

::: solution exr:mcp-threshold
$\mathcal{D}_1(A) = \operatorname{diag}(4, 1, 0)$, with rank 2 and nuclear norm 5. $H_1(A) = \operatorname{diag}(5, 2, 0)$, with rank 2 and nuclear norm 7. The value of @eq:mcp-prox is $\frac12 (1 + 1 + 0.25) + 5 = 6.125$ at $\mathcal{D}_1(A)$ and $\frac12 \cdot 0.25 + 7 = 7.125$ at $H_1(A)$.
:::

::: solution exr:mcp-degrees
Let the columns of $A$ be a basis of the column space of $X$. Each column of $X$ is $A$ times a vector of coefficients, so $X = A B^{\mathsf T}$, and $r = \operatorname{rank} X \le \operatorname{rank} B \le r$. If $A B^{\mathsf T} = A' B'^{\mathsf T}$, both $A$ and $A'$ span the column space of $X$, so $A' = A R$ with $R$ invertible. Then $A (B^{\mathsf T} - R B'^{\mathsf T}) = 0$, and $A$ has independent columns, so $B' = B R^{-\mathsf T}$. The converse is clear. The pairs have $(n + p) r$ numbers and $R$ has $r^2$, which leaves $r (n + p - r)$. For $n = p = 200$ and $r = 5$ this is $5 \cdot 395 = 1975$.
:::

::: solution exr:mcp-unrecoverable
1. $P_\Omega(M) = M$ when $(1, 1) \in \Omega$ and $P_\Omega(M) = 0$ otherwise. The second case has probability $1 - q$. Then a rule $R$ sees the same samples for $M$ and for $0$, so it returns the same matrix $R(0)$ for both, which cannot equal both $M$ and $0$.
2. $M' = (I + e_i e_i^{\mathsf T}) M$, and $I + e_i e_i^{\mathsf T}$ is diagonal and invertible, so $\operatorname{rank} M' = \operatorname{rank} M$. $M' - M = e_i e_i^{\mathsf T} M$ is row $i$ of $M$, which is not zero, so $M' \ne M$. This difference lives in row $i$, where $\Omega$ has no position, so $P_\Omega(M' - M) = 0$. Row $i$ is empty when its $n$ positions all miss $\Omega$, with probability $(1 - q)^n$ by independence.
:::

::: solution exr:mcp-als-ridge
For fixed $V$,
$$ F(U, V) = \sum_{i=1}^m \Big( \tfrac12 \lVert y_i - V_i u_i \rVert^2 + \tfrac{\lambda}{2} \lVert u_i \rVert^2 \Big) + \tfrac{\lambda}{2} \lVert V \rVert_F^2 , $$
and the rows $u_i$ appear in separate terms. Term $i$ is a quadratic in $u_i$ with the Hessian $V_i^{\mathsf T} V_i + \lambda I$, which is positive definite. So it has one minimizer, where the gradient $-V_i^{\mathsf T} (y_i - V_i u_i) + \lambda u_i$ is 0. This is the formula. It is the ridge regression of @prop:ols-ridge-svd. For $V$ with $U$ fixed, use $\lVert P_\Omega(Y - U V^{\mathsf T}) \rVert_F = \lVert P_{\Omega'}(Y^{\mathsf T} - V U^{\mathsf T}) \rVert_F$, where $\Omega'$ holds the positions $(j, i)$ for $(i, j) \in \Omega$.
:::

::: solution exr:mcp-trace-subgradient
All nonzero singular values of $U V^{\mathsf T}$ are 1, so for each $B$ the trace inequality gives $\langle U V^{\mathsf T}, B \rangle \le \sum_i \sigma_i(B) = \lVert B \rVert_*$. Also $\langle U V^{\mathsf T}, X \rangle = \operatorname{tr}(V U^{\mathsf T} U \Sigma V^{\mathsf T}) = \operatorname{tr} \Sigma = \lVert X \rVert_*$. So $\lVert X \rVert_* + \langle U V^{\mathsf T}, B - X \rangle = \langle U V^{\mathsf T}, B \rangle \le \lVert B \rVert_*$ for all $B$.
:::

::: solution exr:mcp-psd-trace
Let $A = Q \Lambda Q^{\mathsf T}$ with $Q$ orthogonal, and let $D$ be diagonal with $D_{ii} = 1$ when $\lambda_i \ge 0$ and $-1$ otherwise. Then $A = Q |\Lambda| (Q D)^{\mathsf T}$ is an SVD, so the singular values are the $|\lambda_i|$ and $\lVert A \rVert_* = \sum_i |\lambda_i|$. For $A$ positive semidefinite this is $\sum_i \lambda_i = \operatorname{tr} A$. For each square $A$, $\pm I$ has spectral norm 1, so @eq:mcp-dual gives $\pm \operatorname{tr} A = \langle \pm I, A \rangle \le \lVert A \rVert_*$. For symmetric $A$, $|\sum_i \lambda_i| = \sum_i |\lambda_i|$ exactly when all $\lambda_i$ have one sign, that is when $A$ or $-A$ is positive semidefinite.
:::

::: solution exr:mcp-norm-chain
Let $s = (\sigma_1, \dots, \sigma_r)$, all positive. Then $\lVert A \rVert_2 = \max_i \sigma_i$, $\lVert A \rVert_F = \lVert s \rVert$ and $\lVert A \rVert_* = \sum_i \sigma_i$. Now $\max_i \sigma_i \le \lVert s \rVert$, and $\lVert s \rVert^2 \le (\sum_i \sigma_i)^2$ since the cross terms are positive. The Cauchy-Schwarz inequality with the vector of $r$ ones gives $\sum_i \sigma_i \le \sqrt r \lVert s \rVert$, and $\lVert s \rVert^2 \le r \max_i \sigma_i^2$. Equality in the third holds exactly when all $\sigma_i$ are equal, that is for $A = c \, U_r V_r^{\mathsf T}$ with $c > 0$.
:::

::: solution exr:mcp-diagonal-subdifferential
(a) If $\lVert g \rVert_D \le 1$ and $\langle g, x \rangle = \lVert x \rVert$, then $\lVert x \rVert + \langle g, b - x \rangle = \langle g, b \rangle \le \lVert g \rVert_D \lVert b \rVert \le \lVert b \rVert$. Conversely, $b = 0$ and $b = 2x$ give $\langle g, x \rangle = \lVert x \rVert$. Then $\langle g, b \rangle \le \lVert b \rVert$ for all $b$, and with $-b$ also $|\langle g, b \rangle| \le \lVert b \rVert$, so $\lVert g \rVert_D \le 1$. The dual of the 1-norm is the $\infty$-norm, so $g$ has $|g_i| \le 1$ and $\sum_i g_i x_i = \sum_i |x_i|$. This holds exactly when $g_i$ is the sign of $x_i$ for $x_i \ne 0$, and $g_i \in [-1, 1]$ for $x_i = 0$.

(b) The dual norm of the nuclear norm is the spectral norm. Indeed $\langle G, B \rangle \le \lVert G \rVert_2 \lVert B \rVert_*$ by @eq:mcp-dual, and $B = x y^{\mathsf T}$ with unit top singular vectors $x, y$ of $G$ gives equality. So by (a), $G$ is a subgradient when $\lVert G \rVert_2 \le 1$ and $\sum_{i \le r} \sigma_i G_{ii} = \sum_{i \le r} \sigma_i$. Each $|G_{ii}| \le \lVert G \rVert_2 \le 1$ and each $\sigma_i > 0$, so $G_{ii} = 1$ for $i \le r$. Row $i$ of $G$ has norm at most $\lVert G \rVert_2 \le 1$, and it has the entry 1, so its other entries are 0. The same holds for column $i$. So $G$ has the blocks $I_r$ and $W$, and $\lVert G \rVert_2 = \max(1, \lVert W \rVert_2)$ gives $\lVert W \rVert_2 \le 1$. Conversely, such a $G$ satisfies both conditions.

(c) $\lVert \tilde U^{\mathsf T} B \tilde V \rVert_* = \lVert B \rVert_*$ and $\langle G, \tilde U B' \tilde V^{\mathsf T} \rangle = \langle \tilde U^{\mathsf T} G \tilde V, B' \rangle$. Put $B = \tilde U B' \tilde V^{\mathsf T}$ in the definition of a subgradient. Then $G \in \partial \lVert A \rVert_*$ exactly when $\tilde U^{\mathsf T} G \tilde V \in \partial \lVert \Sigma \rVert_*$. By (b), $G = U_r V_r^{\mathsf T} + \tilde U_2 W \tilde V_2^{\mathsf T}$, where $\tilde U_2$ and $\tilde V_2$ hold the other columns of $\tilde U$ and $\tilde V$. The matrices $\tilde U_2 W \tilde V_2^{\mathsf T}$ with $\lVert W \rVert_2 \le 1$ are exactly the $W'$ with $U_r^{\mathsf T} W' = 0$, $W' V_r = 0$ and $\lVert W' \rVert_2 \le 1$.
:::

::: solution exr:mcp-balanced
The chain in the proof of @thm:mcp-variational gives $\lVert Z \rVert_* \le \lVert U \rVert_F \lVert V \rVert_F$ for each factorization, and the factors $U_z \Sigma^{1/2}$ and $V_z \Sigma^{1/2}$, padded with zero columns, give $\lVert U \rVert_F \lVert V \rVert_F = \lVert Z \rVert_*$.

Let $(U, V)$ minimize @eq:mcp-variational, and let $E$ be a $k \times k$ matrix. For small $t$, $I + t E$ is invertible, and $U (I + t E)$ and $V (I + t E)^{-\mathsf T}$ are factors of $Z$. As $(I + t E)^{-\mathsf T} = I - t E^{\mathsf T} + O(t^2)$, the cost $g(t)$ of these factors has
$$ g'(0) = \langle U, U E \rangle - \langle V, V E^{\mathsf T} \rangle = \operatorname{tr} \big( (U^{\mathsf T} U - V^{\mathsf T} V) E \big) . $$
The minimum at $t = 0$ gives $g'(0) = 0$ for all $E$. The matrix $D = U^{\mathsf T} U - V^{\mathsf T} V$ is symmetric, and $E = D$ gives $\lVert D \rVert_F^2 = 0$.
:::

::: solution exr:mcp-svt-trace
Write $a_i = \sigma_i(A)$ and $s_i = \sigma_i(Z)$. By the trace inequality $\langle A, Z \rangle \le \sum_i a_i s_i$, so
$$ \tfrac12 \lVert A - Z \rVert_F^2 + \lambda \lVert Z \rVert_* = \tfrac12 \big( \lVert A \rVert_F^2 - 2 \langle A, Z \rangle + \lVert Z \rVert_F^2 \big) + \lambda \sum_i s_i \ge \sum_i \Big( \tfrac12 (a_i - s_i)^2 + \lambda s_i \Big) . $$
Term $i$ is least over $s_i \ge 0$ at $s_i = \max(a_i - \lambda, 0) = S_\lambda(a_i)$. These values decrease with $i$, so they are the singular values of a matrix, and the bound holds for every $Z$. $\mathcal{D}_\lambda(A)$ has these singular values and the singular vectors of $A$, so $\langle A, \mathcal{D}_\lambda(A) \rangle = \sum_i a_i S_\lambda(a_i)$, and it reaches the bound. The objective is the sum of a strictly convex function and a convex one, so its minimizer is unique.
:::

::: solution exr:mcp-soft-impute-rate
The proof of @thm:mcp-soft-impute gives $Q_k(Z) \ge Q_k(Z_{k+1}) + \frac12 \lVert Z - Z_{k+1} \rVert_F^2$ and $Q_k(Z_{k+1}) \ge f(Z_{k+1})$. Also $Q_k(Z) = f(Z) + \frac12 \lVert P_{\Omega^\perp}(Z_k - Z) \rVert_F^2 \le f(Z) + \frac12 \lVert Z_k - Z \rVert_F^2$. At $Z = Z^*$,
$$ f(Z_{k+1}) - f^* \le \tfrac12 \lVert Z_k - Z^* \rVert_F^2 - \tfrac12 \lVert Z_{k+1} - Z^* \rVert_F^2 . $$
The sum over $k = 0, \dots, K - 1$ telescopes to $\sum_{k=1}^K (f(Z_k) - f^*) \le \frac12 \lVert Z_0 - Z^* \rVert_F^2$. By part 1 the values $f(Z_k)$ decrease, so the sum is at least $K (f(Z_K) - f^*)$.
:::

::: solution exr:mcp-certificate
$P_{T^\perp}$ is an orthogonal projection, since $\langle (I - U U^{\mathsf T}) H (I - V V^{\mathsf T}), K \rangle = \langle H, (I - U U^{\mathsf T}) K (I - V V^{\mathsf T}) \rangle$, and its null space is $T$. A feasible point of @eq:mcp-nuclear-min is $M + H$ with $P_\Omega(H) = 0$. Let $P_{T^\perp}(H) = \tilde U S \tilde V^{\mathsf T}$ be a compact SVD and $W = \tilde U \tilde V^{\mathsf T}$. The columns of $\tilde U$ are orthogonal to those of $U$, and those of $\tilde V$ to those of $V$. So $U^{\mathsf T} W = 0$, $W V = 0$, $\lVert W \rVert_2 \le 1$ and $\langle W, P_{T^\perp}(H) \rangle = \lVert P_{T^\perp}(H) \rVert_*$. By @thm:mcp-subdifferential, $G = U V^{\mathsf T} + W$ is a subgradient at $M$.

$\langle \Lambda, H \rangle = \langle P_\Omega(\Lambda), H \rangle = \langle \Lambda, P_\Omega(H) \rangle = 0$, and $G - \Lambda = W - P_{T^\perp}(\Lambda)$ lies in the range of $P_{T^\perp}$. So
$$ \lVert M + H \rVert_* - \lVert M \rVert_* \ge \langle G - \Lambda, H \rangle = \langle W - P_{T^\perp}(\Lambda), P_{T^\perp}(H) \rangle \ge \big( 1 - \lVert P_{T^\perp}(\Lambda) \rVert_2 \big) \lVert P_{T^\perp}(H) \rVert_* , $$
by @eq:mcp-dual. If $H \ne 0$, then $P_{T^\perp}(H) \ne 0$ by (a), and the right side is positive. So $M$ is the only solution.
:::

::: solution exr:mcp-tangent-bound
$P_{T^\perp}(e_a e_b^{\mathsf T}) = (I - P_{\mathcal U}) e_a \, e_b^{\mathsf T} (I - P_{\mathcal V})$ has the squared norm $(1 - \alpha)(1 - \beta)$. $P_T$ is the complementary orthogonal projection, so $\lVert P_T(e_a e_b^{\mathsf T}) \rVert_F^2 = 1 - (1 - \alpha)(1 - \beta) = \alpha + \beta - \alpha \beta$. This is at most $\alpha + \beta$, and the coherence gives $\alpha \le \mu_0 r / n_1$ and $\beta \le \mu_0 r / n_2$.

$P_\Omega(A) = \sum_{a, b} \delta_{ab} A_{ab} e_a e_b^{\mathsf T}$ with independent $\delta_{ab}$ of mean $q$, so $\mathbb{E} P_\Omega = q I$ and $\mathbb{E} P_T P_\Omega P_T = q P_T^2 = q P_T$. Further, $P_T P_\Omega P_T$ is the sum of the independent terms $\delta_{ab} \langle P_T(e_a e_b^{\mathsf T}), \cdot \rangle P_T(e_a e_b^{\mathsf T})$. Each has the operator norm $\delta_{ab} \lVert P_T(e_a e_b^{\mathsf T}) \rVert_F^2$. A Bernstein inequality for sums of random operators needs a bound on each term. With the first bound it shows $\lVert q^{-1} P_T P_\Omega P_T - P_T \rVert \le \frac12$ with high probability once $q n_1 n_2$ exceeds a constant times $\mu_0 r (n_1 + n_2) \log n_2$. This implies condition (a) of @exr:mcp-certificate.
:::

::: hint exr:mcp-fractions
Centre each column by its observed entries, as in @sec:mcp-soft-impute, and add the means back before measuring the error. The functions `Mask`, `Centre`, `Grid`, `Path`, `ALS` and `RelErr` of the package `complete` do each step. Soft-impute should give 0.458, 0.406 and 0.366.
:::

::: hint exr:mcp-phase
The figure runs soft-impute along $\lambda_{\max} 0.5^j$ for $j = 1, \dots, 20$, with at most 200 steps at each penalty and $\varepsilon = 10^{-12}$. Below the fraction $r (2n - r) / n^2$ the samples are fewer than the degrees of freedom of @exr:mcp-degrees, and no trial is expected to succeed.
:::

::: hint exr:mcp-rpca-border
Use `LowRank` with the seed 21 and `SparseNoise` with the seed 22, and $\lambda = 1 / \sqrt{30}$. Allow up to 3000 rounds, since the method slows down near the border.
:::

::: solution exr:mcp-lean-rank
The Mathlib theorem holds over each ordered field, so it applies to $\mathbb{R}$.

```lean
import Mathlib

open Matrix

theorem mcp_rank_gram {m n : Type*} [Fintype m] [Fintype n] (X : Matrix m n ℝ) :
    (Xᵀ * X).rank = X.rank :=
  Matrix.rank_transpose_mul_self X
```
:::
