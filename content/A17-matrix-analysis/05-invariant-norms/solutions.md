---
title: Solutions
---

## Check yourself

::: answer chk:uinv-opening
1. The difference is $\operatorname{diag}(1, 1)$, with the singular values $1, 1$. The distances are $1$, $\sqrt 2$ and $2$.
2. $X^*X = \operatorname{diag}(0, 4)$, so $\sigma(X) = (2, 0)$. All three norms are $2$.
3. No. It is not even a norm, since it is $0$ at $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$.
:::

::: answer chk:uinv-gauge
1. $A^*A = \operatorname{diag}(0, 4, 1)$, so $\sigma(A) = (2, 1, 0)$. The Ky Fan norms are $2$, $3$ and $3$, and $\lVert A \rVert_2 = \sqrt 5$.
2. No: $\Phi(1, 0) = 1$ but $\Phi(0, 1) = 2$, so a permutation changes the value.
3. Both $\Phi_\infty$ and $\Phi_1/2$ are symmetric gauge functions. A maximum of two norms is a norm: it is positive for $x \ne 0$, it is homogeneous, and for $h = \max(f, g)$ we have $f(x + y) \le f(x) + f(y) \le h(x) + h(y)$. The same holds for $g$, so $h(x + y) \le h(x) + h(y)$. Orders and signs change neither function.
:::

::: answer chk:uinv-dominance
1. No. $\sigma = (2, 2)$ and $(3, 1/2)$. Here $2 \le 3$, but $4 > 7/2$, so the trace norm of $\operatorname{diag}(2, 2)$ is larger.
2. $\sigma_1 + \dots + \sigma_k \le k\sigma_1$, since $\sigma_i \le \sigma_1$.
3. $\sigma(\operatorname{diag}(t, 1))$ is $(|t|, 1)$ or $(1, |t|)$ in decreasing order. We need $\max(|t|, 1) \le 3$ and $|t| + 1 \le 4$, so $|t| \le 3$.
:::

::: answer chk:uinv-duality
1. $AB = \operatorname{diag}(1, 0)$, so $\operatorname{tr} AB = 1$. Also $\sigma(A) = \sigma(B) = (1, 0)$, and the right side is $1$. Equality holds.
2. By @cor:uinv-holder with $p = \infty$ and $q = 1$, it is the trace norm $\lVert \cdot \rVert_1$.
3. By @ex:uinv-ky-fan-dual, $\Phi_{(2)}'(y) = \max(\Phi_\infty(y), \Phi_1(y)/2)$. This is $\max(3, 5/2) = 3$ for $(3, 1, 1)$ and $\max(1, 3/2) = 3/2$ for $(1, 1, 1)$.
:::

::: answer chk:uinv-mirsky
1. $\sigma(A) = (4, 2, 1)$ and $A_1 = \operatorname{diag}(0, 4, 0)$. The error $\operatorname{diag}(1, 0, 2)$ has the trace norm $3$.
2. $\sigma(A) - \sigma(B) = (3 - 1.618, 1 - 0.618) \approx (1.382, 0.382)$. The difference $A - B = \begin{pmatrix} 2 & -1 \\ 0 & 0 \end{pmatrix}$ has the rank $1$ and $\sigma(A - B) = (\sqrt 5, 0) \approx (2.236, 0)$. Indeed $1.382 \le 2.236$ and $1.764 \le 2.236$.
3. $B^*B$ has the same kernel as $B$, so its rank is at most $k$, and at most $k$ of its eigenvalues are not $0$. This is also part of @lem:wmin-jordan-wielandt.
:::

::: answer chk:uinv-nearest
1. $\operatorname{diag}(3, -2) = \operatorname{diag}(1, -1)\operatorname{diag}(3, 2)$, so $U = \operatorname{diag}(1, -1)$. The difference $\operatorname{diag}(2, -1)$ has the Frobenius norm $\sqrt 5$.
2. $H = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ and $A - H = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, with the singular values $1, 1$.
3. $\sigma(A) = (2, \dots, 2)$, so @thm:uinv-nearest-unitary with $U = I$ gives $1 \le \lVert A - W \rVert \le 3$. Both bounds are reached, at $W = I$ and $W = -I$.
:::

