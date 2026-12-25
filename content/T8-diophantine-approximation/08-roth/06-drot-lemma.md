---
title: Roth's lemma
---

Step 3 of the plan must show that an integer polynomial with not too large coefficients has a small index at a rational point with large denominators. In one variable this is Gauss's lemma, and in two variables Chapter 7 used a determinant of derivatives (@lem:dsie-nonvanishing). For $m$ variables Roth used determinants with mixed derivatives, and an induction on $m$.

## Generalized Wronskians

Let $K$ be a field of characteristic $0$, and let $\varphi_1, \dots, \varphi_l \in K[x_1, \dots, x_k]$.

::: definition def:drot-wronskian (Generalized Wronskian)
Let $J_1, \dots, J_l$ be multi-indices in $\mathbb{Z}_{\geq0}^k$ with $\lvert J_i\rvert \leq i - 1$ for each $i$. The **generalized Wronskian** of $\varphi_1, \dots, \varphi_l$ for $J_1, \dots, J_l$ is the determinant
$$ \det\bigl(\partial_{J_i}\varphi_\nu\bigr)_{1\leq i,\nu\leq l} . $$ {#eq:drot-wronskian}
:::

For $k = 1$ and $J_i = i - 1$ this is the Wronskian of one variable, up to a nonzero constant factor from the divided derivatives. There are many [[generalized-wronskian|generalized Wronskians]] for several variables.

::: example ex:drot-wronskian-xy (The polynomials 1, x and y)
Let $k = 2$ and $(\varphi_1, \varphi_2, \varphi_3) = (1, x, y)$. For $J_1 = (0, 0)$, $J_2 = (1, 0)$ and $J_3 = (0, 1)$ the rows are $(1, x, y)$, $(0, 1, 0)$ and $(0, 0, 1)$, and the determinant is $1 \neq 0$. With $J_2 = (1, 0)$ and $J_3 = (2, 0)$ the last row is $0$, and so is the determinant.
:::

::: lemma lem:drot-wronskian (Wronskians test independence) {lean="none: Mathlib has only Polynomial.wronskian for two polynomials"}
Let $K$ have characteristic $0$, and let $\varphi_1, \dots, \varphi_l \in K[x_1, \dots, x_k]$. Then $\varphi_1, \dots, \varphi_l$ are linearly independent over $K$ if and only if at least one of their generalized Wronskians is not $0$.
:::

Roth's lemma uses the direction "independent implies a nonzero Wronskian". We prove both.

::: proof
*Dependent gives zero.* Let $\sum_\nu c_\nu\varphi_\nu = 0$ with constants $c_\nu \in K$, not all $0$. Applying $\partial_J$ gives $\sum_\nu c_\nu\partial_J\varphi_\nu = 0$ for every $J$. So the columns in @eq:drot-wronskian satisfy this relation, and each determinant is $0$.

*Independent gives a nonzero determinant.* Let $F = K(x_1, \dots, x_k)$ and $\Phi = (\varphi_1, \dots, \varphi_l) \in F^l$. Write $\partial_J\Phi$ for the vector of the $\partial_J\varphi_\nu$, and $D_h = \partial/\partial x_h$, which is a derivation of $F$. For $s \geq 0$ let $W_s \subseteq F^l$ be the $F$-span of the vectors $\partial_J\Phi$ with $\lvert J\rvert \leq s$.

*Step 1: the chain.* We have $D_h\partial_J = (j_h + 1)\partial_{J+e_h}$, where $e_h$ is the $h$-th unit vector. Suppose that $W_{s+1} = W_s$. Let $\lvert J\rvert = s + 2$, and write $J = J' + e_h$ with $\lvert J'\rvert = s + 1$. Then $\partial_{J'}\Phi = \sum_Ig_I\partial_I\Phi$ with $g_I \in F$ and $\lvert I\rvert \leq s$, and
$$ (j'_h + 1)\,\partial_J\Phi = D_h\partial_{J'}\Phi = \sum_I(D_hg_I)\,\partial_I\Phi + \sum_Ig_I\,(i_h + 1)\,\partial_{I+e_h}\Phi . $$
The first sum lies in $W_s$, the second in $W_{s+1} = W_s$. As $j'_h + 1 \neq 0$ in $K$, we get $\partial_J\Phi \in W_s$. So $W_{s+2} = W_{s+1}$: the chain $W_0 \subseteq W_1 \subseteq \dots$ is constant from the first $s$ on where it does not grow. Since $\dim W_0 = 1$, we have $\dim W_s \geq s + 1$ until the chain stops. Let $W$ be the final space, the span of all $\partial_J\Phi$.

*Step 2: $W = F^l$.* Suppose not. Then the space $V$ of all $g \in F^l$ with $\sum_\nu g_\nu\partial_J\varphi_\nu = 0$ for all $J$ is not $0$. It is closed under each $D_h$: apply $D_h$ to the relation for $J$ and use the relation for $J + e_h$ to get $\sum_\nu(D_hg_\nu)\,\partial_J\varphi_\nu = -\sum_\nu g_\nu\,(j_h + 1)\,\partial_{J+e_h}\varphi_\nu = 0$. Choose $g \in V$, $g \neq 0$, with the least number of nonzero coordinates, and divide it by one of them, so that $g_\mu = 1$. Then $D_hg \in V$ has the coordinate $D_h1 = 0$ at $\mu$, and no nonzero coordinate where $g$ has none. By the choice of $g$, $D_hg = 0$ for all $h$.

*Step 3: constants.* A rational function $g_\nu \in F$ with $D_hg_\nu = 0$ for all $h$ lies in $K$. Write $L = K(x_2, \dots, x_k)$, so $F = L(x_1)$, and $g_\nu = u/v$ with coprime $u, v \in L[x_1]$, $v$ monic. Then $D_1u\cdot v = u\cdot D_1v$, so $v$ divides $u\,D_1v$ and hence $D_1v$. As $D_1v$ has a smaller degree, $D_1v = 0$, and in characteristic $0$ this gives $v = 1$. Then $D_1u = 0$ and $u \in L$ in the same way. So $g_\nu \in K(x_2, \dots, x_k)$, and we go on with $x_2$ in this field. After $k$ steps $g_\nu \in K$.

So $g \in K^l$ is not $0$, and its relation for $J = 0$ is $\sum_\nu g_\nu\varphi_\nu = 0$. This contradicts the independence. Hence $W = F^l$.

*Step 4: the choice of the rows.* Take $J_1 = 0$. For $s = 1, 2, \dots$ extend the list by multi-indices $J$ with $\lvert J\rvert = s$ such that the $\partial_J\Phi$ of the list form a basis of $W_s$. This is possible because $W_s$ is spanned by $W_{s-1}$ and the $\partial_J\Phi$ with $\lvert J\rvert = s$. The list ends with $l$ entries, since $W = F^l$. If $J_i$ has the order $s \geq 1$, then it was added after a basis of $W_{s-1}$, so $i > \dim W_{s-1} \geq s$. Hence $\lvert J_i\rvert \leq i - 1$. The vectors $\partial_{J_1}\Phi, \dots, \partial_{J_l}\Phi$ are a basis of $F^l$, so their determinant is not $0$.
:::

In one variable the proof chooses $J_i = i - 1$, so the ordinary Wronskian of independent polynomials is not $0$. Steps 1 and 3 used characteristic $0$, and in characteristic $p$ the lemma fails (@exr:drot-char-p).

## The statement

We follow the proof in Schmidt's book [@schmidt1980, Chapter V], with constants of our own.

::: theorem thm:drot-roth-lemma (Roth's lemma) {lean="none: Mathlib has no generalized Wronskians"}
Let $m \geq 1$, let $\omega$ be a real number, let $d_1, \dots, d_m$ be positive integers, and let $p_1/q_1, \dots, p_m/q_m$ be fractions in lowest terms with $q_h \geq 1$. Let $P \in \mathbb{Z}[x_1, \dots, x_m]$, $P \neq 0$, have degree at most $d_h$ in $x_h$. Suppose that

1. $0 < \omega \leq 10^{-2^{m-1}}$;
2. $d_{h+1} \leq \omega d_h$ for $1 \leq h < m$;
3. $q_h^{d_h} \geq q_1^{d_1}$ for $1 \leq h \leq m$, and $q_1^\omega \geq 64$;
4. $H(P) \leq q_1^{\omega d_1}$.

Then the index of $P$ at $r = (p_1/q_1, \dots, p_m/q_m)$ with the weights $1/d_1, \dots, 1/d_m$ satisfies
$$ \operatorname{ind}P \leq 10\,\omega^{2^{1-m}} . $$ {#eq:drot-roth-lemma}
:::

This is **Roth's lemma**. By hypothesis 1 the right side of @eq:drot-roth-lemma is at most $1$. Hypothesis 2, that the degrees fall quickly, cannot be left out: $(x_1 - x_2)^d$ with $d_1 = d_2 = d$ has the index $1$ at $(\frac pq, \frac pq)$ and small coefficients (@exr:drot-decreasing-degrees).

## The proof

The proof is by induction on $m$, and @fig:drot-induction shows one step.

::: figure fig:drot-induction {fig=t8-drot-induction width=0.95}
The step of the induction in Roth's lemma. The Wronskian $W$ of the split of $P$ is a product $U(x_1, \dots, x_{m-1})V(x_m)$ up to a constant. The lemma for $m - 1$ bounds the index of $U$, and Gauss's lemma bounds that of $V$. The index of $P$ bounds that of $W$ from below.
:::

::: proof
*The case $m = 1$.* Let $k$ be the order of the zero of $P$ at $p_1/q_1$, so $\operatorname{ind}P = k/d_1$. The polynomial $(q_1x - p_1)^k$ divides $P$ in $\mathbb{Q}[x]$, and it is primitive, because $\gcd(p_1, q_1) = 1$ and powers of primitive polynomials are primitive (@thm:pring-gauss-lemma). So it divides $P$ in $\mathbb{Z}[x]$ (@lem:pring-divides-primitive), and $q_1^k$ divides the leading coefficient of $P$. Hence $q_1^k \leq H(P) \leq q_1^{\omega d_1}$. As $q_1 \geq 64^{1/\omega} > 1$, we get $k \leq \omega d_1$, and $\operatorname{ind}P \leq \omega \leq 10\omega$.

*The step.* Let $m \geq 2$, and suppose that the lemma holds for $m - 1$ variables. Let $\theta = \operatorname{ind}P$ at $r$. Write $x' = (x_1, \dots, x_{m-1})$, $D = d_1 + \dots + d_m$, and $\partial_m^{(k)}$ for the divided derivative of order $k$ in $x_m$.

*Step 1: the split.* Write $P = \sum_{k=0}^{d_m}P_k(x')x_m^k$. Let $l$ be the dimension of the $\mathbb{Q}$-span of $P_0, \dots, P_{d_m}$, and choose a basis $\varphi_1, \dots, \varphi_l$ among the $P_k$. Each $P_k$ is a rational combination $\sum_\nu b_{k\nu}\varphi_\nu$, and
$$ P = \sum_{\nu=1}^l\varphi_\nu(x')\,\psi_\nu(x_m), \qquad \psi_\nu = \sum_{k=0}^{d_m}b_{k\nu}x_m^k . $$ {#eq:drot-split}
Here $1 \leq l \leq d_m + 1$, the $\varphi_\nu$ have integer coefficients and degree at most $d_h$ in $x_h$, and they are independent over $\mathbb{Q}$. The matrix $(b_{k\nu})$ has rank $l$, since the $P_k$ span an $l$-dimensional space, so the $\psi_\nu$ are independent too.

*Step 2: the Wronskian.* By @lem:drot-wronskian there are multi-indices $J_1, \dots, J_l$ in $m - 1$ variables with $\lvert J_i\rvert \leq i - 1$ and $U_0 = \det\bigl(\partial_{J_i}\varphi_\nu\bigr)_{i,\nu} \neq 0$, and in one variable $V_0 = \det\bigl(\partial_m^{(k-1)}\psi_\nu\bigr)_{\nu,k} \neq 0$. Let
$$ W = \det\bigl(\partial_{J_i}\partial_m^{(k-1)}P\bigr)_{1\leq i,k\leq l} . $$ {#eq:drot-w}
By @eq:drot-split the matrix is the product of the two matrices, and $W = U_0V_0 \neq 0$.

*Step 3: integer factors.* We have $W \in \mathbb{Z}[x]$. Write $U_0 = uU$ and $V_0 = vV$ with rational $u, v$ and primitive $U \in \mathbb{Z}[x']$, $V \in \mathbb{Z}[x_m]$, that is, with coprime integer coefficients. The coefficients of $UV$ are the products of a coefficient of $U$ and one of $V$, since the variables are disjoint. A prime that divides all these products divides all coefficients of $U$ or all of $V$. So $UV$ is primitive, and as $W = uv\,UV$ has integer coefficients, $uv$ is a nonzero integer. Hence $H(U)\,H(V) = H(UV) \leq H(W)$.

*Step 4: the size of $W$.* Each entry of @eq:drot-w has degree at most $d_h$ in $x_h$, so at most $2^D$ monomials. Its coefficients are at most $2^DH(P)$, by the second consequence of @eq:drot-divided-monomial. For polynomials $A$ and $B$ we have $H(AB) \leq aH(A)H(B)$ if $A$ has $a$ monomials. So each of the $l!$ products in the determinant has coefficients of at most $2^{D(l-1)}(2^DH(P))^l$. With $l! \leq l^l \leq (d_m + 1)^l \leq 2^{Dl}$,
$$ H(W) \leq l!\,2^{D(l-1)}\,2^{Dl}H(P)^l \leq \bigl(8^DH(P)\bigr)^l . $$
By hypothesis 2, $D \leq d_1(1 + \omega + \omega^2 + \dots) \leq 2d_1$, so $8^D \leq 64^{d_1} \leq q_1^{\omega d_1}$ by hypothesis 3. With hypothesis 4, $H(W) \leq q_1^{2\omega ld_1}$.

*Step 5: the index of $U$, by induction.* The polynomial $U \neq 0$ has integer coefficients and degree at most $ld_h$ in $x_h$ for $h < m$, since each entry of $U_0$ has degree at most $d_h$. Apply the lemma for $m - 1$ variables with the degrees $d'_h = ld_h$, the number $\omega' = 2\omega$ and the fractions $p_1/q_1, \dots, p_{m-1}/q_{m-1}$. Its hypotheses hold:

1. $\omega' \leq 2\cdot10^{-2^{m-1}} \leq 10^{-2^{m-2}}$, because $2 \leq 10^{2^{m-2}}$;
2. $d'_{h+1} \leq \omega ld_h \leq \omega'd'_h$;
3. $q_h^{d'_h} = (q_h^{d_h})^l \geq (q_1^{d_1})^l = q_1^{d'_1}$, and $q_1^{\omega'} \geq q_1^\omega \geq 64$;
4. $H(U) \leq H(W) \leq q_1^{2\omega ld_1} = q_1^{\omega'd'_1}$, by steps 3 and 4.

So the index of $U$ with the weights $1/(ld_h)$ is at most $10(2\omega)^{2^{2-m}}$. With the weights $1/d_h$ every weight is $l$ times larger, and $\operatorname{ind}U \leq 10\,l\,(2\omega)^{2^{2-m}}$.

*Step 6: the index of $V$.* The polynomial $V \in \mathbb{Z}[x_m]$ is not $0$. Let $k$ be the order of its zero at $p_m/q_m$. As in the case $m = 1$, $q_m^k \leq H(V) \leq q_1^{2\omega ld_1} \leq q_m^{2\omega ld_m}$, by steps 3 and 4 and hypothesis 3. So $k \leq 2\omega ld_m$, and with the weight $1/d_m$ we get $\operatorname{ind}V \leq 2\omega l$.

*Step 7: the index of $W$ from below.* The degrees decrease, so $d_h \geq d_{m-1}$ for $h < m$, and the weight of $J_i$ is at most $\lvert J_i\rvert/d_{m-1} \leq (i - 1)/d_{m-1}$. By rule 3 of @prop:drot-index-rules the entry $(i, k)$ of @eq:drot-w has an index of at least $\max(0, \theta - \frac{k-1}{d_m}) - \frac{i-1}{d_{m-1}}$. A term of the determinant takes one entry from each row and each column. By rules 1 and 2,
$$ \operatorname{ind}W \geq \sum_{k=0}^{l-1}\max\Bigl(0, \theta - \frac k{d_m}\Bigr) - \frac{l(l-1)}{2d_{m-1}} . $$
The last term is at most $\frac{l\,d_m}{2d_{m-1}} \leq \frac{l\omega}2$, since $l - 1 \leq d_m \leq \omega d_{m-1}$. We may assume $\theta > 0$, since for $\theta = 0$ there is nothing to prove. For the sum $s$ there are two cases, with $d = d_m$. If $\theta d \geq l - 1$, all terms are $\theta - k/d$, and $s = l\theta - \frac{l(l-1)}{2d} \geq \frac{l\theta}2$. If $\theta d < l - 1$, let $K = \lfloor\theta d\rfloor$. The nonzero terms have $k \leq K$, and $s = (K + 1)(\theta - \frac K{2d}) \geq (K + 1)\frac\theta2 > \frac{\theta^2d}2 \geq \frac{l\theta^2}4$, because $K \leq \theta d < K + 1$ and $l \leq d + 1 \leq 2d$. In both cases $s \geq \frac l4\min(\theta, \theta^2)$, and
$$ \operatorname{ind}W \geq \frac l4\min(\theta, \theta^2) - \frac{l\omega}2 . $$ {#eq:drot-ind-w}

*Step 8: the end.* By rule 2, $\operatorname{ind}W = \operatorname{ind}U + \operatorname{ind}V$, since $uv$ is a nonzero constant. From steps 5 and 6 and @eq:drot-ind-w, after division by $\frac l4$,
$$ \min(\theta, \theta^2) \leq 40\,(2\omega)^{2^{2-m}} + 8\omega + 2\omega \leq 80\,\omega^{2^{2-m}} + 10\,\omega^{2^{2-m}} = 90\,\omega^{2^{2-m}} . $$
Here $2^{2^{2-m}} \leq 2$, and $\omega \leq \omega^{2^{2-m}}$ because $\omega < 1$ and $2^{2-m} \leq 1$. By hypothesis 1, $\omega^{2^{2-m}} = (\omega^{2^{1-m}})^2 \leq \frac1{100}$, so the right side is at most $0.9$. If $\theta \geq 1$, the left side would be $\theta \geq 1$. So $\theta < 1$, the left side is $\theta^2$, and $\theta \leq \sqrt{90}\,\omega^{2^{1-m}} < 10\,\omega^{2^{1-m}}$. This is @eq:drot-roth-lemma for $m$ variables.
:::

Each step takes a square root at the end, and this forces the size of $\omega$ in hypothesis 1. For $m = 139$, the value of the counting lemma for a quadratic number and $\varepsilon = \frac1{10}$, this is $10^{-2^{138}}$. Section 8.7 uses that lemma with $\frac\varepsilon{12}$, so its $m$ is far larger. So the proof needs fractions far beyond any computation.

::: check chk:drot-lemma
1. Find a nonzero generalized Wronskian of $1$, $x$ and $x^2 + y$ in $\mathbb{Q}[x, y]$.
2. In step 1, let $P = x_1x_2 + x_1 + 2x_2 + 2$. Find $l$, the $\varphi_\nu$ and the $\psi_\nu$.
3. For $m = 2$, what is the largest $\omega$ allowed by hypothesis 1, and what does @eq:drot-roth-lemma give for it?
:::
