---
title: Exercises
---

::: exercise exr:kext-coin-cylinders {level=1}
In $\{0, 1\}^{\mathbb{N}}$, take the cylinders $\{\omega : (\omega(1), \ldots, \omega(n)) \in B\}$ with $n \ge 1$ and $B \subseteq \{0, 1\}^n$.

1. Show that these sets form an algebra.
2. Show that $\{\omega : \omega(k) = 1 \text{ for some } k\}$ is a countable union of them, but not one of them. So the algebra is not a σ-algebra.
:::

::: exercise exr:kext-coins-consistent {level=1}
For each $t \in T$ let $p_t \in [0, 1]$. For a list $t_1, \ldots, t_k$ of distinct times, let $\nu_{t_1 \ldots t_k}$ give the point $x \in \{0, 1\}^k$ the mass $\prod_i p_{t_i}^{x_i} (1 - p_{t_i})^{1 - x_i}$. Check @eq:kext-permute and @eq:kext-remove directly.
:::

::: exercise exr:kext-walk-positive {level=1}
For the Gaussian walk, show that $\mathbb{P}(S_1 > 0, \, S_2 > 0) = \frac38$. Use that $(S_1, S_2 - S_1)$ is a standard normal vector in the plane, whose law does not change under rotations.
:::

::: exercise exr:kext-sup-not-measurable {level=1}
Show with @thm:kext-countable-coordinates that $\{\omega \in \mathbb{R}^{[0, 1]} : \sup_t \omega(t) \le 1\}$ is not in $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$.
:::

::: exercise exr:kext-cylinder-product {level=2}
1. Prove part 2 of @prop:kext-cylinder-product in detail: the measurable cylinders of $E^T$ form an algebra.
2. Show that the one-point cylinders $\pi_t^{-1}(B)$ do not form an algebra when $T$ has two points and $\mathcal{E}$ has a set other than $\varnothing$ and $E$. Which family of finite intersections of them is a π-system that generates $\mathcal{E}^{\otimes T}$?
:::

::: exercise exr:kext-gaussian-consistent {level=2}
1. Let $(X_t)_{t \in T}$ be a process such that $(X_t)_{t \in J}$ is a Gaussian vector for each finite $J$. Show that $K(s, t) = \operatorname{Cov}(X_s, X_t)$ is positive semidefinite, and that the finite-dimensional distributions are the laws $\mathcal{N}(m_J, K_J)$ of @prop:kext-gaussian-consistent with $m(t) = \mathbb{E} X_t$.
2. Show that $K(s, t) = \cos(s - t)$ is positive semidefinite on $\mathbb{R}$, with the process $X_t = Z_1 \cos t + Z_2 \sin t$ for independent standard normal $Z_1, Z_2$.
:::

::: exercise exr:kext-markov-chain {level=2}
Let $P$ be the kernel on $\mathbb{N}$ with $P(0, 1) = 1$, and $P(x, x + 1) = p$ and $P(x, x - 1) = 1 - p$ for $x \ge 1$, with $p \in [0, 1]$.

1. With @thm:kext-extension and @ex:kext-markov-family, build a sequence $(X_n)$ with the laws @eq:kext-markov-fdd for $\mu = \delta_0$. Here $\mathbb{N}$ with the discrete metric is Polish.
2. Show that $\mathbb{P}(X_{n+1} = y \mid X_0, \ldots, X_n) = P(X_n, y)$ almost surely.
3. Find $\mathbb{P}(X_2 = 0)$ and $\mathbb{P}(X_4 = 0)$.
:::

::: exercise exr:kext-polya {level=2 compute=true}
Let $(X_n)_{n \ge 0}$ be the draws of Pólya's urn of @ex:kext-polya-kernels.