::: answer chk:uinv-compound
1. The minors of a diagonal matrix with $S \ne T$ are $0$, so $C_2 = \operatorname{diag}(ab, ac, bc)$.
2. $|\lambda| = (1, 1)$ and $\sigma \approx (1.618, 0.618)$. For $k = 1$: $1 \le 1.618$. For $k = 2$: $1 = 1$, which is $|\det A|$.
3. By parts 1 and 2 of @prop:uinv-compound, $C_k(A)C_k(A^{-1}) = C_k(I) = I$. So $C_k(A)^{-1} = C_k(A^{-1})$.
:::

::: answer chk:uinv-agm
1. $A^*B = \operatorname{diag}(3, 2)$ and $AA^* + BB^* = \operatorname{diag}(10, 5)$. Then $6 \le 10$ and $4 \le 5$.
2. $2|\bar ab| \le |a|^2 + |b|^2$.
3. $S^* = S$, so $(XS)^*(XS) = S^*X^*XS = SX^*XS$.
:::

## Exercises

::: solution exr:uinv-ky-fan-small
$\sigma(A) = (2, 1)$, so $\lVert A \rVert_{(1)} = 2$ and $\lVert A \rVert_{(2)} = 3$. $B$ has the eigenvalues $2$ and $0$, so $\sigma(B) = (2, 0)$ and both norms are $2$. $C^*C = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$ has the eigenvalues $5$ and $0$, so $\sigma(C) = (\sqrt 5, 0)$ and both norms are $\sqrt 5 \approx 2.236$. By @thm:uinv-dominance, $B$ is at most $A$ and at most $C$ in every unitarily invariant norm. For $A$ and $C$ we have $2 < \sqrt 5$ but $3 > \sqrt 5$, so neither is at most the other in all norms.
:::

::: solution exr:uinv-rank-one
A matrix of rank $1$ has $\sigma(A) = (\sigma_1, 0, \dots, 0) = \sigma_1e_1$, so $\lVert A \rVert_\Phi = \sigma_1\Phi(e_1) = \Phi(e_1)\lVert A \rVert$. For the given $A$, $A^*A = \operatorname{diag}(25, 0)$, so $\sigma(A) = (5, 0)$ and $\lVert A \rVert_p = 5$ for each $p \in [1, \infty]$.
:::

::: solution exr:uinv-dual-operator
For $z \in \mathbb{C}$ put $u(z) = z/|z|$ if $z \ne 0$ and $u(0) = 1$, so $|u(z)| = 1$ and $\overline{u(z)}z = |z|$. Take $A = \operatorname{diag}(u(a), u(b))$. It is unitary, so $\lVert A \rVert = 1$, and $\operatorname{tr} A^*B = \overline{u(a)}a + \overline{u(b)}b = |a| + |b|$. Conversely, @cor:uinv-holder with $p = \infty$ and $q = 1$ gives $|\operatorname{tr} A^*B| \le \lVert A \rVert \lVert B \rVert_1 \le |a| + |b|$ when $\lVert A \rVert \le 1$, since $\sigma(B)$ is $(|a|, |b|)$ in decreasing order.
:::

::: solution exr:uinv-compound-e3
With the sets $\{1, 2\}, \{1, 3\}, \{2, 3\}$ the nine minors give
$$ C_2(E) = \begin{pmatrix} 1 & 1 & 2 \\ -2 & 1 & 2 \\ -1 & -1 & 1 \end{pmatrix} . $$
For example the entry in the row $\{1, 3\}$ and the column $\{1, 2\}$ is $\det \begin{pmatrix} 1 & 2 \\ 1 & 0 \end{pmatrix} = -2$. The expansion along the first row gives $\det E = 1 \cdot 1 - 2 \cdot (0 - 1) + 0 = 3$, and the same for $C_2(E)$ gives $1 \cdot (1 + 2) - 1 \cdot (-2 + 2) + 2 \cdot (2 + 1) = 9 = 3^2$.
:::

::: solution exr:uinv-nearest-two
$M = A^*A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$ has $\det M = 1$ and $\operatorname{tr} M = 3$. So $P = M^{1/2} = (M + I)/\sqrt 5 = \frac{1}{\sqrt 5}\begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$, and $P^2 = M$ can be checked directly. Then $P^{-1} = \frac{1}{\sqrt 5}\begin{pmatrix} 3 & -1 \\ -1 & 2 \end{pmatrix}$ and
$$ U = AP^{-1} = \frac{1}{\sqrt 5}\begin{pmatrix} 2 & 1 \\ -1 & 2 \end{pmatrix} . $$
$A$ is invertible, so this $U$ is the unique polar factor, and by @thm:uinv-nearest-unitary it is a nearest unitary matrix in every unitarily invariant norm. The singular values of $A$ are $(\sqrt 5 \pm 1)/2$, so $\sigma(A - U)$ is made of $(\sqrt 5 - 1)/2 \approx 0.618$ and $(3 - \sqrt 5)/2 \approx 0.382$. The Frobenius distance is $(\frac{6 - 2\sqrt 5}{4} + \frac{14 - 6\sqrt 5}{4})^{1/2} = \sqrt{5 - 2\sqrt 5} \approx 0.7265$.
:::

