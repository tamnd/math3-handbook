---
title: Traces and duality
---

In this section we bound $|\operatorname{tr} AB|$ by the singular values and find the dual of each unitarily invariant norm. The trace of a product pairs two matrices, as the inner product pairs two vectors. The first tool is a summation by parts.

::: lemma lem:uinv-abel (Summation by parts) {lean="none: Mathlib has summation by parts for finite sums, but not this inequality"}
Let $a_1 \ge a_2 \ge \dots \ge a_n \ge 0$, and let $u, v \in \mathbb{R}^n$ with $\sum_{i \le k} u_i \le \sum_{i \le k} v_i$ for $k = 1, \dots, n$. Then $\sum_{i = 1}^n a_iu_i \le \sum_{i = 1}^n a_iv_i$.
:::

::: proof
Put $U_k = u_1 + \dots + u_k$ with $U_0 = 0$, and put $a_{n + 1} = 0$. Then
$$ \sum_{i = 1}^n a_iu_i = \sum_{i = 1}^n a_i(U_i - U_{i - 1}) = \sum_{k = 1}^n (a_k - a_{k + 1})U_k . $$
Each $a_k - a_{k + 1}$ is $\ge 0$. So the sum does not decrease when each $U_k$ is replaced by $V_k = v_1 + \dots + v_k$, which is at least $U_k$, and the same identity for $v$ gives the claim.
:::

