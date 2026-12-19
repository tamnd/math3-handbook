---
title: Exercises
---

::: exercise exr:rmk-which-radon {level=1}
Which of these Borel measures on $\mathbb{R}$ are Radon measures? (a) $\delta_0 + m$. (b) $\mu(E)$ is the number of integers in $E$. (c) $\mu(E) = \int_{E \setminus \{0\}} x^{-2} \, dx$.
:::

::: exercise exr:rmk-urysohn-explicit {level=1}
Let $K = [0, 1]$ and $V = (-\frac12, 2)$. Compute $f(x) = d(x, \mathbb{R} \setminus V)/(d(x, \mathbb{R} \setminus V) + d(x, K))$ on each piece of $\mathbb{R}$, and check that $K \prec f \prec (-1, 3)$.
:::

::: exercise exr:rmk-not-positive {level=1}
Which of these linear functionals on $C_c(\mathbb{R})$ are positive? (a) $f(0) + f(1)$. (b) $\int_{-1}^{1} x f(x) \, dx$. (c) $\int_{\mathbb{R}} f \, dx - f(0)$.
:::

::: exercise exr:rmk-sum-measure {level=2}
Let $\Lambda_1$ and $\Lambda_2$ be positive functionals on $C_c(X)$ with Radon measures $\mu_1$ and $\mu_2$, and let $c \ge 0$. Show that the Radon measure of $\Lambda_1 + c \Lambda_2$ is $\mu_1 + c \mu_2$.
:::

::: exercise exr:rmk-compact-space {level=2}
Let $X$ be a compact Hausdorff space and $\Lambda$ a positive functional on $C_c(X)$. Show that $\lVert \Lambda \rVert = \Lambda 1$ for the uniform norm, and that its measure has $\mu(X) = \Lambda 1$.
:::

::: exercise exr:rmk-haar-positive-reals {level=2}
Let $f \in C_c((0, \infty))$ and $c > 0$. Show that $\int_0^\infty f(cx) \, dx/x = \int_0^\infty f(x) \, dx/x$ with the substitution $x = e^t$. Show that Lebesgue measure on $(0, \infty)$ is not a Haar measure of the group $(0, \infty)$ under multiplication.
:::

::: exercise exr:rmk-weak-riemann {level=2}
Let $\nu_n = \frac1n \sum_{k=0}^{n-1} \delta_{k/n}$ and $\rho_n = \frac1n \sum_{k=1}^{n} \delta_{(k - 1/2)/n}$ on $[0, 1]$. Show that both converge weakly to Lebesgue measure on $[0, 1]$. Compute the errors $|\int f \, d\nu_n - \frac13|$ and $|\int f \, d\rho_n - \frac13|$ for $f(x) = x^2$.
:::

::: exercise exr:rmk-dirac-limit {level=2}
Show that $\delta_{1/n}$ converges weakly to $\delta_0$ on $\mathbb{R}$, although $\delta_{1/n}((0, \infty)) = 1$ for every $n$. Show that $\int f \, d\delta_n \to 0$ for every $f \in C_c(\mathbb{R})$, but that $\delta_n$ converges weakly to no finite Radon measure.
:::

::: exercise exr:rmk-cc-dense-l1 {level=2}
Let $\mu = \delta_0 + m$ on $\mathbb{R}$ and $f = \mathbf{1}_{\mathbb{Q} \cap [0, 1]}$. For $\varepsilon > 0$, find a $g \in C_c(\mathbb{R})$ with $\int |f - g| \, d\mu < \varepsilon$.
:::

::: exercise exr:rmk-cc-not-dense-linf {level=2}
Show that $\lVert \mathbf{1}_{[0, \infty)} - g \rVert_\infty \ge \frac12$ in $L^\infty(m)$ for every continuous $g : \mathbb{R} \to \mathbb{R}$. So $C_c(\mathbb{R})$ is not dense in $L^\infty(m)$.
:::

::: exercise exr:rmk-dual-signed {level=2}
Let $\Lambda f = f(0) - f(1)$ on $C_0(\mathbb{R})$. Find the signed measure $\nu$ of @thm:rmk-dual, its total variation $|\nu|$, and $\lVert \Lambda \rVert$.
:::

::: exercise exr:rmk-support {level=3}
Let $\mu$ be a Radon measure on $X$, and let $S$ be the set of the points $x$ such that every open set that contains $x$ has positive measure. Show that $S$ is closed and that $\mu(X \setminus S) = 0$. Find $S$ for $m$, $\delta_x$ and the measures $\mu_n$ of @prop:rmk-riemann-sums.
:::

::: exercise exr:rmk-lusin {level=3}
Prove @prop:rmk-lusin. First let $0 \le f < 1$ vanish outside a compact set, and write $f = \sum_{k \ge 1} 2^{-k} \mathbf{1}_{T_k}$ with Borel sets $T_k$.
:::

::: exercise exr:rmk-weak-cdf {level=3}
Let $\mu_n$ and $\mu$ be Borel probability measures on $\mathbb{R}$ with $F_n(x) = \mu_n((-\infty, x])$ and $F(x) = \mu((-\infty, x])$. Show that if $\mu_n$ converges weakly to $\mu$, then $F_n(x) \to F(x)$ at every point $x$ where $F$ is continuous.
:::

::: exercise exr:rmk-riesz1909 {level=4 source=riesz1909}
Riesz wrote functionals on $C[a, b]$ as Stieltjes integrals. Let $\Lambda$ be a positive functional on $C[a, b]$, let $\alpha$ be its increasing function from @prop:bv-riesz-positive, and let $\mu$ be its Radon measure from @thm:rmk-riesz. Show that $\alpha(t) = \mu([a, t])$ for $a < t < b$ and $\alpha(b) = \mu([a, b])$. How does $\alpha$ show a point mass at $a$?
:::

::: exercise exr:rmk-haar1933 {level=4 source=haar1933}
Haar counted translates. For a compact $K \subseteq \mathbb{R}$ and $V_N = (0, 1/N)$, let $(K : V_N)$ be the least number of translates $x + V_N$ that cover $K$. Show that $([0, a] : V_N) = \lfloor aN \rfloor + 1$ for $a > 0$. Show that $(K : V_N)/([0, 1] : V_N) \to m(K)$ when $K$ is a union of finitely many disjoint closed intervals.
:::

::: exercise exr:rmk-compute {level=2 compute=true}
Run @alg:rmk-measure for $\Lambda f = \int_0^3 x f(x) \, dx + f(1)$ on $[a, b] = [1, 2]$ with $h = 2^{-k}$, $k = 2, \dots, 12$. Find the limits of the bounds and explain them. What does the algorithm give for $\Lambda f = f(1)$?
:::

::: exercise exr:rmk-lean {level=2 lean=true}
In Mathlib, `RealRMK.rieszMeasure` is the measure of @thm:rmk-riesz. Check with Lean that a Dirac measure is finite on compact sets, the first condition of @def:rmk-radon.
:::