::: solution exr:uinv-unitary-hull
Each unitary matrix has the norm $1$, and the unit ball of a norm is convex. So the convex hull of the unitary matrices lies in the ball. Conversely let $\lVert A \rVert \le 1$, and write $A = U\operatorname{diag}(s)V^*$ by @cor:spec-svd, with $0 \le s_i \le 1$. For $\varepsilon \in \{1, -1\}^n$ put $w_\varepsilon = \prod_i (1 + \varepsilon_is_i)/2 \ge 0$. Summing over $\varepsilon_1, \dots, \varepsilon_n$ one at a time gives
$$ \sum_\varepsilon w_\varepsilon = \prod_i \Big( \frac{1 + s_i}{2} + \frac{1 - s_i}{2} \Big) = 1 , \qquad \sum_\varepsilon w_\varepsilon\varepsilon_j = \frac{1 + s_j}{2} - \frac{1 - s_j}{2} = s_j . $$
In the second sum the factors for $i \ne j$ again add up to $1$. So $\sum_\varepsilon w_\varepsilon\operatorname{diag}(\varepsilon) = \operatorname{diag}(s)$ and $A = \sum_\varepsilon w_\varepsilon \, U\operatorname{diag}(\varepsilon)V^*$, a convex combination of unitary matrices.
:::

::: solution exr:uinv-ky-fan-not-schatten
Suppose $\lVert A \rVert_{(2)} = c\lVert A \rVert_p$ on $M_3$. The matrix $\operatorname{diag}(1, 0, 0)$ gives $1 = c$. If $p = \infty$, then $\operatorname{diag}(1, 1, 0)$ gives $2 = c = 1$, which is false. If $p < \infty$, then $\operatorname{diag}(1, 1, 0)$ gives $2 = 2^{1/p}$, so $p = 1$. Then $I_3$ gives $2 = 3$, which is false. On $M_2$ we have $\lVert \cdot \rVert_{(1)} = \lVert \cdot \rVert_\infty$ and $\lVert \cdot \rVert_{(2)} = \lVert \cdot \rVert_1$.
:::

::: solution exr:uinv-trace-equality
For $B = A^*$ we get $\operatorname{tr} AA^* = \lVert A^* \rVert_F^2 = \sum_i \sigma_i(A)^2$, and $\sigma(A^*) = \sigma(A)$ by @lem:wmin-jordan-wielandt. So both sides are $\sum_i \sigma_i(A)^2$. If $A$ is Hermitian, then $A = A^*$ and this is the case $B = A$. For $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ we have $A^2 = 0$, so the left side is $0$, while $\sigma(A) = (1, 0)$ gives the right side $1$.
:::

::: solution exr:uinv-three-holder
Put $a_i = \sigma_i(A)$ and $b_i = \sigma_i(B)$. By @thm:uinv-horn-product, $\sigma(AB) \prec_{w \log} (a_ib_i)_i$, and the list $(a_ib_i)$ is decreasing. So @prop:majz-log with the power $r$ gives, for $k = n$, $\sum_i \sigma_i(AB)^r \le \sum_i a_i^rb_i^r$. Since $1/r = 1/p + 1/q$, the numbers $p' = p/r$ and $q' = q/r$ satisfy $1/p' + 1/q' = r/p + r/q = 1$, and $p', q' > 1$. @lem:uinv-holder-lists with these exponents and the lists $(a_i^r)$ and $(b_i^r)$ gives
$$ \sum_i a_i^rb_i^r \le \Big( \sum_i a_i^p \Big)^{r/p} \Big( \sum_i b_i^q \Big)^{r/q} = \lVert A \rVert_p^r \lVert B \rVert_q^r . $$
Take the power $1/r$.
:::