::: theorem thm:uinv-trace (von Neumann's trace inequality) {lean="none: Mathlib has no singular value decomposition of a complex matrix"}
Let $A, B \in M_n$. Then
$$ |\operatorname{tr} AB| \le \sum_{i = 1}^n \sigma_i(A)\sigma_i(B) . $$ {#eq:uinv-trace}
The right side is the maximum of $|\operatorname{tr} UAVB|$ over all unitary $U, V \in M_n$, and the maximum is reached.
:::

::: proof
By @cor:spec-svd we can write $A = U_1\Sigma_AV_1^*$ and $B = U_2\Sigma_BV_2^*$ with unitary $U_1, V_1, U_2, V_2$ and $\Sigma_A = \operatorname{diag}(\sigma(A))$, $\Sigma_B = \operatorname{diag}(\sigma(B))$. Since $\operatorname{tr} XY = \operatorname{tr} YX$,
$$ \operatorname{tr} AB = \operatorname{tr}(\Sigma_A V_1^*BU_1) = \sum_{i = 1}^n \sigma_i(A) c_{ii} , \qquad C = V_1^*BU_1 . $$
So $|\operatorname{tr} AB| \le \sum_i \sigma_i(A)|c_{ii}|$. The matrix $C$ has the same singular values as $B$. By @prop:shor-singular-diagonal and @eq:majz-max-form,
$$ \sum_{i \le k} |c_{ii}| \le S_k(|c_{11}|, \dots, |c_{nn}|) \le \sum_{i \le k} \sigma_i(B) \qquad (k = 1, \dots, n) . $$
Now @lem:uinv-abel with $a = \sigma(A)$, $u_i = |c_{ii}|$ and $v = \sigma(B)$ gives @eq:uinv-trace.

For unitary $U$ and $V$ we have $\sigma(UAV) = \sigma(A)$, so @eq:uinv-trace gives $|\operatorname{tr} UAVB| \le \sum_i \sigma_i(A)\sigma_i(B)$. Take $U = V_2U_1^*$ and $V = V_1U_2^*$. Then
$$ UAVB = V_2U_1^*U_1\Sigma_AV_1^*V_1U_2^*U_2\Sigma_BV_2^* = V_2\Sigma_A\Sigma_BV_2^* , $$
whose trace is $\sum_i \sigma_i(A)\sigma_i(B)$.
:::

We call @eq:uinv-trace **von Neumann's trace inequality**. For $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $B = A$ the left side is $0$ and the right side is $1$, so the inequality can be strict.

Now duality. For a norm $N$ on $M_n$, its dual norm is $N'(B) = \max\{|\operatorname{tr} A^*B| : N(A) \le 1\}$. It is the dual for the inner product $\operatorname{tr} A^*B$, which is linear in $B$. The maximum exists, since the unit ball of $N$ is closed and bounded. For lists we make the same construction.

::: definition def:uinv-dual-gauge (Dual gauge function) {lean="none: Mathlib has dual norms, but not this class of norms"}
Let $\Phi$ be a symmetric gauge function on $\mathbb{R}^n$. Its **dual gauge function** is
$$ \Phi'(y) = \max\Big\{ \sum_{i = 1}^n x_iy_i : x \in \mathbb{R}^n, \ \Phi(x) \le 1 \Big\} \qquad (y \in \mathbb{R}^n) . $$
:::

The maximum exists. The set $\{\Phi \le 1\}$ is closed, since $\Phi$ is continuous, and it is bounded by @eq:uinv-gauge-bounds. The function $\Phi'$ is again a symmetric gauge function. Indeed, $x = 0$ gives $\Phi'(y) \ge 0$, and for $y \ne 0$ the point $x = y/\Phi(y)$ gives $\Phi'(y) \ge \sum_i y_i^2/\Phi(y) > 0$. For a real $c$ replace $x$ by $(\operatorname{sgn} c)x$, which has the same value of $\Phi$; this gives $\Phi'(cy) = |c|\Phi'(y)$. A maximum of a sum is at most the sum of the maxima, so $\Phi'(y + z) \le \Phi'(y) + \Phi'(z)$. For a permutation matrix $P$ we have $\sum_i x_i(Py)_i = \sum_i (P^Tx)_iy_i$ and $\Phi(P^Tx) = \Phi(x)$, so $\Phi'(Py) = \Phi'(y)$. The signs work in the same way. Finally, scaling $x$ gives
$$ \sum_{i = 1}^n x_iy_i \le \Phi(x)\Phi'(y) \qquad (x, y \in \mathbb{R}^n) . $$ {#eq:uinv-dual-pair}
By @lem:uinv-holder-lists with $p$ and $q$ exchanged, $\Phi_p' = \Phi_q$ for conjugate exponents $p$ and $q$.

::: theorem thm:uinv-duality (Dual norms) {lean="none: Mathlib has no unitarily invariant norms"}
Let $\Phi$ be a symmetric gauge function on $\mathbb{R}^n$. The dual norm of $\lVert \cdot \rVert_\Phi$ is $\lVert \cdot \rVert_{\Phi'}$:
$$ \max\{ |\operatorname{tr} A^*B| : \lVert A \rVert_\Phi \le 1 \} = \lVert B \rVert_{\Phi'} \qquad (B \in M_n) . $$
In particular $|\operatorname{tr} A^*B| \le \lVert A \rVert_\Phi \lVert B \rVert_{\Phi'}$ for all $A, B \in M_n$.
:::

::: proof
Let $\lVert A \rVert_\Phi \le 1$. By @lem:wmin-jordan-wielandt, $\sigma(A^*) = \sigma(A)$. So @eq:uinv-trace and @eq:uinv-dual-pair give
$$ |\operatorname{tr} A^*B| \le \sum_i \sigma_i(A)\sigma_i(B) \le \Phi(\sigma(A))\Phi'(\sigma(B)) \le \lVert B \rVert_{\Phi'} . $$

For the other direction, choose $x$ with $\Phi(x) \le 1$ and $\sum_i x_i\sigma_i(B) = \Phi'(\sigma(B))$. Put $\tilde x = |x|^\downarrow$, so $\Phi(\tilde x) = \Phi(x) \le 1$. The partial sums of $|x|$ are at most those of $\tilde x$, by @eq:majz-max-form. So @lem:uinv-abel with $a = \sigma(B)$ gives
$$ \sum_i x_i\sigma_i(B) \le \sum_i |x_i|\sigma_i(B) \le \sum_i \tilde x_i\sigma_i(B) \le \Phi'(\sigma(B)) . $$
Hence $\sum_i \tilde x_i\sigma_i(B) = \Phi'(\sigma(B))$. Write $B = U\operatorname{diag}(\sigma(B))V^*$ with unitary $U$ and $V$, and put $A = U\operatorname{diag}(\tilde x)V^*$. The list $\tilde x$ is decreasing with entries $\ge 0$, so $\sigma(A) = \tilde x$ and $\lVert A \rVert_\Phi \le 1$. Also $A^*B = V\operatorname{diag}(\tilde x)\operatorname{diag}(\sigma(B))V^*$, whose trace is $\sum_i \tilde x_i\sigma_i(B) = \lVert B \rVert_{\Phi'}$.
:::

For the Schatten norms the theorem gives Hölder's inequality.

::: corollary cor:uinv-holder (Hölder's inequality for Schatten norms) {lean="none: Mathlib has no Schatten norms"}
Let $1 \le p \le \infty$ with the conjugate exponent $q$. For $A, B \in M_n$,
$$ |\operatorname{tr} A^*B| \le \lVert A \rVert_p \lVert B \rVert_q \quad \text{and} \quad |\operatorname{tr} AB| \le \lVert A \rVert_p \lVert B \rVert_q . $$
The dual norm of $\lVert \cdot \rVert_p$ is $\lVert \cdot \rVert_q$.
:::

::: proof
We saw that $\Phi_p' = \Phi_q$, so @thm:uinv-duality gives the first inequality and the dual norm. For the second apply the first to $A^*$ in place of $A$, since $\lVert A^* \rVert_p = \lVert A \rVert_p$ by @lem:wmin-jordan-wielandt.
:::

For $p = q = 2$ this is the inequality of Cauchy and Schwarz for the inner product $\operatorname{tr} A^*B$. For $p = 1$ it says $|\operatorname{tr} A^*B| \le \lVert A \rVert_1 \lVert B \rVert$, and the dual of the trace norm is the operator norm.

::: example ex:uinv-ky-fan-dual (The dual of a Ky Fan norm)
Let $1 \le k \le n$. We show that $\Phi_{(k)}'(y) = \max(\Phi_\infty(y), \Phi_1(y)/k)$. So the dual norm of $\lVert \cdot \rVert_{(k)}$ is $\max(\lVert B \rVert, \lVert B \rVert_1/k)$. Call the right side $m$. The point $x = (\operatorname{sgn} y_j)e_j$ with $|y_j| = \Phi_\infty(y)$, and the point $x$ with $x_i = (\operatorname{sgn} y_i)/k$, both have $\Phi_{(k)}(x) = 1$. They give $\Phi_{(k)}'(y) \ge m$. Conversely let $\Phi_{(k)}(x) \le 1$. Put $a = |x|^\downarrow$ and $b = |y|^\downarrow$. Reorder the indices so that $|y|$ is decreasing. Then the partial sums of $|x|$ are at most those of $a$, and @lem:uinv-abel gives $\sum_i x_iy_i \le \sum_i a_ib_i$. For $i < k$ write $a_i = a_k + (a_i - a_k)$, and for $i \ge k$ use $a_i \le a_k$. Then
$$ \sum_i a_ib_i \le a_k\sum_i b_i + \sum_{i < k} (a_i - a_k)b_1 \le a_k km + (S_k(a) - ka_k)m = S_k(a)m \le m . $$
:::

The last result of the section bounds the norm of a product. Chapter 6 uses it.

::: proposition prop:uinv-ideal (Products with a fixed factor) {lean="none: Mathlib has no unitarily invariant norms"}
Let $\Phi$ be a symmetric gauge function. For $A, X, B \in M_n$,
$$ \lVert AXB \rVert_\Phi \le \lVert A \rVert \, \lVert X \rVert_\Phi \, \lVert B \rVert . $$
The same holds for rectangular matrices with the form of Section 5.2, when the product is defined.
:::

::: proof
Part 2 of @thm:wmin-singular with $i = 1$ gives $\sigma_j(AY) \le \sigma_1(A)\sigma_j(Y)$, and with $j = 1$ it gives $\sigma_j(XB) \le \sigma_j(X)\sigma_1(B)$. With $Y = XB$ we get $\sigma_j(AXB) \le \sigma_1(A)\sigma_1(B)\sigma_j(X)$ for each $j$. Part 1 of @lem:uinv-gauge-monotone gives $\Phi(\sigma(AXB)) \le \Phi(\sigma_1(A)\sigma_1(B)\sigma(X)) = \lVert A \rVert \lVert B \rVert \lVert X \rVert_\Phi$. Part 2 of @thm:wmin-singular holds for rectangular matrices, so the same proof works for them.
:::

For example, if the columns of $P$ and of $Q$ are orthonormal, then $\lVert P \rVert = \lVert Q \rVert = 1$, and $\lVert Q^*HP \rVert_\Phi \le \lVert H \rVert_\Phi$ for each $H$ of the right size.

::: check chk:uinv-duality
1. Check @eq:uinv-trace for $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $B = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$.
2. What is the dual norm of the operator norm $\lVert \cdot \rVert_\infty$?
3. Find $\Phi_{(2)}'(y)$ on $\mathbb{R}^3$ for $y = (3, 1, 1)$ and for $y = (1, 1, 1)$.
:::
