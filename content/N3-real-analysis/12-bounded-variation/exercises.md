---
title: Exercises
---

::: exercise exr:bv-variations {level=1}
Find the total variation of each function.

1. $f(x) = \sin x + \cos x$ on $[0, 2\pi]$.
2. The fractional part $f(x) = x - \lfloor x \rfloor$ on $[0, 3]$.
3. The sign function on $[-1, 1]$, with the value $0$ at $0$.
4. The indicator function of the rationals on $[0, 1]$.
5. The function on $[0, 1]$ with $f(1/n) = 1/n^2$ for $n = 1, 2, 3, \dots$ and $f(x) = 0$ at all other points.
:::

::: exercise exr:bv-rs-examples {level=1}
Compute each integral with @prop:bv-step-integrator, @prop:bv-smooth-integrator and the linearity in the integrator.

1. $\int_0^2 x^2 \, d(x^3)$.
2. $\int_0^3 x \, d(\lfloor x \rfloor + x)$.
3. $\int_{-1}^{1} e^x \, d|x|$.
4. $\int_0^2 x^2 \, d(x - \lfloor x \rfloor)$.
:::

::: exercise exr:bv-jumps-example {level=1}
1. Let $f(x) = x$ on $[0, 1)$, $f(1) = 2$ and $f(x) = x + 2$ on $(1, 2]$. Find the jumps of $f$, its jump function $J$ and the continuous part $f - J$.
2. Let $r_1, r_2, r_3, \dots$ list the rationals in $(0, 1]$, and let $f(x) = \sum_{k \colon r_k \le x} 2^{-k}$ on $[0, 1]$. Show that $f$ is increasing, that $f$ jumps by $2^{-k}$ at $r_k$, and that $f$ is continuous at each irrational point. Find $f - J$.
:::

::: exercise exr:bv-algebra {level=1}
Let $f, g \in BV[a, b]$.

1. Show that $V_a^b(f g) \le \lVert f \rVert_\infty V_a^b(g) + \lVert g \rVert_\infty V_a^b(f)$, so $f g \in BV[a, b]$.
2. Let $|g(x)| \ge m > 0$ for all $x$. Show that $V_a^b(1/g) \le V_a^b(g)/m^2$.
3. Show that $\max(f, g) \in BV[a, b]$. Hint: $\max(f, g) = \frac12 (f + g + |f - g|)$.
4. Show that the function $x \sin(1/x)$ of @ex:bv-xsin is a uniform limit of functions in $BV[0, 1]$. So $BV[0, 1]$ is not closed in $C[0, 1]$.
:::

::: exercise exr:bv-lipschitz-composition {level=2}
1. Let $f \in BV[a, b]$, and let $\varphi$ be Lipschitz with constant $L$ on an interval that contains the values of $f$. Show that $V_a^b(\varphi \circ f) \le L \, V_a^b(f)$. Deduce that $|f|$ and $f^2$ have bounded variation.
2. Let $f(x) = x^2 \sin(1/x^2)$ for $x \ne 0$ and $f(0) = 0$. Show that $f$ is differentiable at each point of $[0, 1]$, but that $f \notin BV[0, 1]$.
3. Let $g(x) = x^2 \sin^2(1/x)$ for $x \ne 0$ and $g(0) = 0$, and let $h(y) = \sqrt{y}$. Show that $g$ and $h$ have bounded variation on $[0, 1]$, but that $h \circ g$ does not.
:::

::: exercise exr:bv-jordan-examples {level=2}
Find the variation function $v$ and the functions $p$ and $n$ of @eq:bv-jordan for each function.

1. $f(x) = |x|$ on $[-1, 1]$.
2. $f(x) = x^3 - 3x$ on $[-2, 2]$.
3. The function on $[-1, 1]$ with $f(0) = 1$ and $f(x) = 0$ for $x \ne 0$. Are $p$ and $n$ continuous?
:::

::: exercise exr:bv-power-sine {level=2}
Let $a > 0$, and let $f_a(x) = x^a \sin(1/x)$ for $0 < x \le 1$ and $f_a(0) = 0$.

1. Show that $f_a \notin BV[0, 1]$ for $a \le 1$.
2. Show that $V_0^1(f_a) \le 2 + 1/(a - 1)$ for $a > 1$. Hint: bound $\int_\varepsilon^1 |f_a'| \, dx$.
3. Show that $f_a$ is not Lipschitz on $[0, 1]$ for $1 < a < 2$. So the class $BV$ is larger than the class of Lipschitz functions even among the differentiable functions on $(0, 1]$.
:::

::: exercise exr:bv-floor-integral {level=2}
Let $n \ge 1$ be an integer.

