---
title: Exercises
---

::: exercise exr:dnsk-separable {level=1}
Show without the theorem of Stone and Weierstrass that $C[0, 1]$ is separable. Use polygons with rational values at the times $\frac kn$.
:::

::: exercise exr:dnsk-continuous {level=1}
At which paths are these functionals on $C[0, 1]$ continuous? Is $B$ almost surely such a path?

1. $h(x) = \int_0^1 x(t)^2 \, dt$
2. $h(x) = \mathbf{1}\{\max_t x(t) \ge 1\}$
3. $h(x) = \mathbf{1}\{x(t) = 0 \text{ for some } t \in [\frac12, 1]\}$
:::

::: exercise exr:dnsk-minimum {level=1}
Let the steps be uniform on $[-\sqrt 3, \sqrt 3]$. Find the limits of $\mathbb{P}(\min_{k \le n} S_k \ge -\sqrt n)$ and of $\mathbb{P}(\min_{k \le n} S_k \le -2 \sqrt n)$.
:::

::: exercise exr:dnsk-converse {level=2}
1. Let $X_n \Rightarrow X$ on $C[0, 1]$. Show with the mapping theorem and @thm:dnsk-tightness that the laws of the $X_n$ are tight.
2. Let $T$ be uniform on $[0, 1]$, and let $X_n(t) = \max(0, 1 - n \lvert t - T \rvert)$. Show that the finite-dimensional laws converge to those of the path $0$. Is the sequence tight?
:::

::: exercise exr:dnsk-half {level=2}
Let $\widetilde{W}_n$ be as in @thm:dnsk-donsker.

1. Show that $\mathbb{P}(S_n > 0, \, S_{2n} > 0) \to \frac38$.
2. Show that $\frac{1}{\sigma^2 n^2} \sum_{k=1}^n S_k^2 \Rightarrow \int_0^1 B_t^2 \, dt$, and find the mean of the limit.
:::

::: exercise exr:dnsk-etemadi {level=2}
Let $\xi_1, \ldots, \xi_n$ be independent, without any condition on moments. Etemadi's inequality says that for $\lambda > 0$
$$ \mathbb{P}\big(\max_{k \le n} \lvert S_k \rvert \ge 3 \lambda\big) \le 3 \max_{k \le n} \mathbb{P}(\lvert S_k \rvert \ge \lambda) . $$

1. Prove it. Split by the first $k$ with $\lvert S_k \rvert \ge 3 \lambda$.
2. Derive part 2 of @lem:dnsk-maximal from it.
:::

::: exercise exr:dnsk-joint {level=2}
Let $\sigma = 1$ and $M_n = \max_{k \le n} S_k$. Show that $(M_n, S_n) / \sqrt n$ converges in law, and find the limit of $\mathbb{P}(M_n \ge \sqrt n, \, S_n \le 0)$.
:::

::: exercise exr:dnsk-uniform-embedding {level=2}
Embed the uniform law on $[-1, 1]$ as in @thm:dnsk-skorokhod-embedding.

1. Find the density of $(U, V)$ and check that its integral is $1$.
2. Compute $\mathbb{P}(V > \frac12)$. Why is it larger than $\frac12$?
3. Show that $\tau$ is at most the exit time from $(-1, 1)$. Find $\mathbb{E}[\tau]$.
:::

::: exercise exr:dnsk-last-zero {level=2}
Let $S$ be the simple walk with the steps $\pm 1$.

1. Show with @lem:dnsk-simple-walk that $\mathbb{P}(S_1 \ge 0, \ldots, S_{2m} \ge 0) = u_{2m}$, and that $\mathbb{P}(S_1 \ne 0, \ldots, S_{2m} \ne 0) = u_{2m}$.
2. Let $2k$ be the time of the last zero of $S$ up to the time $2n$. Show that its law is $u_{2k} u_{2n-2k}$, $0 \le k \le n$.
:::

::: exercise exr:dnsk-bounded-steps {level=3}
1. Let $X_n$ be random elements of $C[0, 1]$ with $X_n(0) = 0$, such that for each $\varepsilon > 0$
$$ \lim_{\delta \to 0} \limsup_{n \to \infty} \ \sup_{0 \le s \le 1 - \delta} \frac1\delta \, \mathbb{P}\big(\max_{s \le t \le s + \delta} \lvert X_n(t) - X_n(s) \rvert \ge \varepsilon\big) = 0 . $$
Show that their laws are tight.
2. Let $\xi_1, \xi_2, \ldots$ be independent with perhaps different laws, with the mean $0$, the variance $1$ and $\lvert \xi_k \rvert \le c$. Define $\widetilde{W}_n$ from their sums as in @def:dnsk-rescaled-walk, with $\sigma = 1$. Show that $\widetilde{W}_n \Rightarrow B$.
:::