1. Show by induction on $n$ that a sequence of $n$ draws with $k$ red has the probability $k! \, (n - k)! / (n + 1)!$. Deduce that the draws are exchangeable.
2. Show that the number of red draws among the first $n$ is uniform on $\{0, \ldots, n\}$.
3. The fraction of red balls converges almost surely, by P3, Chapter 11. Show that its limit is uniform on $[0, 1]$.
4. Run `PolyaFraction` and `KSUniform` for $10^3$ runs of $10^3$ draws, and compare the Kolmogorov distance with that of $10^4$ runs.
:::

::: exercise exr:kext-not-measurable-sets {level=2}
Show with @thm:kext-countable-coordinates that none of these sets of paths is in $\mathcal{B}(\mathbb{R})^{\otimes [0, 1]}$:

1. the paths with $\omega(t) = 0$ for some $t$;
2. the increasing paths;
3. the bounded paths;
4. the paths that are Borel functions of $t$. Use a set $V \subseteq [0, 1]$ that is not Borel.
:::

::: exercise exr:kext-bridge {level=2}
Let $(B_t)$ be a Brownian motion and $X_t = B_t - t B_1$ for $t \in [0, 1]$.

1. Show that $\operatorname{Cov}(X_s, X_t) = \min(s, t) - st$. Deduce that this function is positive semidefinite on $[0, 1]$.
2. Use @cor:kext-existence to get a process with these finite-dimensional distributions, and find the variance of its value at the time $t$. Where is it largest?
:::

::: exercise exr:kext-ulam {level=3}
Ulam's lemma needs a complete metric. Take as known a set $V \subseteq [0, 1]$ such that $V$ and $[0, 1] \setminus V$ both have the Lebesgue outer measure $1$. Give $V$ the metric of the line and the trace of the Borel sets.

1. Show that $\mu(B \cap V) = \lambda(B)$, for Borel $B \subseteq [0, 1]$, is a well defined probability on the Borel sets of $V$.
2. Show that $\mu(K) = 0$ for each compact $K \subseteq V$. So @lem:kext-ulam fails on the separable metric space $V$.
3. Which step of the proof of @lem:kext-ulam fails for $V$?
:::

::: exercise exr:kext-extension-from-it {level=3}
Assume the general form of the Ionescu-Tulcea theorem in P3 (@thm:mkv-ionescu-tulcea), which has no condition on $E$ [@ionescutulcea1949]. Let $(\lambda_n)$ be laws on $\mathbb{R}^{n+1}$ with $\lambda_{n+1}(C \times \mathbb{R}) = \lambda_n(C)$.

1. Let $(Y_0, \ldots, Y_{n+1})$ have the law $\lambda_{n+1}$. With @thm:cexp-regular-exists, find a kernel $P_n$ from $\mathbb{R}^{n+1}$ to $\mathbb{R}$ such that $\lambda_{n+1}$ is given by @eq:kext-it-step.
2. Deduce @thm:kext-extension for $S = \mathbb{R}$ and $T = \mathbb{N}$.
:::

