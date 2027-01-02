---
title: Divided differences and the Loewner matrix
---

To test if $f$ keeps the order, we move from $A$ to $B$ along the segment $A + t(B - A)$ and watch the derivative of $f(A + t(B - A))$. This section computes that derivative. It is a Schur product, with a matrix of divided differences of $f$ as one factor. So Loewner's first test follows from the Schur product theorem of Chapter 7. At the end we compute second derivatives in the same way and find a test for convexity.

Throughout this section $J$ is an open interval.

## Divided differences

::: definition def:mmon-divided (Divided differences) {lean="none: Mathlib has the slope function dslope, but not the divided differences of two or three points in this form"}
Let $f : J \to \mathbb{R}$ have a continuous derivative. For $a, b \in J$ the first divided difference is
$$ f[a, b] = \frac{f(a) - f(b)}{a - b} \quad (a \ne b), \qquad f[a, a] = f'(a) . $$
Let $f$ also have a continuous second derivative. For $a, b, c \in J$ the second divided difference with the center $b$ is
$$ f[a, b, c] = \frac{f[a, b] - f[c, b]}{a - c} \quad (a \ne c), \qquad f[a, b, a] = \frac{d}{dx}f[x, b]\Big|_{x = a} . $$
:::

The center $b$ stays fixed in both cases. The next lemma shows that the derivative in the second case exists. For a polynomial, $f[a, b, c]$ turns out to be symmetric in all three points, but for general $f$ we need only the symmetry $f[a, b, c] = f[c, b, a]$, which is clear from the definition.

::: lemma lem:mmon-divided (Rules for divided differences) {lean="none: Mathlib has no divided differences of three points with a center"}
Let $f : J \to \mathbb{R}$ have a continuous derivative.

