---
title: Solutions
---

## Check yourself

::: answer chk:riem-limits
1. After $r_8 = \frac15$ come $r_9 = \frac25$, $r_{10} = \frac35$, $r_{11} = \frac45$, $r_{12} = \frac16$, $r_{13} = \frac56$.
2. The limit is $0$ on $[0, 1)$ and $1$ at $1$, which is Riemann integrable with integral $0 = \lim \frac{1}{n+1}$. The convergence is not uniform, since $\sup_{[0, 1)} x^n = 1$ for every $n$.
3. $S_1 = [0, \frac38] \cup [\frac58, 1]$, and the two ramps $[\frac38, \frac12]$ and $[\frac12, \frac58]$ each add a triangle of area $\frac12 \cdot \frac18 = \frac1{16}$. So $d_1(g_1, \varphi_1) = \frac18$.
:::

::: answer chk:riem-n3
1. The interval $(0, \frac1{200})$ contains $\frac1n$ for $n > 200$. Cover each of the other $200$ points by an interval of length $\frac1{50000}$. The total is $0.005 + 0.004 < 0.01$.
2. Yes. They are the numbers $k / 10^n$, a countable set, so @prop:riem-rationals-null applies.
3. The integral is $0$. Thomae's function is continuous at the irrationals, so it is Riemann integrable by @thm:leb-criterion, and its lower sums are $0$ because every piece contains irrationals.
:::

::: answer chk:riem-slicing
1. $E_1 = \{0 \le f < 2\} = [1, 2) \cup [3, 4]$ and $E_2 = \{2 \le f < 4\} = [0, 1) \cup [2, 3)$, each of length $2$. The lower sum is $0 \cdot 2 + 2 \cdot 2 = 4$ and the upper sum $2 \cdot 2 + 4 \cdot 2 = 12$, around the integral $7$.
2. $E_1 = [0, \frac12)$, $E_2 = [\frac12, 1]$, $E_3 = \emptyset$. The lower sum is $0 \cdot \frac12 + \frac12 \cdot \frac12 + 1 \cdot 0 = \frac14$. On the right of @eq:riem-layer-cake, $\frac12 |\{f \ge \frac12\}| + \frac12 |\{f \ge 1\}| = \frac14 + 0$.
3. No: for $f(x) = x$ the set $\{f \ge 0\} = [0, \infty)$ is not open. It is closed, as the complement of the open set $\{f < t\}$.
:::

::: answer chk:riem-length
1. $[0, 1]$ is the disjoint union of $[0, 1] \setminus \mathbb{Q}$ and the countable set $\mathbb{Q} \cap [0, 1]$, so $m([0, 1] \setminus \mathbb{Q}) = 1 - 0 = 1$. And $m(\mathbb{Q}) = 0$ by part 2 of @prop:riem-wish-consequences.
2. The sets increase to $[0, 1)$, and $m(A_n) = 1 - \frac1n \to 1 = m([0, 1))$.
3. The intervals are disjoint, so L3 and L1 give $\sum_{n \ge 1} 2^{-n} = 1$.
:::

::: answer chk:riem-vitali
1. $\frac12 - \frac13 = \frac16$ is rational, so yes. $\frac12 - \frac{\sqrt 2}{2}$ is irrational, so no.
2. A translate by $q_n \ne 0$ leaves $[0, 1)$. Taken mod $1$, the copies would fill $[0, 1)$ exactly, but L2 speaks of translations of $\mathbb{R}$, and a turn of the circle moves two parts of a set by different amounts. The line avoids this step.
3. The covering fails: for $x \in [0, 1)$ the rational $x - v$ lies in $(-1, 1)$, not always in $[-\frac12, \frac12]$, so the lower bound $1$ is lost.
:::

::: answer chk:riem-paradoxes
1. $a b^{-1} a \, a^{-1} b a = a b^{-1} b a = a a$, with inverse $a^{-1} a^{-1}$.
2. $b W(b^{-1})$ is the set of words that do not start with $b$; those of length at most $1$ are $e$, $a$, $a^{-1}$, $b^{-1}$. No word of it starts with $b$, so it misses $W(b)$.
3. $\{e\}$ is not used. That is allowed: @def:riem-paradoxical asks for disjoint subsets of $E$, not for a partition.
:::

