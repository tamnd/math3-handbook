---
title: Exercises
---

::: exercise exr:leb-covers {level=1}
1. Cover the set $\{0, \frac12, 1\}$ by open intervals of total length less than $0.01$.
2. Let $A$ be the set of the numbers $k / 2^n$ in $[0, 1]$, for $n \ge 0$ and $0 \le k \le 2^n$. List $A$ as a sequence, and cover it by open intervals of total length less than $\varepsilon$.
3. Show that the set of the real roots of all polynomials with integer coefficients has measure zero. Use that this set is countable.
:::

::: exercise exr:leb-oscillations-practice {level=1}
Find the oscillation $\omega_f(x)$ at each point $x$.

1. $f(x) = \lfloor x \rfloor$ on $[0, 3]$.
2. $f(x) = x \sin(1/x)$ on $[-1, 1]$, with $f(0) = 0$.
3. $f(x) = x$ for rational $x$ and $f(x) = 0$ for irrational $x$, on $[-1, 1]$.
4. $f(x) = x$ for rational $x$ and $f(x) = 1 - x$ for irrational $x$, on $[0, 1]$.
:::

::: exercise exr:leb-integrable-or-not {level=1}
Use @thm:leb-criterion to decide which of these functions are Riemann integrable on $[0, 1]$.

1. The function of part 3 of @exr:leb-oscillations-practice.
2. $f(x) = 1$ if $\sin(1/x) > 0$ and $f(x) = 0$ otherwise, with $f(0) = 0$.
3. The indicator function of the Cantor set.
4. The indicator function of the fat Cantor set.
5. $f(p/q) = 1/q$ for a fraction $p/q$ in lowest terms, and $f(x) = 1$ for irrational $x$.
:::

::: exercise exr:leb-interval-kinds {level=2}
1. Suppose that for each $\varepsilon > 0$ a set $A$ can be covered by countably many closed intervals of total length less than $\varepsilon$. Show that $A$ has measure zero.
2. Show the same for half-open intervals $[c, d)$.
3. Show that in @def:leb-measure-zero one may ask for intervals of the form $(k 2^{-n}, (k + 1) 2^{-n})$ with integers $k$ and $n$, if each point of $A$ may lie in the closure of the union instead of the union.
:::

::: exercise exr:leb-digit-seven {level=2}
Let $A$ be the set of the numbers in $[0, 1]$ that have a decimal expansion without the digit $7$.

1. Show that $A$ lies in a union of $9^n$ closed intervals of length $10^{-n}$, for each $n$.
2. Deduce that $A$ has measure zero.
3. Show that $A$ is uncountable. Hint: use a diagonal argument, or compare with the Cantor set.
:::

::: exercise exr:leb-monotone-jumps {level=2}
Let $f$ be increasing on $[a, b]$.

1. Show that $f$ has at most $n (f(b) - f(a))$ jumps of size at least $\frac1n$. Deduce that $f$ has at most countably many discontinuities, and that $f$ is integrable.
2. Let $r_1, r_2, \dots$ list the rationals of $(0, 1]$, and let $f(x) = \sum_{k \colon r_k \le x} 2^{-k}$. Show that $f$ is increasing and discontinuous at each rational point of $(0, 1]$. Why is it still integrable?
:::

::: exercise exr:leb-ae-examples {level=2}
Prove or disprove each statement about functions on $[0, 1]$.

1. If $f = g$ almost everywhere and $g = h$ almost everywhere, then $f = h$ almost everywhere.
2. If $f_n = g_n$ almost everywhere for each $n$, and $f_n \to f$ and $g_n \to g$ at each point, then $f = g$ almost everywhere.
3. If $f$ is continuous and $f = 0$ almost everywhere, then $f = 0$ at each point.
4. If $f$ is increasing and $f = 0$ almost everywhere, then $f = 0$ at each point.
5. If $f$ is continuous almost everywhere and $g$ is continuous, then $g \circ f$ is continuous almost everywhere.
:::

::: exercise exr:leb-compute {level=2 compute=true}
Use the program `oscillation` of @alg:leb-bad-intervals, or write your own.

