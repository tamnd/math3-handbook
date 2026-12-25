---
title: "Itô's formula"
---

The product rule handles $x^2$, $x^3$ and every polynomial, one factor at a time. A function in $C^2$ is a limit of polynomials together with its first and second derivatives, on each compact set, and the formula passes to the limit. The approximation comes first. We write $\lvert x \rvert$ for the Euclidean norm, and $\operatorname{dist}(x, F)$ for the distance from a point $x$ to a closed set $F$.

::: lemma lem:itof-approx (Polynomials approximate with two derivatives)
Let $U \subseteq \mathbb{R}^m$ be open, $f \in C^2(U)$, $K \subset U$ compact and $\varepsilon > 0$. There is a polynomial $p$ in $m$ variables with $\lvert p - f \rvert < \varepsilon$, $\lvert \partial_i p - \partial_i f \rvert < \varepsilon$ and $\lvert \partial_{ij} p - \partial_{ij} f \rvert < \varepsilon$ on $K$ for all $i$ and $j$. The same holds on $U = \mathbb{R} \times V$, with $V \subseteq \mathbb{R}^d$ open, for $f \in C^{1,2}(\mathbb{R} \times V)$ and the derivatives $\partial_t f$, $\partial_i f$ and $\partial_{ij} f$, where $\partial_i$ acts on the last $d$ variables.
:::

::: proof
First a cutoff. The function $\psi(u) = 6u^5 - 15u^4 + 10u^3$ on $[0, 1]$, with $\psi = 0$ for $u < 0$ and $\psi = 1$ for $u > 1$, is in $C^2(\mathbb{R})$, since $\psi'$ and $\psi''$ vanish at $0$ and at $1$. For a cube $Q$ with the centre $c$ and the half side $r$, let $\chi_Q(x) = \prod_i \psi(2 - \lvert x_i - c_i \rvert / r)$. This function is in $C^2$, equals $1$ on $Q$, and vanishes outside the cube $2Q$ with the same centre and the half side $2r$. Cover $K$ by finitely many open cubes $Q_1, \dots, Q_N$ with $2\overline{Q}_l \subset U$, and put $\chi = 1 - \prod_l (1 - \chi_{Q_l})$. Then $g = \chi f$, set to $0$ outside $U$, is in $C^2(\mathbb{R}^m)$ with compact support, and $g = f$ on a neighbourhood of $K$. Replace $g$ by $g_c(x) = g(cx)$ with $c \ge 1$ so large that $g_c$ vanishes outside $[-\frac12, \frac12]^m$ and $K/c \subset [-\frac14, \frac14]^m$. If a polynomial $p$ approximates $g_c$ with its derivatives up to order $2$ within $\varepsilon$ on $K/c$, then $p(x/c)$ approximates $g$ within $\varepsilon$ on $K$. Indeed, a derivative of order $k$ of $p(x/c) - g(x)$ is $c^{-k}$ times the same derivative of $p - g_c$ at $x/c$. And $p(x/c)$ is a polynomial. So we may assume that $g$ vanishes outside $[-\frac12, \frac12]^m$ and that $K \subset [-\frac14, \frac14]^m$.

Let $Q_n(s) = c_n (1 - s^2)^n$ be the Landau kernel of @eq:sw-landau, here as a polynomial on all of $\mathbb{R}$, and $L_n(z) = \prod_{i=1}^m Q_n(z_i)$. Then
$$ p_n(x) = \int_{\mathbb{R}^m} g(y) \, L_n(x - y) \, dy $$
is a polynomial in $x$: expand $L_n(x - y)$ in powers of the $x_i$. Differentiate under the integral and integrate by parts in $y$; the boundary terms vanish because $g$ has compact support. This gives $\partial^\alpha p_n(x) = \int \partial^\alpha g(y) \, L_n(x - y) \, dy$ for each derivative $\partial^\alpha$ of order at most $2$ that $g$ has.

