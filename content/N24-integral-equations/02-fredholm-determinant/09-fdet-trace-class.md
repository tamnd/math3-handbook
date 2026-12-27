---
title: Products of two Hilbert-Schmidt operators
---

The regularized determinant exists for many operators, but its rule for products has an extra factor (@eq:fdet-det2-product). For a smaller class of operators we can put the trace back. In this book such an operator always comes as a product $T = AB$ of two Hilbert-Schmidt operators, for example of two Hankel operators in Chapter 10.

All Hilbert spaces are separable and complex, and $\lVert \cdot \rVert_{\mathrm{HS}}$ is the Hilbert-Schmidt norm. The operators $A : H_2 \to H_1$ and $B : H_1 \to H_2$ may act between two different spaces. If $S$ is bounded and $T$ is a Hilbert-Schmidt operator, then $|STe_n| \le \lVert S \rVert \, |Te_n|$ for an orthonormal basis $(e_n)$, so $\lVert ST \rVert_{\mathrm{HS}} \le \lVert S \rVert \, \lVert T \rVert_{\mathrm{HS}}$ by @def:cst-hilbert-schmidt. The adjoint operator has the same Hilbert-Schmidt norm, so also $\lVert TS \rVert_{\mathrm{HS}} \le \lVert S \rVert \, \lVert T \rVert_{\mathrm{HS}}$.

::: proposition prop:fdet-trace (The trace of a product) {lean="none: the library has the trace only for operators of finite rank"}
Let $A : H_2 \to H_1$ and $B : H_1 \to H_2$ be Hilbert-Schmidt operators and $T = AB$. For each orthonormal basis $(e_n)$ of $H_1$ the series
$$ \operatorname{tr} T = \sum_n \langle e_n, T e_n \rangle $$
converges absolutely, and its sum does not depend on the basis. Moreover $|\operatorname{tr} AB| \le \lVert A \rVert_{\mathrm{HS}} \lVert B \rVert_{\mathrm{HS}}$ and $\operatorname{tr} AB = \operatorname{tr} BA$.
:::

::: proof
We have $\langle e_n, ABe_n \rangle = \langle A^*e_n, Be_n \rangle$. By the inequality of Cauchy and Schwarz $\sum_n |\langle A^*e_n, Be_n \rangle| \le \lVert A^* \rVert_{\mathrm{HS}} \lVert B \rVert_{\mathrm{HS}}$, and $\lVert A^* \rVert_{\mathrm{HS}} = \lVert A \rVert_{\mathrm{HS}}$. This gives the absolute convergence and the bound.

Let $(f_m)$ be an orthonormal basis of $H_2$. By Parseval's identity
$$ \langle A^*e_n, Be_n \rangle = \sum_m \langle A^*e_n, f_m \rangle \langle f_m, Be_n \rangle = \sum_m \langle B^*f_m, e_n \rangle \langle e_n, Af_m \rangle . $$
The double series over $n$ and $m$ converges absolutely, since $\sum_{n,m} |\langle e_n, Af_m \rangle|^2 = \lVert A \rVert_{\mathrm{HS}}^2$ and the same holds for $B$. So we may sum over $n$ first. This gives $\sum_m \langle B^*f_m, Af_m \rangle = \sum_m \langle f_m, BAf_m \rangle$, and hence
$$ \sum_n \langle e_n, ABe_n \rangle = \sum_m \langle f_m, BAf_m \rangle . $$
The right side does not contain $(e_n)$, so the left side is the same for each basis. This is $\operatorname{tr} AB = \operatorname{tr} BA$.
:::

The sum uses only $T$, so it does not depend on the factors $A$ and $B$ either.

A sum $T = A_1B_1 + \dots + A_rB_r$ is also one product. Let $A : H_2^r \to H_1$ be the operator $(y_1, \dots, y_r) \mapsto \sum_i A_i y_i$ and $B : H_1 \to H_2^r$ the operator $x \mapsto (B_1x, \dots, B_rx)$. Then $T = AB$, and both are Hilbert-Schmidt operators. If $C$ is bounded, then $CT = (CA)B$ and $TC = A(BC)$ are products again. So these operators form a two-sided ideal, and the trace is linear.

