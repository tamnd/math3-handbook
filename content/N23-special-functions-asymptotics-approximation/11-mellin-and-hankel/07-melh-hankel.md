---
title: The Hankel transform
---

## A transform with a Bessel function

By @thm:bsfn-radial-fourier the Fourier transform of a function of $|x|$ in $\mathbb{R}^d$ is an integral over $(0, \infty)$ with the kernel $J_{d/2-1}$. We now study this kernel for every order $\nu > -1$, without a dimension behind it.

::: definition def:melh-hankel (Hankel transform) {lean="none: Mathlib has the Bessel functions as Complex.besselJ but no Hankel transform"}
Let $\nu > -1$ be real, and let $f \colon (0, \infty) \to \mathbb{C}$ be continuous with compact support in $(0, \infty)$. The **Hankel transform** of order $\nu$ of $f$ is
$$ \mathcal{H}_\nu f(y) = \int_0^\infty f(x) \, J_\nu(xy) \, x \, dx \qquad (y > 0) . $$ {#eq:melh-hankel}
:::

We use the same formula for other functions if the integral converges absolutely. The natural space is $L^2((0, \infty), x \, dx)$ with $\langle f, g \rangle = \int_0^\infty \overline{f(x)} \, g(x) \, x \, dx$. For $\nu = \frac d2 - 1$ the factor $x$ is what is left of the volume in $\mathbb{R}^d$. Some books take the kernel $\sqrt{xy} \, J_\nu(xy)$ and the measure $dx$ instead, which is the same operator for the function $\sqrt x \, f(x)$.

We need a bound for all $\nu > -1$: there is a $C_\nu$ with
$$ |J_\nu(x)| \le C_\nu \, x^\nu (1 + x^2) \qquad (x > 0) . $$ {#eq:melh-bessel-bound}
For $\nu > -\frac12$ even $|J_\nu(x)| \le C_\nu x^\nu$ holds, because the cosine in Poisson's integral @eq:bsfn-poisson is at most 1. For $-1 < \nu \le -\frac12$ the recurrence @eq:frob-bessel-three-term gives $J_\nu(x) = \frac{2(\nu + 1)}{x} J_{\nu+1}(x) - J_{\nu+2}(x)$. The orders on the right are positive, and the bound follows.

## The transform is unitary

For $n \ge 0$ let $L_n^{(\nu)}$ be the polynomial of Laguerre (@def:opol-classical) and
$$ \phi_n(x) = x^\nu e^{-x^2/2} L_n^{(\nu)}(x^2) \qquad (x > 0) . $$ {#eq:melh-eigenfunctions}

::: theorem thm:melh-hankel-plancherel (Plancherel's theorem for the Hankel transform) {lean="none: Mathlib has no Hankel transform"}
Let $\nu > -1$ be real.

1. The functions $\phi_n$, $n \ge 0$, are an orthogonal basis of $L^2((0, \infty), x \, dx)$. The integral @eq:melh-hankel converges absolutely for them, and $\mathcal{H}_\nu \phi_n = (-1)^n \phi_n$.
2. $\mathcal{H}_\nu$ extends in exactly one way from the continuous functions with compact support in $(0, \infty)$ to a bounded operator on $L^2((0, \infty), x \, dx)$. This operator is unitary and is its own inverse. In particular
$$ \int_0^\infty |\mathcal{H}_\nu f(y)|^2 \, y \, dy = \int_0^\infty |f(x)|^2 \, x \, dx . $$ {#eq:melh-hankel-plancherel}
3. For $f \in L^2((0, \infty), x \, dx)$ the functions $y \mapsto \int_{1/N}^N f(x) J_\nu(xy) \, x \, dx$ tend to $\mathcal{H}_\nu f$ in this space. If the integral @eq:melh-hankel converges absolutely for almost every $y$, then it is $\mathcal{H}_\nu f(y)$ for almost every $y$.
:::

The proof has four steps.

1. We compute $\mathcal{H}_\nu$ on the space $V_n$ of the functions $x^\nu e^{-x^2/2} q(x^2)$ with a polynomial $q$ of degree at most $n$. It maps $V_n$ into itself.
2. $\mathcal{H}_\nu$ is symmetric. Since $\phi_n \in V_n$ is orthogonal to $V_{n-1}$, it must be an eigenfunction.
3. The $\phi_n$ are complete, by the theorem on polynomials in Chapter 8. So there is a unitary operator $U$ with $U \phi_n = (-1)^n \phi_n$.
4. For continuous $f$ with compact support $U f$ is the integral @eq:melh-hankel. This is not automatic, since $U$ is defined by a series in $L^2$.

::: proof
*Step 1.* Let $\psi_m(x) = x^{\nu + 2m} e^{-x^2/2}$ for an integer $m \ge 0$, so $V_n$ is spanned by $\psi_0, \dots, \psi_n$. We insert the series of $J_\nu(xy)$ (@def:frob-bessel) and integrate term by term. With $w = \frac{x^2}{2}$ we have $\int_0^\infty x^{2\nu + 2m + 2k + 1} e^{-x^2/2} \, dx = 2^{\nu + m + k} \, \Gamma(\nu + m + k + 1)$. With $z = \frac{y^2}{2}$ this gives
$$ \mathcal{H}_\nu \psi_m(y) = \sum_{k=0}^\infty \frac{(-1)^k (y/2)^{\nu + 2k}}{k! \, \Gamma(\nu + k + 1)} \, 2^{\nu + m + k} \, \Gamma(\nu + m + k + 1) = 2^m y^\nu \sum_{k=0}^\infty \frac{(-z)^k}{k!} \, (\nu + k + 1)_m . $$
The last series converges absolutely. So the sum of the integrals of the moduli is finite, and the exchange is allowed by @thm:fub-tonelli and @thm:fub-fubini. The Pochhammer symbol $(\nu + k + 1)_m$ is a polynomial in $k$ of degree $m$ with the leading coefficient 1. So it is $\sum_{j=0}^m b_j \, k (k - 1) \cdots (k - j + 1)$ with $b_m = 1$. Since $\sum_k \frac{(-z)^k}{k!} \, k (k-1) \cdots (k - j + 1) = (-z)^j e^{-z}$, we get
$$ \mathcal{H}_\nu \psi_m(y) = 2^m \, y^\nu e^{-y^2/2} \sum_{j=0}^m b_j \Big( {-\frac{y^2}{2}} \Big)^j . $$ {#eq:melh-hankel-gaussian}
This is in $V_m$, and its highest term is $(-1)^m y^{\nu + 2m} e^{-y^2/2}$. So $\mathcal{H}_\nu$ maps $V_n$ into $V_n$, and for each $f \in V_n$ we have $\mathcal{H}_\nu f - (-1)^n f \in V_{n-1}$, with $V_{-1} = \{0\}$.

*Step 2.* Let $g \in V_n$ for some $n$, and let $f$ be in some $V_m$ or continuous with compact support in $(0, \infty)$. Then
$$ \int_0^\infty \mathcal{H}_\nu f(y) \, g(y) \, y \, dy = \int_0^\infty f(x) \, \mathcal{H}_\nu g(x) \, x \, dx . $$ {#eq:melh-hankel-symmetric}
This is @thm:fub-fubini. Indeed $|f(x)|$ and $|g(x)|$ are at most $C x^\nu (1 + x)^L e^{-x^2/2}$ for some $C$ and $L$, and $1 + x^2 y^2 \le (1 + x^2)(1 + y^2)$. So by @eq:melh-bessel-bound, $|f(x) \, g(y) \, J_\nu(xy) \, xy|$ is at most a product of two functions of the form $C' x^{2\nu + 1} (1 + x)^{L+2} e^{-x^2/2}$, one in $x$ and one in $y$. They are integrable since $2\nu + 1 > -1$.

With $u = x^2$ the inner product of $\phi_n$ and $\psi_m$ is $\frac12 \int_0^\infty L_n^{(\nu)}(u) \, u^m \, u^\nu e^{-u} \, du$. This is 0 for $m < n$ by @def:opol-classical. So $\phi_n$ is orthogonal to $V_{n-1}$, and all $\phi_n$ are orthogonal to each other. Let $h = \mathcal{H}_\nu \phi_n - (-1)^n \phi_n$, which is in $V_{n-1}$. For real $g \in V_{n-1}$ also $\mathcal{H}_\nu g \in V_{n-1}$, so
$$ \langle h, g \rangle = \langle \phi_n, \mathcal{H}_\nu g \rangle - (-1)^n \langle \phi_n, g \rangle = 0 . $$
With $g = h$ we get $h = 0$.

*Step 3.* Let $f \in L^2((0, \infty), x \, dx)$ be orthogonal to all $\phi_n$, and so to all $\psi_m$. Let $F(u) = f(\sqrt u) \, u^{-\nu/2} e^{u/2}$ and $w(u) = u^\nu e^{-u}$ for $u > 0$, and $w = 0$ on $(-\infty, 0]$. Then $\int |F|^2 w \, du = 2 \int_0^\infty |f(x)|^2 x \, dx < \infty$, and $\int F(u) \, u^m \, w(u) \, du = 2 \int_0^\infty f(x) \, \psi_m(x) \, x \, dx = 0$ for all $m \ge 0$. By @thm:opol-complete the polynomials are dense in $L^2(w \, du)$, so $F = 0$ and $f = 0$ almost everywhere. Hence the functions $e_n = \phi_n / \lVert \phi_n \rVert$ are an orthonormal basis. We define $U f = \sum_n (-1)^n \langle e_n, f \rangle \, e_n$. By Parseval's identity (@thm:hilb-parseval), $U$ is unitary, and $U^2$ is the identity.

*Step 4.* Let $f$ be continuous with support in $[\alpha, \beta] \subset (0, \infty)$. By @eq:melh-bessel-bound, $|\mathcal{H}_\nu f(y)| \le C y^\nu (1 + y^2)$. Let $h = \mathcal{H}_\nu f - U f$. By @eq:melh-hankel-symmetric and step 2, for every $n$
$$ \int_0^\infty \mathcal{H}_\nu f \; \phi_n \, y \, dy = \int_0^\infty f \; \mathcal{H}_\nu \phi_n \, x \, dx = (-1)^n \int_0^\infty f \, \phi_n \, x \, dx = \int_0^\infty U f \; \phi_n \, y \, dy . $$
So $\int_0^\infty h(y) \, \psi_m(y) \, y \, dy = 0$ for all $m$. We do not know yet that $h$ is in $L^2(y \, dy)$. But $h(y) e^{-y^2/4}$ is, because $U f$ is in this space and $y^{2\nu + 1} (1 + y^2)^2 e^{-y^2/2}$ is integrable. Let $H(u) = h(\sqrt u) \, u^{-\nu/2}$ and $w_1(u) = u^\nu e^{-u/2}$. Then
$$ \int_0^\infty |H|^2 \, w_1 \, du = 2 \int_0^\infty |h(y)|^2 e^{-y^2/2} \, y \, dy < \infty , \qquad \int_0^\infty H(u) \, u^m \, w_1(u) \, du = 2 \int_0^\infty h \, \psi_m \, y \, dy = 0 . $$
Again by @thm:opol-complete, $H = 0$ almost everywhere. So $\mathcal{H}_\nu f = U f$ almost everywhere.

*The end.* This proves part 1. The continuous functions with compact support in $(0, \infty)$ are dense in $L^2((0, \infty), x \, dx)$. For $\sqrt x \, f(x)$ and the measure $dx$ this is @thm:lsp-dense and a cutoff near 0. So $U$ is the only bounded extension, and part 2 is proved.

For part 3 let $f$ first have its support in $[\frac1N, N]$. There are continuous $f_j$ with support in $[\frac{1}{2N}, 2N]$ and $f_j \to f$ in $L^2(x \, dx)$. For fixed $y$ the function $J_\nu(xy)$ is bounded on $[\frac{1}{2N}, 2N]$. So by the Cauchy-Schwarz inequality the integrals of $f_j(x) J_\nu(xy) x$ tend to the integral for $f$. They also tend to $U f$ in $L^2$, so the integral is $U f(y)$ for almost all $y$. For general $f$ the functions $f \cdot 1_{[1/N, N]}$ tend to $f$ in $L^2(x \, dx)$, and $U$ is continuous. If the integral for $f$ converges absolutely at $y$, it is the limit of the integrals over $[\frac1N, N]$. A sequence that converges in $L^2$ has a subsequence that converges almost everywhere to the same function. So the two limits agree.
:::

@fig:melh-eigen shows the first eigenfunctions for $\nu = 0$. The squares of the norms are $\int_0^\infty \phi_n(x)^2 \, x \, dx = \frac{\Gamma(n + \nu + 1)}{2 \, n!}$, by @prop:opol-norms.

::: figure fig:melh-eigen {fig=n23-melh-eigen width=0.85}
The eigenfunctions $\phi_n(x) = e^{-x^2/2} L_n(x^2)$ of $\mathcal{H}_0$ for $n = 0, 1, 2, 3$ and $0 \le x \le 5$. All have the value 1 at 0, and $\phi_n$ has $n$ zeros. The transform leaves $\phi_0$ and $\phi_2$ fixed (solid) and changes the sign of $\phi_1$ and $\phi_3$ (dashed).
:::

::: example ex:melh-indicator (The transform of a disc)
Let $\nu = 0$, and let $f = 1$ on $(0, 1]$ and $f = 0$ on $(1, \infty)$. The integral converges absolutely, and $(x J_1(x))' = x J_0(x)$ by @eq:frob-bessel-derivative. So
$$ \mathcal{H}_0 f(y) = \int_0^1 J_0(xy) \, x \, dx = \frac{1}{y^2} \int_0^y v \, J_0(v) \, dv = \frac{J_1(y)}{y} . $$ {#eq:melh-indicator}
From @eq:melh-hankel-plancherel we get $\int_0^\infty \frac{J_1(y)^2}{y} \, dy = \int_0^1 x \, dx = \frac12$, as in @exr:bsfn-ball. The function $\frac{J_1(y)}{y}$ decays like $y^{-3/2}$, so its own Hankel integral does not converge absolutely. Still $\mathcal{H}_0 \big( \frac{J_1(y)}{y} \big) = f$ in $L^2$. A function with a jump has a transform that decays slowly, as for the Fourier transform.
:::

## Radial functions

::: corollary cor:melh-radial (The Fourier transform of a radial function in $L^2$) {lean="none: Mathlib has no Hankel transform"}
Let $d \ge 2$ and $\nu = \frac d2 - 1$. Let $f \in L^2(\mathbb{R}^d)$ have the form $f(x) = F(|x|)$ with a Borel function $F$, and let $f_0(r) = r^\nu F(r)$. Then $f_0 \in L^2((0, \infty), r \, dr)$, and for almost every $\xi \in \mathbb{R}^d$
$$ \hat f(\xi) = 2\pi \, |\xi|^{-\nu} \, (\mathcal{H}_\nu f_0)(2\pi |\xi|) . $$ {#eq:melh-radial}
If $f$ is also in $L^1(\mathbb{R}^d)$, the integral for $\mathcal{H}_\nu f_0(y)$ converges absolutely for each $y > 0$.
:::

::: proof
Let $\omega_{d-1}$ be the area of the unit sphere. In polar coordinates $\int |f|^2 \, dx = \omega_{d-1} \int_0^\infty |F(r)|^2 r^{d-1} \, dr = \omega_{d-1} \int_0^\infty |f_0(r)|^2 \, r \, dr$, because $r^{d-1} = r^{2\nu} \cdot r$.

Let first $f \in L^1 \cap L^2$. Then @eq:bsfn-radial-fourier holds for $\xi \ne 0$ with an integral that converges absolutely. With $r^{d/2} F(r) = f_0(r) \, r$ and $1 - \frac d2 = -\nu$ its right side is $2\pi |\xi|^{-\nu} \int_0^\infty f_0(r) \, J_\nu(2\pi|\xi| r) \, r \, dr$. By part 3 of @thm:melh-hankel-plancherel this is the right side of @eq:melh-radial for almost all $\xi$.

For general $f$ let $f_N(x) = f(x)$ for $|x| \le N$ and 0 for $|x| > N$. This function is in $L^1 \cap L^2$, and $f_N \to f$ in $L^2$. So $\hat f_N \to \hat f$ in $L^2(\mathbb{R}^d)$ by @thm:plch-plancherel. The right sides converge too: by polar coordinates and @eq:melh-hankel-plancherel, the map $f_0 \mapsto 2\pi |\xi|^{-\nu} (\mathcal{H}_\nu f_0)(2\pi|\xi|)$ is $\sqrt{\omega_{d-1}}$ times an isometry of $L^2((0, \infty), r \, dr)$ into $L^2(\mathbb{R}^d)$. Hence the limits agree almost everywhere.
:::

For radial functions the inversion of the Fourier transform is therefore the statement $\mathcal{H}_\nu^2 = 1$. The factors $2\pi$ belong to the normalization $e^{-2\pi i x \cdot \xi}$, and $\mathcal{H}_\nu$ itself has none.

::: check chk:melh-hankel
1. For $\nu = \frac12$ and $\nu = -\frac12$ write $\mathcal{H}_\nu$ as an integral with a sine or a cosine. Use $J_{1/2}(x) = \sqrt{\frac{2}{\pi x}} \sin x$ and $J_{-1/2}(x) = \sqrt{\frac{2}{\pi x}} \cos x$.
2. Let $f_a(x) = f(ax)$ with $a > 0$. Express $\mathcal{H}_\nu f_a$ with $\mathcal{H}_\nu f$.
3. What is $\mathcal{H}_0$ of $e^{-x^2/2} (1 - x^2)$?
:::