1. For all $a, b \in J$, $f[a, b] = f[b, a] = \int_0^1 f'(b + s(a - b)) \, ds$. The function $(a, b) \mapsto f[a, b]$ is continuous on $J \times J$.
2. Let $f$ have a continuous second derivative. Then $f[a, b, a]$ exists for all $a, b \in J$, and
$$ f[a, b, a] = \frac{f'(a)(a - b) - f(a) + f(b)}{(a - b)^2} \quad (a \ne b), \qquad f[a, a, a] = \tfrac12 f''(a) . $$
3. For $f(t) = t^m$ with $m \ge 0$ and all $a, b, c \in J$,
$$ f[a, b] = \sum_{p + q = m - 1} a^pb^q , \qquad f[a, b, c] = \sum_{p + q + r = m - 2} a^pb^qc^r , $$
where $p, q, r$ run over the integers at least $0$, and an empty sum is $0$. So for a polynomial $f$, the number $f[a, b, c]$ is a polynomial in $a, b, c$ that does not change when we permute the three points.
4. Let $f$ have a continuous second derivative, and let $a, b, c$ be distinct points of $[\alpha, \beta] \subseteq J$. Then $f[a, b, c] = \tfrac12 f''(\xi)$ for some $\xi \in [\alpha, \beta]$. If $q$ is a polynomial, then $\lvert q[a, b, c] \rvert \le \tfrac12\max_{[\alpha, \beta]}\lvert q'' \rvert$ for all $a, b, c \in [\alpha, \beta]$.
5. Let $f$ and $f_k$ have continuous second derivatives, and let $f_k(t) \to f(t)$, $f_k'(t) \to f'(t)$ and $f_k''(t) \to f''(t)$ for each $t \in J$. Then $f_k[a, b, c] \to f[a, b, c]$ for all $a, b, c \in J$.
:::

::: proof
Part 1. For $a \ne b$, the function $G(s) = f(b + s(a - b))$ has the continuous derivative $(a - b)f'(b + s(a - b))$. By @thm:ftc-second, $f(a) - f(b) = G(1) - G(0) = (a - b)\int_0^1 f'(b + s(a - b)) \, ds$. For $a = b$ the integral is $f'(a)$. The symmetry is clear for $a \ne b$. For the continuity, fix a closed interval $[\alpha, \beta] \subseteq J$. The function $f'$ is uniformly continuous on it. So for $\varepsilon > 0$ there is $\delta > 0$ such that $\lvert f'(x) - f'(y) \rvert < \varepsilon$ for $x, y \in [\alpha, \beta]$ with $\lvert x - y \rvert < \delta$. If $\lvert a - a' \rvert < \delta$ and $\lvert b - b' \rvert < \delta$, all in $[\alpha, \beta]$, then the two integrands differ by less than $\varepsilon$ at each $s$, since $\lvert (b + s(a - b)) - (b' + s(a' - b')) \rvert \le (1 - s)\lvert b - b' \rvert + s\lvert a - a' \rvert < \delta$. So $\lvert f[a, b] - f[a', b'] \rvert \le \varepsilon$.

Part 2. Let $a \ne b$. Near $x = a$ the function $x \mapsto f[x, b] = (f(x) - f(b))/(x - b)$ is a quotient of differentiable functions, and the quotient rule gives the formula. Let $a = b$, and put $g(x) = f[x, a]$. Then $g(a) = f'(a)$, and for $x \ne a$
$$ \frac{g(x) - g(a)}{x - a} = \frac{f(x) - f(a) - f'(a)(x - a)}{(x - a)^2} . $$
By @thm:taylor-peano with $n = 2$, the numerator is $\tfrac12 f''(a)(x - a)^2 + o((x - a)^2)$. So the quotient tends to $\tfrac12 f''(a)$.

Part 3. For $a \ne b$ the first formula is the identity $a^m - b^m = (a - b)\sum_{p + q = m - 1} a^pb^q$. For $a = b$ the sum has $m$ terms $a^{m - 1}$, and $f'(a) = ma^{m - 1}$. For the second formula let $a \ne c$. Then
$$ \frac{f[a, b] - f[c, b]}{a - c} = \sum_{p + q = m - 1} b^q\,\frac{a^p - c^p}{a - c} = \sum_{p + q = m - 1} b^q \sum_{i + j = p - 1} a^ic^j = \sum_{i + q + j = m - 2} a^ib^qc^j . $$
For $a = c$ we differentiate $f[x, b] = \sum_{p + q = m - 1} x^pb^q$ at $x = a$ and get $\sum_{p + q = m - 1} pa^{p - 1}b^q$. This agrees with the formula, since the pairs $(i, j)$ with $i + j = p - 1$ are $p$ in number and each gives $a^ia^j = a^{p - 1}$. Both sides are linear in $f$, so the formulas extend to polynomials. The last sum does not change when we permute $a$, $b$ and $c$.

Part 4. Put $d = f[a, b, c]$ and $P(x) = f(b) + f[a, b](x - b) + d(x - a)(x - b)$. Then $P(b) = f(b)$ and $P(a) = f(b) + f[a, b](a - b) = f(a)$. Since $(c - a)d = f[c, b] - f[a, b]$,
$$ P(c) = f(b) + f[a, b](c - b) + (c - b)\bigl(f[c, b] - f[a, b]\bigr) = f(b) + (c - b)f[c, b] = f(c) . $$
So $g = f - P$ vanishes at the three distinct points $a$, $b$ and $c$. By @thm:rolle, $g'$ vanishes at two distinct points between them, and $g''$ vanishes at a point $\xi$ between these. So $f''(\xi) = P''(\xi) = 2d$.

For a polynomial $q$, the bound holds at all distinct triples. By part 3, $q[a, b, c]$ is a polynomial in $a$, $b$ and $c$, so it is continuous. Each point of $[\alpha, \beta]^3$ is a limit of distinct triples in $[\alpha, \beta]^3$, and the bound passes to the limit.

Part 5. If $a \ne b$, then $f_k[a, b] \to f[a, b]$ since $f_k(a) \to f(a)$ and $f_k(b) \to f(b)$. If $a = b$, this is $f_k'(a) \to f'(a)$. So $f_k[a, b, c] \to f[a, b, c]$ when $a \ne c$. When $a = c \ne b$ or $a = b = c$ we use the formulas of part 2, which contain only values of $f$, $f'$ and $f''$.
:::

## The derivative of a matrix function

The next identity compares the eigenvectors of two matrices. It holds for all $A, B \in H_n(J)$. Let $Au_i = \lambda_iu_i$ and $Bv_j = \mu_jv_j$. Then $u_i^*f(B)v_j = f(\mu_j)u_i^*v_j$ and $u_i^*f(A)v_j = f(\lambda_i)u_i^*v_j$, and in the same way $u_i^*(B - A)v_j = (\mu_j - \lambda_i)u_i^*v_j$. So
$$ u_i^*\bigl(f(B) - f(A)\bigr)v_j = f[\mu_j, \lambda_i]\,u_i^*(B - A)v_j . $$ {#eq:mmon-two-bases}
If $\mu_j = \lambda_i$, both sides are $0$, since then $u_i^*(B - A)v_j = 0$.

::: theorem thm:mmon-daleckii-krein (Daleckii-Krein formula) {lean="none: Mathlib has the continuous functional calculus, but not the derivative of a matrix function"}
Let $f : J \to \mathbb{R}$ have a continuous derivative, and let $A \in H_n(J)$. Let $\alpha_1, \dots, \alpha_r$ be the distinct eigenvalues of $A$, and let $P_k$ be the orthogonal projection onto the eigenspace of $\alpha_k$. Then for every $H \in H_n$
$$ \lim_{t \to 0} \frac{f(A + tH) - f(A)}{t} = \sum_{k, l = 1}^r f[\alpha_k, \alpha_l]\,P_kHP_l . $$ {#eq:mmon-daleckii-krein}
If $A = U\operatorname{diag}(\lambda_1, \dots, \lambda_n)U^*$ with a unitary $U$, the limit is $U\bigl(L \circ (U^*HU)\bigr)U^*$, where $L = [f[\lambda_i, \lambda_j]]$.
:::

::: proof
Call the right side of @eq:mmon-daleckii-krein $Z$. By @cor:man-weyl, each eigenvalue of $A + tH$ lies within $\lvert t \rvert\lVert H \rVert$ of an eigenvalue of $A$. Since $J$ is open, $A + tH \in H_n(J)$ when $\lvert t \rvert$ is small. For the limit we choose a unitary $U$ with $A = U\operatorname{diag}(\lambda_1, \dots, \lambda_n)U^*$ and $\lambda_1 \ge \dots \ge \lambda_n$. Let $u_1, \dots, u_n$ be its columns, so that $Au_i = \lambda_iu_i$.

Let $t_m \to 0$ with $t_m \ne 0$, put $B_m = A + t_mH$ and $X_m = (f(B_m) - f(A))/t_m$. Choose a unitary $V_m$ whose columns $v_1^{(m)}, \dots, v_n^{(m)}$ are eigenvectors of $B_m$ with the eigenvalues $\lambda_1(B_m) \ge \dots \ge \lambda_n(B_m)$. By @cor:man-weyl, $\lambda_j(B_m) \to \lambda_j$ for each $j$. By @eq:mmon-two-bases,
$$ u_i^*X_mv_j^{(m)} = f[\lambda_j(B_m), \lambda_i]\,u_i^*Hv_j^{(m)} . $$
The entries of $V_m$ have modulus at most $1$. By @thm:bolzano-weierstrass, applied to the real and imaginary parts of the entries one after the other, a subsequence of $(V_m)$ converges to a matrix $W$. It is unitary, since $V_m^*V_m = I$. Its columns $w_j$ satisfy $Aw_j = \lambda_jw_j$, as the limit of $B_mv_j^{(m)} = \lambda_j(B_m)v_j^{(m)}$. Along the subsequence, part 1 of @lem:mmon-divided gives
$$ U^*X_mV_m \to N , \qquad N_{ij} = f[\lambda_j, \lambda_i]\,u_i^*Hw_j . $$
So $X_m \to Y = UNW^*$ along the subsequence, and $u_i^*Yw_j = f[\lambda_i, \lambda_j]\,u_i^*Hw_j$.

Now compare $Y$ with $Z$. If $\lambda_i = \alpha_k$, then $P_ku_i = u_i$ and $P_{k'}u_i = 0$ for $k' \ne k$. In the same way $P_lw_j = w_j$ for $\lambda_j = \alpha_l$ and $P_{l'}w_j = 0$ for $l' \ne l$. So $u_i^*Zw_j = f[\lambda_i, \lambda_j]\,u_i^*Hw_j = u_i^*Yw_j$ for all $i$ and $j$. Both $(u_i)$ and $(w_j)$ are bases, so $Y = Z$.

So every sequence $t_m \to 0$ has a subsequence along which $X_m \to Z$. If the limit @eq:mmon-daleckii-krein failed, there would be an $\varepsilon > 0$ and a sequence $t_m \to 0$ with $\lVert X_m - Z \rVert \ge \varepsilon$ for all $m$. No subsequence of it could converge to $Z$. This proves @eq:mmon-daleckii-krein. For the last claim, let now $U$ be any unitary matrix as in the theorem, with the columns $u_i$. The same computation with $w_j$ replaced by $u_j$ gives $u_i^*Zu_j = f[\lambda_i, \lambda_j]\,u_i^*Hu_j$, which is the entry $(i, j)$ of $L \circ (U^*HU)$.
:::

::: definition def:mmon-derivative (Derivative of a matrix function) {lean="none: Mathlib has no derivative of matrix functions in this form"}
Let $f : J \to \mathbb{R}$ have a continuous derivative, and let $A \in H_n(J)$. The **derivative of the matrix function** $f$ at $A$ is the linear map $H \mapsto Df(A)[H]$ on $H_n$ given by the limit @eq:mmon-daleckii-krein.
:::

We call @eq:mmon-daleckii-krein the **Daleckii-Krein formula**, after Ju. L. Daleckii and S. G. Krein. The map is linear in $H$, since the right side of @eq:mmon-daleckii-krein is. The formula shows also that $Df(A)[H]$ is Hermitian, since $f[\alpha_k, \alpha_l] = f[\alpha_l, \alpha_k]$ is real.

::: example ex:mmon-derivative-examples (The square and the inverse)
For $f(t) = t^2$ we have $f[a, b] = a + b$. So $L = [\lambda_i + \lambda_j]$, and the entry $(i, j)$ of $L \circ (U^*HU)$ is $\lambda_ig_{ij} + g_{ij}\lambda_j$, where $G = U^*HU$. This is the entry of $\Lambda G + G\Lambda$ with $\Lambda = \operatorname{diag}(\lambda_i)$. So $Df(A)[H] = AH + HA$. The direct computation $(A + tH)^2 = A^2 + t(AH + HA) + t^2H^2$ gives the same result.

For $f(t) = 1/t$ on $(0, \infty)$ we have $f[a, b] = (1/a - 1/b)/(a - b) = -1/(ab)$, also for $a = b$. The entry $(i, j)$ of $L \circ G$ is $-\lambda_i^{-1}g_{ij}\lambda_j^{-1}$, so $Df(A)[H] = -A^{-1}HA^{-1}$. Directly, $(A + tH)^{-1} - A^{-1} = -(A + tH)^{-1}(tH)A^{-1}$, and we divide by $t$ and let $t \to 0$.
:::

## The Loewner matrix

::: definition def:mmon-loewner-matrix (Loewner matrix) {lean="none: Mathlib has no Loewner matrices"}
Let $f : J \to \mathbb{R}$ have a continuous derivative, and let $\lambda_1, \dots, \lambda_n \in J$, not necessarily distinct. The **Loewner matrix** of $f$ at these points is the real symmetric matrix
$$ L_f(\lambda_1, \dots, \lambda_n) = \bigl[f[\lambda_i, \lambda_j]\bigr]_{i, j = 1}^n . $$
:::

::: theorem thm:mmon-loewner-matrix (Loewner's test) {lean="none: Mathlib has no Loewner matrices"}
Let $f : J \to \mathbb{R}$ have a continuous derivative, and let $n \ge 1$. Then $f$ is monotone of order $n$ on $J$ if and only if $L_f(\lambda_1, \dots, \lambda_n) \succeq 0$ for all $\lambda_1, \dots, \lambda_n \in J$.
:::

::: proof
Let $f$ be monotone of order $n$, and let $\lambda_1, \dots, \lambda_n \in J$. Put $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ and let $E$ be the matrix with all entries $1$. It is positive semidefinite, since $x^*Ex = \lvert x_1 + \dots + x_n \rvert^2$. For small $t > 0$ we have $\Lambda + tE \in H_n(J)$ and $\Lambda \preceq \Lambda + tE$. So $(f(\Lambda + tE) - f(\Lambda))/t \succeq 0$. As $t \to 0$, @thm:mmon-daleckii-krein with $U = I$ gives the limit $L \circ E = L$. Limits of positive semidefinite matrices are positive semidefinite (@prop:psdm-cone), so $L \succeq 0$.

Conversely, let all Loewner matrices of size $n$ be positive semidefinite, and let $A \preceq B$ in $H_n(J)$. Put $H = B - A \succeq 0$ and $A_t = A + tH$. For $0 \le t \le 1$ the matrix $A_t$ lies in $H_n(J)$, since this set is convex. Fix $x \in \mathbb{C}^n$ and put $\psi(t) = x^*f(A_t)x$. By @thm:mmon-daleckii-krein at the point $A_t$, the function $\psi$ is differentiable on $[0, 1]$, with
$$ \psi'(t) = x^*Df(A_t)[H]x = y^*\bigl(L_t \circ (U_t^*HU_t)\bigr)y , \qquad y = U_t^*x , $$
where $A_t = U_t\operatorname{diag}(\lambda_i(A_t))U_t^*$ and $L_t$ is the Loewner matrix at the eigenvalues of $A_t$. Both $L_t$ and $U_t^*HU_t$ are positive semidefinite, so their Schur product is positive semidefinite by @thm:psdm-schur-product. So $\psi'(t) \ge 0$. By @thm:mean-value, $\psi(1) - \psi(0) = \psi'(\xi) \ge 0$ for some $\xi$. Thus $x^*f(B)x \ge x^*f(A)x$ for every $x$, that is, $f(A) \preceq f(B)$.
:::

For $n = 2$ the test reads as follows. A real symmetric $2 \times 2$ matrix is positive semidefinite if and only if its diagonal entries and its determinant are at least $0$.

::: corollary cor:mmon-order-two (Monotone of order 2) {lean="none: Mathlib has no Loewner matrices"}
Let $f : J \to \mathbb{R}$ have a continuous derivative.

1. The function $f$ is monotone of order $2$ on $J$ if and only if $f' \ge 0$ and $f'(x)f'(y) \ge f[x, y]^2$ for all $x, y \in J$.
2. If $f$ is monotone of order $2$ on $J$ and $f'(x_0) = 0$ for some $x_0 \in J$, then $f$ is constant on $J$.
:::

::: proof
Part 1 is @thm:mmon-loewner-matrix with $n = 2$, since $\det L_f(x, y) = f'(x)f'(y) - f[x, y]^2$. For part 2, take $x = x_0$ in part 1. Then $0 \ge f[x_0, y]^2$, so $f(y) = f(x_0)$ for every $y \ne x_0$.
:::

::: example ex:mmon-loewner-examples (Three Loewner matrices)
1. The square root on $(0, \infty)$. For $a \ne b$, $f[a, b] = (\sqrt a - \sqrt b)/(a - b) = 1/(\sqrt a + \sqrt b)$, and $f'(a) = 1/(2\sqrt a)$ fits the same formula. So $L_f(\lambda_1, \dots, \lambda_n) = [1/(x_i + x_j)]$ with $x_i = \sqrt{\lambda_i}$. If the $\lambda_i$ are distinct, this is positive definite by part 2 of @prop:psdm-cauchy. If some of them agree, let $y_1, \dots, y_m$ be the distinct values of the $x_i$, and let $P$ be the $m \times n$ matrix with $p_{ki} = 1$ when $x_i = y_k$ and $0$ otherwise. Then $L_f = P^{\mathsf T}[1/(y_k + y_l)]P$, which is positive semidefinite by part 2 of @lem:psdm-basics. So @thm:mmon-loewner-matrix proves a second time that $\sqrt t$ is operator monotone on $(0, \infty)$.
2. The square. For $f(t) = t^2$ we get $L_f(1, 2) = \begin{pmatrix} 2 & 3 \\ 3 & 4 \end{pmatrix}$, with the determinant $-1$. In general $\det L_f(x, y) = 4xy - (x + y)^2 = -(x - y)^2 < 0$ for $x \ne y$. So $t^2$ is not monotone of order $2$ on any open interval.
3. The tangent on $(-\pi/2, \pi/2)$. The addition formula gives $\tan x - \tan y = \sin(x - y)/(\cos x\cos y)$. So
$$ \tan[x, y] = \frac{1}{\cos x}\,\sigma(x - y)\,\frac{1}{\cos y} , \qquad \sigma(u) = \frac{\sin u}{u} = \int_0^1 \cos(su) \, ds , $$
with $\sigma(0) = 1$, and this holds also for $x = y$, since $\tan'(x) = 1/\cos^2 x$. The addition formula $\cos(s(x - y)) = \cos sx\cos sy + \sin sx\sin sy$ gives, for $z \in \mathbb{C}^n$ and points $x_1, \dots, x_n$,
$$ \sum_{i, j} \bar z_i\,\sigma(x_i - x_j)\,z_j = \int_0^1 \Bigl(\Bigl\lvert \sum_i z_i\cos sx_i \Bigr\rvert^2 + \Bigl\lvert \sum_i z_i\sin sx_i \Bigr\rvert^2\Bigr) ds \ge 0 . $$
So $[\sigma(x_i - x_j)] \succeq 0$. With $D = \operatorname{diag}(1/\cos x_i)$ we get $L_{\tan} = D[\sigma(x_i - x_j)]D \succeq 0$. Thus $\tan$ is operator monotone on $(-\pi/2, \pi/2)$, although it is convex on $(0, \pi/2)$.
:::

The tangent shows that an operator monotone function on a bounded interval need not be concave. This is different on $(0, \infty)$, as Section 8.4 shows.

## Second derivatives and convexity

The same method gives a test for convexity. We need it only in one direction, and only for the proof in Section 8.6. The test goes back to F. Kraus in 1936 [@hansen2013, Section 1.1], and we follow the proof of Hansen [@hansen2013, Theorem 3.5] with a different choice of the matrices.

::: proposition prop:mmon-kraus (Kraus's test) {lean="none: Mathlib has no divided differences of three points"}
Let $h : J \to \mathbb{R}$ have a continuous second derivative, and let $h$ be convex of order $n + 1$ on $J$. Then for all $\lambda_1, \dots, \lambda_n, u \in J$
$$ \bigl[h[\lambda_i, u, \lambda_j]\bigr]_{i, j = 1}^n \succeq 0 . $$
:::

::: proof
Put $N = n + 1$. We fix a diagonal $\Lambda \in H_N(J)$ and $H \in H_N$, and compute the second derivative of $r \mapsto h(\Lambda + rH)$ at $r = 0$. We do it for polynomials first and then pass to $h$ by approximation. At the end we choose $\Lambda$ and $H$.

Step 1: a formula for polynomials. Let $D = \operatorname{diag}(d_1, \dots, d_N)$ and $G \in M_N$. For $q(t) = t^m$, the coefficient of $t^2$ in $(D + tG)^m$ is $\sum_{a + b + c = m - 2} D^aGD^bGD^c$. Its entry $(i, j)$ is
$$ \sum_{k = 1}^N \sum_{a + b + c = m - 2} d_i^a\,g_{ik}\,d_k^b\,g_{kj}\,d_j^c = \sum_{k = 1}^N q[d_i, d_k, d_j]\,g_{ik}g_{kj} , $$
by part 3 of @lem:mmon-divided. Both sides are linear in $q$, so for every polynomial $q$ the coefficient of $t^2$ in $q(D + tG)$ is the matrix
$$ Q_q(D, G) = \Bigl[\sum_{k = 1}^N q[d_i, d_k, d_j]\,g_{ik}g_{kj}\Bigr]_{i, j = 1}^N . $$ {#eq:mmon-kraus-coefficient}

Step 2: a bound. By @cor:man-weyl we can choose $r_0 > 0$ and a closed interval $[\alpha, \beta] \subseteq J$ that contains all eigenvalues of $A_r = \Lambda + rH$ for $\lvert r \rvert \le r_0$. For a polynomial $q$ put $\varphi_q(r) = q(A_r)$. Its entries are polynomials in $r$. Fix $r$, and write $A_r = VDV^*$ with $V$ unitary and $D$ diagonal. Then $\varphi_q(r + t) = Vq(D + tG)V^*$ with $G = V^*HV$. The coefficient of $t^2$ in a polynomial in $t$ is half its second derivative at $t = 0$. So by Step 1,
$$ \varphi_q''(r) = 2V\,Q_q(D, G)\,V^* . $$
The entries of $G$ have modulus at most $\lVert G \rVert = \lVert H \rVert$, and those of $V$ at most $1$. By part 4 of @lem:mmon-divided, each entry of $Q_q(D, G)$ has modulus at most $\tfrac12 N\max_{[\alpha, \beta]}\lvert q'' \rvert\,\lVert H \rVert^2$. So each entry of $\varphi_q''(r)$ has modulus at most
$$ c_q = N^3\max_{[\alpha, \beta]}\lvert q'' \rvert\,\lVert H \rVert^2 , \qquad \lvert r \rvert \le r_0 . $$

Step 3: passage to $h$. By @thm:weierstrass-approximation there are polynomials $g_k$ with $g_k \to h''$ uniformly on $[\alpha, \beta]$. Put
$$ p_k(t) = h(\alpha) + h'(\alpha)(t - \alpha) + \int_\alpha^t \int_\alpha^u g_k(v) \, dv \, du . $$
Then $p_k'' = g_k$. By @thm:ftc-second, $h'(t) = h'(\alpha) + \int_\alpha^t h''$ and $h(t) = h(\alpha) + \int_\alpha^t h'$. So $p_k' \to h'$ and $p_k \to h$ uniformly on $[\alpha, \beta]$. Put $\psi_k = \varphi_{p_k}$ and $\varphi_h(r) = h(A_r)$. We apply @thm:uniform-limit-derivative to each entry, with its real and imaginary parts, on $[-r_0, r_0]$.

1. By Step 2 applied to $q = p_k - p_l$, each entry of $\psi_k'' - \psi_l''$ has modulus at most $N^3\max\lvert g_k - g_l \rvert\,\lVert H \rVert^2$. So $(\psi_k'')$ converges uniformly to a continuous function $\Phi_2$.
2. By @thm:mmon-daleckii-krein at $A_0 = \Lambda$, $\psi_k'(0) = L_{p_k} \circ H$, and this tends to $L_h \circ H$. So $(\psi_k')$ converges uniformly to a function $\Phi_1$ with $\Phi_1' = \Phi_2$.
3. For each $r$, $\psi_k(r) = Vp_k(D)V^* \to Vh(D)V^* = \varphi_h(r)$. So $\varphi_h$ is differentiable with $\varphi_h' = \Phi_1$, and $\varphi_h'' = \Phi_2$ is continuous.

At $r = 0$ we have $V = I$ and $D = \Lambda$, so $\psi_k''(0) = 2Q_{p_k}(\Lambda, H)$. The functions $p_k$, $p_k'$ and $p_k''$ tend to $h$, $h'$ and $h''$ at each point, so part 5 of @lem:mmon-divided gives $Q_{p_k}(\Lambda, H) \to Q_h(\Lambda, H)$, where $Q_h$ is defined by @eq:mmon-kraus-coefficient with $h$ in place of $q$. Thus $\varphi_h''(0) = 2Q_h(\Lambda, H)$.

Step 4: convexity. The matrix $\Lambda$ is the midpoint of $A_r$ and $A_{-r}$. Convexity of order $N$ with $s = \tfrac12$ gives $h(A_r) + h(A_{-r}) - 2h(\Lambda) \succeq 0$ for $\lvert r \rvert \le r_0$. Fix $x \in \mathbb{C}^N$ and put $\chi(r) = x^*\varphi_h(r)x$, a real function with a continuous second derivative. By @thm:taylor-peano,
$$ 0 \le \chi(r) + \chi(-r) - 2\chi(0) = \chi''(0)r^2 + o(r^2) . $$
Divide by $r^2$ and let $r \to 0$: $\chi''(0) = 2x^*Q_h(\Lambda, H)x \ge 0$. The matrix $\varphi_h''(0)$ is Hermitian as a limit of Hermitian matrices. So $Q_h(\Lambda, H) \succeq 0$.

Step 5: the choice. Let $\Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n, u)$ and
$$ H = \begin{pmatrix} 0 & e \\ e^* & 0 \end{pmatrix} , \qquad e = (1, \dots, 1)^{\mathsf T} \in \mathbb{C}^n . $$
For $i, j \le n$ the product $h_{ik}h_{kj}$ is $0$ unless $k = N$, and $h_{iN}h_{Nj} = 1$. So the entry $(i, j)$ of $Q_h(\Lambda, H)$ is $h[\lambda_i, u, \lambda_j]$. The upper left block of size $n$ of a positive semidefinite matrix is positive semidefinite (@lem:psdm-basics).
:::

::: example ex:mmon-kraus-examples (Kraus matrices of three functions)
For $h(t) = t^2$, part 3 of @lem:mmon-divided gives $h[x, u, y] = 1$. The matrix with all entries $1$ is positive semidefinite, which agrees with part 4 of @prop:mmon-examples.

For $h(t) = 1/t$ on $(0, \infty)$, the first differences are $h[x, u] = -1/(xu)$. So $h[x, u, y] = \bigl(-1/(xu) + 1/(yu)\bigr)/(x - y) = 1/(xuy)$, also for $x = y$ by continuity. The matrix $[1/(\lambda_iu\lambda_j)] = u^{-1}ww^{\mathsf T}$ with $w = (1/\lambda_i)$ is positive semidefinite, which agrees with part 5 of @prop:mmon-examples.

For $h(t) = t^3$ we get $h[x, u, y] = x + u + y$. At two points $x \ne y$ the matrix $\begin{pmatrix} 2x + u & x + y + u \\ x + y + u & 2y + u \end{pmatrix}$ has the determinant $-(x - y)^2 < 0$. So $t^3$ is not convex of order $3$ on any open interval, although it is convex on $(0, \infty)$. @exr:mmon-cube-not-convex finds a pair of $2 \times 2$ matrices.
:::

::: check chk:mmon-derivatives
1. Compute $L_f(1, 4, 9)$ for $f(t) = \sqrt t$, and check that its upper left $2 \times 2$ block has a positive determinant.
2. Use @cor:mmon-order-two to show that $f(t) = t^3$ is not monotone of order $2$ on $(-1, 1)$.
3. Compute $Df(A)[H]$ for $f(t) = t^3$ from the formula of @thm:mmon-daleckii-krein, and compare it with the expansion of $(A + tH)^3$.
:::
