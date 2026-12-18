---
title: Solutions
---

## Check yourself

::: answer chk:lint-simple
1. The standard form is $4 \cdot \mathbf{1}_{[0, 1]} + \mathbf{1}_{(1, 4]}$, with the integral $4 + 3 = 7$. With overlapping sets, $3 \cdot 1 + 1 \cdot 4 = 7$.
2. The integrals are $3$ and $\infty$.
3. The standard form has the value $0$ on $\mathbb{R} \setminus [0, 1]$, a set of measure $\infty$. The term $0 \cdot \infty$ must be $0$ for the integral to be $1$.
:::

::: answer chk:lint-nonnegative
1. For $n = 1$ the cap at $1$ acts: $\varphi_1$ takes the values $0$, $\frac12$ and $1$ on $[0, \frac14)$, $[\frac14, \frac12)$ and $[\frac12, 1]$, so $\int \varphi_1 \, dm = \frac58$. For $n \ge 2$ the cap at $n$ plays no part, and $\varphi_n = 2^{-n} k$ on $[k/2^{n+1}, (k + 1)/2^{n+1})$ for $k = 0, \dots, 2^{n+1} - 1$. So $\int \varphi_n \, dm = 2^{-n} \cdot 2^{-n-1} \sum k = 1 - 2^{-n-1}$, and the limit is $1 = \int_0^1 2x \, dx$.
2. $0 \le \int g \le \int f = 0$, so $\int g \, d\mu = 0$.
3. The $\varphi_n$ increase to $\mathbf{1}_{[0, \infty)}$, so $\int \mathbf{1}_{[0, \infty)} \, dm = \lim n = \infty$.
:::

::: answer chk:lint-examples
1. By @prop:lint-counting, $\sum \big( \frac1n - \frac{1}{n+1} \big) = 1$.
2. $(1 + 1) + (4 + 1) = 7$.
3. $\{f > 0\}$ is the union of the sets $\{f > 1/n\}$, so one of them is uncountable and so infinite. Then $\int f \, d\mu \ge \frac1n \mu\{f > 1/n\} = \infty$.
:::

::: answer chk:lint-integrable
1. $f = x(x - 1)(x + 1)$ is positive on $(-1, 0) \cup (1, 2]$. So $f^+ = x^3 - x$ there and $0$ elsewhere, and $f^- = x - x^3$ on $[-2, -1) \cup (0, 1)$ and $0$ elsewhere.
2. No: $\int_1^b \frac{dx}{x} = \log b \to \infty$. Yes: $\int_1^\infty \frac{dx}{x^2} = 1$. Both follow from @thm:lint-improper.
3. $m\{|f| \ge 10\} \le \frac{5}{10} = \frac12$.
:::

::: answer chk:lint-riemann
1. It is not Riemann integrable (@prop:ri-dirichlet). It is a simple function with the Lebesgue integral $m(\mathbb{Q} \cap [0, 1]) = 0$.
2. Yes. $|\cos x / x^2| \le 1/x^2$, so the improper integral of the absolute value converges, and @thm:lint-improper applies.
3. Each term $k \, 2^{-n}$ with $k = \lfloor 2^n f(x_i) \rfloor$ is at most $f(x_i)$ and larger than $f(x_i) - 2^{-n}$. So the Lebesgue sum lies below the Riemann sum, by less than $2^{-n}$.
:::

::: answer chk:lint-functional
1. $2$, by part 2 of @prop:lint-translation with $y = -5$.
2. By part 1, $\int y \, d(T_*m) = \int_0^1 x^2 \, dx = \frac13$.
3. $\delta = 0.0025$. If $m(A) = a$, then $\int_A x^{-1/2} \, dx \le \int_0^a x^{-1/2} \, dx = 2\sqrt{a}$, because $A \setminus (0, a)$ and $(0, a) \setminus A$ have the same measure and $f \le a^{-1/2}$ on the first and $f \ge a^{-1/2}$ on the second. For $a < 0.0025$ this is less than $0.1$.
:::

::: answer chk:lint-link-p1
1. $X = 1 \cdot \mathbf{1}_{\{X = 1\}} + 2 \cdot \mathbf{1}_{\{X = 2\}} + 3 \cdot \mathbf{1}_{\{X = 3\}}$, so $\mathbb{E}[X] = \frac12 + \frac23 + \frac12 = \frac53$.
2. $\mathbb{E}[X^2] = \int_0^1 x^2 \, dx = \frac13$.
3. $X^2 = 0$ almost surely by @prop:lint-zero-ae, so $X = 0$ almost surely.
:::

## Exercises