Let $h$ be one of these continuous functions $\partial^\alpha g$, all of which vanish outside $[-\frac12, \frac12]^m$. For $x \in [-\frac14, \frac14]^m$ put $z = x - y$. Then $h(x - z) = 0$ unless $z \in [-1, 1]^m$, where $L_n \ge 0$ with $\int_{[-1, 1]^m} L_n = 1$ by @lem:sw-landau-kernel (1). So
$$ \lvert \partial^\alpha p_n(x) - h(x) \rvert \le \int_{[-1, 1]^m} \lvert h(x - z) - h(x) \rvert \, L_n(z) \, dz . $$
Given $\eta > 0$, choose $\delta \in (0, 1)$ with $\lvert h(u) - h(v) \rvert < \eta$ whenever all coordinates of $u - v$ are less than $\delta$ in size; $h$ is uniformly continuous. On the part where all $\lvert z_i \rvert < \delta$, the integrand is at most $\eta L_n(z)$. On the rest some $\lvert z_i \rvert \ge \delta$, and @lem:sw-landau-kernel (3) bounds $Q_n(z_i)$ by $\sqrt n \, (1 - \delta^2)^n$, so this part contributes at most $2 \lVert h \rVert_\infty \cdot m \cdot 2 \sqrt n \, (1 - \delta^2)^n$, which tends to $0$. Hence $\partial^\alpha p_n \to \partial^\alpha g$ uniformly on $[-\frac14, \frac14]^m \supseteq K$, where $\partial^\alpha g = \partial^\alpha f$. In the case $C^{1,2}$ the same argument runs with the derivatives $\partial_t$, $\partial_i$ and $\partial_{ij}$ only.
:::

