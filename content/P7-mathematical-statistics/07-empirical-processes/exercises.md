---
title: Exercises
---

::: exercise exr:dnkc-three-atoms {level=1}
Let $P$ have the mass $\frac12$ at $0$ and $\frac14$ at $1$ and at $2$. Find the bracketing number in $L_1(P)$ of the class of half-lines $\mathbf{1}_{(-\infty, t]}$ for $\varepsilon = \frac14$ and for $\varepsilon = 0.3$.
:::

::: exercise exr:dnkc-bridge-covariance {level=1}
Let $P$ be uniform on $[0, 1]$ and $f_t = \mathbf{1}_{(-\infty, t]}$. Find $\operatorname{Cov}(G_P f_s, G_P f_t)$ and compare it with the covariance of $W_t - t W_1$ for a Brownian motion $W$. Where is the variance largest?
:::

::: exercise exr:dnkc-size-three {level=1}
Two samples of size $3$ come from one continuous law. Find the law of their largest distance with @eq:dnkc-two-samples. Which orders of the six values give the distance $1$?
:::

::: exercise exr:dnkc-rational-intervals {level=1}
Let $\mathcal{F}$ hold the indicators of all finite unions of intervals with rational ends. Show that $\lVert P_n - P \rVert_{\mathcal{F}} = 1$ for the uniform law on $[0, 1]$ and every $n$. Is the supremum reached?
:::

::: exercise exr:dnkc-finite {level=2}
Let $\mathcal{F} = \{f_1, \ldots, f_m\}$ with $P f_i^2 < \infty$. Show that $\mathcal{F}$ is a Donsker class for $P$, first with @thm:dnkc-donsker and then with the central limit theorem only.
:::

::: exercise exr:dnkc-union {level=2}
Show that the union of two Donsker classes $\mathcal{F}$ and $\mathcal{G}$ for $P$ is a Donsker class for $P$. Hint: give a function of $\mathcal{F}$ and one of $\mathcal{G} \setminus \mathcal{F}$ the distance $1$.
:::

::: exercise exr:dnkc-one-side {level=2}
1. In @thm:dnkc-two-samples let $D^+$ be the largest value of $F_n - F_n'$. Show that $P(D^+ \ge \frac kn) = \binom{2n}{n+k} / \binom{2n}{n}$.
2. Show that $P(\sup B > x) = e^{-2x^2}$ for $x > 0$.
:::

::: exercise exr:dnkc-discs {level=2}
Show that the class of the indicators of all closed discs in the plane is a Donsker class for every $P$.
:::

::: exercise exr:dnkc-cramer-mises {level=2}
Let $F$ be continuous and $C_n = n \int (F_n - F)^2 \, dF$, the Cramér-von Mises statistic. Show that $C_n \Rightarrow \int_0^1 B(t)^2 \, dt$, and that $E \, C_n = \frac16$ for every $n$.
:::

::: exercise exr:dnkc-trimmed-mean {level=2}
Let $0 < \alpha < \frac12$ and $T(F) = \frac{1}{1 - 2\alpha} \int_\alpha^{1-\alpha} F^{-1}(u) \, du$. Let $F$ satisfy the hypothesis of @lem:dnkc-quantile on $[\alpha, 1 - \alpha]$. Find the Hadamard derivative of $T$ at $F$, and the limit law of $\sqrt n \, (T(F_n) - T(F))$. Compute the variance for $N(0, 1)$ and $\alpha = 0.1$.
:::

::: exercise exr:dnkc-lipschitz-functions {level=3}
Let $\mathcal{F}$ hold all $f : [0, 1] \to \mathbb{R}$ with $f(0) = 0$ and $\lvert f(s) - f(t) \rvert \le \lvert s - t \rvert$. Show that finitely many balls of radius $3 \varepsilon$ in the supremum distance cover $\mathcal{F}$, at most $3^{1/\varepsilon}$, and that $\mathcal{F}$ is a Donsker class for every $P$ on $[0, 1]$.
:::

::: exercise exr:dnkc-jump {level=3}
Let $X = 0$ with the chance $\frac12$, and let $X$ be uniform on $[0, 1]$ otherwise. Find the limit law of $S_n = \sqrt n \, \sup_t (F_n(t) - F(t))$: show that for $x > 0$ its distribution function is $\Phi(2x) - \frac12 e^{-2x^2}$. Compare the chances above $x = 1.2239$ with those for a continuous $F$. Hint: $(1 - t) \, W(t/(1-t))$ is a bridge on $[0, 1)$.
:::

::: exercise exr:dnkc-regression-jump {level=3}
Let $X$ be uniform on $[0, 1]$ and $Y = \mathbf{1}\{X > \theta_0\} + e$ with $0 < \theta_0 < 1$ and $e$ independent of $X$, $E e = 0$ and $E e^2 < \infty$. Let $\hat\theta_n$ minimize $\sum_i (Y_i - \mathbf{1}\{X_i > \theta\})^2$ over $[0, 1]$. Show with @thm:dnkc-rate that $n (\hat\theta_n - \theta_0) = O_P(1)$. Hint: $d(\theta) = \lvert \theta - \theta_0 \rvert^{1/2}$.
:::

::: exercise exr:dnkc-bridge-eigenvalues {level=4 source=andersondarling1952}
1. Show that $\int_0^1 (\min(s, t) - s t) \sin(\pi j s) \, ds = \frac{1}{\pi^2 j^2} \sin(\pi j t)$ for $j \ge 1$.
2. Show that $\int_0^1 B(t)^2 \, dt = \sum_{j \ge 1} Z_j^2 / (\pi^2 j^2)$ almost surely with independent $N(0, 1)$ variables $Z_j$.
3. Find the mean, the variance and the Laplace transform of this law.
:::

::: exercise exr:dnkc-normality-table {level=2 compute=true}
Extend @ex:dnkc-normality: find the 10, 5 and 1 percent points of $\hat D$ for $n = 20$. How often does the test at 5 percent reject for data from an exponential law?
:::

::: exercise exr:dnkc-lean {level=2 lean=true}
Prove @thm:dnkc-gc-bracketing in Lean from the strong law for the ends of the brackets. Here `E n f` is the mean of `f` over the first $n$ data, for one sequence of data. The proof needs only that it is monotone.

```lean
open MeasureTheory Filter Topology

example {S : Type*} [MeasurableSpace S] {P : Measure S} (E : ℕ → (S → ℝ) → ℝ)
    (hE : ∀ n, Monotone (E n)) (F : Set (S → ℝ)) (hF : ∀ f ∈ F, Integrable f P)
    (hB : ∀ ε > 0, ∃ B : Finset ((S → ℝ) × (S → ℝ)),
      (∀ b ∈ B, Integrable b.1 P ∧ Integrable b.2 P ∧ ∫ x, b.2 x ∂P < ∫ x, b.1 x ∂P + ε ∧
        Tendsto (E · b.1) atTop (𝓝 (∫ x, b.1 x ∂P)) ∧
        Tendsto (E · b.2) atTop (𝓝 (∫ x, b.2 x ∂P))) ∧
      ∀ f ∈ F, ∃ b ∈ B, b.1 ≤ f ∧ f ≤ b.2) :
    ∀ ε > 0, ∀ᶠ n in atTop, ∀ f ∈ F, |E n f - ∫ x, f x ∂P| < ε := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:dnkc-equicontinuity what equicontinuity forbids.
- **Discuss.** Why does the bootstrap work for the median and not for the best interval?
- **Project.** Take two samples that interest you. Find their largest distance and its exact chance. What do ties change?