::: solution exr:lint-three-values
For Lebesgue measure, $2 + 3 + \frac12 \cdot 4 = 7$. For the integer points, $[0, 2)$ has $2$ of them, $[2, 3)$ has $1$ and $[3, 7)$ has $4$, so the integral is $2 + 3 + 2 = 7$ again. For $\delta_{5/2}$ it is $\varphi(5/2) = 3$.
:::

::: solution exr:lint-counting-finite
$f$ takes at most $n$ values, and every set is measurable, so $f$ is simple. Its standard form is $\sum_v v \, \mathbf{1}_{\{f = v\}}$, and $\mu\{f = v\}$ is the number of $k$ with $f(k) = v$. So $\int f \, d\mu = \sum_v v \, \#\{k : f(k) = v\} = \sum_k f(k)$. For real $f$, $\int |f| \, d\mu = \sum_k |f(k)| < \infty$. Finally $\int k^2 \, d\mu(k) = \frac{n(n + 1)(2n + 1)}{6}$.
:::

::: solution exr:lint-parts-sine
On $[0, 2\pi]$, $f^+ = \sin x$ on $[0, \pi]$ and $0$ after, and $f^- = -\sin x$ on $[\pi, 2\pi]$ and $0$ before. By @thm:lint-riemann, $\int f^+ = 2$, $\int f^- = 2$, $\int f = 0$ and $\int |f| = 4$. On $[0, \frac{3\pi}{2}]$, $\int f^+ = 2$ and $\int f^- = \int_\pi^{3\pi/2} (-\sin x) \, dx = 1$, so $\int f = 1$ and $\int |f| = 3$.
:::

::: solution exr:lint-form-independent
The sets $A_i \cap B_j$ are disjoint, and $A_i$ is the union of $A_i \cap B_1, \dots, A_i \cap B_l$. So $\mu(A_i) = \sum_j \mu(A_i \cap B_j)$, and in the same way for $B_j$. If $A_i \cap B_j$ is not empty, a point in it gives $a_i = b_j$. If it is empty, its measure is $0$. In both cases $a_i \mu(A_i \cap B_j) = b_j \mu(A_i \cap B_j)$, so
$$ \sum_i a_i \mu(A_i) = \sum_{i, j} a_i \mu(A_i \cap B_j) = \sum_{i, j} b_j \mu(A_i \cap B_j) = \sum_j b_j \mu(B_j) . $$
:::

::: solution exr:lint-markov-square
1. $\int_0^2 x^2 \, dx = \frac83$, and $m\{x^2 \ge t\} = m([\sqrt t, 2]) = 2 - \sqrt t$ for $0 \le t \le 4$. At $t = 1$ the exact value is $1$ and the bound is $\frac83$. At $t = 3$ the exact value is $2 - \sqrt3 \approx 0.268$ and the bound is $\frac89 \approx 0.889$.
2. Let $h = g - t \mathbf{1}_{\{g \ge t\}} \ge 0$. By @thm:lint-additive, $\int g = \int h + t \mu\{g \ge t\}$, and all terms are finite. So equality holds exactly when $\int h = 0$, that is $h = 0$ almost everywhere by @prop:lint-zero-ae. Now $h = 0$ at a point exactly when $g = 0$ there or $g = t$ there.
:::

::: solution exr:lint-inverse-sqrt
Each $s_n$ takes finitely many values, each on a finite union of intervals and points, so $s_n$ is simple. The $s_n$ increase to $f$ at each point, with $f(0) = 0$. On $((k - 1)/2^n, k/2^n)$ the value is $(k/2^n)^{-1/2}$, so with $N = 2^n$
$$ \int s_n \, dm = \sum_{k=1}^N 2^{-n} (k/2^n)^{-1/2} = 2^{-n/2} \sum_{k=1}^N k^{-1/2} . $$
The bounds follow from $\int_k^{k+1} x^{-1/2} \, dx \le k^{-1/2} \le \int_{k-1}^k x^{-1/2} \, dx$, the second for $k \ge 2$. They give $2\sqrt{1 + 2^{-n}} - 2^{1 - n/2} \le \int s_n \le 2 - 2^{-n/2}$. Both sides tend to $2$, so $\int f \, dm = 2$ by @thm:lint-simple-increasing.
:::

::: solution exr:lint-dirichlet
$f_n$ is $0$ except at $n$ points, so its Riemann integral is $0$. Also $f_n \le f_{n+1}$. At $x = q_k$, $f_n(x) = 1$ for $n \ge k$, and at an irrational $x$, $f_n(x) = 0$. So $f_n \to \mathbf{1}_{\mathbb{Q} \cap [0, 1]}$, which is not Riemann integrable by @prop:ri-dirichlet. The $f_n$ are simple with integral $0$, so @thm:lint-simple-increasing gives the Lebesgue integral $0$ for the limit, as it must since $m(\mathbb{Q}) = 0$. By @thm:lint-linear, $\int_0^1 \mathbf{1}_{[0, 1] \setminus \mathbb{Q}} \, dx = 1 - 0 = 1$.
:::