N7 calls a compact operator with $\sum_n s_n(T) < \infty$ a [[trace-class-operator|trace class operator]] (@def:cst-trace-class). This is the same class. If $Tx = \sum_n s_n \langle e_n, x \rangle f_n$ as in @thm:cst-schmidt, let $Bx = \sum_n s_n^{1/2} \langle e_n, x \rangle e_n$ and $Ax = \sum_n s_n^{1/2} \langle e_n, x \rangle f_n$. Then $T = AB$ and $\lVert A \rVert_{\mathrm{HS}}^2 = \lVert B \rVert_{\mathrm{HS}}^2 = \sum_n s_n$. Conversely, let $T = AB$. Then $\sum_n s_n = \sum_n \langle f_n, Te_n \rangle = \sum_n \langle A^*f_n, Be_n \rangle \le \lVert A \rVert_{\mathrm{HS}} \lVert B \rVert_{\mathrm{HS}}$.

::: definition def:fdet-trace-class-determinant (Determinant of the identity plus a trace class operator)
Let $T = AB$ be a product of two Hilbert-Schmidt operators. The number
$$ \det(I + T) = \det\nolimits_2(I + T) \, e^{\operatorname{tr} T} $$
is the determinant of the identity plus a trace class operator, in short the **determinant for trace class operators**. Here $\det_2(I + T)$ is the regularized determinant $\det_2(I - A')$ for the operator $A' = -T$.
:::

This is the usual determinant if $T$ has finite rank, by the definition of $\det_2$. The two factors on the right depend only on $T$. So the value does not depend on the product $AB$ with which we write $T$.

::: theorem thm:fdet-trace-class-determinant (Rules for the determinant) {lean="none: the library has no determinants of operators on spaces of infinite dimension"}
Let $S$ and $T = AB$ be products of two Hilbert-Schmidt operators.

1. If $A_n \to A$ and $B_n \to B$ in the Hilbert-Schmidt norm, then $\det(I + A_nB_n) \to \det(I + AB)$. In particular, if $\Pi_n$ is the orthogonal projection onto the span of the first $n$ vectors $e_1, \dots, e_n$ of an orthonormal basis, then
$$ \det \big( \delta_{ij} + \langle e_i, T e_j \rangle \big)_{i, j \le n} = \det(I + \Pi_n T \Pi_n) \to \det(I + T) . $$
2. $\det \big( (I + S)(I + T) \big) = \det(I + S) \det(I + T)$.
3. $\det(I + AB) = \det(I + BA)$.
4. $\det(I + T) = 0$ if and only if $I + T$ is not invertible.
5. Let $T(t) = A(t)B(t)$ for $t$ in an open interval, where $A(t)$ and $B(t)$ are differentiable in the Hilbert-Schmidt norm. Then $T' = A'B + AB'$. At each $t$ for which $I + T(t)$ is invertible, $\det(I + T(t))$ is differentiable, and
$$ \frac{1}{\det(I + T(t))} \, \frac{d}{dt} \det(I + T(t)) = \operatorname{tr} \big( (I + T(t))^{-1} \, T'(t) \big) . $$ {#eq:fdet-log-derivative}
:::

The left side of @eq:fdet-log-derivative is the derivative of $\log\det(I + T(t))$ for each branch of the logarithm.

::: proof
*Part 1.* We have $\lVert A_nB_n - AB \rVert_{\mathrm{HS}} \le \lVert A_n - A \rVert_{\mathrm{HS}} \lVert B_n \rVert_{\mathrm{HS}} + \lVert A \rVert_{\mathrm{HS}} \lVert B_n - B \rVert_{\mathrm{HS}} \to 0$. So $\det_2(I + A_nB_n) \to \det_2(I + AB)$ by @thm:fdet-regularized. The number $\operatorname{tr} A_nB_n - \operatorname{tr} AB$ is $\operatorname{tr} (A_n - A)B_n + \operatorname{tr} A(B_n - B)$, and it goes to 0 with the same bound. This gives the limit. For the special case let $A_n = \Pi_n A$ and $B_n = B\Pi_n$. We have $\Pi_n A \to A$ in the Hilbert-Schmidt norm, since $\lVert A - \Pi_n A \rVert_{\mathrm{HS}}^2 = \sum_{j > n} |A^*e_j|^2 \to 0$. In the same way $B\Pi_n \to B$. The matrix is that of $\Pi_nT\Pi_n$ in the basis $e_1, \dots, e_n$ of its space.

*Part 2.* Let $S = A_1B_1$ and $T = A_2B_2$. Then $(I + S)(I + T) = I + U$ with
$$ U = S + T + ST = A_1B_1 + A_2B_2 + A_1 (B_1T) . $$
This is a sum of three products, so it is one product $\mathcal{A}\mathcal{B}$ with the factors $\mathcal{A} = (A_1, A_2, A_1)$ and $\mathcal{B} = (B_1, B_2, B_1T)$. Replace $A_i$ by $\Pi_nA_i$ and $B_i$ by $B_i\Pi_n$, also in $T$. All factors converge in the Hilbert-Schmidt norm. For each $n$ the operators have finite rank, and the rule is true for matrices. By part 1 all three determinants converge, and the rule holds in the limit.

*Part 3.* Let first $A$ and $B$ have finite rank. Let $V_1$ and $V_2$ be spaces of finite dimension that contain $\operatorname{ran} A$ and $\operatorname{ran} B$. Then $A : V_2 \to V_1$ and $B : V_1 \to V_2$ are matrices, and the claim is @lem:fdet-sylvester with $P = -A$ and $Q = B$. For the general case take $A_n = \Pi_nA$ and $B_n = B\Pi_n$ and use part 1 for $A_nB_n$ and for $B_nA_n$.

*Part 4* is part 3 of @thm:fdet-regularized, since $e^{\operatorname{tr} T} \ne 0$.

*Part 5.* First we need the determinant near $I$. Let $X$ be a Hilbert-Schmidt operator with $\eta = \lVert X \rVert_{\mathrm{HS}} \le \frac12$, and let $f(z) = \det_2(I + zX)$. For $X$ of finite rank $f(0) = 1$ and $f'(0) = 0$, since $f(z) = \det(I + zX)e^{-z\operatorname{tr}X}$. By @thm:cif-weierstrass this remains true for all $X$. By part 1 of @thm:fdet-regularized $|f(z)| \le e^{1/2}$ for $|z| \le \frac1\eta$. So Cauchy's estimates bound the coefficient of $z^n$ by $e^{1/2}\eta^n$, and
$$ |\det\nolimits_2(I + X) - 1| \le e^{1/2} \sum_{n \ge 2} \eta^n \le 2 e^{1/2} \eta^2 . $$ {#eq:fdet-near-one}

Now fix $t$ and write $A = A(t)$, $B = B(t)$, $T = AB$, and $T_h = T(t + h)$. We have
$$ \frac{T_h - T}{h} = \frac{A(t + h) - A}{h} \, B(t + h) + A \, \frac{B(t + h) - B}{h} . $$ {#eq:fdet-difference-quotient}
All factors converge in the Hilbert-Schmidt norm, so this converges to $T' = A'B + AB'$. Let $I + T$ be invertible with the inverse $Q$. Then $I + T_h = (I + T)(I + X_h)$ with $X_h = Q(T_h - T)$. By part 2
$$ \frac{\det(I + T_h)}{\det(I + T)} = \det(I + X_h) = \det\nolimits_2(I + X_h) \, e^{\operatorname{tr} X_h} . $$
By @eq:fdet-difference-quotient $\lVert X_h \rVert_{\mathrm{HS}} \le C|h|$ for small $h$, so $\det_2(I + X_h) = 1 + O(h^2)$ by @eq:fdet-near-one. The bound for the trace in @prop:fdet-trace and @eq:fdet-difference-quotient give $\frac1h \operatorname{tr} X_h \to \operatorname{tr} (QT')$. Hence the quotient is $1 + h \operatorname{tr}(QT') + o(h)$, and this is @eq:fdet-log-derivative.
:::

## Three determinants

For a kernel $k$ on $[a, b]$ and its operator $K$ we now have three functions of $\lambda$.

| Function | What it needs | Zeros |
| --- | --- | --- |
| $D(\lambda)$ | a continuous kernel with its values $k(x, x)$ | the characteristic values, with multiplicity |
| $\det_2(I - \lambda K)$ | a kernel in $L^2$ | the characteristic values |
| $\det(I - \lambda K)$ | $K$ is a product of two Hilbert-Schmidt operators | the characteristic values |

If all three exist, then
$$ \det\nolimits_2(I - \lambda K) = D(\lambda) \, e^{\lambda \int_a^b k(x, x) \, dx} = \det(I - \lambda K) \, e^{\lambda \operatorname{tr} K} . $$ {#eq:fdet-three}
So $D(\lambda) = \det(I - \lambda K)$ for all $\lambda$ exactly when $\operatorname{tr} K = \int_a^b k(x, x) \, dx$. Here is a proof for the case $k(x, y) = \int_a^b a(x, z) \, b(z, y) \, dz$ with continuous kernels $a$ and $b$. The norm $\lVert B \rVert_{\mathrm{HS}}^2 = \iint |b|^2$ belongs to the inner product $\sum_n \langle A^*e_n, Be_n \rangle = \iint a(y, x) \, b(x, y) \, dx \, dy$, since a norm determines its inner product. So $\operatorname{tr} AB = \int_a^b k(y, y) \, dy$. The equation $\operatorname{tr} K = \int_a^b k(x, x) \, dx$ is true for each continuous kernel of a trace class operator [@bornemann2010, Section 2]. We state this without a proof.

::: example ex:fdet-factors (One kernel, two factors)
Let $M$ be the operator on $L^2[0, 1]$ with the kernel 1 for $y \le x$ and 0 for $y > x$. It is a Hilbert-Schmidt operator, and so is $M^{\mathsf T}$. The kernel of $MM^{\mathsf T}$ is $\int_0^1 \mathbf{1}_{z \le x} \mathbf{1}_{z \le y} \, dz = \min(x, y)$, and the kernel of $M^{\mathsf T}M$ is $1 - \max(x, y)$. By part 3 of @thm:fdet-trace-class-determinant the two kernels have the same determinant $\det(I - \lambda MM^{\mathsf T}) = \det(I - \lambda M^{\mathsf T}M)$. The trace of $MM^{\mathsf T}$ is $\iint \mathbf{1}_{z \le x} \, dz \, dx = \frac12$, which is also $\int_0^1 x \, dx$. So this determinant is $D(\lambda) = \cos\sqrt\lambda$ from @ex:fdet-min-kernel.

Now take $A(t) = -tM$ and $B = M^{\mathsf T}$. By @eq:fdet-log-derivative the derivative of $\log \cos \sqrt t$ is $- \operatorname{tr} \big( (I - tK)^{-1} K \big)$ with $K = MM^{\mathsf T}$. At $t = 0$ both sides are $-\frac12$.
:::

::: pitfall pit:fdet-commutator (The trace of $AB - BA$)
The rule $\operatorname{tr} AB = \operatorname{tr} BA$ needs two Hilbert-Schmidt operators, or one trace class operator and one bounded operator. It is not enough that $AB - BA$ has finite rank. On $\ell^2$ let $S(x_1, x_2, \dots) = (0, x_1, x_2, \dots)$. Then $S^*S - SS^*$ is the projection onto the first coordinate, and its trace is 1 and not 0.
:::

::: check chk:fdet-trace-class
1. Let $T = AB$ be a product of two Hilbert-Schmidt operators and $C$ bounded. Show that $\operatorname{tr} CT = \operatorname{tr} TC$.
2. Let $T$ be the diagonal operator $(x_n) \mapsto (t_n x_n)$ on $\ell^2$ with $\sum_n |t_n| < \infty$. Show that $\det(I + T) = \prod_n (1 + t_n)$.
3. Let $I + T$ be invertible. Show that $(I + T)^{-1} = I + S$ with a trace class operator $S$, and find $\det(I + S)$.
:::
