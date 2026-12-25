---
title: Exercises
---

::: exercise exr:bpth-time-change {level=1}
Let $B$ be a Brownian motion.

1. Let $W_0 = 0$ and $W_t = t B_{1/t}$ for $t > 0$. Compute $\operatorname{Cov}(W_s, W_t)$. Which values of $B$ determine the path of $W$ on $[0, 1]$?
2. Let $X_t = (1 - t) \, B_{t/(1 - t)}$ for $0 \le t < 1$. Compute $\operatorname{Cov}(X_s, X_t)$, and show that $X_t \to 0$ almost surely as $t \uparrow 1$.
3. Show that $U_s = e^{-s/2} B_{e^s}$, $s \in \mathbb{R}$, has the covariance $e^{-\lvert s - t \rvert/2}$.
:::

::: exercise exr:bpth-level-sets {level=1}
1. Let $a$ be a real number. Show that the set $\{t \ge 0 : B_t = a\}$ has Lebesgue measure $0$ almost surely.
2. Let $\varepsilon > 0$. Show that the expected Lebesgue measure of $\{t \le 1 : \lvert B_t \rvert \le \varepsilon\}$ is at most $4 \varepsilon / \sqrt{2 \pi}$.
:::

::: exercise exr:bpth-absolute-increments {level=1}
Cut $[0, t]$ into $n$ intervals of the lengths $h_1, \ldots, h_n$, and let $V$ be the sum of the $\lvert B_v - B_u \rvert$ over these intervals $[u, v]$.

1. Show that $\mathbb{E}[V] = \sqrt{2/\pi} \, \sum_k \sqrt{h_k}$ and $\operatorname{Var}(V) = (1 - \frac2\pi) \, t$.
2. For which lengths is the mean largest, if $n$ is fixed?
3. Compute the mean and the standard deviation for $t = 1$ and $n = 2^{20}$ equal intervals.
:::

::: exercise exr:bpth-germ-past {level=2}
Let $s \ge 0$ and $A \in \mathcal{F}_{s+}$. Show that there is an event $A' \in \mathcal{F}_s$ with $\mathbb{P}(A \mathbin{\triangle} A') = 0$. Find $A'$ for the event of @ex:bpth-instant. *Hint:* test $\mathbf{1}_A - \mathbb{P}(A \mid \mathcal{F}_s)$ against products $G H$, where $G$ depends on the path up to $s$ and $H$ on the increments after $s$.
:::

::: exercise exr:bpth-sqrt-crossings {level=2}
1. Show that almost surely, for all real $c$ and all $\varepsilon > 0$ at once, the equation $B_t = c \sqrt t$ has a solution in $(0, \varepsilon)$.
2. Let $\alpha > 0$. Answer the same question for $B_t = c \, t^\alpha$.
:::

::: exercise exr:bpth-add-function {level=2}
1. Let $f \colon [0, \infty) \to \mathbb{R}$ be of bounded variation on each $[0, T]$. Show that almost surely $B + f$ is monotone on no interval of positive length.
2. Show the same for every function $f \colon [0, \infty) \to \mathbb{R}$. *Hint:* let $B'$ be an independent copy of $B$, and look at $B - B'$.
:::

::: exercise exr:bpth-exceptional-set {level=2}
Let $E$ be the random set of the times $s > 0$ at which the first upper limit of @cor:bpth-local-lil is not $1$.

1. Show that almost surely $E$ has Lebesgue measure $0$ and is dense in $(0, \infty)$.
2. Let $s > 0$ be fixed. Find the upper limit of $(B_s - B_{s-h}) / \sqrt{2 h \log \log (1/h)}$ as $h \downarrow 0$.
:::

::: exercise exr:bpth-p-variation {level=2}
Let $p > 0$, and let $V^p_n(t)$ be the sum of $\lvert B_{k 2^{-n}} - B_{(k-1) 2^{-n}} \rvert^p$ over $1 \le k \le 2^n t$. Show that almost surely $2^{n(p/2 - 1)} V^p_n(t) \to t \, \mathbb{E} \lvert Z \rvert^p$ for all $t \ge 0$, with $Z \sim N(0, 1)$. What happens to $V^p_n(1)$ for $p < 2$, $p = 2$ and $p > 2$?
:::

::: exercise exr:bpth-tail {level=3}
Let $\mathcal{T} = \bigcap_{t > 0} \sigma(B_u : u \ge t)$.

1. Show that each event in $\mathcal{T}$ has the probability $0$ or $1$.
2. Deduce, without @thm:bpth-lil, that almost surely $\limsup_{t \to \infty} B_t / \sqrt t = \infty$ and that $B$ has arbitrarily large zeros.
3. Is $\{B_n > 0 \text{ for infinitely many whole } n\}$ in $\mathcal{T}$? Find its probability.
:::

::: exercise exr:bpth-modulus-intervals {level=3}
For $0 \le a < b$ let $\omega_{a,b}(h)$ be the largest $\lvert B_t - B_s \rvert$ over $s, t \in [a, b]$ with $\lvert t - s \rvert \le h$.

1. Show that $\omega_{a,b}(h) / g(h) \to 1$ almost surely for fixed $a < b$.
2. Show that almost surely this holds for all real $0 \le a < b$ at once.
3. Does $\sup_{t \ge 0} \lvert B_{t+h} - B_t \rvert / g(h)$ tend to $1$?
:::