::: solution exr:uinv-nearest-psd
Put $K = (A - A^*)/2$, so $A - X = (H - X) + K$, where $Y = H - X$ is Hermitian and $K^* = -K$. Then $\lVert Y + K \rVert_F^2 = \lVert Y \rVert_F^2 + \lVert K \rVert_F^2 + 2\operatorname{Re}\operatorname{tr}(Y^*K)$. Now
$$ \overline{\operatorname{tr}(YK)} = \operatorname{tr}((YK)^*) = \operatorname{tr}(K^*Y) = -\operatorname{tr}(KY) = -\operatorname{tr}(YK) , $$
so $\operatorname{tr}(Y^*K) = \operatorname{tr}(YK)$ has the real part $0$. This gives the identity, and it remains to minimize $\lVert H - X \rVert_F$.

Let $U$ be the unitary matrix with the columns $u_i$, and put $Z = U^*XU$, which is positive semidefinite. Its diagonal entries $z_{ii} = u_i^*Xu_i$ are $\ge 0$. The Frobenius norm is unitarily invariant, so
$$ \lVert H - X \rVert_F^2 = \lVert \operatorname{diag}(\lambda) - Z \rVert_F^2 \ge \sum_i (\lambda_i - z_{ii})^2 \ge \sum_{\lambda_i < 0} \lambda_i^2 , $$
since $(\lambda_i - z_{ii})^2 \ge \lambda_i^2$ when $\lambda_i < 0 \le z_{ii}$. For $X = H_+$ the matrix $H - H_+ = \sum_{\lambda_i < 0} \lambda_iu_iu_i^*$ has exactly this squared norm.
:::

::: solution exr:uinv-frobenius-between
$\lVert A \rVert_F^2 = \sum_i \sigma_i^2 \le \sigma_1\sum_i \sigma_i = \lVert A \rVert \lVert A \rVert_1$, since $\sigma_i^2 \le \sigma_1\sigma_i$. Equality holds if and only if $\sigma_i(\sigma_1 - \sigma_i) = 0$ for each $i$, that is, when all nonzero singular values are equal.
:::

::: solution exr:uinv-pinching-norm
By @prop:shor-pinching, $\mathcal{C}(A) = \frac1k \sum_{m = 0}^{k - 1} W^mAW^{-m}$ with a unitary $W$. Each term has the norm $\lVert A \rVert_\Phi$, so the triangle inequality gives $\lVert \mathcal{C}(A) \rVert_\Phi \le \lVert A \rVert_\Phi$. For the blocks of size $1$ the pinching is $\operatorname{diag}(a_{11}, \dots, a_{nn})$, whose singular values are the numbers $|a_{ii}|$ in decreasing order. So $\Phi(|a_{11}|, \dots, |a_{nn}|) = \lVert \mathcal{C}(A) \rVert_\Phi \le \lVert A \rVert_\Phi$.
:::

::: solution exr:uinv-lean-diagonal
Mathlib has `Matrix.diagonal_conjTranspose`, which says $\operatorname{diag}(d)^* = \operatorname{diag}(\bar d)$, and `Matrix.diagonal_mul_diagonal`, which multiplies two diagonal matrices entry by entry. `Pi.star_apply` evaluates $\bar d$ at $i$. For the second statement, `Complex.mul_conj` gives $z\bar z = |z|^2$ as the real number `Complex.normSq z`.

```lean
import Mathlib

open Matrix

theorem uinv_diag_conjTranspose_mul {n : Type*} [Fintype n] [DecidableEq n] (d : n → ℂ) :
    (diagonal d)ᴴ * diagonal d = diagonal (fun i => star (d i) * d i) := by
  simp only [diagonal_conjTranspose, diagonal_mul_diagonal, Pi.star_apply]

theorem uinv_star_mul_self (z : ℂ) : star z * z = ((‖z‖ ^ 2 : ℝ) : ℂ) := by
  rw [Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]
```

This proof was checked with Lean 4 and Mathlib on our test machine.

So $\operatorname{diag}(d)^*\operatorname{diag}(d) = \operatorname{diag}(|d_1|^2, \dots, |d_n|^2)$. Its eigenvalues are the numbers $|d_i|^2$, so the singular values of $\operatorname{diag}(d)$ are the numbers $|d_i|$, and their sum is $\lVert \operatorname{diag}(d) \rVert_1$.
:::

::: solution exr:uinv-p-less-one
For $p = 1$ this is the triangle inequality for the trace norm. Let $0 < p < 1$.