1. Compute the bad length $\beta_n(0.1)$ of Thomae's function for $n = 10^3, 10^4, 10^5$. Explain why $n \beta_n(0.1) = 48$. Hint: there are $33$ fractions in $[0, 1]$ with a denominator at most $10$, and some of them are ends of cells.
2. Compute $\beta_n(\frac12)$ for the fat Cantor indicator with $n = 4^k$ cells, $k = 2, \dots, 8$. Show numerically that $\beta_n(\frac12) - \frac12$ is close to $2 / \sqrt n$.
3. Use the function `Sampled` with $s = 4$ to estimate $\beta_n(0.5)$ for $\sin(1/x)$ on $[0, 1]$, with the value $0$ at $0$, for $n = 10^2, \dots, 10^5$. Show numerically that $\sqrt n \, \beta_n(0.5)$ stays close to $1.1$, and explain the factor $\sqrt n$. Why can the estimate never be larger than the exact value?
:::

::: exercise exr:leb-lean {level=2 lean=true}
In Mathlib the length of subsets of $\mathbb{R}$ is the measure `volume`. A set of measure zero in the sense of @def:leb-measure-zero is a set `s` with `volume s = 0`. State and prove in Lean:

1. the set of the rationals, as the range of the map `((↑) : ℚ → ℝ)`, has measure zero;
2. the set of the irrationals in $[0, 1]$ has measure $1$.

Use `Set.countable_range`, `Set.Countable.measure_zero`, `MeasureTheory.measure_sdiff_null` and `Real.volume_Icc`.
:::

::: lean exr:leb-lean
:::

::: exercise exr:leb-bad-length {level=3}
Let $\beta_n(\varepsilon)$ be the bad length of @prop:leb-bad-length for the cells of $[0, 1]$.

1. For Thomae's function, let $N(\varepsilon)$ be the number of fractions $p/q \in [0, 1]$ with $1/q \ge \varepsilon$. Show that $\beta_n(\varepsilon) \le 2 N(\varepsilon) / n$.
2. For the fat Cantor indicator, show that $\beta_n(\varepsilon) \ge \frac12$ for each $n$ and each $\varepsilon \le 1$.
3. Let $f$ be bounded with finitely many discontinuities. Show that $\beta_n(\varepsilon) \to 0$ for each $\varepsilon > 0$ directly from the definition, without @thm:leb-criterion.
:::

::: exercise exr:leb-fat-cantor-general {level=3}
Let $r_1, r_2, \dots > 0$ with $c = \sum_k 2^{k-1} r_k < 1$. Build $S$ as in @sec:leb-consequences, with removed middle intervals of length $r_k$ at stage $k$.

1. Show that each stage is possible, that $S$ is closed and contains no interval, and that $S$ does not have measure zero.
2. Show that $\lambda(S) = 1 - c$ in the sense of @sec:leb-next.
3. Use such sets with $c = 1/m$ for $m = 2, 3, \dots$ to find closed sets $F_1, F_2, \dots$ with no interior points whose union has a complement of measure zero in $[0, 1]$. Compare with @thm:baire-category: a set can be small in the sense of Baire and large in the sense of measure.
:::

::: exercise exr:leb-composition-fails {level=3}
1. Let $f(0) = 0$ and $f(y) = 1$ for $y \ne 0$, and let $T$ be Thomae's function. Show that $f$ and $T$ are integrable on $[0, 1]$, but $f \circ T$ is not.
2. Let $g(x)$ be the distance from $x$ to the fat Cantor set $S$. Show that $g$ is continuous and that $f \circ g$ is not integrable. So $f \circ g$ can fail to be integrable even for a continuous $g$ and an $f$ with one discontinuity.
:::

::: exercise exr:leb-zero-integral {level=3}
1. Let $f \ge 0$ be Riemann integrable on $[a, b]$ with $\int_a^b f = 0$. Show that $f = 0$ at each point where $f$ is continuous, so $f = 0$ almost everywhere.
2. Deduce that $d_1(f, g) = 0$ exactly when $f = g$ almost everywhere, for Riemann integrable $f$ and $g$.
3. Let $f$ be a function on $[a, b]$ with $f = 0$ except on a set of measure zero. Show that $f$ is Lebesgue integrable with the integral $0$, even when $f$ is unbounded.
:::