::: exercise exr:dnsk-exponential-ks {level=3}
Let $E_1, E_2, \ldots$ be independent exponential variables with the mean $1$, and let $T_k = E_1 + \cdots + E_k$.

1. Show that $(T_1, \ldots, T_n) / T_{n+1}$ has the law of the order statistics $(U_{(1)}, \ldots, U_{(n)})$ of $n$ independent uniform points on $[0, 1]$.
2. Let $F_n$ be the empirical distribution function of these points, and $D_n = \sup_t \lvert F_n(t) - t \rvert$. Show that $\lvert D_n - \max_{i \le n} \lvert U_{(i)} - \frac{i}{n+1} \rvert \rvert \le \frac{1}{n+1}$.
3. Deduce from @thm:dnsk-donsker that $\sqrt n \, D_n \Rightarrow \max_{t \le 1} \lvert B_t - t B_1 \rvert$.
:::

::: exercise exr:dnsk-embedding-rate {level=3}
Let $\mathbb{E}[\xi_1^4] < \infty$ and $\sigma = 1$, and let $\tau_n$ be as in @thm:dnsk-skorokhod-embedding.

1. Show that $\mathbb{E}[\tau_1^2] \le 4 \, \mathbb{E}[\xi_1^4]$. Use the martingale $B_t^4 - 6 t B_t^2 + 3 t^2$ and the inequality of Cauchy and Schwarz.
2. Show that for each $\eta > 0$ there is a $C$ with $\mathbb{P}(\lvert B_{\tau_n} - B_n \rvert > C n^{1/4}) \le \eta$ for all $n$.
:::

::: exercise exr:dnsk-limit-points {level=3}
Show that almost surely the set of the limit points of $S_n / (\sigma \psi(n))$ is the interval $[-1, 1]$.
:::

::: exercise exr:dnsk-donsker-paper {level=4 source=donsker1951}
Read the paper of Donsker [@donsker1951].

1. For which functionals and under which conditions on the steps does he state his theorem? Compare with @cor:dnsk-functionals.
2. Does he use tightness? Which step of his paper does the work of @lem:dnsk-maximal?
:::

::: exercise exr:dnsk-strassen {level=4 source=strassen1964}
1. Let $\sigma = 1$ and $S_k = B_{\tau_k}$. Show that $\max_{k \le n} \lvert S_k - B_k \rvert / \psi(n) \to 0$ almost surely.
2. Let $x_n$ be the path $x_n(t) = \sqrt n \, \widetilde{W}_n(t) / \psi(n)$ in $C[0, 1]$. Read the paper of Strassen [@strassen1964]. Which set of paths takes the place of the interval in @exr:dnsk-limit-points?
:::

::: exercise exr:dnsk-distance {level=2 compute=true}
Compute the largest distance over $a$ between $\mathbb{P}(\max_{k \le n} S_k \le a \sqrt n)$ and $2 \Phi(a) - 1$ for $n = 10, 100, 1000$. Do it exactly for the steps $\pm 1$, and by simulation for the steps $E - 1$. How fast does it decrease, and where is it attained?
:::

::: exercise exr:dnsk-lean {level=2 lean=true}
Prove in Lean Prokhorov's theorem for the laws on $C[0, 1]$: a set of laws is tight if and only if its closure is compact. Mathlib has the two directions for general spaces.

```lean
import Mathlib.MeasureTheory.Measure.Prokhorov
import Mathlib.MeasureTheory.Constructions.BorelSpace.ContinuousMap
import Mathlib.Topology.ContinuousMap.Compact
open MeasureTheory

example [MeasurableSpace C(unitInterval, ℝ)] [BorelSpace C(unitInterval, ℝ)]
    (S : Set (ProbabilityMeasure C(unitInterval, ℝ))) :
    IsTightMeasureSet {((μ : ProbabilityMeasure C(unitInterval, ℝ)) :
      Measure C(unitInterval, ℝ)) | μ ∈ S} ↔ IsCompact (closure S) := by
  sorry
```
:::

::: exercise exr:dnsk-change-point {level=2 compute=true}
Let $x_1, \ldots, x_n$ be i.i.d. with a variance $\sigma^2 \in (0, \infty)$, and let $S_k$ be their partial sums. Let $R_n = \max_{k \le n} \lvert S_k - \frac kn S_n \rvert / (\hat\sigma \sqrt n)$, where $\hat\sigma^2 = \frac1n \sum_{k \le n} \big(x_k - \frac1n S_n\big)^2$.

1. Show that $R_n \Rightarrow \max_{t \le 1} \lvert B_t - t B_1 \rvert$. The mean need not be $0$.
2. Take the $190$ gaps between the coal mining disasters of @ex:ppp-coal. Compute $R_n$ and the index $k$ of the maximum. Do the gaps have one law?
:::
