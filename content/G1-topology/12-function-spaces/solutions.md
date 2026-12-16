---
title: Solutions
---

## Check yourself

::: answer chk:fsp-pointwise
1. Yes, to the map $0$: for each $x$ the numbers $x/n$ tend to $0$. By @prop:fsp-pointwise-product the sequence converges to $0$ in $\mathbb{R}^{\mathbb{R}}$.
2. Yes, to $0$. At $x = 0$ all the values are $0$. At $x > 0$ we have $1/n < x$ for large $n$, and then $f_n(x) = 0$. The values $n$ grow, but each point sees only one of them.
3. Yes. The map $f \mapsto f(1) - f(0)$ is continuous, since each projection is continuous, and the set is the preimage of the closed set $[0, \infty)$.
:::

::: answer chk:fsp-uniform
1. Not uniformly: for each $n$ the value at $x = n \pi/2$ is $1$, so $\rho(f_n, 0) = 1$. In the topology of compact convergence, yes: on $[-a, a]$ we have $|\sin(x/n)| \le a/n$.
2. No. On the compact space $[0, 1]$ this is uniform convergence, by @prop:fsp-comparison. A uniform limit is also the pointwise limit, which is not continuous, and @thm:nsp-uniform-limit forbids this.
3. Take $K = \{ 1, 2 \}$ and $\varepsilon = 1$. If $|g(x)| < 1$ for $x = 1, 2$, then $|g(1)| < 1$ and $|g(2)| < 3$.
:::

::: answer chk:fsp-compact-open
1. It is the set of the continuous functions with $f(x) > 0$ for all $x$. It is open in the uniform metric: $f$ has a minimum $m > 0$ on $[0, 1]$, and the ball of radius $\min(m, 1)$ about $f$ lies in the set.
2. A map sends $K \cup K'$ into $U$ exactly when it sends $K$ into $U$ and $K'$ into $U$.
3. Yes. The map $f \mapsto f(0)$ is continuous, since $V(\{ 0 \}, U)$ is open, and the set is the preimage of the closed set $\{ 0 \}$.
:::

::: answer chk:fsp-evaluation
1. The map $y \mapsto 2 y$.
2. $H(x, t) = (1 - t) x$. Then $H_0$ is the identity and $H_1 = 0$.
3. Yes: the map $(t, x) \mapsto t x$ is continuous, so $\gamma$ is continuous by part 1 of @thm:fsp-exponential-law. For the uniform metric it is not a path: for $s \ne t$ we have $\rho(\gamma(s), \gamma(t)) = \sup_x \min(|s - t| |x|, 1) = 1$.
:::

::: answer chk:fsp-ascoli
1. Yes: $|f(y) - f(x)| = |y - x|$ for each map of the family, so $\delta = \varepsilon$ works. The values at $x$ lie in $[x, x + 1]$, so the family is pointwise bounded, and its closure is compact by @thm:fsp-ascoli.
2. No: the values at each point fill $\mathbb{R}$. The family is equicontinuous, so its closure is not compact only because of the missing bound.
3. Each open cover has a member that contains the limit. This member contains all the terms from some index on, and finitely many more members cover the other terms. If $X$ is locally compact Hausdorff, @thm:fsp-ascoli then shows that the sequence is equicontinuous.
:::

::: answer chk:fsp-looking-back
1. The Ascoli theorem (@thm:fsp-ascoli) uses Tychonoff's theorem for the product $\prod_x C_x$. The exponential law (@thm:fsp-exponential-law) uses the tube lemma in part 1.
2. Chapter 5 defined local compactness and proved the tube lemma, and Chapter 11 gave the small compact closures of @lem:cplt-lch-closures, which the proof of @thm:fsp-evaluation uses.
:::

## Exercises

::: solution exr:fsp-neighbourhoods
A pointwise neighbourhood is $\{ g : |g(0)| < 1 \}$. A neighbourhood for compact convergence is $B_{[-1, 1]}(0, 1)$, the set of the maps with $|g(x)| < 1$ on $[-1, 1]$. A uniform neighbourhood is the ball $\{ g : \rho(g, 0) < 1/2 \}$. The map $g(x) = x^2/100$ lies in the first two, since $g(0) = 0$ and $|g| \le 1/100$ on $[-1, 1]$. It is not in the third: $g(x) \ge 1$ for $|x| \ge 10$, so $\rho(g, 0) = 1$.
:::