::: answer chk:riem-plan
1. For $0 < h \le 1$ the window $[1 - h, 1 + h]$ meets $[0, 1]$ in $[1 - h, 1]$, so $A_h f(1) = \frac12$.
2. Limits under the integral: Chapter 6. Completeness: Chapter 8. Volterra's function: Chapter 10.
3. Yes: $\{D > t\}$ is $[0, 1]$ for $t < 0$, $\mathbb{Q} \cap [0, 1]$ for $0 \le t < 1$, and $\emptyset$ for $t \ge 1$. The middle set is a countable union of points, which are closed.
:::

::: answer chk:riem-probability
1. On the circle the turned copies of $V$ fill $[0, 1)$ exactly, so their probabilities add up to $1$. On the line the translates spill out of $[0, 1)$, and only the bounds $1$ and $3$ are available.
2. $\mathbb{P}(X > x)$ is $1$ on $[0, 1)$, $\frac23$ on $[1, 2)$, $\frac13$ on $[2, 3)$ and $0$ after, so the integral is $1 + \frac23 + \frac13 = 2 = \mathbb{E}[X]$.
:::

## Exercises

::: solution exr:riem-step-sums
1. The Riemann sum is $3 + 1 + 4 + 1 + 2 = 11$. With the levels $0, \dots, 5$: $E_1 = \emptyset$, $E_2 = [1, 2) \cup [3, 4)$, $E_3 = [4, 5]$, $E_4 = [0, 1)$, $E_5 = [2, 3)$, so the lower Lebesgue sum is $1 \cdot 2 + 2 \cdot 1 + 3 \cdot 1 + 4 \cdot 1 = 11$.
2. $E_1 = \{\varphi < 2.5\}$ has length $3$ and $E_2 = \{2.5 \le \varphi < 5\}$ length $2$. The sums are $0 \cdot 3 + 2.5 \cdot 2 = 5$ and $2.5 \cdot 3 + 5 \cdot 2 = 17.5$, around $11$, and they differ by $12.5 = 2.5 \cdot 5$.
:::

::: solution exr:riem-square-slices
For $t = -1$: $[-1, 2]$, length $3$. For $t = 0$: $[-1, 0) \cup (0, 2]$, length $3$. For $t = \frac14$: $[-1, -\frac12) \cup (\frac12, 2]$, length $2$. For $t = 1$: $(1, 2]$, length $1$, since $f(-1) = 1$ is not greater than $1$. For $t = 4$: $\emptyset$. The sets are open relative to $[-1, 2]$.
:::

::: solution exr:riem-dirichlet-double-limit
1. $|\cos(m! \pi x)| \le 1$, with equality exactly when $m! x$ is an integer. So the limit is $1$ if $m! x \in \mathbb{Z}$ and $0$ otherwise.
2. If $x = p/q$, then $m! x$ is an integer for all $m \ge q$, so the limit in $m$ is $1$. If $x$ is irrational, $m! x$ is never an integer, and the limit is $0$.
:::

::: solution exr:riem-monotone-limits
The map $x \mapsto \operatorname{dist}(x, S)$ satisfies $|\operatorname{dist}(x, S) - \operatorname{dist}(y, S)| \le |x - y|$, so $\psi_k$ is continuous. On $S$ it is $1$. For $x \notin S$, $\operatorname{dist}(x, S) > 0$ since $S$ is closed, and $\psi_k(x) = 0$ once $k \ge 1/\operatorname{dist}(x, S)$; and $\psi_{k+1} \le \psi_k$. So $\psi_k$ decreases to $\mathbf 1_S$. Every point of $S$ is a limit of points outside $S$, since $S$ contains no interval, so $\mathbf 1_S$ is discontinuous on $S$, which does not have measure zero (@prop:leb-fat-cantor). By @thm:leb-criterion, $\mathbf 1_S$ is not Riemann integrable.
:::

::: solution exr:riem-countable-null
$\sum_{n \ge 1} \varepsilon 2^{-n-1} = \frac{\varepsilon}{2}$, and every point $x_n$ lies in its interval, so a countable set has covers of total length at most $\varepsilon/2 < \varepsilon$. For $\varepsilon = \frac1{10}$ the intervals are $(-0.0125, 0.0125)$, $(0.99375, 1.00625)$, $(0.496875, 0.503125)$, $(0.3317708, 0.3348958)$, $(0.6658854, 0.6674479)$, the last two rounded outwards.
:::