::: theorem thm:itof-ito (Itô's formula)
Let $U \subseteq \mathbb{R}^d$ be open, $f \in C^2(U)$, and let $X = (X^1, \dots, X^d)$ be continuous semimartingales such that every path of $X$ stays in $U$. Then, almost surely, for all $t \ge 0$,
$$ f(X_t) = f(X_0) + \sum_{i=1}^d \int_0^t \partial_i f(X_s) \, dX^i_s + \frac12 \sum_{i, j = 1}^d \int_0^t \partial_{ij} f(X_s) \, d\langle X^i, X^j \rangle_s . $$ {#eq:itof-ito}
In particular $f(X)$ is a continuous semimartingale, with the martingale part $\sum_i \int \partial_i f(X) \, dM^i$, where $M^i$ is the martingale part of $X^i$.
:::

::: proof
The last integrals are Stieltjes integrals path by path against the processes $\langle X^i, X^j \rangle$ of finite variation. Let $\mathcal{A}$ be the set of $f \in C^2(\mathbb{R}^d)$ for which @eq:itof-ito holds for every $X$. It is a vector space, and it contains the constants and the coordinates $x_i$, for which @eq:itof-ito reads $X^i_t = X^i_0 + \int_0^t dX^i$.

*Step 1: $\mathcal{A}$ is closed under products.* Let $f, g \in \mathcal{A}$, and put $F = f(X)$ and $G = g(X)$. By @eq:itof-ito, $F$ and $G$ are semimartingales with the martingale parts $\sum_i \int \partial_i f(X) \, dM^i$ and $\sum_j \int \partial_j g(X) \, dM^j$, so by @prop:itoi-stopping (2) in its local form,
$$ \langle F, G \rangle_t = \sum_{i, j} \int_0^t \partial_i f(X_s) \, \partial_j g(X_s) \, d\langle X^i, X^j \rangle_s . $$
By the associativity of the integral (@eq:itoi-associativity, applied to both parts of @def:itoi-semimartingale-integral), $\int F \, dG = \sum_j \int f \partial_j g(X) \, dX^j + \frac12 \sum_{i, j} \int f \partial_{ij} g(X) \, d\langle X^i, X^j \rangle$, and the same with $f$ and $g$ exchanged. Put these into @thm:itof-product for $FG$. Since $\partial_i (fg) = f \partial_i g + g \partial_i f$ and
$$ \partial_{ij}(fg) = f \partial_{ij} g + g \partial_{ij} f + \partial_i f \, \partial_j g + \partial_j f \, \partial_i g , $$
and since $\langle X^i, X^j \rangle$ is symmetric in $i$ and $j$, the covariation $\langle F, G \rangle$ is exactly half the sum of the last two terms against $d\langle X^i, X^j \rangle$. So $fg \in \mathcal{A}$, and by induction on the degree every polynomial is in $\mathcal{A}$.

*Step 2: the limit.* Let $K_k = \{ x : \lvert x \rvert \le k, \ \operatorname{dist}(x, U^c) \ge 1/k \}$; these are compact subsets of $U$, and every compact subset of $U$ lies in one of them. By @lem:itof-approx choose polynomials $p_k$ with $p_k$, $\partial_i p_k$ and $\partial_{ij} p_k$ within $1/k$ of $f$, $\partial_i f$ and $\partial_{ij} f$ on $K_k$. Then all three converge uniformly on each $K_m$, so the numbers $\varphi(m) = \sup_k \sup_{K_m} \sum_{i, j} (\lvert \partial_i p_k \rvert + \lvert \partial_{ij} p_k \rvert)$ are finite and increase with $m$. Extend $\varphi$ to $[1, \infty)$ by $\varphi(r) = \varphi(\lceil r \rceil)$, and let $\bar\varphi(r) = \int_r^{r + 1} \varphi(u) \, du$, a continuous increasing function with $\bar\varphi \ge \varphi$.

Fix $t$. On $[0, t]$ each path of $X$ is a compact subset of $U$, so it lies in some $K_m$, and $p_k(X_s) \to f(X_s)$, and the same for the derivatives, uniformly in $s \le t$. Let $\lambda_s = 1 + \sup_{r \le s} \max(\lvert X_r \rvert, 1/\operatorname{dist}(X_r, U^c))$, a continuous adapted process (with $1/\operatorname{dist} = 0$ if $U = \mathbb{R}^d$), so that $X_r \in K_{\lceil \lambda_s \rceil}$ for $r \le s$. Then $\lvert \partial_i p_k(X_s) \rvert \le \bar\varphi(\lambda_s)$ for all $k$, a continuous adapted bound. By Step 1,
$$ p_k(X_t) = p_k(X_0) + \sum_i \int_0^t \partial_i p_k(X_s) \, dX^i_s + \frac12 \sum_{i, j} \int_0^t \partial_{ij} p_k(X_s) \, d\langle X^i, X^j \rangle_s . $$
As $k \to \infty$, the left side tends to $f(X_t)$. The stochastic integrals tend to $\int_0^t \partial_i f(X) \, dX^i$ in probability by @thm:itoi-dominated. The Stieltjes integrals converge for every path, since the integrands converge uniformly on $[0, t]$ and $\langle X^i, X^j \rangle$ has finite variation there. So @eq:itof-ito holds almost surely for each $t$, and by continuity for all $t$ at once. The martingale part is read off from @def:itoi-semimartingale-integral.
:::

In dimension one, with $U = \mathbb{R}$, the formula is
$$ f(X_t) = f(X_0) + \int_0^t f'(X_s) \, dX_s + \frac12 \int_0^t f''(X_s) \, d\langle X \rangle_s , $$
and for $X = B$ it is @eq:itof-one. Both are **Itô's formula**, also called the Itô formula or Itô's lemma. In differentials, $df(X) = \sum_i \partial_i f(X) \, dX^i + \frac12 \sum_{i, j} \partial_{ij} f(X) \, dX^i \, dX^j$: expand to second order and compute the products of the differentials by the rules $dX^i \, dX^j = d\langle X^i, X^j \rangle$, $dA \, dX = 0$ for $A$ of finite variation, and $dt \, dt = 0$. For a Brownian motion in $\mathbb{R}^d$ the components have $\langle B^i \rangle_t = t$ and $\langle B^i, B^j \rangle = 0$ for $i \ne j$ (@ex:qvs-correlated), which gives the table of @fig:itof-table:
$$ dB^i \, dB^j = \delta_{ij} \, dt , \qquad dB^i \, dt = 0 , \qquad dt \, dt = 0 , $$
and the formula
$$ f(B_t) = f(B_0) + \int_0^t \nabla f(B_s) \cdot dB_s + \frac12 \int_0^t \Delta f(B_s) \, ds , $$ {#eq:itof-brownian}
where $\int \nabla f(B) \cdot dB = \sum_i \int \partial_i f(B) \, dB^i$.

::: figure fig:itof-table {fig=p6-itof-table width=0.62}
The products of the increments over a step of length $h$. $\Delta B^i \, \Delta B^i$ is of the order $h$ and adds up to the elapsed time. The product $\Delta B^i \, \Delta B^j$ for $i \ne j$ is of the order $h$ but has the mean $0$ and adds up to $0$. The product $\Delta B \, h$ is of the order $h^{3/2}$ and $h^2$ of the order $h^2$, so their sums vanish in the limit.
:::

::: example ex:itof-powers (Powers and the squared distance)
1. For $f(x) = x^n$ with $n \ge 2$,
$$ B_t^n = B_0^n + n \int_0^t B_s^{n - 1} \, dB_s + \frac{n(n - 1)}{2} \int_0^t B_s^{n - 2} \, ds . $$ {#eq:itof-powers}
For $n = 2$ this is @eq:itoi-square. For $n = 3$, $B_t^3 - 3 \int_0^t B_s \, ds = 3 \int_0^t B_s^2 \, dB_s$ is a local martingale.
2. For $B$ in $\mathbb{R}^d$ and $f(x) = \lvert x \rvert^2$, $\partial_i f = 2x_i$ and $\Delta f = 2d$, so
$$ \lvert B_t \rvert^2 = \lvert B_0 \rvert^2 + 2 \sum_i \int_0^t B^i_s \, dB^i_s + d \, t . $$
The squared distance grows on average by $d$ per unit of time, the sum of the $d$ variances.
:::

The formula also gives covariations. Since the martingale part of $f(X)$ is $\sum_i \int \partial_i f(X) \, dM^i$, @prop:itoi-stopping (2) gives, for every continuous semimartingale $Y$,
$$ \langle f(X), Y \rangle_t = \sum_i \int_0^t \partial_i f(X_s) \, d\langle X^i, Y \rangle_s . $$ {#eq:itof-covariation}
This settles the promise of Section 2.7 about the Stratonovich integral. Let $f \in C^3(\mathbb{R})$ and let $Y$ be a continuous semimartingale. By @thm:itof-ito, $f'(Y)$ is a semimartingale, and by @eq:itof-covariation, $\langle f'(Y), Y \rangle = \int f''(Y) \, d\langle Y \rangle$. Then @eq:itoi-stratonovich and the formula for $f$ give
$$ \int_0^t f'(Y_s) \circ dY_s = \int_0^t f'(Y_s) \, dY_s + \frac12 \int_0^t f''(Y_s) \, d\langle Y \rangle_s = f(Y_t) - f(Y_0) . $$ {#eq:itof-stratonovich-chain}
The Stratonovich integral obeys the chain rule of ordinary calculus. With $Y = B$ and $f = F \in C^3$ this identifies the limit $F(B_t) - F(0)$ of the integrals $\int_0^t F'(B^n) \, dB^n$ along the polygons $B^n$ of Section 2.7 as $\int_0^t F'(B) \circ dB$. In the same way $\langle \sigma(X), B \rangle = \int \sigma'(X) \, d\langle X, B \rangle$ for $\sigma \in C^2$, which is the conversion of Section 2.7 from the Stratonovich to the Itô form.

::: check chk:itof-formula
1. Compute $d \cos(B_t)$, and find the process of finite variation that makes $\cos(B_t) + \frac12 \int_0^t \cos(B_s) \, ds$ a local martingale.
2. For $B$ in $\mathbb{R}^2$, compute $d(B^1_t B^2_t)$ by @thm:itof-ito with $f(x) = x_1 x_2$, and compare with @thm:itof-product.
:::