::: solution exr:fsp-powers
Pointwise, yes: $x^n \to 0$ for each $x \in [0, 1)$. In the compact-open topology, yes: a compact $K \subseteq [0, 1)$ has a largest point $a < 1$, so $\sup_K x^n = a^n \to 0$, and @thm:fsp-compact-open-metric gives convergence to $0$. In the uniform metric, no. A uniform limit is also a pointwise limit, so it would be $0$, but $\sup_{[0, 1)} x^n = 1$ for each $n$. So $\rho(f_n, 0) = 1$.
:::

::: solution exr:fsp-homotopy-plane
Let $H((\cos s, \sin s), t) = (2 t + \cos s, \sin s)$. It is continuous, $H_0 = f$ and $H_1 = g$. Each $H_t$ is the circle $f$ moved by the vector $(2 t, 0)$, so each $H_t$ is injective.
:::

::: solution exr:fsp-pointwise-product
Let $f_i \to f$ and $x \in X$. Let $U$ be an open set of $Y$ with $f(x) \in U$. The set $\{ g : g(x) \in U \}$ is an open neighbourhood of $f$, so by @def:fil-net-limit it holds $f_i$ for all $i$ from some index on. Then $f_i(x) \in U$ for these $i$, so $f_i(x) \to f(x)$.

Conversely, let $f_i(x) \to f(x)$ for each $x$, and let $W$ be a neighbourhood of $f$. It contains a basic set $\{ g : g(x_k) \in U_k \text{ for } k = 1, \dots, m \}$ that contains $f$. For each $k$ there is an index $i_k$ with $f_i(x_k) \in U_k$ for all $i \ge i_k$. The index set is directed, so some $i_0$ satisfies $i_0 \ge i_k$ for each $k$. For $i \ge i_0$ the map $f_i$ lies in the basic set, so $f_i \to f$.
:::

::: solution exr:fsp-discrete
Each subset of $X$ is open, so each preimage is open, and each map is continuous. Each point of $X$ is an open set, so finitely many points cover a compact set of $X$, and the set is finite. For $K = \{ x_1, \dots, x_k \}$,
$$ V(K, U) = \{ f : f(x_1) \in U \} \cap \dots \cap \{ f : f(x_k) \in U \} , $$
a finite intersection of subbasic sets of the product topology. Conversely, each subbasic set $\{ f : f(x) \in U \}$ of the product topology is $V(\{ x \}, U)$. So each subbasis lies in the other topology, and the two topologies are equal.
:::

::: solution exr:fsp-convex
Let $f, g \colon X \to C$ be continuous, and let $H(x, t) = (1 - t) f(x) + t g(x)$. Since $C$ is convex, $H(x, t) \in C$. The map $H$ is continuous, since sums and products of continuous maps are continuous. So $H$ is a homotopy from $f$ to $g$. By part 1 of @thm:fsp-exponential-law the map $t \mapsto H_t$ is a path in $C(X, C)$ from $f$ to $g$. So $C(X, C)$ is path-connected when $C$ is nonempty. This half of @prop:fsp-homotopy-paths needs no condition on $X$, so the result holds for each space $X$.
:::

::: solution exr:fsp-lean
Mathlib gives $C(X, Y)$ the compact-open topology. Evaluation is `continuous_eval`, and the two halves of the exponential law are `ContinuousMap.curry` and `ContinuousMap.uncurry`.

```lean
import Mathlib

theorem fsp_eval {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] [LocallyCompactSpace X] :
    Continuous (fun p : C(X, Y) × X => p.1 p.2) :=
  continuous_eval

theorem fsp_curry {X Y Z : Type*} [TopologicalSpace X] [TopologicalSpace Y] [TopologicalSpace Z]
    (f : C(X × Y, Z)) : ∃ g : C(X, C(Y, Z)), ∀ x y, g x y = f (x, y) :=
  ⟨f.curry, fun _ _ => rfl⟩

theorem fsp_uncurry {X Y Z : Type*} [TopologicalSpace X] [TopologicalSpace Y] [TopologicalSpace Z]
    [LocallyCompactSpace Y] (g : C(X, C(Y, Z))) : ∃ f : C(X × Y, Z), ∀ x y, f (x, y) = g x y :=
  ⟨g.uncurry, fun _ _ => rfl⟩

#print axioms fsp_eval
#print axioms fsp_curry
#print axioms fsp_uncurry
```

The last three lines print:

