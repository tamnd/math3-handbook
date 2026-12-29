---
title: Exercises
---

::: exercise exr:vrnl-clarke-max {level=1}
Let $f(x) = \max(x, 0)$ and $g(x) = \min(x, 0)$ on $\mathbb{R}$. Find $\partial_C f(x)$ and $\partial_C g(x)$ for each $x$. Then find $\partial_L g(0)$, and compare with @thm:vrnl-clarke-hull.
:::

::: exercise exr:vrnl-minus-abs {level=1}
Let $f(x) = -\lvert x \rvert$ on $\mathbb{R}$. Show that $\hat\partial f(0) = \varnothing$. Use the cone $N_{\operatorname{epi} f}(0, 0)$ of @sec:vrnl-normals to show that $\partial_L f(0) = \{ -1, 1 \}$, and find $\partial_C f(0)$.
:::

::: exercise exr:vrnl-square-corner {level=1}
Find $\hat N_C(0)$ and $N_C(0)$ for the square $C = [0, 1]^2$ and for the closed set $S = \mathbb{R}^2 \setminus (0, 1)^2$.
:::

::: exercise exr:vrnl-cube-map {level=1}
Let $F(x) = x^3$ on $\mathbb{R}$. Show that $F$ is not metrically regular at $0$ for $0$. Show that $F$ is metrically regular at $1$ for $1$ with every constant $\kappa > \frac13$.
:::

::: exercise exr:vrnl-epi-intervals {level=1}
Let $a_k \le b_k$ be real numbers with $a_k \to a$ and $b_k \to b$. Show that $\iota_{[a_k, b_k]} \xrightarrow{e} \iota_{[a, b]}$. Find the epi-limit of $\iota_{(0, 1/k)}$.
:::

::: exercise exr:vrnl-clarke-minus {level=2}
Let $f$ be Lipschitz near $x$ in a Banach space. Show that $(-f)^\circ(x; v) = f^\circ(x; -v)$ and that $\partial_C (-f)(x) = -\partial_C f(x)$. Show that $\partial_L (-g)(0) \ne -\partial_L g(0)$ for $g(x) = \lvert x \rvert$ on $\mathbb{R}$.
:::

::: exercise exr:vrnl-min-smooth {level=2}
Let $f_1, f_2 \colon \mathbb{R}^n \to \mathbb{R}$ be $C^1$, $g = \min(f_1, f_2)$, and let $f_1(x) = f_2(x)$ and $\nabla f_1(x) \ne \nabla f_2(x)$. Show that $\partial_L g(x) = \{ \nabla f_1(x), \nabla f_2(x) \}$ and that $\partial_C g(x)$ is the segment between the two gradients.

Hint: at a point $y$ with $f_1(y) = f_2(y)$, a Fréchet subgradient of $g$ is one of $f_1$ and one of $f_2$.
:::

::: exercise exr:vrnl-sphere {level=2}
Let $S = \{ x \in \mathbb{R}^n : \lVert x \rVert = 1 \}$ and $x \in S$. Use @cor:vrnl-tangent-space to find $T_S(x)$. Then show from the definitions that $\hat N_S(x) = N_S(x) = \mathbb{R} x$.
:::