Step 1. Let $r = \operatorname{rank} E$ and $x_i = \lambda_i(X)$. Then $\min(x_i, s) \le s$ for $i \le r$ and $\min(x_i, s) \le x_i$ for $i > r$, so $\sum_i \min(x_i, s) \le sr + \sum_{i > r} x_i$. Let the columns of the $n \times r$ matrix $V$ be an orthonormal basis of the range of $E$, so $E = VV^*$. By @thm:wmin-ky-fan, $\operatorname{tr}(EX) = \operatorname{tr}(V^*XV) \le x_1 + \dots + x_r$. Hence $\sum_{i > r} x_i = \operatorname{tr} X - \sum_{i \le r} x_i \le \operatorname{tr}((I - E)X)$. For $r = 0$ the claim is clear.

Step 2. Let $E_P$ be the projection onto the span of the eigenvectors of $P$ with eigenvalues $> s$, and $E_Q$ the same for $Q$. Let $E$ be the projection onto the sum of their ranges. Then $\operatorname{rank} E \le \operatorname{rank} E_P + \operatorname{rank} E_Q$, and $\operatorname{rank} E_P$ is the number of $i$ with $\lambda_i(P) > s$. The range of $E_P$ lies in that of $E$, so $(I - E)E_P = 0$. Write $P = P_h + P_l$ with $P_h = PE_P$ and $P_l = P(I - E_P)$, both positive semidefinite, since $P$ commutes with $E_P$. Then $(I - E)P_h(I - E) = 0$, and
$$ \operatorname{tr}((I - E)P) = \operatorname{tr}((I - E)P_l(I - E)) = \operatorname{tr}(P_l^{1/2}(I - E)P_l^{1/2}) \le \operatorname{tr} P_l = \sum_{\lambda_i(P) \le s} \lambda_i(P) . $$
The same holds for $Q$. Step 1 for $X = P + Q$ gives
$$ \begin{aligned} g_{P + Q}(s) &\le s\,\#\{i : \lambda_i(P) > s\} + \sum_{\lambda_i(P) \le s} \lambda_i(P) + s\,\#\{i : \lambda_i(Q) > s\} + \sum_{\lambda_i(Q) \le s} \lambda_i(Q) \\ &= g_P(s) + g_Q(s) . \end{aligned} $$

Step 3. For $t > 0$,
$$ \int_0^\infty \min(t, s)s^{p - 2}\,ds = \int_0^t s^{p - 1}\,ds + t\int_t^\infty s^{p - 2}\,ds = \frac{t^p}{p} + \frac{t^p}{1 - p} = \frac{t^p}{p(1 - p)} , $$
and both sides of the formula are $0$ for $t = 0$. Sum the formula over the eigenvalues. Then $\sum_i \lambda_i(X)^p = p(1 - p)\int_0^\infty g_X(s)s^{p - 2}\,ds$, and step 2 gives the inequality for $P + Q$.

Step 4. $R = W^*(A + B)$ is positive semidefinite with the eigenvalues $\sigma_i(A + B)$. Since $R$ is Hermitian, $R = (R + R^*)/2 = R_A + R_B$ with $R_A = (W^*A + A^*W)/2$ and $R_B = (W^*B + B^*W)/2$. Write $R_A = U\operatorname{diag}(\alpha)U^*$, and let $P = U\operatorname{diag}(\max(\alpha_i, 0))U^*$. Then $P - R_A$ is positive semidefinite, so $R_A \preceq P$, and $\lambda_i(P) = \max(\lambda_i(R_A), 0) \le \sigma_i(W^*A) = \sigma_i(A)$ by @lem:uinv-real-part. Define $Q$ from $R_B$ in the same way. Then $R \preceq P + Q$, and @prop:wmin-monotone gives $\sigma_i(A + B) \le \lambda_i(P + Q)$. With step 3,
$$ \sum_i \sigma_i(A + B)^p \le \sum_i \lambda_i(P + Q)^p \le \sum_i \lambda_i(P)^p + \sum_i \lambda_i(Q)^p \le \sum_i \sigma_i(A)^p + \sum_i \sigma_i(B)^p . $$
:::

