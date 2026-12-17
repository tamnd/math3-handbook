---
title: Exercises
---

::: exercise exr:omeas-rationals-cover {level=1}
Let $q_1, q_2, \dots$ list the rationals in $[0, 1]$.

1. Cover the first ten of them by intervals of total length at most $0.01$, and say how to continue so that the total length of all the intervals stays at most $0.01$.
2. Show that the irrationals in $[0, 1]$ have outer measure $1$.
:::

::: exercise exr:omeas-no-seven {level=1}
Let $A$ be the set of $x \in [0, 1]$ that have a decimal expansion with no digit $7$. Show that $m^*(A) = 0$. How many intervals of length $10^{-3}$ cover $A$, and what is their total length?
:::

::: exercise exr:omeas-floor {level=1}
Let $F(x) = \lfloor x \rfloor$. Find $\mu_F((0, \frac52])$, $\mu_F([0, 1))$ and $\mu_F(\{3\})$. Show that $\mu_F(B)$ is the number of integers in $B$ for every Borel set $B$.
:::

::: exercise exr:omeas-restrict-outer {level=2}
Let $\mu^*$ be an outer measure on $X$, let $Y \subseteq X$, and let $\nu^*(E) = \mu^*(E \cap Y)$ for $E \subseteq X$.

1. Show that $\nu^*$ is an outer measure and that every $\mu^*$-measurable set is $\nu^*$-measurable.
2. Let $\mu^* = m^*$ and $Y = [0, 1]$. Find a set that is $\nu^*$-measurable but not Lebesgue measurable.
:::

::: exercise exr:omeas-g-delta {level=2}
Find a $G_\delta$ set $G$ with $\mathbb{Q} \subseteq G$ and $m(G) = 0$, and an $F_\sigma$ set $H$ with $H \subseteq [0, 1] \setminus \mathbb{Q}$ and $m(H) = 1$. Is $G$ countable?
:::

::: exercise exr:omeas-simple-outer {level=2}
Let $X = \{1, 2, 3\}$. For each set function below, check that it is an outer measure and find all its Carathéodory measurable sets.

1. $\mu^*(\emptyset) = 0$ and $\mu^*(E) = 1$ for $E \ne \emptyset$.
2. $\mu^*(\emptyset) = 0$, $\mu^*(E) = 1$ if $E$ has one or two points, and $\mu^*(X) = 2$.
3. $\mu^*(E) = 1$ if $1 \in E$ and $\mu^*(E) = 0$ otherwise.
:::

::: exercise exr:omeas-stieltjes-points {level=2}
Let $F$ be increasing and right continuous, and write $F(a-)$ for the limit of $F(x)$ as $x$ increases to $a$.

1. Show that $\mu_F(\{a\}) = F(a) - F(a-)$, $\mu_F((a, b)) = F(b-) - F(a)$ and $\mu_F([a, b]) = F(b) - F(a-)$.
2. Show that $\mu_F$ has no atoms exactly when $F$ is continuous.
3. Show that $\mu_F$ has at most countably many atoms.
:::

::: exercise exr:omeas-left-continuous {level=2}
Let $F(x) = 0$ for $x \le 0$ and $F(x) = 1$ for $x > 0$. This $F$ is increasing but not right continuous. Define $\mu_0((a, b]) = F(b) - F(a)$ on intervals, as in @def:omeas-stieltjes.

1. Write $(0, 1]$ as a disjoint union of intervals $(a_j, b_j]$ with $\sum_j \mu_0((a_j, b_j]) \ne \mu_0((0, 1])$. So $\mu_0$ is not a premeasure.
2. Let $\tilde F$ be the right continuous function equal to $F$ away from $0$. Which measure is $\mu_{\tilde F}$?
:::

::: exercise exr:omeas-finite-union {level=2}
Let $E \subseteq \mathbb{R}$ be Lebesgue measurable with $m(E) < \infty$, and let $\varepsilon > 0$. Show that there is a finite union $J$ of open intervals with $m(E \triangle J) < \varepsilon$. Use @thm:omeas-regularity and the fact that an open subset of $\mathbb{R}$ is a countable disjoint union of open intervals.
:::

::: exercise exr:omeas-quantile-examples {level=2}
Find the quantile function $G$ of @prop:omeas-quantile and check @eq:omeas-quantile for one set $B$ in each case.

1. $F$ is the distribution function of a fair die, with jumps of $\frac16$ at $1, 2, \dots, 6$.
2. $F$ is the Cantor function on $[0, 1]$, with $F = 0$ for $x < 0$ and $F = 1$ for $x > 1$. Find $G(\frac12)$ and $G(\frac14)$, and show that $G(u)$ lies in the Cantor set for every $u \in (0, 1)$.
:::

::: exercise exr:omeas-dyadic-counts {level=2 compute=true}
Let $A_k(K)$ be the outer dyadic area of a set $K \subseteq \mathbb{R}^2$, as in @alg:omeas-dyadic.