::: solution exr:lint-dirac-sum
The proof of @prop:lint-counting works on the Borel sets too: for a simple $\varphi$, $\int \varphi \, d\mu = \sum_k 2^{-k} \varphi(1/k)$, and staircases give it for each measurable $f \ge 0$. So $\mu([0, 1]) = \sum 2^{-k} = 1$, $\int x \, d\mu = \sum_k \frac{2^{-k}}{k} = \log 2$, and $\int x^{-1} \, d\mu = \sum_k k \, 2^{-k} = 2$. So $x^{-1}$ is integrable, although it is $\infty$ at $0$: the point $0$ has measure $0$. Each $1/k$ is rational, so $\mu$ of the irrationals is $0$.
:::

::: solution exr:lint-dilation
Let $g(x) = e^{-x^2/2}$. Then $e^{-(x - a)^2/(2\sigma^2)} = g((x - a)/\sigma)$. By part 2 of @prop:lint-translation the shift by $a$ does not change the integral, and by part 3 with $r = 1/\sigma$, $\int g(x/\sigma) \, dx = \sigma \int g = \sigma \sqrt{2\pi}$. The first integral is a Lebesgue integral by @thm:lint-improper on $[0, \infty)$ and on $(-\infty, 0]$, since $g \ge 0$ is continuous and its improper integral converges.
:::

::: solution exr:lint-finite-not-integrable
Let $f(x) = 1/x$ for $x > 0$ and $f(0) = 0$. By @thm:lint-improper, $\int f \, dm = \lim_{c \to 0^+} \int_c^1 \frac{dx}{x} = \lim (-\log c) = \infty$. For the counting measure, $a_n = 1/n$ has $\int a \, d\mu = \sum 1/n = \infty$.
:::

::: solution exr:lint-simple-increasing-egorov
We must show $\lim \int \varphi_n \ge \int \psi$ for each simple $\psi \le f$, since the other direction holds by monotonicity. The $\varphi_n$ and $f$ have real values and $\mu(X) < \infty$, so Egorov's theorem gives $E$ with $\mu(X \setminus E) < \varepsilon$ on which $\varphi_n \to f$ uniformly. For $n$ large, $\varphi_n \ge f - \varepsilon \ge \psi - \varepsilon$ on $E$. So $\varphi_n + \varepsilon \mathbf{1}_E \ge \psi \mathbf{1}_E$ everywhere, and $\psi \le \psi \mathbf{1}_E + M \mathbf{1}_{X \setminus E}$. By @prop:lint-well-defined,
$$ \int \varphi_n \, d\mu \ge \int \psi \mathbf{1}_E \, d\mu - \varepsilon \mu(E) \ge \int \psi \, d\mu - M\varepsilon - \varepsilon \mu(X) . $$
Let $n \to \infty$ and then $\varepsilon \to 0$, and take the supremum over $\psi$.
:::

::: solution exr:lint-linear-ae
Let $N = \{|f| = \infty\} \cup \{|g| = \infty\}$. By @prop:lint-finite-ae, $\mu(N) = 0$. The functions $f \mathbf{1}_{N^c}$ and $g \mathbf{1}_{N^c}$ are real, integrable, and equal to $f$ and $g$ almost everywhere, so they have the same integrals by @prop:lint-zero-ae. Now $h = f \mathbf{1}_{N^c} + g \mathbf{1}_{N^c}$, and @thm:lint-linear gives $\int h = \int f + \int g$.
:::

::: solution exr:lint-riemann-upper
A piece of $P_{n+1}$ lies inside a piece of $P_n$, and the supremum over a smaller set is smaller. So $S_1 \ge S_2 \ge \dots \ge f$, and $S_1 - S_n \ge 0$ are simple and increase. At each point of continuity of $f$ that is in no $P_n$, $S_n \to f$. So $S_1 - S_n \to S_1 - f$ off a null set $N$, as in the proof of @thm:lint-riemann. Then @thm:lint-simple-increasing, applied with the factor $\mathbf{1}_{N^c}$, gives
$$ \int (S_1 - f) \, dm = \lim_n \int (S_1 - S_n) \, dm = U(f, P_1) - \lim_n U(f, P_n) . $$
All these numbers are finite, and @thm:lint-linear gives $\int f \, dm = \lim_n U(f, P_n)$, which is the Riemann integral by @cor:ri-sequence-of-partitions.
:::