::: exercise exr:vrnl-smooth-coderivative {level=2}
Let $F \colon \mathbb{R}^n \to \mathbb{R}^m$ be $C^1$ near $\bar x$ and $\bar y = F(\bar x)$. Show that $D^* F(\bar x \mid \bar y)(w) = \{ F'(\bar x)^{\mathsf T} w \}$ for each $w$.

Hint: apply @lem:vrnl-diffeo to $\Psi(x, y) = (x, y - F(x))$.
:::

::: exercise exr:vrnl-kappa-compute {level=2 compute=true}
Write two values of the type `System` of `examples/C17/variational`. The first is $g_1 = -x_2$, $g_2 = x_2 - x_1^2$ near $0$. The second is $g_1 = x_1^2 + x_2^2 - 2$, $g_2 = x_1 + x_2 - 2$ near $(1, 1)$. Compute `KappaGrid` with $n = 7$ and $r = 0.1$, $0.05$ for both. Explain the numbers with @cor:vrnl-mfcq. In the second system the two gradients at $(1, 1)$ are parallel. Is the system regular?
:::

::: exercise exr:vrnl-exact-penalty {level=2}
Let $X$, $Y$ be Banach spaces and $F \colon X \to Y$ continuous, with $F(\bar x) = 0$, and let $F$ be metrically regular at $\bar x$ for $0$ with the constant $\kappa$. Let $f \colon X \to \mathbb{R}$ be Lipschitz near $\bar x$ with the constant $L$, and let $\bar x$ be a local minimizer of $f$ on $F^{-1}(0)$. Show that $\bar x$ is a local minimizer of $f + \mu \lVert F(\cdot) \rVert$ for each $\mu > L \kappa$.
:::

::: exercise exr:vrnl-penalty-epi {level=2}
Let $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ be lower semicontinuous and $C \subseteq \mathbb{R}^n$ closed. Show that $f + k \operatorname{dist}(\cdot, C)^2 \xrightarrow{e} f + \iota_C$.
:::

::: exercise exr:vrnl-everywhere-square {level=3}
Let $E \subseteq \mathbb{R}$ be a measurable set such that $E \cap I$ and $I \setminus E$ have positive measure for each open interval $I$. Let $f(x) = \int_0^x (\mathbf 1_E - \mathbf 1_{\mathbb{R} \setminus E})$. Show that $f$ is Lipschitz and that $\partial_C f(x) = [-1, 1]$ for each $x$. Then build such a set $E$.

Hint: use @thm:vrnl-gradient-formula and the theorem of Lebesgue on the derivative of an integral. For $E$, enumerate the intervals with rational end points, and place in each, one after the other, two disjoint closed nowhere dense sets of positive measure that do not meet the earlier ones.
:::

::: exercise exr:vrnl-perturbation {level=3}
Let $X$, $Y$ be Banach spaces and $F \colon X \to Y$ continuous and metrically regular at $\bar x$ for $F(\bar x)$ with the constant $\kappa$. Let $g \colon X \to Y$ be Lipschitz near $\bar x$ with the constant $\mu < 1/\kappa$. Show that $F + g$ is metrically regular at $\bar x$ for $F(\bar x) + g(\bar x)$ with every constant larger than $\kappa/(1 - \kappa \mu)$.

Hint: take $\kappa' > \kappa$ with $\kappa' \mu < 1$. From $x_0 = x$, choose $x_{j+1} \in F^{-1}(y - g(x_j))$ near $x_j$, and show that the steps shrink by the factor $\kappa' \mu$.
:::

::: exercise exr:vrnl-product-set {level=3}
Let $C = \{ x \in \mathbb{R}^2 : x_1 x_2 \le 0 \}$.

1. Show that $\hat N_C(0) = \{ 0 \}$ and that $N_C(0)$ is the union of the two axes, a cone that is not convex.
2. Let $F(x) = [x_1 x_2, \infty)$. Use @thm:vrnl-mordukhovich to show that $F$ is not metrically regular at $0$ for $0$, and check this with $x = 0$ and $y = -\varepsilon$.
:::

::: exercise exr:vrnl-distance {level=3}
Let $C \subseteq \mathbb{R}^n$ be closed, $d_C = \operatorname{dist}(\cdot, C)$, and let $\overline{B}$ be the closed unit ball.

1. For $x \in C$, show that $\hat\partial d_C(x) = \hat N_C(x) \cap \overline{B}$.
2. For $x \notin C$ and $v \in \hat\partial d_C(x)$, show that $v = (x - p)/d_C(x)$ for each nearest point $p$ of $C$ to $x$, and that $x - p \in \hat N_C(p)$.
3. For $\bar x \in C$, conclude that $\partial_L d_C(\bar x) = N_C(\bar x) \cap \overline{B}$.
:::

::: exercise exr:vrnl-kl-rate {level=3}
In @thm:vrnl-finite-length, let $f$ have the KL property at the limit $\tilde x$ with $\varphi(s) = c s^{1 - \theta}$.

1. For $\theta = 0$, show that the sequence is constant from some index on.
2. For $0 < \theta \le \frac12$, put $S_k = \sum_{i > k} \lVert x_i - x_{i-1} \rVert$. Show that $S_k \le \frac{M}{1 + M} S_{k-1}$ for large $k$, with $M = 1 + c^2 (1 - \theta) b^2 / a$, and conclude that $\lVert x_k - \tilde x \rVert \le C q^k$ for some $C$ and $q < 1$.
:::

::: exercise exr:vrnl-mexican-hat {level=4 source=absil2005}
In polar coordinates on $\mathbb{R}^2$ put $s(r) = 1/(1 - r^2)$, $g(r) = 4 r^4 / (4 r^4 + (1 - r^2)^4)$ and
$$ f(r, \theta) = e^{-s(r)} \bigl( 1 - g(r) \sin(\theta - s(r)) \bigr) \quad \text{for } r < 1 , \qquad f = 0 \quad \text{for } r \ge 1 . $$
Absil, Mahony and Andrews show that $f$ is $C^\infty$. Take this as given.

1. Show that $f > 0$ for $r < 1$, so that each point of the unit circle is a minimizer.
2. Show that the curve $\theta = s(r)$, $0 < r < 1$, is a gradient curve: along it, $-\nabla f$ is tangent to the curve, and $r$ increases. Hint: show that $g/(1 - g) = r^2 s'(r)^2$.
3. Show that the solution of $x' = -\nabla f(x)$ that starts on the curve has $r(t) \to 1$, that every point of the unit circle is a limit point, and that its length is infinite.
4. Show that $f$ does not have the KL property at any point of the unit circle.
:::

::: exercise exr:vrnl-lean {level=2 lean=true}
In Lean with Mathlib, let $E$ be a real normed space. Say that a number $c$ bounds the quotients of @def:vrnl-clarke-derivative for $f \colon E \to \mathbb{R}$ at $x$ in the direction $v$ if for each $\varepsilon > 0$ some $\delta > 0$ has $(f(y + t v) - f(y))/t \le c + \varepsilon$ for $\lVert y - x \rVert < \delta$ and $0 < t < \delta$. Prove that bounds $a$ for $f$ and $b$ for $g$ give the bound $a + b$ for $f + g$. This is the first step of @prop:vrnl-clarke-sum.
:::

## Talk about it

- Clarke's subdifferential is convex and has a rich duality, and the limiting subdifferential is smaller and sees more. For which problems would you choose each?
- The extremal principle replaces the separation theorem. What does the proof use in place of convexity, and where would it fail in an infinite-dimensional space?
- Metric regularity asks for an estimate near a point, while the open mapping theorem gives one on the whole space. Which conclusions of this chapter need only the local estimate?
- Each proper lower semicontinuous semialgebraic function has the KL property, but the hat of Absil, Mahony and Andrews does not. What does the proof of finite length need from the function, and what does a method need from the data?
