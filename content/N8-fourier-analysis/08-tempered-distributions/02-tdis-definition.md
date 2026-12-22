---
title: The space of tempered distributions
---

A functional on $\mathcal{S}(\mathbb{R}^n)$ is useful only if small changes of the test function change its value little. The Schwartz seminorms $\lVert \varphi \rVert_{\alpha, \beta} = \sup |x^\alpha \partial^\beta \varphi|$ of @eq:ftr-seminorm say what a small change is. For an integer $N \ge 0$ we collect finitely many of them in
$$ q_N(\varphi) = \sum_{|\alpha| \le N, \, |\beta| \le N} \lVert \varphi \rVert_{\alpha, \beta} . $$ {#eq:tdis-qn}
Then $q_0 \le q_1 \le q_2 \le \cdots$, and $\varphi_k \to \varphi$ in $\mathcal{S}(\mathbb{R}^n)$ exactly when $q_N(\varphi_k - \varphi) \to 0$ for each $N$. Since $(1 + |x|^2)^m$ is a sum of multiples of the monomials $x^{2\alpha}$ with $|\alpha| \le m$, there are constants $C_m$ with
$$ (1 + |x|^2)^m \, |\partial^\beta \varphi(x)| \le C_m \, q_N(\varphi) , \qquad N \ge \max(2m, |\beta|) . $$ {#eq:tdis-weight}

## The definition

Both functionals of Section 8.1 have a bound by one $q_N$. For the delta, $|\varphi(0)| \le \sup |\varphi| = q_0(\varphi)$. For the constant $1$ on $\mathbb{R}$, @eq:tdis-weight with $m = 1$ gives $\big| \int \varphi \big| \le C_1 q_2(\varphi) \int \frac{dx}{1 + x^2} = \pi C_1 q_2(\varphi)$.

::: definition def:tdis-tempered (Tempered distribution)
A **tempered distribution** on $\mathbb{R}^n$ is a linear functional $T : \mathcal{S}(\mathbb{R}^n) \to \mathbb{C}$ for which there are a constant $C$ and an integer $N \ge 0$ with
$$ |T(\varphi)| \le C \, q_N(\varphi) \qquad \text{for all } \varphi \in \mathcal{S}(\mathbb{R}^n) . $$ {#eq:tdis-bound}
The tempered distributions on $\mathbb{R}^n$ form the vector space $\mathcal{S}'(\mathbb{R}^n)$.
:::

The bound is the same as continuity: a linear functional $T$ on $\mathcal{S}(\mathbb{R}^n)$ is tempered exactly when $\varphi_k \to \varphi$ in $\mathcal{S}(\mathbb{R}^n)$ implies $T(\varphi_k) \to T(\varphi)$. If @eq:tdis-bound holds, then $|T(\varphi_k) - T(\varphi)| \le C q_N(\varphi_k - \varphi) \to 0$. If it fails for every pair $C = N = k$, there are $\varphi_k$ with $|T(\varphi_k)| > k \, q_k(\varphi_k)$. Then $q_k(\varphi_k) > 0$, and $\theta_k = \varphi_k / (k \, q_k(\varphi_k))$ has $q_N(\theta_k) \le \frac1k$ for $k \ge N$. So $\theta_k \to 0$, while $|T(\theta_k)| > 1$.

## Tempered distributions are distributions

A distribution on $\mathbb{R}^n$, in the sense of N7 Chapter 12, is a linear functional $u$ on $C_c^\infty(\mathbb{R}^n)$ with a bound on each compact set $K$. For the $\varphi$ with support in $K$, $|u(\varphi)|$ is at most a constant times a norm $p_m(\varphi) = \max_{|\beta| \le m} \sup |\partial^\beta \varphi|$. Here the constant and $m$ may depend on $K$. For a tempered distribution they may not, and the polynomial weights limit the growth.

::: lemma lem:tdis-dense (Test functions are dense)
Let $\chi \in C_c^\infty(\mathbb{R}^n)$ with $\chi = 1$ on the unit ball, and let $\varphi \in \mathcal{S}(\mathbb{R}^n)$. Then $\varphi_R(x) = \chi(x/R) \, \varphi(x)$ tends to $\varphi$ in $\mathcal{S}(\mathbb{R}^n)$ as $R \to \infty$.
:::

::: proof
Let $R \ge 1$. By the Leibniz rule, $\partial^\beta (\varphi_R - \varphi)$ is $(\chi(x/R) - 1) \, \partial^\beta \varphi$ plus a finite sum of terms $c \, R^{-|\gamma|} (\partial^\gamma \chi)(x/R) \, \partial^{\beta - \gamma} \varphi$ with $0 \ne \gamma \le \beta$. All these terms vanish for $|x| < R$, and their first factors are bounded by a constant. For $|x| \ge R$ we have $1 \le |x|^2 / R^2$. So $|x^\alpha \partial^\beta (\varphi_R - \varphi)(x)|$ is at most $\frac{C}{R^2} \sum_{\gamma \le \beta} |x|^2 |x^\alpha \, \partial^{\gamma} \varphi(x)|$, which is at most $\frac{C'}{R^2} \, q_N(\varphi)$ with $N = |\alpha| + |\beta| + 2$.
:::

Let $T$ be tempered with the bound @eq:tdis-bound, and let $K$ lie in the ball of radius $R \ge 1$. For $\varphi \in C_c^\infty(\mathbb{R}^n)$ with support in $K$, $|x^\alpha \partial^\beta \varphi| \le R^N p_N(\varphi)$ when $|\alpha|, |\beta| \le N$. So $|T(\varphi)| \le C' R^N p_N(\varphi)$, and the restriction of $T$ to $C_c^\infty(\mathbb{R}^n)$ is a distribution. The restriction loses nothing: if $T_1 = T_2$ on $C_c^\infty(\mathbb{R}^n)$, then $T_1(\varphi) = \lim T_1(\varphi_R) = \lim T_2(\varphi_R) = T_2(\varphi)$ for each $\varphi \in \mathcal{S}(\mathbb{R}^n)$, by @lem:tdis-dense. So $\mathcal{S}'(\mathbb{R}^n)$ is a subspace of the space $\mathcal{D}'(\mathbb{R}^n)$ of all distributions, the smaller class that N7 announced. The test functions are included the other way: $C_c^\infty(\mathbb{R}^n) \subset \mathcal{S}(\mathbb{R}^n)$. More test functions mean fewer functionals (@fig:tdis-classes).

::: figure fig:tdis-classes {fig=n8-tdis-classes width=0.9}
Left: the test functions $C_c^\infty$ lie inside the Schwartz space $\mathcal{S}$, which contains the Gaussian $e^{-\pi x^2}$. Right: the functionals are nested the other way. Every tempered distribution is a distribution, and $e^x$ is a distribution that is not tempered.
:::

## Examples

A measurable function $g$ with $g \varphi$ integrable for each $\varphi \in \mathcal{S}(\mathbb{R}^n)$ gives the functional
$$ T_g(\varphi) = \int_{\mathbb{R}^n} g(x) \, \varphi(x) \, dx . $$ {#eq:tdis-function}

::: proposition prop:tdis-examples (Functions, measures and the principal value)
The following are tempered distributions.

1. $T_g$, for a measurable $g$ such that $(1 + |x|^2)^{-m} g$ is integrable for some $m$. This includes every $g \in L^p(\mathbb{R}^n)$, $1 \le p \le \infty$. If $T_{g_1} = T_{g_2}$, then $g_1 = g_2$ almost everywhere.
2. $\mu(\varphi) = \int \varphi \, d\mu$, for a Borel measure $\mu \ge 0$ with $\int (1 + |x|^2)^{-m} \, d\mu < \infty$ for some $m$. This includes every finite measure, and the delta $\delta_a(\varphi) = \varphi(a)$ at a point $a$.
3. On $\mathbb{R}$, the principal value $\operatorname{pv} \frac1x$, which maps $\varphi$ to $\lim_{\varepsilon \to 0} \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x} \, dx = \int_0^\infty \frac{\varphi(x) - \varphi(-x)}{x} \, dx$.
:::

::: proof
**Parts 1 and 2.** By @eq:tdis-weight with $\beta = 0$, $\int |g \varphi| \le C_m \, q_{2m}(\varphi) \int (1 + |x|^2)^{-m} |g| \, dx$. The bound for $\mu$ is the same, with $d\mu$ in place of $|g| \, dx$. If $g \in L^p$, take $2m > n$. Then $(1 + |x|^2)^{-m}$ is bounded and integrable, by polar coordinates (@thm:cvar-polar), so it lies in $L^{p'}$, and Hölder's inequality (@thm:lsp-holder) applies.

Let $T_{g_1} = T_{g_2}$ and $g = g_1 - g_2$. Then $g$ is integrable on each ball, and $\int g \varphi = 0$ for each $\varphi \in C_c^\infty(\mathbb{R}^n)$. For $\chi$ as in @lem:tdis-dense, the integrable function $f = \chi(\cdot/R) \, g$ satisfies $\int f(y) \, \rho_\varepsilon(x - y) \, dy = 0$ for all $x$ and each mollifier $\rho_\varepsilon$ (@def:lsp-mollifier). These convolutions tend to $f$ in $L^1$ by @prop:lsp-mollify. So $f = 0$ almost everywhere, and $g = 0$ almost everywhere on the ball of radius $R$, for each $R$.

**Part 3.** The two integrals over $x \ge \varepsilon$ and $x \le -\varepsilon$ add up to $\int_\varepsilon^\infty \frac{\varphi(x) - \varphi(-x)}{x} \, dx$. By the mean value theorem, applied to the real and imaginary parts, the integrand is at most $4 \sup |\varphi'|$ in absolute value. For $x \ge 1$ it is at most $\frac{2}{x^2} \sup |y \varphi(y)|$. So the limit exists, and its absolute value is at most $4 \sup |\varphi'| + 2 \sup |y \varphi(y)| \le 4 q_1(\varphi)$.
:::

By part 1 we may write $g$ for $T_g$, and we do so from now on. The function $\frac1x$ itself is not integrable near $0$, so it does not define a functional by @eq:tdis-function. The principal value takes its place.

::: definition def:tdis-temperate-growth (Temperate growth)
A **function of temperate growth** on $\mathbb{R}^n$ is a function $g : \mathbb{R}^n \to \mathbb{C}$ with derivatives of all orders such that for each multi-index $\beta$ there are $C$ and $m$ with
$$ |\partial^\beta g(x)| \le C \, (1 + |x|^2)^m \qquad \text{for all } x . $$ {#eq:tdis-temperate}
:::

The numbers $C$ and $m$ may depend on $\beta$. Polynomials are of temperate growth, and so are $e^{2\pi i a \cdot x}$ and $(1 + |x|^2)^{s/2}$ for real $s$. So is $e^{i\pi |x|^2}$, although its derivatives of order $k$ grow like $|x|^k$. The function $\sin(e^x)$ on $\mathbb{R}$ is smooth and bounded, but its derivative $e^x \cos(e^x)$ is not bounded by a polynomial. So it is not of temperate growth. Each function of temperate growth is a tempered distribution, by part 1 of @prop:tdis-examples.

## A distribution that is not tempered

The function $e^x$ is integrable on bounded intervals, so $u(\varphi) = \int e^x \varphi(x) \, dx$ is a distribution on $\mathbb{R}$. We show that no tempered distribution agrees with $u$ on $C_c^\infty(\mathbb{R})$. It is not enough that $\int e^x \varphi$ diverges for some $\varphi \in \mathcal{S}(\mathbb{R})$: a tempered extension of $u$ need not be given by that integral. We need test functions in $C_c^\infty(\mathbb{R})$ that break every bound @eq:tdis-bound.

Let $\psi \in C_c^\infty(\mathbb{R})$ with $\psi \ge 0$, $\psi \ne 0$ and support in $[0, 1]$, and let $\varphi_k(x) = e^{-k/2} \psi(x - k)$ for $k = 1, 2, \dots$. On the support $|x| \le k + 1$, so $q_N(\varphi_k) \le C_N e^{-k/2} (k + 1)^N \to 0$ for each $N$. So $\varphi_k \to 0$ in $\mathcal{S}(\mathbb{R})$. But
$$ u(\varphi_k) = e^{-k/2} \int e^x \psi(x - k) \, dx = e^{k/2} \int_0^1 e^x \psi(x) \, dx \to \infty . $$ {#eq:tdis-not-tempered}
A tempered $T$ with $T = u$ on $C_c^\infty(\mathbb{R})$ would have $T(\varphi_k) \to 0$. @fig:tdis-not-tempered shows the case $\psi(x) = e^{4 - 1/(x(1 - x))}$ on $(0, 1)$, with $\int_0^1 e^x \psi = 0.6389$. The values $u(\varphi_k)$ for $k = 2, 4, 6, 8$ are $1.7367$, $4.7207$, $12.8323$ and $34.8818$.

::: figure fig:tdis-not-tempered {fig=n8-tdis-not-tempered width=0.95}
Left: the test functions $\varphi_k(x) = e^{-k/2} \psi(x - k)$ for $k = 0, \dots, 4$, with heights $e^{-k/2}$. Right: the products $e^x \varphi_k(x)$, whose areas $u(\varphi_k)$ grow like $e^{k/2}$. The test functions tend to $0$ in $\mathcal{S}(\mathbb{R})$, and the values of $e^x$ on them do not.
:::

Large values are not the only reason to fail, and size can be hidden by oscillation. @exr:tdis-not-tempered shows that $e^x \cos(e^x)$ is tempered, although it is as large as $e^x$ at many points.

::: check chk:tdis-definition
1. Find $C$ and $N$ in @eq:tdis-bound for $T(\varphi) = \varphi'(2)$ on $\mathbb{R}$.
2. Is $\log |x|$ a tempered distribution on $\mathbb{R}$?
3. Is $e^{-x}$, $x \in \mathbb{R}$, of temperate growth? Is $e^{ix^3}$?
:::
