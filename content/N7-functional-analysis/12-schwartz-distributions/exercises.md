---
title: Exercises
---

::: exercise exr:lcvx-seminorm-examples {level=1}
Which of these are seminorms on $C^1[0, 1]$? Which seminorms are norms?

1. $|f(0)| + |f'(0)|$.
2. $\sup |f'|$.
3. $|f(0)|^2$.
4. $\big| \int_0^1 f(x) \, dx \big|$.
:::

::: exercise exr:lcvx-jump {level=1}
Let $a_1 < \dots < a_k$, with $a_0 = -\infty$ and $a_{k+1} = \infty$. Let $g$ be a function on $\mathbb{R}$ whose restriction to each open interval $(a_i, a_{i+1})$ extends to a $C^1$ function on its closure (a closed half-line at the two ends). Let $\{ g' \}$ be the pointwise derivative, defined for $x \ne a_i$. Show that
$$ g' = \{ g' \} + \sum_{i = 1}^k \big( g(a_i +) - g(a_i -) \big) \, \delta_{a_i} . $$
Compute the derivative of $g(x) = (x + 1) \, \mathbf{1}_{[0, 1]}(x)$.
:::

::: exercise exr:lcvx-max {level=1}
Compute the first, second and third derivatives of $\max(x, 0)$ on $\mathbb{R}$ as distributions.
:::

::: exercise exr:lcvx-delta-support {level=1}
1. Find the supports of $\delta_a$, of $\delta'$ and of $H$.
2. Show that $x \delta' = - \delta$. So a smooth function that vanishes on the support of $u$ need not give $a u = 0$.
:::

::: exercise exr:lcvx-pv-derivative {level=2}
Show that for each test function $\varphi$ on $\mathbb{R}$,
$$ \Big\langle \Big( \operatorname{pv} \frac1x \Big)' , \varphi \Big\rangle = - \lim_{\varepsilon \to 0} \Big( \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x^2} \, dx - \frac{2 \varphi(0)}{\varepsilon} \Big) = - \int_0^\infty \frac{\varphi(x) + \varphi(-x) - 2 \varphi(0)}{x^2} \, dx . $$
:::

::: exercise exr:lcvx-x-pv {level=2}
Show that $x \operatorname{pv} \frac1x = 1$. Show that $u = \operatorname{pv} \frac1x + c \, \delta$ also solves $x u = 1$, for each constant $c$.
:::

::: exercise exr:lcvx-delta-prime-order {level=2}
Show that $\delta'$ has order exactly $1$.
:::

::: exercise exr:lcvx-approx-identity {level=2}
1. Let $g \in L^1(\mathbb{R})$ with $\int g = 1$, and $g_\varepsilon(x) = g(x/\varepsilon)/\varepsilon$. Show that $g_\varepsilon \to \delta$ as $\varepsilon \to 0$. Deduce the limit of the Gaussians of @fig:lcvx-delta.
2. Show that $n^2 \big( \mathbf{1}_{[-1/n, 0]} - \mathbf{1}_{[0, 1/n]} \big) \to \delta'$.
:::

::: exercise exr:lcvx-smooth-no-norm {level=2}
Show that no norm on $C^\infty[0, 1]$ gives the topology of the norms $q_k$ of Section 12.1.
:::

::: exercise exr:lcvx-constant {level=2}
Let $u \in \mathcal{D}'(\mathbb{R})$ with $u' = 0$. Show that $u$ is a constant function. Hint: fix a test function $\theta$ with $\int \theta = 1$, and show that a test function with integral $0$ is the derivative of a test function.
:::

::: exercise exr:lcvx-smooth-complete {level=3}
Show that $C^\infty[0, 1]$ with the norms $q_k$ is complete, so it is a Fréchet space.
:::

::: exercise exr:lcvx-density-c1 {level=3}
Let $C^1_0(\mathbb{R})$ be the space of the $C^1$ functions $g$ with $g(x) \to 0$ and $g'(x) \to 0$ as $|x| \to \infty$, with the norm $\sup |g| + \sup |g'|$. Show that $C_c^\infty(\mathbb{R})$ is dense in $C^1_0(\mathbb{R})$.
:::

::: exercise exr:lcvx-heat {level=3}
On $\mathbb{R}^2$ with the points $(t, x)$, let $E(t, x) = H(t) \, (4 \pi t)^{-1/2} e^{-x^2/(4 t)}$. Show that $E$ is locally integrable and that $(\partial_t - \partial_x^2) E = \delta$.
:::

::: exercise exr:lcvx-x-power {level=3}
Let $k \ge 1$. Show that $u \in \mathcal{D}'(\mathbb{R})$ satisfies $x^k u = 0$ exactly when $u = \sum_{j < k} c_j \, \delta^{(j)}$ for some constants $c_j$.
:::

::: exercise exr:lcvx-schwartz1950 {level=4 source=schwartz1950}
Let $u \in \mathcal{D}'(\mathbb{R})$, and let $I$ be a bounded open interval. Show that there are a continuous function $G$ on $\mathbb{R}$ and an integer $N$ with $u = G^{(N)}$ on $I$, that is, $\langle u, \varphi \rangle = (-1)^N \int G \varphi^{(N)} \, dx$ for each $\varphi$ with support in $I$. Hint: bound $p_m(\varphi)$ by $\int |\varphi^{(m+1)}|$, and use the Hahn-Banach theorem and the dual of $L^1$.
:::

::: exercise exr:lcvx-malgrange1956 {level=4 source=malgrange1956}
Let $P(z) = z^k + a_{k-1} z^{k-1} + \dots + a_0$ with complex $a_j$, and let $D = d/dx$.

1. For $\lambda \in \mathbb{C}$, show that $(D - \lambda)(H e^{\lambda x}) = \delta$.
2. Let $y$ solve $P(D) y = 0$ with $y(0) = \dots = y^{(k-2)}(0) = 0$ and $y^{(k-1)}(0) = 1$. Show that $P(D)(H y) = \delta$.
3. If $P$ has distinct roots $\lambda_1, \dots, \lambda_k$, show that $y = \sum_j e^{\lambda_j x} / P'(\lambda_j)$.
4. Find a fundamental solution of $D^2 + 1$.
:::

::: exercise exr:lcvx-rates {level=2 compute=true}
Let $\psi$ be the bump on $\mathbb{R}$, $a_n = n \int_0^{1/n} \psi(x) \, dx$, and $b_n = \int x \psi(x) \sin(n x) \, dx$.

1. Compute $a_n - 1/e$ for $n = 10$, $100$ and $1000$. Show that $n^2 (a_n - 1/e)$ is near a constant, find the constant from Taylor's formula, and find the slope of $\log |a_n - 1/e|$ against $\log n$.
2. Why is $x \psi(x)$ used in $b_n$ and not $\psi$? Compute $b_n$ for $n = 20, 40, \dots, 640$, and the numbers $k_n = \log_2 |b_n / b_{2n}|$. Explain why the $k_n$ for $n = 20 \cdot 2^i$, $i \ge 0$, are not bounded.
:::

::: exercise exr:lcvx-lean {level=1 lean=true}
In Lean with Mathlib, let `p : Seminorm ℝ E` on a real vector space `E`. Prove `p (x + y) ≤ p x + p y` with `map_add_le_add p x y`, and prove `p 0 = 0`.
:::

::: lean exr:lcvx-lean
:::