::: exercise exr:kext-countable-functions {level=3}
1. Let $f \colon E^T \to \mathbb{R}$ be measurable for $\mathcal{E}^{\otimes T}$. Show that there is a countable $T_0 \subseteq T$ such that $f(\omega) = f(\omega')$ whenever $\omega$ and $\omega'$ agree on $T_0$. Use the sets $\{f < q\}$ for rational $q$.
2. Let $(X_t)_{t \in [0, 1]}$ be a process whose paths are all continuous. Show that $\sup_t X_t$ is a random variable, and explain why this does not contradict @exr:kext-sup-not-measurable.
:::

::: exercise exr:kext-uncountable-coins {level=3}
Let $\mu$ be the law of independent fair coins $X_t$, $t \in [0, 1]$, on $\{0, 1\}^{[0, 1]}$.

1. Explain why $\mu$ exists.
2. Show that $\{\omega : \omega(t) = 1 \text{ for some } t\}$ is not in the product σ-algebra, and that it contains a set of the product σ-algebra with the probability $1$.
3. Suppose that $(t, \omega) \mapsto X_t(\omega)$ is measurable for $\mathcal{B}[0, 1] \otimes \mathcal{F}$. For each interval $A \subseteq [0, 1]$, find $\mathbb{E}\big[\big(\int_A (X_t - \frac12) \, dt\big)^2\big]$ with Fubini's theorem. Deduce that almost every path has $X_t = \frac12$ for almost every $t$, which is false. So no such process is jointly measurable.
:::

::: exercise exr:kext-doob1953 {level=4 source=doob1953}
Doob's book of 1953 builds a process from its finite-dimensional laws. Find where, and note what it assumes on the state space. Then show that some assumption is needed. Take as known that $[0, 1]$ is the disjoint union of sets $V_1, V_2, \ldots$ with the Lebesgue outer measure $\lambda^*(V_k) = 1$. Let $A_n = \bigcup_{k \ge n} V_k$, with the trace of the Borel sets.

1. Show that $P_n(B \cap A_n) = \lambda(B)$, for Borel $B \subseteq [0, 1]$, is a well defined probability on $A_n$.
2. Let $\mu_n$ be the image of $P_n$ under $x \mapsto (x, \ldots, x)$ in $A_1 \times \cdots \times A_n$. Show that the $\mu_n$ are consistent.
3. Show that no probability on $\prod_n A_n$ has the images $\mu_n$. Use the events $\{\omega_1 = \cdots = \omega_n\}$.

Here the spaces $A_n$ differ, while @def:kext-projective-family has one $E$. The definition and @thm:kext-extension carry over to products of different Polish spaces, with the same proof.
:::

::: exercise exr:kext-daniell1919 {level=4 source=daniell1919}
Daniell's paper of 1919 builds an integral in a space of infinitely many dimensions from integrals in finitely many. Read how he does it, and compare with @eq:kext-mu0. Then prove @thm:kext-extension for a compact metric space $S$ and $T = \mathbb{N}$ by integrals of functions:

1. Show that $S^{\mathbb{N}}$ is a compact metric space.
2. Let $\mathcal{C}$ be the functions $g \circ \pi_J$ with a finite $J$ and $g \in C(S^J)$. Show with @thm:sw-stone-weierstrass that $\mathcal{C}$ is dense in $C(S^{\mathbb{N}})$.
3. Show that $\Lambda(g \circ \pi_J) = \int g \, d\mu_J$ is well defined, positive and linear on $\mathcal{C}$, with $\lvert \Lambda f \rvert \le \lVert f \rVert_\infty$. Extend it to $C(S^{\mathbb{N}})$, and apply @thm:rmk-riesz.
:::

::: exercise exr:kext-brownian-grid {level=2 compute=true}
Use `CovMatrix`, `Cholesky` and `GaussianSample` with the covariance $\min(s, t)$ at the $1000$ times $k / 1000$.

1. Check that each entry of the factor $L$ on or below the diagonal is $\sqrt{1/1000}$.
2. Sample $2000$ vectors with seed $1$, and compute the sample variance of each of the $1000$ increments. Compare the mean, the smallest and the largest of them with $\frac{1}{1000}$.
3. Explain the spread of part 2 by the law of a sample variance of $2000$ normal values.
:::

::: exercise exr:kext-lean-unique {level=2 lean=true}
Mathlib proves that a finite measure on a product is fixed by its images on the finite subproducts, as `MeasureTheory.IsProjectiveLimit.unique`. Prove the form of @prop:kext-fdd-determine for a probability $\mu$.

```lean
open MeasureTheory

example {ι : Type*} {α : ι → Type*} [∀ i, MeasurableSpace (α i)]
    (μ ν : Measure (∀ i, α i)) [IsProbabilityMeasure μ]
    (h : ∀ I : Finset ι, μ.map I.restrict = ν.map I.restrict) : μ = ν := by
  sorry
```
:::