```text
'fsp_eval' depends on axioms: [propext, Classical.choice, Quot.sound]
'fsp_curry' depends on axioms: [propext, Classical.choice, Quot.sound]
'fsp_uncurry' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Mathlib's `LocallyCompactSpace` asks only that each point has a basis of compact neighbourhoods, with no Hausdorff condition, so these statements are a little more general than @thm:fsp-evaluation. The two maps `curry` and `uncurry` agree with $f$ and $g$ by definition, so `rfl` closes the equations. The proofs that they are continuous use `Classical.choice` through the general facts on compact sets.
:::

::: solution exr:fsp-closure-dense
Let $h \in \mathbb{R}^{[0, 1]}$, and let $W$ be a neighbourhood of $h$. It contains a basic set given by points $x_1 < \dots < x_k$ and open intervals $U_i \ni h(x_i)$. Let $g$ be the map that is $h(x_1)$ on $[0, x_1]$, $h(x_k)$ on $[x_k, 1]$, and linear on each $[x_i, x_{i + 1}]$ with $g(x_i) = h(x_i)$. Then $g$ is continuous and $g(x_i) = h(x_i) \in U_i$, so $g \in W$. Each neighbourhood of each point meets $C([0, 1], \mathbb{R})$, so this set is dense.
:::

::: solution exr:fsp-eval-rationals
First, a compact $K \subseteq \mathbb{Q}$ has empty interior. If $K$ contains $(a, b) \cap \mathbb{Q}$ with $a < b$, take an irrational $r \in (a, b)$ and rationals $q_n \in (a, b)$ with $q_n \to r$. Each subsequence of $(q_n)$ tends to $r$ in $\mathbb{R}$, so it has no limit in $\mathbb{Q}$. A compact metric space is sequentially compact, so this is a contradiction.

Let $0$ also denote the zero map, and suppose $\operatorname{ev}$ is continuous at $(0, 0)$. There are a neighbourhood $W$ of the zero map and an open $N \ni 0$ in $\mathbb{Q}$ with $\operatorname{ev}(W \times N) \subseteq (-1, 1)$. We can take $W = V(K_1, U_1) \cap \dots \cap V(K_m, U_m)$ with $0 \in U_j$ for each $j$. Let $K = K_1 \cup \dots \cup K_m$, a compact set. It has empty interior, so some $q \in N$ is not in $K$. If $K$ is empty, let $g = 2$. Otherwise $K$ is closed, so $d(q, K) > 0$. Let
$$ g(x) = 2 \min \bigl( 1, d(x, K)/d(q, K) \bigr) . $$
Then $g$ is continuous, $g = 0$ on each $K_j$, so $g \in W$, and $g(q) = 2$. So $\operatorname{ev}(g, q) \notin (-1, 1)$, a contradiction.
:::

::: solution exr:fsp-metric-r
Write $p_n(f, g) = \min(\sup_{|x| \le n} |f(x) - g(x)|, 1)$. Each $p_n$ is symmetric and satisfies the triangle inequality, so $D$ does too, and $D \le 1$. If $D(f, g) = 0$, then $f = g$ on each $[-n, n]$, so $f = g$. So $D$ is a metric.

The topologies agree. Let $0 < \varepsilon < 1$ and $K \subseteq [-n, n]$ compact. If $D(f, g) < 2^{-n} \varepsilon$, then $p_n(f, g) < \varepsilon$, so $g \in B_K(f, \varepsilon)$. So each set $B_K(f, \varepsilon)$ is open for $D$, since each of its points $g$ has such a set $B_K(g, \delta)$ inside it. Conversely, let $r > 0$ and take $N$ with $2^{-N} < r/2$. If $g \in B_{[-N, N]}(f, r/2)$, then $p_n(f, g) < r/2$ for $n \le N$, and
$$ D(f, g) < \sum_{n \le N} 2^{-n} \frac{r}{2} + \sum_{n > N} 2^{-n} < \frac{r}{2} + 2^{-N} < r . $$
So each $D$-ball is open for compact convergence. By @thm:fsp-compact-open-metric this is the compact-open topology.

Let $(f_k)$ be a Cauchy sequence for $D$. The first estimate shows that $(f_k)$ is uniformly Cauchy on each $[-n, n]$. By @prop:nsp-uniformly-cauchy it converges uniformly on $[-n, n]$, and the limits on the intervals agree. So $f_k \to f$ uniformly on each $[-n, n]$, and $f$ is continuous on each $(-n, n)$ by @thm:nsp-uniform-limit. So $f$ is continuous, and $D(f_k, f) \to 0$ by the second estimate.
:::

::: solution exr:fsp-regular
The set $\{ f : f(K) \subseteq F \}$ is closed for each $K \subseteq X$ and each closed $F$. Its complement is the union over $x \in K$ of the open sets $V(\{ x \}, Y \setminus F)$.

The space $Y$ is regular, so it is a Hausdorff space, and $C(X, Y)$ is a Hausdorff space by @prop:fsp-hausdorff. So it is a $T_1$ space, and we can use @prop:sax-regular-nbhd. Let $f \in W = V(K_1, U_1) \cap \dots \cap V(K_m, U_m)$. Fix $j$. Each $y \in f(K_j)$ has an open $O_y \ni y$ with $\overline{O_y} \subseteq U_j$. Finitely many of these sets cover the compact set $f(K_j)$; let $O_j$ be their union. Then $\overline{O_j}$ is the union of their closures, so $\overline{O_j} \subseteq U_j$. Now
$$ f \in V(K_j, O_j) \subseteq \{ g : g(K_j) \subseteq \overline{O_j} \} \subseteq V(K_j, U_j) . $$
The intersection over $j$ of the middle sets is a closed set. It contains the open set $\bigcap_j V(K_j, O_j) \ni f$, and it lies in $W$. So $C(X, Y)$ is regular.
:::

::: solution exr:fsp-ascoli-sin
The family is not equicontinuous at $0$. Let $N$ be a neighbourhood of $0$, and take $y \in N$ with $y > 0$. For $t = \pi/(2 y)$ we have $|f_t(y) - f_t(0)| = 1$. So no $N$ works for $\varepsilon = 1/2$. By @thm:fsp-ascoli the closure of the family is not compact.

The map $(t, x) \mapsto \sin(t x)$ is continuous on $[-1, 1] \times \mathbb{R}$. By part 1 of @thm:fsp-exponential-law the map $t \mapsto f_t$ from $[-1, 1]$ to $C(\mathbb{R}, \mathbb{R})$ is continuous. So its image $\{ f_t : |t| \le 1 \}$ is compact by @thm:tcpt-image.
:::

::: solution exr:fsp-fox-paper
Fox takes a space $X$, a space $Y$ and the set $F$ of the continuous maps $X \to Y$. A map $h \colon X \times T \to Y$ that is continuous in $x$ gives a map $h^* \colon T \to F$. He asks for a topology on $F$ for which $h^*$ is continuous exactly when $h$ is continuous, for all spaces $T$ [@fox1945]. For $T = [0, 1]$, $h$ is a homotopy and $h^*$ is a path in $F$, so such a topology makes homotopies the same as paths. This is @prop:fsp-homotopy-paths.

Fox notes that the compact-open topology has this property when $X$ is locally compact. This is @thm:fsp-exponential-law with the factors in the other order. He also shows that for a separable metric space $X$ such a topology exists only when $X$ is locally compact. So part 2 of our theorem needs its condition on $Y$ in general.
:::

::: solution exr:fsp-arens-paper
Let $\tau$ be a topology on $C(X, Y)$ for which $\operatorname{ev}$ is continuous. We show that each $V(K, U)$ is open for $\tau$. Let $f \in V(K, U)$. For each $x \in K$, $\operatorname{ev}(f, x) = f(x) \in U$. By the continuity of $\operatorname{ev}$ there are a $\tau$-open $W_x \ni f$ and an open $N_x \ni x$ with $g(y) \in U$ for all $g \in W_x$ and $y \in N_x$. This is the tube lemma for the compact set $\{ f \} \times K$. Finitely many sets $N_{x_1}, \dots, N_{x_m}$ cover $K$. Let $W = W_{x_1} \cap \dots \cap W_{x_m}$, a $\tau$-open set that contains $f$. For $g \in W$ and $y \in K$, take $i$ with $y \in N_{x_i}$; then $g(y) \in U$. So $W \subseteq V(K, U)$, and $V(K, U)$ is $\tau$-open.

So $\tau$ is finer than the compact-open topology, with no condition on $X$. For a locally compact Hausdorff $X$ the compact-open topology itself makes $\operatorname{ev}$ continuous (@thm:fsp-evaluation). So it is the coarsest such topology [@arens1946].
:::

::: solution exr:fsp-ascoli-paper
Ascoli studies a family of curves $y = f(x)$ on a closed interval $[a, b]$ [@ascoli1884]. His condition asks that for each $\varepsilon > 0$ there is one $\delta > 0$ with $|f(x) - f(x')| < \varepsilon$ whenever $|x - x'| < \delta$, for all the curves of the family at once. In the words of N3 the family is uniformly equicontinuous (@def:asc-uniformly-equicontinuous). On the compact interval this is the same as equicontinuity at each point (@thm:asc-uniform-equicontinuity), so in the words of this chapter the family is equicontinuous. With a bound on the values, Ascoli's theorem gives a uniformly convergent subsequence, and Arzelà proved the converse [@arzela1895].
:::