1. Show that $A_k(K) \to m(K)$ for every compact set $K$. Compare with @prop:omeas-jordan, which needs the inner counts as well.
2. Run `DyadicCounts` from `examples/N6/outer` for the unit disc. For which $k$ does the gap between the outer and inner areas first drop below $0.01$?
3. Run it for the fat Cantor strip $S \times [0, 1]$ of @sec:omeas-rn for $k \le 10$. How does the error $A_k - \frac12$ change when $k$ grows by $2$? Compare with the disc.
:::

::: exercise exr:omeas-lean {level=2 lean=true}
In Lean with Mathlib, `volume` is Lebesgue measure on `ℝ`. Prove:

1. `volume (Set.Icc (1 : ℝ) 3) = 2`;
2. `volume ({a} : Set ℝ) = 0` for every `a : ℝ`;
3. `volume (Set.Ioc (0 : ℝ) 1 ∪ Set.Ioc 2 4) = 3`.

Use `Real.volume_Icc`, `Real.volume_Ioc`, `MeasureTheory.measure_singleton` and `MeasureTheory.measure_union`.
:::

::: exercise exr:omeas-lebesgue-original {level=3}
Let $A \subseteq [a, b]$. Show that $A$ is Lebesgue measurable if and only if @eq:omeas-lebesgue-original holds. For the hard direction, take Borel sets $G \supseteq A$ and $H \supseteq [a, b] \setminus A$ inside $[a, b]$ with $m(G) = m^*(A)$ and $m(H) = m^*([a, b] \setminus A)$, and look at $G \cap H$.
:::

::: exercise exr:omeas-completion {level=3}
Let $\mu_0$ be a $\sigma$-finite premeasure on an algebra $\mathcal{A}$ of subsets of $X$, let $\mu^*$ be its outer measure @eq:omeas-induced-outer, and let $\mu$ be the measure on $\mathcal{M}_{\mu^*}$ of @thm:omeas-extension.

1. Let $E \in \mathcal{M}_{\mu^*}$ with $\mu(E) < \infty$. Show that there is $B \in \sigma(\mathcal{A})$ with $E \subseteq B$ and $\mu(B \setminus E) = 0$.
2. Show that every $E \in \mathcal{M}_{\mu^*}$ has the form $B \setminus N$, where $B \in \sigma(\mathcal{A})$ and $N$ is a subset of a set $Z \in \sigma(\mathcal{A})$ with $\mu(Z) = 0$.
3. What does this say for $\mathcal{L}$ and the Borel sets?
:::

::: exercise exr:omeas-non-borel {level=3}
Let $c$ be the Cantor function and $\varphi(x) = x + c(x)$ for $x \in [0, 1]$.

1. Show that $\varphi$ is a continuous, strictly increasing map of $[0, 1]$ onto $[0, 2]$, and that $m(\varphi(C)) = 1$ for the Cantor set $C$.
2. Show that every set $P$ with $m^*(P) > 0$ contains a set that is not Lebesgue measurable. Use a Vitali set $V$ and the sets $P \cap (V + q)$.
3. Let $W \subseteq \varphi(C)$ be not measurable and $A = \varphi^{-1}(W)$. Show that $A$ is Lebesgue measurable but not a Borel set.
:::

::: exercise exr:omeas-steinhaus {level=3}
Let $E \subseteq \mathbb{R}$ be Lebesgue measurable with $m(E) > 0$. Show that the set $E - E = \{ x - y : x, y \in E \}$ contains an interval $(-\delta, \delta)$. Start from a compact $K \subseteq E$ and an open $U \supseteq K$ with $0 < m(K)$ and $m(U) < 2 m(K)$.
:::

::: exercise exr:omeas-metric-outer {level=4}
An outer measure $\mu^*$ on $\mathbb{R}^n$ is a *metric outer measure* if $\mu^*(A \cup B) = \mu^*(A) + \mu^*(B)$ whenever the distance between $A$ and $B$ is positive. Show that every closed set, and so every Borel set, is Carathéodory measurable for a metric outer measure. For a closed set $F$ and a test set $E$, use the sets $R_j = \{ x \in E \setminus F : \frac{1}{j+1} \le d(x, F) < \frac1j \}$.
:::

::: exercise exr:omeas-caratheodory-linear {level=4}
For $E \subseteq \mathbb{R}^2$ and $\delta > 0$ let $\Lambda_\delta(E)$ be the infimum of $\sum_j \operatorname{diam} U_j$ over all countable covers of $E$ by sets $U_j$ of diameter less than $\delta$, and let $\Lambda(E) = \lim_{\delta \to 0} \Lambda_\delta(E)$. This is the linear measure of Carathéodory [@caratheodory1914].

1. Show that $\Lambda$ is a metric outer measure, so that its measurable sets contain the Borel sets by @exr:omeas-metric-outer.
2. Show that the segment $[0, 1] \times \{0\}$ has $\Lambda$ equal to $1$.
3. Show that the unit square has $\Lambda$ equal to $\infty$.
:::
