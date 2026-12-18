---
title: Exercises
---

::: exercise exr:lint-three-values {level=1}
Let $\varphi = \mathbf{1}_{[0, 2)} + 3 \cdot \mathbf{1}_{[2, 3)} + \frac12 \mathbf{1}_{[3, 7)}$ on $\mathbb{R}$. Compute $\int \varphi \, d\mu$ for Lebesgue measure, for the measure $\mu(E) = \#(E \cap \mathbb{Z})$ on the Borel sets, and for $\delta_{5/2}$.
:::

::: exercise exr:lint-counting-finite {level=1}
Let $X = \{1, \dots, n\}$ with the counting measure. Show from @def:lint-simple-integral that every $f : X \to [0, \infty)$ is simple with $\int f \, d\mu = \sum_{k=1}^n f(k)$, and that every $f : X \to \mathbb{R}$ is integrable. Compute $\int k^2 \, d\mu(k)$.
:::

::: exercise exr:lint-parts-sine {level=1}
Find $f^+$ and $f^-$ for $f(x) = \sin x$ on $[0, 2\pi]$, and compute $\int f^+$, $\int f^-$, $\int f$ and $\int |f|$. Do the same on $[0, \frac{3\pi}{2}]$.
:::

::: exercise exr:lint-form-independent {level=2}
Let $\sum_{i=1}^k a_i \mathbf{1}_{A_i} = \sum_{j=1}^l b_j \mathbf{1}_{B_j}$, where the $A_i$ are disjoint with union $X$, the $B_j$ are disjoint with union $X$, and all $a_i, b_j \ge 0$. Show that $\sum_i a_i \mu(A_i) = \sum_j b_j \mu(B_j)$ without the use of @prop:lint-well-defined.
:::

::: exercise exr:lint-markov-square {level=2}
Let $f(x) = x^2$ on $[0, 2]$ with Lebesgue measure.

1. Compare the bound of @prop:lint-markov with the exact value of $m\{f \ge t\}$ for $t = 1$ and $t = 3$.
2. Let $g \ge 0$ be measurable with $\int g \, d\mu < \infty$, and let $t > 0$. Show that equality holds in Markov's inequality for $g$ exactly when $g \in \{0, t\}$ almost everywhere.
:::

::: exercise exr:lint-inverse-sqrt {level=2}
Let $s_n$ be the step functions of @ex:leb-unbounded in N3, which increase to $f(x) = x^{-1/2}$ on $(0, 1]$. Show that $s_n$ are simple, and use @thm:lint-simple-increasing and the bounds $2\sqrt{N + 1} - 2 \le \sum_{k=1}^N k^{-1/2} \le 2\sqrt{N} - 1$ to show $\int_{(0, 1]} f \, dm = 2$.
:::

::: exercise exr:lint-dirichlet {level=2}
Let $q_1, q_2, \dots$ list the rationals in $[0, 1]$, and let $f_n = \mathbf{1}_{\{q_1, \dots, q_n\}}$. Show that each $f_n$ is Riemann integrable with integral $0$, that $f_n$ increase to $\mathbf{1}_{\mathbb{Q} \cap [0, 1]}$, which is not Riemann integrable, and that the Lebesgue integrals behave well. What is $\int_0^1 \mathbf{1}_{[0, 1] \setminus \mathbb{Q}} \, dx$?
:::

::: exercise exr:lint-dirac-sum {level=2}
Let $\mu = \sum_{k=1}^\infty 2^{-k} \delta_{1/k}$ on the Borel sets of $[0, 1]$. Compute $\mu([0, 1])$, $\int x \, d\mu$ and $\int x^{-1} \, d\mu$, with $x^{-1} = \infty$ at $0$. Is $x^{-1}$ integrable for $\mu$? Is $\mu$ equal to $0$ on the irrationals?
:::

::: exercise exr:lint-dilation {level=2}
Use $\int_{\mathbb{R}} e^{-x^2/2} \, dx = \sqrt{2\pi}$ and @prop:lint-translation to compute $\int_{\mathbb{R}} e^{-(x - a)^2/(2\sigma^2)} \, dx$ for $a \in \mathbb{R}$ and $\sigma > 0$. Why is the first integral a Lebesgue integral?
:::

::: exercise exr:lint-finite-not-integrable {level=2}
Show that the converse of @prop:lint-finite-ae fails: find a measurable $f : [0, 1] \to [0, \infty)$ with $\int f \, dm = \infty$. Find a sequence $a$ with $a_n \to 0$ that is not integrable for the counting measure on $\mathbb{N}$.
:::