1. Show that $\int_0^n x \, d\lfloor x \rfloor = n (n + 1)/2$.
2. Use @eq:bv-parts to deduce $\int_0^n \lfloor x \rfloor \, dx = n (n - 1)/2$, and check this directly.
3. Compute $\int_0^n x^2 \, d\lfloor x \rfloor$ in two ways, once with @prop:bv-step-integrator and once with @eq:bv-parts, and deduce $\sum_{k = 1}^{n} k^2 = n (n + 1)(2n + 1)/6$.
:::

::: exercise exr:bv-cantor-integrals {level=2}
Let $c$ be the Cantor function, and let $m_k = \int_0^1 x^k \, dc$.

1. Show that $m_1 = \frac12$, with @eq:bv-parts and the symmetry $c(1 - x) = 1 - c(x)$ of @chk:bv-jumps.
2. Show that $c(x/3) = c(x)/2$ and $c(\frac23 + \frac{x}{3}) = \frac12 + \frac12 c(x)$ for $x \in [0, 1]$.
3. Split $[0, 1]$ into thirds, and use @prop:bv-change-variables to show that $m_2 = \frac{1}{18} m_2 + \frac{1}{18} (4 + 4 m_1 + m_2)$. Deduce $m_2 = \frac38$.
:::

::: exercise exr:bv-compute {level=2 compute=true}
Use the program `stieltjes` of @alg:bv-rs-sum, or write your own.

1. For the distribution function $F$ of @ex:bv-mixed-distribution on $[-1, 2]$, compute the sums for $\int x \, dF$ with $n = 300, 3000, 30000$ equal pieces and the tags $t_i = x_{i-1} + \theta (x_i - x_{i-1})$ for $\theta = 0, \frac12, 1$. Show that the error is $(\theta - \frac34) h$ with $h = 3/n$.
2. Compute the Cantor function from its digits (part 3 of @prop:bv-cantor-function), and compute the sums for $m_1$ and $m_2$ of @exr:bv-cantor-integrals with $n = 3^4, 3^6, 3^8$ equal pieces. Which tags give $m_1$ exactly?
3. Compute $H_N - \ln N - \gamma$ for $N = 10, 100, 1000$, with $\gamma = 0.5772156649$, and compare it with the bound $1/N$ of @ex:bv-harmonic.
:::

::: exercise exr:bv-lean {level=2 lean=true}
In Mathlib the variation of `f` on a set `s` is `eVariationOn f s`, with values in $[0, \infty]$, and `BoundedVariationOn f s` means `eVariationOn f s ≠ ∞`. State and prove in Lean:

1. a function that is monotone on $[a, b]$ has bounded variation on $[a, b]$;
2. its variation is `ENNReal.ofReal (f b - f a)`;
3. a function that is Lipschitz on $[a, b]$ has bounded variation on $[a, b]$.

Use `MonotoneOn.locallyBoundedVariationOn`, `MonotoneOn.eVariationOn_eq` and `LipschitzOnWith.locallyBoundedVariationOn`, and the definition of `LocallyBoundedVariationOn`.
:::

::: lean exr:bv-lean
:::

::: exercise exr:bv-jordan-minimal {level=3}
Let $f \in BV[a, b]$ with the functions $p$ and $n$ of @thm:bv-jordan. Let $f = g - h$ with $g$ and $h$ increasing.

1. Show that $g - p$ and $h - n$ are increasing. Hint: for $x < y$, compare $V_x^y(f)$ with $(g(y) - g(x)) + (h(y) - h(x))$.
2. Deduce that $V_a^b(f)$ is the smallest value of $\big( g(b) - g(a) \big) + \big( h(b) - h(a) \big)$ over all such pairs.
:::

::: exercise exr:bv-common-discontinuity {level=3}
On $[0, 2]$ let $f = 0$ on $[0, 1]$ and $f = 1$ on $(1, 2]$, and let $\alpha = 0$ on $[0, 1)$ and $\alpha = 1$ on $[1, 2]$.

1. Show that $\int_0^2 f \, d\alpha$ does not exist in the sense of @def:bv-rs-integral.
2. Show that $S(f, \alpha, P, t) = 0$ for each partition $P$ that contains the point $1$ and each choice of tags. So the integral exists and is $0$ if partitions become finer by refinement.
3. Show that if the integral exists in the sense of @def:bv-rs-integral, then it exists with the same value in the sense of refinement.
:::

::: exercise exr:bv-cantor-holder {level=3}
Let $c$ be the Cantor function, and let $s = \ln 2 / \ln 3$.