::: solution exr:riem-thomae-slices
$T(x) \ge t > 0$ means $x = p/q$ with $q \le 1/t$, and there are finitely many such $x$ in $[0, 1]$. So $E_1 = \{T < \frac1m\}$ is $[0, 1]$ minus a finite set, of length $1$, and every other $E_k$ is finite, of length $0$. The lower sum is $0$ and the upper sum $\frac1m$, and both tend to $0$.
:::

::: solution exr:riem-finite-unions
1. If $E$ is the disjoint union of $I_1, \dots, I_n$, then $\mathbf 1_E = \sum_j \mathbf 1_{I_j}$ is a step function and $\int \mathbf 1_E = \sum_j |I_j|$, so $|E| = \int \mathbf 1_E$ depends on $E$ only.
2. For disjoint $E$ and $F$, $\mathbf 1_{E \cup F} = \mathbf 1_E + \mathbf 1_F$, and the integral is linear. Translating each $I_j$ by $x$ keeps its length.
3. The points $r_1, r_2, \dots$ are in $\mathcal{E}$, but their union $\mathbb{Q} \cap [0, 1]$ is not: a finite union of intervals is either finite or contains an interval of positive length, which contains irrationals.
:::

::: solution exr:riem-compute
The program gives these values.

| $m$ | lower Lebesgue | upper Lebesgue | left Riemann | midpoint Riemann |
| --- | --- | --- | --- | --- |
| $10$ | $0.289491$ | $0.389491$ | $0.285$ | $0.3325$ |
| $100$ | $0.328537$ | $0.338537$ | $0.32835$ | $0.333325$ |
| $1000$ | $0.332840$ | $0.333840$ | $0.332834$ | $0.33333325$ |

By @eq:riem-layer-cake with $y_j - y_{j-1} = \frac1m$ and $|\{x^2 \ge j/m\}| = 1 - \sqrt{j/m}$, the lower sum is $\frac1m \sum_{j=1}^{m-1} (1 - \sqrt{j/m})$; the term $j = m$ is $0$. Its error $\frac13 - L_m$ is $0.0438$, $0.0048$, $0.00049$, close to $\frac{1}{2m}$, and so is the error $\frac{3m - 1}{6m^2}$ of the left Riemann sum. The midpoint sum, with error $\frac{1}{12 m^2}$, is much better. Lebesgue sums gain nothing for a smooth function; they gain for functions such as $D$.
:::

::: solution exr:riem-lean
Lebesgue measure is invariant under translation, which Mathlib states for every measure with `IsAddRightInvariant`. The indicator of the rationals is $0$ outside a null set, so its integral is $0$. The code was checked with Lean 4.36.0 and Mathlib.

```lean
import Mathlib

open Set MeasureTheory

theorem countable_null {s : Set ℝ} (hs : s.Countable) : volume s = 0 :=
  hs.measure_zero volume

theorem translate_length (s : Set ℝ) (a : ℝ) :
    volume ((fun x => x + a) ⁻¹' s) = volume s :=
  measure_preimage_add_right volume a s

theorem dirichlet_integral :
    ∫ x in Icc (0 : ℝ) 1, (range ((↑) : ℚ → ℝ)).indicator (fun _ => (1 : ℝ)) x = 0 := by
  have h : volume (range ((↑) : ℚ → ℝ)) = 0 := (countable_range _).measure_zero volume
  apply integral_eq_zero_of_ae
  apply ae_restrict_of_ae
  exact indicator_ae_eq_zero.2 (measure_mono_null inter_subset_left h)
```
:::