::: exercise exr:lint-simple-increasing-egorov {level=3}
Give a second proof of @thm:lint-simple-increasing when $\mu(X) < \infty$ and $f$ has finite values. Let $\psi \le f$ be simple and $\varepsilon > 0$, and use Egorov's theorem (@thm:mfn-egorov) to show $\lim_n \int \varphi_n \, d\mu \ge \int \psi \, d\mu - \varepsilon (M + \mu(X))$, where $M = \max \psi$.
:::

::: exercise exr:lint-linear-ae {level=3}
Let $f$ and $g$ be integrable with values in $\overline{\mathbb{R}}$. Then $f + g$ may be undefined at some points. Let $h = f + g$ where $f$ and $g$ are both finite, and $h = 0$ elsewhere. Show that $h$ is integrable and $\int h \, d\mu = \int f \, d\mu + \int g \, d\mu$.
:::

::: exercise exr:lint-riemann-upper {level=3}
Give a second proof of the formula in @thm:lint-riemann with upper step functions. Let $S_n$ be the supremum of $f$ on each open piece of $P_n$, and $f$ at the points of $P_n$. Show that the simple functions $S_1 - S_n$ increase to $S_1 - f$ almost everywhere, and deduce $\int f \, dm = \lim_n U(f, P_n)$.
:::

::: exercise exr:lint-absolute-continuity-sequences {level=3}
Let $f$ be integrable.

1. Show that $\int_{\{|f| > M\}} |f| \, d\mu \to 0$ as $M \to \infty$. Use @prop:lint-markov and @thm:lint-absolute-continuity.
2. Show that $F(x) = \int_0^x f(t) \, dt$ is uniformly continuous on $\mathbb{R}$ when $f$ is integrable on $\mathbb{R}$.
3. For $f(x) = 1/x$ on $(0, 1]$, show that part 1 and @thm:lint-absolute-continuity fail.
:::

::: exercise exr:lint-lebesgue-1904 {level=4 source=lebesgue1904}
Lebesgue's lectures of 1904 cut the range of a bounded function into pieces [@lebesgue1904]. Let $f$ be measurable on $[a, b]$ with $l \le f < L$. For $l = y_0 < y_1 < \dots < y_n = L$ let $E_i = \{y_{i-1} \le f < y_i\}$, and let
$$ s = \sum_{i=1}^n y_{i-1} \, m(E_i), \qquad S = \sum_{i=1}^n y_i \, m(E_i) . $$
Show that $s \le \int_a^b f \, dx \le S$ and $S - s \le (b - a) \max_i (y_i - y_{i-1})$. So both sums tend to the integral as the pieces shrink, which was Lebesgue's definition. Compare it with @def:lint-nonnegative.
:::

::: exercise exr:lint-daniell-1918 {level=4 source=daniell1918}
Daniell built an integral from a linear map $I$ on a space of functions with one condition: if $h_n \ge 0$ and $h_n \downarrow 0$ at each point, then $I(h_n) \to 0$ [@daniell1918].

1. Let $s_n \ge 0$ be step functions on $[a, b]$ with $s_n \downarrow 0$ at each point. Use @thm:lint-simple-increasing to show $\int_a^b s_n \to 0$.
2. Show the same for continuous $h_n \ge 0$ on $[a, b]$ with $h_n \downarrow 0$, through Dini's theorem.
3. Explain why the condition fails for the map $I(h) = \lim_{x \to 0^+} h(x)$ on the bounded continuous functions on $(0, 1]$ for which the limit exists.
:::

::: exercise exr:lint-level-compute {level=2 compute=true}
Run @alg:lint-level-sum for $f(x) = x \sin(1/x)$ on $[0, 1]$ with $M = 2^{20}$ cells and $n = 2, 4, \dots, 16$. Tabulate the error of the Lebesgue sum and the ratio of the gap between the two sums to $2^{-n}$. Explain the limit of the ratio.
:::

::: exercise exr:lint-lean {level=2 lean=true}
In Lean with Mathlib, the integral of a function $X \to [0, \infty]$ is `∫⁻ x, f x ∂μ`. Prove that the integral of the indicator of a measurable set `s` is `μ s`, with `lintegral_indicator_one`. Then prove `∫⁻ x, (Set.Icc (0 : ℝ) 2).indicator 1 x = 2` for Lebesgue measure `volume`.
:::