::: solution exr:uinv-weyl-two
For $A = \begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix}$ the matrix $A^*A$ has the trace $|\lambda_1|^2 + |\lambda_2|^2 + c^2$ and the determinant $|\lambda_1\lambda_2|^2$. Its eigenvalues are $s_1^2$ and $s_2^2$ exactly when the trace is $s_1^2 + s_2^2$ and the determinant is $s_1^2s_2^2$. The determinant is right by assumption. So we need $c^2 = s_1^2 + s_2^2 - |\lambda_1|^2 - |\lambda_2|^2 \ge 0$.

Put $P = s_1s_2 = |\lambda_1||\lambda_2|$. If $P = 0$, then $s_2 = 0$ or $s_1 = 0$, and $\lambda_2 = 0$ since $|\lambda_2| \le |\lambda_1|$ and $|\lambda_1\lambda_2| = 0$. Then $c^2 = s_1^2 - |\lambda_1|^2 \ge 0$, as $s_1^2 + s_2^2 \ge s_1^2$. Let $P > 0$. The function $f(t) = t + P^2/t$ has $f'(t) = 1 - P^2/t^2 \ge 0$ for $t \ge P$, so it is increasing there. Now $|\lambda_1|^2 \ge |\lambda_1||\lambda_2| = P$ and $s_1^2 \ge s_1s_2 = P$, and $|\lambda_1|^2 \le s_1^2$. So $|\lambda_1|^2 + |\lambda_2|^2 = f(|\lambda_1|^2) \le f(s_1^2) = s_1^2 + s_2^2$.
:::

::: solution exr:uinv-scalar-distance
Part 1. Put $\tau = \operatorname{tr} A$. Then
$$ \lVert A - \lambda I \rVert_F^2 = \lVert A \rVert_F^2 - 2\operatorname{Re}(\bar\lambda\tau) + n|\lambda|^2 = \lVert A \rVert_F^2 - |\tau|^2/n + n|\lambda - \tau/n|^2 . $$
The last term is $\ge 0$, and it is $0$ only at $\lambda = \tau/n$.

Part 2. $\lVert A - \lambda I \rVert = \max(|\lambda|, |1 - \lambda|, |3 - \lambda|) \ge \max(|\lambda|, |3 - \lambda|) \ge 3/2$, since $|\lambda| + |3 - \lambda| \ge 3$. At $\lambda = 3/2$ the value is $\max(3/2, 1/2, 3/2) = 3/2$, so the minimum is $3/2$. Part 1 gives $\lambda = 4/3$, where the operator norm is $\max(4/3, 1/3, 5/3) = 5/3$. So the best scalar depends on the norm.

Part 3. By @eq:uinv-trace with $B = I$, $|\operatorname{tr} X| \le \sum_i \sigma_i(X)$. The average of the $k$ largest singular values is at least the average of all of them, so $k|\operatorname{tr} X|/n \le \sigma_1(X) + \dots + \sigma_k(X)$. The matrix $(\operatorname{tr} X/n)I$ has all singular values equal to $|\operatorname{tr} X|/n$. So $\sigma((\operatorname{tr} X/n)I) \prec_w \sigma(X)$, and @thm:uinv-dominance gives $\lVert (\operatorname{tr} X/n)I \rVert_\Phi \le \lVert X \rVert_\Phi$. Now let $X = A - \lambda I$. Then $A - (\operatorname{tr} A/n)I = X - (\operatorname{tr} X/n)I$, and the triangle inequality gives $\lVert A - (\operatorname{tr} A/n)I \rVert_\Phi \le 2\lVert X \rVert_\Phi$.
:::

::: solution exr:uinv-weyl-converse
For $n = 1$ the condition says $|\lambda_1| = \sigma_1$, and $(\lambda_1)$ works. Let $n \ge 2$, and assume the claim for $n - 1$.

Step 1. If $\lambda_1 = 0$, then all $\lambda_i = 0$, and the equality for $k = n$ gives $\sigma_1 \cdots \sigma_n = 0$, so $\sigma_n = 0$. The matrix $N$ with $Ne_{i + 1} = \sigma_ie_i$ for $i < n$ and $Ne_1 = 0$ is upper triangular with the diagonal $0$, and $N^*N = \operatorname{diag}(0, \sigma_1^2, \dots, \sigma_{n - 1}^2)$. So its singular values are $\sigma_1, \dots, \sigma_{n - 1}, 0$. If $0 < |\lambda_1| \le \sigma_n$, then
$$ |\lambda_1 \cdots \lambda_n| \le |\lambda_1|^n \le \sigma_n^n \le \sigma_1 \cdots \sigma_n = |\lambda_1 \cdots \lambda_n| , $$
so all these numbers are equal. Hence $|\lambda_i| = |\lambda_1| = \sigma_n = \sigma_i$ for each $i$, and $\operatorname{diag}(\lambda)$ works.