::: solution exr:riem-vitali-weaker
Let $c = m([0, 1))$. L3 with all sets empty gives $m(\emptyset) \in \{0, \infty\}$, and $m(\emptyset) = \infty$ would give $m([0, 1)) = \infty$; so $m(\emptyset) = 0$, and finite additivity and monotonicity follow. $[-1, 2)$ is the disjoint union of three translates of $[0, 1)$, so $m([-1, 2)) = 3c$, and the proof gives $c \le \sum_n m(V) \le 3c$, impossible for $0 < c < \infty$. For the second part, $[0, 1)$ is the disjoint union of $n$ translates of $[0, \frac1n)$, so $m([0, \frac1n)) = \frac1n$, and $[a, a + \frac pq)$ is a union of $p$ translates of $[0, \frac1q)$. A point has measure $0$, since infinitely many translates of it lie in $[0, 1)$, so every interval with rational ends gets its length.
:::

::: solution exr:riem-not-complete-direct
1. For $l > k$, $S_l \subseteq S_k$, so $d_1(\varphi_k, \varphi_l) = |S_k| - |S_l| < 2^{-k-1}$.
2. Let $J$ be an interval removed at stage $j$. For $k \ge j$, $\varphi_k = 0$ on $J$, so $\int_J |g| \le d_1(\varphi_k, g) \to 0$, and $\int_J |g| = 0$. Let $g$ be continuous at $x$ and $\varepsilon > 0$, with $|g - g(x)| < \varepsilon$ on $(x - \delta, x + \delta)$. If $x \notin S$, $x$ lies in a removed interval; if $x \in S$, the interval $(x - \delta, x + \delta)$ contains a removed interval, since $S$ contains no interval. Either way some removed $J$ meets $(x - \delta, x + \delta)$ in an interval $J'$ of positive length, and $(|g(x)| - \varepsilon) |J'| \le \int_{J'} |g| = 0$. So $|g(x)| \le \varepsilon$ for every $\varepsilon$, and $g(x) = 0$.
3. By @thm:leb-criterion $g$ is continuous almost everywhere, so $|g| = 0$ almost everywhere, and $\int |g| = 0$ by @prop:leb-ae-zero-integral. Then $d_1(\varphi_k, g) \ge \int \varphi_k - \int |g| = |S_k| \ge \frac12$, against $d_1(\varphi_k, g) \to 0$.
:::

::: solution exr:riem-vitali-inner
With the $q_n$ of @thm:riem-vitali, the sets $A + q_n$ are disjoint, since they lie in the disjoint sets $V + q_n$; they are in $\mathcal{A}$, and so is their union $U$, which lies in $[-1, 2)$. Since $[-1, 2) \setminus U \in \mathcal{A}$, additivity gives $\sum_n m(A) = m(U) \le 3$, so $m(A) = 0$. If $V \in \mathcal{A}$, this gives $m(V) = 0$, so the union of the $V + q_n$ has measure $0$; but it contains $[0, 1)$, and $[0, 1)$ and the rest of the union are in $\mathcal{A}$, so its measure is at least $1$.
:::

::: solution exr:riem-lebesgue-sums-converge
$\mathbf 1_{E_k}$ is a step function, so $f \mathbf 1_{E_k}$ is Riemann integrable, and $\int_a^b f = \sum_k \int_a^b f \mathbf 1_{E_k}$. On $E_k$, $y_{k-1} \le f < y_k$, so $y_{k-1} |E_k| \le \int_a^b f \mathbf 1_{E_k} \le y_k |E_k|$. Adding gives the two bounds, and the difference is $\sum_k (y_k - y_{k-1}) |E_k| \le \max_k (y_k - y_{k-1}) (b - a)$. The function $x \sin(1/x)$, with value $0$ at $0$, has the zero set $\{0\} \cup \{1/(k\pi) : k \ge 1\}$, which is infinite and contains no interval.
:::

::: solution exr:riem-vitali-note
Vitali turns a segment of length $1$ as a circle, as in @fig:riem-vitali-circle. The rational turns of his set are disjoint and fill the segment, so countably many equal measures would add up to its measure. He needs only that this measure is positive and finite, and L2 becomes invariance under the turns.
:::

::: solution exr:riem-lebesgue-problem
By @exr:riem-vitali-weaker with $m([0, 1)) = 1$, an interval with rational ends has its length. An interval with ends $a < b$ contains such intervals of length close to $b - a$ and lies in others, so monotonicity gives its length. Lebesgue solves the problem only for the sets whose outer and inner measures agree, and leaves open whether every set is one; @thm:riem-vitali shows that not every set is.
:::