1. Show that $c$ increases by $2^{-n}$ on each of the $2^n$ intervals of $C_n$, and that $c$ changes by at most $2 \cdot 2^{-n}$ on each interval of length $3^{-n}$.
2. Deduce that $|c(x) - c(y)| \le 4 |x - y|^s$ for all $x, y \in [0, 1]$.
3. Show that no bound $|c(x) - c(y)| \le K |x - y|^r$ with $r > s$ holds for all $x, y$. Hint: $c(3^{-n})$.
:::

::: exercise exr:bv-helly-convergence {level=3}
Let $\alpha_n, \alpha \colon [a, b] \to \mathbb{R}$ with $V_a^b(\alpha_n) \le M$ for all $n$, and let $\alpha_n(x) \to \alpha(x)$ for each $x$.

1. Show that $V_a^b(\alpha) \le M$.
2. Let $f$ be continuous, and let $P$ be a partition of mesh $\delta$ with tags $t$. Show that $\big| \int_a^b f \, d\beta - S(f, \beta, P, t) \big| \le \omega(\delta) V_a^b(\beta)$ for each $\beta \in BV[a, b]$, where $\omega$ is the modulus of continuity of $f$.
3. Deduce that $\int_a^b f \, d\alpha_n \to \int_a^b f \, d\alpha$ for each $f \in C[a, b]$.
4. Show that the bound on the variations is needed: find $\alpha_n \to 0$ pointwise on $[0, 1]$ and a continuous $f$ with $\int_0^1 f \, d\alpha_n = 1$ for all $n$.
:::

::: exercise exr:bv-helly {level=3}
Prove Helly's selection theorem: if $|f_n(a)| \le M$ and $V_a^b(f_n) \le M$ for all $n$, then a subsequence of $(f_n)$ converges at each point of $[a, b]$ to a function $f$ with $V_a^b(f) \le M$.

1. Let $g_n$ be increasing with $0 \le g_n \le M$. Use @prop:asc-diagonal to find a subsequence that converges at each point of $D = (\mathbb{Q} \cap [a, b]) \cup \{a, b\}$, to an increasing function $\varphi$ on $D$.
2. Let $G(x) = \sup \{ \varphi(d) : d \in D, d \le x \}$. Show that the subsequence converges to $G(x)$ at each point $x$ where $G$ is continuous.
3. Use @prop:monotone-discontinuities-countable and the diagonal argument again to get convergence at every point.
4. Prove the theorem with @thm:bv-jordan.
:::

::: exercise exr:bv-riesz {level=4 source=riesz1909}
This exercise makes the integrator of @thm:bv-riesz unique. Call $\alpha \in BV[a, b]$ normalized if $\alpha(a) = 0$ and $\alpha$ is continuous from the right at each point of $(a, b)$.

1. Let $\gamma \in BV[a, b]$ with $\int_a^b f \, d\gamma = 0$ for each $f \in C[a, b]$. Show that $\gamma(b) = \gamma(a)$, and that $\gamma(t^+) = \gamma(a)$ for each $t \in [a, b)$. Hint: apply @eq:bv-parts to the functions $h_{t, n}$ of @eq:bv-riesz-ramp, and show that $\int_a^b \gamma \, dh_{t, n} = -n \int_t^{t + 1/n} \gamma \, dx$.
2. Deduce that two normalized integrators that give the same functional are equal.
3. Show that the function $\alpha$ of @prop:bv-riesz-positive is normalized.
4. Deduce that each bounded linear functional $\Lambda$ on $C[a, b]$ has exactly one normalized integrator $\alpha$, and that $V_a^b(\alpha) = \lVert \Lambda \rVert$.
:::

::: exercise exr:bv-young {level=4 source=young1936}
L. C. Young extended the integral to some integrators that do not have bounded variation. Let $f, g \colon [0, 1] \to \mathbb{R}$ satisfy $|f(x) - f(y)| \le K |x - y|^\beta$ and $|g(x) - g(y)| \le K |x - y|^\eta$ with $\beta + \eta > 1$. Let $x_i = i 2^{-n}$, and let $S_n = \sum_{i = 1}^{2^n} f(x_{i-1}) \big( g(x_i) - g(x_{i-1}) \big)$.

1. Show that $S_{n+1} - S_n = \sum_{i} \big( f(u_i) - f(x_{i-1}) \big) \big( g(x_i) - g(u_i) \big)$, where $u_i$ is the midpoint of $[x_{i-1}, x_i]$.
2. Deduce that $|S_{n+1} - S_n| \le K^2 2^{-n(\beta + \eta - 1)}$, and that $S_n$ converges.
3. Let $f = g$ and $\beta > \frac12$. Show that $S_n \to \frac12 \big( f(1)^2 - f(0)^2 \big)$.
4. Let $T$ be Takagi's function (@def:fs-takagi). Use @exr:fs-takagi-modulus to show that the sums $S_n$ for $f = g = T$ converge to $0$.
:::