::: solution exr:lint-absolute-continuity-sequences
1. Let $\varepsilon > 0$ and take $\delta$ from @thm:lint-absolute-continuity. By @prop:lint-markov, $\mu\{|f| > M\} \le \frac1M \int |f| \, d\mu < \delta$ when $M > \int |f| / \delta$. Then $\int_{\{|f| > M\}} |f| \, d\mu < \varepsilon$.
2. For $x < y$, $F(y) - F(x) = \int_{(x, y]} f \, dt$, by @thm:lint-linear in each case of the signs of $x$ and $y$. So $|F(y) - F(x)| \le \int_{(x, y]} |f| \, dt < \varepsilon$ when $y - x < \delta$.
3. $\int_{(0, \delta)} \frac{dx}{x} = \infty$ for each $\delta > 0$, and $\{1/x > M\} = (0, 1/M)$ for $M \ge 1$. So both statements fail.
:::

::: solution exr:lint-lebesgue-1904
Let $\varphi = \sum_i y_{i-1} \mathbf{1}_{E_i}$ and $\psi = \sum_i y_i \mathbf{1}_{E_i}$. The $E_i$ are measurable, disjoint, and cover $[a, b]$. So $\varphi \le f < \psi$ and $\psi - \varphi \le \max_i (y_i - y_{i-1})$. Both are bounded on a set of finite measure, so they are integrable, and by @thm:lint-linear $\int \varphi = s$ and $\int \psi = S$. Monotonicity gives $s \le \int f \le S$, and $S - s = \sum_i (y_i - y_{i-1}) m(E_i) \le (b - a) \max_i (y_i - y_{i-1})$. Lebesgue took the common limit of $s$ and $S$ as his integral. Here $s$ and $S$ are integrals of simple functions below and above $f$. For bounded $f$ on a set of finite measure the two limits agree with the supremum of @def:lint-nonnegative. The supremum also works when $f$ is not bounded or $\mu(X) = \infty$, where the upper sums can be infinite.
:::

::: solution exr:lint-daniell-1918
1. Step functions are simple and integrable on $[a, b]$. The $s_1 - s_n \ge 0$ increase and tend to $s_1$ at each point. By @thm:lint-simple-increasing, $\int (s_1 - s_n) \to \int s_1$, so $\int s_n = \int s_1 - \int (s_1 - s_n) \to 0$.
2. By Dini's theorem the convergence is uniform on the compact $[a, b]$, so $\int_a^b h_n \le (b - a) \max h_n \to 0$.
3. Let $h_n(x) = \max(0, 1 - nx)$. Then $h_n \ge 0$ are continuous and bounded, $h_n \downarrow 0$ at each $x \in (0, 1]$, and $I(h_n) = 1$ for each $n$. So $I$ is linear and positive, but it fails Daniell's condition. Chapter 6 shows that an integral for a measure satisfies the condition, so $I$ is the integral for no measure on $(0, 1]$.
:::

::: solution exr:lint-level-compute
The Riemann sum is within $6 \times 10^{-9}$ of the exact value $0.378530$. The Lebesgue sums give

| $n$ | exact minus Lebesgue sum | gap divided by $2^{-n}$ |
|---|---|---|
| $2$ | $0.1126$ | $0.450$ |
| $4$ | $0.0311$ | $0.497$ |
| $6$ | $7.70 \times 10^{-3}$ | $0.493$ |
| $8$ | $1.96 \times 10^{-3}$ | $0.501$ |
| $10$ | $4.89 \times 10^{-4}$ | $0.501$ |
| $12$ | $1.22 \times 10^{-4}$ | $0.500$ |
| $14$ | $3.05 \times 10^{-5}$ | $0.500$ |
| $16$ | $7.63 \times 10^{-6}$ | $0.500$ |

The gap at a cell is $2^{-n}$ times the fractional part of $2^n f(x_i)$. For large $n$ these fractional parts are spread evenly over $[0, 1)$, so their mean tends to $\frac12$, and the error of the Lebesgue sum is about $2^{-n-1}$.
:::

::: solution exr:lint-lean
`lintegral_indicator_one` states the first claim for a measurable set. For the interval, `Real.volume_Icc` gives the measure `ENNReal.ofReal (2 - 0)`, and `norm_num` finishes.

```lean
import Mathlib

open MeasureTheory

theorem lintegral_indicator_one_example {α : Type*} [MeasurableSpace α] (μ : Measure α)
    {s : Set α} (hs : MeasurableSet s) :
    ∫⁻ x, s.indicator 1 x ∂μ = μ s :=
  lintegral_indicator_one hs

example : ∫⁻ x, (Set.Icc (0 : ℝ) 2).indicator 1 x = 2 := by
  rw [lintegral_indicator_one measurableSet_Icc, Real.volume_Icc]
  norm_num
```
:::