::: exercise exr:bpth-lil-plane {level=3}
Let $B = (B^1, \ldots, B^d)$ have independent Brownian motions as coordinates, and let $\psi$ be as in @eq:bpth-psi.

1. Show that almost surely $\limsup_{t \to \infty} \lvert B_t \rvert / \psi(t) = 1$, with the Euclidean norm.
2. Show that almost surely $\limsup_{t \to \infty} \langle v, B_t \rangle / \psi(t) = 1$ for all unit vectors $v$ at once.
:::

::: exercise exr:bpth-distinct-maxima {level=3}
Show that almost surely:

1. two different local maxima of the path have different values;
2. no local maximum and no local minimum has the value $0$;
3. at each zero $t > 0$ the path takes values of both signs in every neighbourhood of $t$.
:::

::: exercise exr:bpth-dvoretzky1961 {level=4 source=dvoretzky1961}
Let $S$ be the simple random walk, and call $k$ a point of increase of $S_0, \ldots, S_N$ if $S_i \le S_k \le S_j$ for all $i \le k \le j$. Let $u_n = \mathbb{P}(S_1 \ge 0, \ldots, S_n \ge 0)$.

1. Show that $1 / \sqrt{2(n+1)} \le u_n \le 1 / \sqrt{n + 1}$.
2. Let $f$ and $g$ be increasing functions of $n$ independent fair signs. Show that $\mathbb{E}[fg] \ge \mathbb{E}[f] \, \mathbb{E}[g]$, and deduce $\mathbb{P}(0 \le S_j \le S_l \text{ for } 0 \le j \le l) \ge u_l^2$.
3. Let $p_n$ be the probability that $S_0, \ldots, S_{2n}$ has a point of increase $k \le n$. Show that $p_n \le 8 / \log n$ for $n \ge 2$. *Hint:* look at the first one.
4. Let $T_0 = 0$, and let $T_{m+1}$ be the first $t > T_m$ with $\lvert B_t - B_{T_m} \rvert = r$. Grant the following consequence of the strong Markov property (Chapter 12): the values $B_{T_m}/r$ form a simple random walk, and the differences $T_{m+1} - T_m$ are independent with one law. Prove @prop:bpth-no-increase.
:::

::: exercise exr:bpth-levy1948 {level=4 source=levy1948}
Let $0 < \lambda < 1$, let $J \subseteq [0, 1]$ be a dyadic interval, and let $N_n$ be the number of the steps $[k 2^{-n}, (k+1) 2^{-n}] \subseteq J$ with $\lvert B_{(k+1) 2^{-n}} - B_{k 2^{-n}} \rvert \ge \lambda \, g(2^{-n})$.

1. Show that almost surely $\frac1n \log_2 N_n \to 1 - \lambda^2$.
2. Show that almost surely there is a dense set of times $t \in [0, 1]$ with $\limsup_{h \downarrow 0} \lvert B_{t+h} - B_t \rvert / g(h) = 1$. *Hint:* find a nested sequence of intervals.
3. What does the local law of the iterated logarithm say at these times?
:::

::: exercise exr:bpth-compute {level=2 compute=true}
Simulate five Brownian paths with $2^{20}$ steps on $[0, 1]$.

1. Compute $M(h) / g(h)$ over the grid times for $h = 2^{-k}$, $k = 4, \ldots, 20$.
2. For $k = 20$ find the exact probability that the quotient is larger than $1$. Compare it with your paths.
:::

::: exercise exr:bpth-lean {level=2 lean=true}
In Mathlib `IsBrownianReal B P` says that the process `B` with times in `ℝ≥0` is a Brownian motion with almost surely continuous paths. Prove that $c^{-1/2} B_{ct}$ is a Brownian motion for $c > 0$, and that $3 B_{t/9}$ is one.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) (c : ℝ≥0) (hc : c ≠ 0) :
    IsBrownianReal (fun t ω ↦ (√c)⁻¹ * B (c * t) ω) P := by
  sorry

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) :
    IsBrownianReal (fun t ω ↦ 3 * B (t / 9) ω) P := by
  sorry
```
:::

::: exercise exr:bpth-median {level=2}
Let $m_n$ be the median of the largest of $n$ independent variables $\lvert Z_k \rvert$, $Z_k \sim N(0, 1)$.

1. Show that $n \, \mathbb{P}(\lvert Z_1 \rvert > m_n) \to \log 2$.
2. Show that $m_n^2 = 2 \log n - \log \log n + O(1)$, and deduce $m_n / \sqrt{2 \log n} = 1 - \frac{\log \log n}{4 \log n} + O(\frac{1}{\log n})$.
3. Compare this for $n = 2^{20}$ with the numbers of @ex:bpth-disjoint.
:::

::: exercise exr:bpth-sparse-lil {level=3}
Let $t_n = 2^{2^n}$.

1. Show that almost surely $\limsup_{n \to \infty} B_{t_n} / \sqrt{2 t_n \log n} = 1$.
2. Deduce that $B_{t_n} / \psi(t_n) \to 0$ almost surely. Why does this not contradict @thm:bpth-lil?
:::