::: exercise exr:leb-upper-not-symmetric {level=3}
Let $G = [0, 1] \setminus S$ for the fat Cantor set $S$. @sec:leb-riesz-integral showed that $\mathbf 1_G$ is an upper function.

1. Let $\varphi$ be a step function with $\varphi \le -\mathbf 1_G$ almost everywhere. Show that $\varphi \le -1$ except at finitely many points.
2. Deduce that $-\mathbf 1_G$ is not an upper function.
3. Is $\mathbf 1_S$ an upper function?
:::

::: exercise exr:leb-improper {level=3}
Let $0 < s$ and let $f(x) = x^{-s}$ for $0 < x \le 1$, with $f(0) = 0$.

1. For $s < 1$, show as in @ex:leb-unbounded that $f$ is an upper function with $\int_0^1 f = 1/(1 - s)$.
2. For $s \ge 1$, show that $f$ is not Lebesgue integrable. Hint: compare $f$ with $\min(f, N)$ and use that $f \ge g$ almost everywhere gives $\int f \ge \int g$.
3. Let $f$ be Lebesgue integrable on $[0, 1]$, and continuous on $(0, 1]$. Show that $\int_\delta^1 f \to \int_0^1 f$ as $\delta \to 0$, using @thm:leb-dominated-convergence.
:::

::: exercise exr:leb-volterra {level=4 source=volterra1881}
This exercise builds the function $V$ of @rem:leb-volterra. Let $h(x) = x^2 \sin(1/x)$ for $x > 0$ and $h(0) = 0$.

1. Show that $h$ is differentiable on $[0, \infty)$ with $h'(0) = 0$, that $|h'(x)| \le 3$ for $0 \le x \le 1$, and that $h'$ has the oscillation $2$ at $0$.
2. For an interval $[\alpha, \beta]$ of length $\ell \le 1$, let $c$ be the largest point of $(0, \ell/2]$ with $h'(c) = 0$. Let $\psi(x) = h(x - \alpha)$ on $[\alpha, \alpha + c]$, $\psi(x) = h(c)$ on $[\alpha + c, \beta - c]$ and $\psi(x) = h(\beta - x)$ on $[\beta - c, \beta]$. Show that $\psi$ is differentiable, that $|\psi'| \le 3$ and that $|\psi(x)| \le \min(x - \alpha, \beta - x)^2$.
3. Let $V = \psi$ on each removed interval of the fat Cantor set $S$, built for that interval, and $V = 0$ on $S$. Show that $V$ is differentiable at each point $x \in S$ with $V'(x) = 0$. Hint: $|V(y)| \le |y - x|^2$.
4. Show that $V'$ has the oscillation at least $2$ at each end of a removed interval. Use @prop:leb-oscillation-closed to show that the same holds at each point of $S$. Deduce that $V'$ is bounded and not Riemann integrable.
:::

::: exercise exr:leb-l1-complete {level=4 source=riesznagy1955}
This exercise proves @thm:leb-l1-complete from the convergence theorems.

1. Let $(f_n)$ be a Cauchy sequence for $d_1$. Choose $n_1 < n_2 < \dots$ with $d_1(f_{n_k}, f_{n_{k+1}}) < 2^{-k}$.
2. Let $g_m = |f_{n_1}| + \sum_{k < m} |f_{n_{k+1}} - f_{n_k}|$. Use @thm:leb-monotone-convergence to show that $g_m \to g$ almost everywhere, for a Lebesgue integrable $g$.
3. Deduce that $f_{n_k}$ converges almost everywhere to a function $f$ with $|f| \le g$. Use @thm:leb-dominated-convergence with the bound $|f_{n_k} - f| \le 2 g$ to show that $f$ is integrable and $d_1(f_{n_k}, f) \to 0$.
4. Show that $d_1(f_n, f) \to 0$ for the whole sequence.
5. Let $u$ be an upper function with step functions $\varphi_n \uparrow u$. Show that $d_1(\varphi_n, u) \to 0$. Deduce that the step functions are dense in $L^1[a, b]$.
:::