Step 2. Now $|\lambda_1| > \sigma_n$, and $|\lambda_1| \le \sigma_1$ by the case $k = 1$. So $j$ exists, $1 \le j \le n - 1$, and $\sigma_{j + 1} < |\lambda_1| \le \sigma_j$. Then $\mu = \sigma_{j + 1} \cdot \sigma_j/|\lambda_1| \ge \sigma_{j + 1}$ and $\mu = \sigma_j \cdot \sigma_{j + 1}/|\lambda_1| \le \sigma_j$. So $\sigma'$ is decreasing with entries $\ge 0$. Put $\lambda' = (\lambda_2, \dots, \lambda_n)$. For $k < j$ and $i \le k$ we have $|\lambda_{i + 1}| \le |\lambda_1| \le \sigma_j \le \sigma_i$, so $|\lambda'_1 \cdots \lambda'_k| \le \sigma_1 \cdots \sigma_k = \sigma'_1 \cdots \sigma'_k$. For $j \le k \le n - 1$,
$$ \sigma'_1 \cdots \sigma'_k = \frac{\sigma_1 \cdots \sigma_{k + 1}}{|\lambda_1|} \ge \frac{|\lambda_1 \cdots \lambda_{k + 1}|}{|\lambda_1|} = |\lambda'_1 \cdots \lambda'_k| , $$
with equality for $k = n - 1$. So the induction gives an upper triangular $A'$ with the diagonal $\lambda'$ and $\sigma(A') = \sigma'$.

Step 3. Write $A' = U'D'V'^*$ by @cor:spec-svd, with $D' = \operatorname{diag}(\sigma')$. Put $c = (\sigma_j^2 + \sigma_{j + 1}^2 - |\lambda_1|^2 - \mu^2)^{1/2}$; we show below that the number under the root is $\ge 0$. Let $y = cV'e_j$ and $M = \begin{pmatrix} \lambda_1 & y^* \\ 0 & A' \end{pmatrix}$. It is upper triangular with the diagonal $\lambda$. Since $y^*V' = ce_j^T$,
$$ (1 \oplus U')^*M(1 \oplus V') = \begin{pmatrix} \lambda_1 & ce_j^T \\ 0 & D' \end{pmatrix} . $$
In this matrix the rows and columns $1$ and $j + 1$ hold the block $B = \begin{pmatrix} \lambda_1 & c \\ 0 & \mu \end{pmatrix}$, since the entry $j$ of $D'$ is $\mu$. The rest is diagonal with the entries $\sigma'_i$, $i \ne j$, which are $\sigma_1, \dots, \sigma_{j - 1}, \sigma_{j + 2}, \dots, \sigma_n$. A permutation of rows and columns does not change singular values. As in @exr:uinv-weyl-two, $B^*B$ has the trace $|\lambda_1|^2 + c^2 + \mu^2 = \sigma_j^2 + \sigma_{j + 1}^2$ and the determinant $|\lambda_1|^2\mu^2 = \sigma_j^2\sigma_{j + 1}^2$, so $\sigma(B) = (\sigma_j, \sigma_{j + 1})$. Hence $\sigma(M) = \sigma$.

It remains to show $c^2 \ge 0$. If $\sigma_{j + 1} = 0$, then $\mu = 0$ and $c^2 = \sigma_j^2 - |\lambda_1|^2 \ge 0$. Otherwise put $P = \sigma_j\sigma_{j + 1} = |\lambda_1|\mu > 0$ and $f(t) = t + P^2/t$, which is increasing for $t \ge P$. Let $t_0 = \max(|\lambda_1|^2, \mu^2)$. The product of $|\lambda_1|^2$ and $\mu^2$ is $P^2$, so $t_0 \ge P$ and $f(t_0) = |\lambda_1|^2 + \mu^2$. Also $t_0 \le \sigma_j^2$, since $|\lambda_1| \le \sigma_j$ and $\mu \le \sigma_j$, and $\sigma_j^2 \ge P$. So $|\lambda_1|^2 + \mu^2 = f(t_0) \le f(\sigma_j^2) = \sigma_j^2 + \sigma_{j + 1}^2$.
:::
