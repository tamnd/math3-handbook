---
title: Exercises
---

::: exercise exr:mtop-open-closed-practice {level=1}
Decide whether each set is open, closed, both or neither in the given space.

1. $(0, 1]$, $\mathbb{Z}$, $\{1/n : n \ge 1\}$ and $\mathbb{R} \setminus \mathbb{Q}$ in $\mathbb{R}$.
2. $\{ (x, y) : xy > 1 \}$, $\{ (x, y) : x^2 + y^2 \le 1, \ x \ne 0 \}$ and $\mathbb{Q} \times \mathbb{Q}$ in $\mathbb{R}^2$.
3. $\{ x : x_1 > 0 \}$ and $\{ x : x_k > 0 \text{ for each } k \}$ in $\ell^\infty$.
:::

::: exercise exr:mtop-linf-limits {level=1}
Decide whether each sequence converges in $\ell^\infty$, and find the limit when it does.

1. $x_n = (\tfrac1n, \tfrac1n, \tfrac1n, \dots)$.
2. $x_n = (1, \tfrac12, \tfrac13, \dots, \tfrac1n, 0, 0, \dots)$.
3. $x_n = e^{(1)} + e^{(2)} + \dots + e^{(n)} = (1, \dots, 1, 0, 0, \dots)$, with $n$ ones.
4. Decide the same for the sequence of part 2 in $\ell^1$.
:::

::: exercise exr:mtop-closure-practice {level=1}
Find the interior, the closure and the boundary of each set.

1. $\mathbb{Q} \cap [0, 1]$ in $\mathbb{R}$.
2. $\{ (x, y) : y < x^2 \}$ in $\mathbb{R}^2$.
3. $\{ \tfrac1m + \tfrac1n : m, n \ge 1 \}$ in $\mathbb{R}$.
4. A set $A$ of a discrete space.
:::

::: exercise exr:mtop-boundary-closed {level=2}
Let $A \subseteq X$.

1. Show that $\partial A = \overline{A} \cap \overline{X \setminus A}$, and deduce that $\partial A$ is closed and $\partial A = \partial (X \setminus A)$.
2. Show that $\partial A = \emptyset$ exactly when $A$ is both open and closed.
3. Show that $\operatorname{int} A$, $\partial A$ and $\operatorname{int} (X \setminus A)$ are pairwise disjoint with union $X$.
4. Find a set $A$ of $\mathbb{R}$ with $\partial(\partial A) \ne \partial A$.
:::

::: exercise exr:mtop-derived-closed {level=2}
For $A \subseteq X$, let $A'$ be the set of the limit points of $A$, the derived set of Cantor.

1. Show that a finite set has no limit points, and deduce that it is closed.
2. Show that $A'$ is closed. If $x$ is a limit point of $A'$, show that each ball about $x$ contains infinitely many points of $A$.
3. Show that $\overline{A} = A \cup A'$ and $(A \cup B)' = A' \cup B'$.
:::

::: exercise exr:mtop-normed-ball-closure {level=2}
1. In $\mathbb{R}^n$ with $d_2$, in $\ell^\infty$ and in $C[a, b]$ with $d_\infty$, show that the closure of $B(x, r)$ is $\overline{B}(x, r)$ and the interior of $\overline{B}(x, r)$ is $B(x, r)$.
2. In $\mathbb{Q}$ with the 2-adic distance, show that $B(0, 1) = \overline{B}(0, \tfrac12)$, so that the ball $B(0, 1)$ is closed. Show that $1 \in \overline{B}(0, 1)$, and deduce that the closure of $B(0, 1)$ is not $\overline{B}(0, 1)$.
3. Show that in each ultrametric space each open ball is closed.
:::

::: exercise exr:mtop-integers-open {level=2}
1. Show that each subset of $\mathbb{Z}$ is open and closed in $\mathbb{Z}$, and that a sequence in $\mathbb{Z}$ converges exactly when it is constant from some index on.
2. On the positive integers let $d(m, n) = |\tfrac1m - \tfrac1n|$. Show that $d$ is a metric equivalent to the discrete metric, and that no inequality $\delta \le b\, d$ holds, where $\delta$ is the discrete metric.
3. Let $Y = [0, 1) \cup \{2\}$ with the distance of $\mathbb{R}$. Show that $\{2\}$ and $[0, 1)$ are both open and closed in $Y$.
:::

::: exercise exr:mtop-arctan-metric {level=2}
Let $d(x, y) = |\arctan x - \arctan y|$ for real $x$ and $y$.

1. Show that $d$ is a metric on $\mathbb{R}$ equivalent to the usual metric.
2. Show that $\mathbb{R}$ is bounded for $d$, and that $d$ is not comparable with the usual metric.
3. Show that for $d$ the sequence $x_n = n$ has terms that come close together, $d(x_m, x_n) \to 0$ as $m, n \to \infty$, and that it has no limit in $\mathbb{R}$.
:::

::: exercise exr:mtop-closed-lean {level=2 lean=true}
In Mathlib, `IsClosed s` says that a set `s` of a metric space is closed, and `Filter.Tendsto x Filter.atTop (nhds a)` says that the sequence `x` converges to `a`. Prove in Lean that `Metric.closedBall a r` is closed, and that if `x n ∈ s` for all `n` and `x` converges to `a`, with `s` closed, then `a ∈ s`.
:::

::: lean exr:mtop-closed-lean
:::

::: exercise exr:mtop-binary-compute {level=2 compute=true}
1. For $n \le 12$, list the $2^n$ words of $\{0, 1\}^n$, and check that any two different words are at $d_\infty$ distance 1.
2. Given a list $w_1, \dots, w_n$ of words of length $n$, let $v$ be the word whose letter $k$ differs from letter $k$ of $w_k$. Check on many random lists that $d_\infty(v, w_k) = 1$ for each $k$.
3. Explain how part 2 shows that no sequence of points of $\ell^\infty$ meets each of the balls $B(s, \tfrac12)$ for $s \in \{0, 1\}^{\mathbb{N}}$.
:::

::: exercise exr:mtop-countable-base {level=3}
Let $X$ be a metric space.

1. Let $D$ be a countable dense subset of $X$. Show that each open set of $X$ is a union of balls $B(a, 1/m)$ with $a \in D$ and $m \ge 1$, so that $X$ has a countable family of open sets with this property, a countable base.
2. Conversely, show that a metric space with a countable base is separable.
3. Deduce that each subspace of a separable metric space is separable.
4. Find a dense subset of $\mathbb{R}^2$ that contains no point of the subspace $\{ (x, 0) : x \in \mathbb{R} \}$, and explain why part 3 needs a proof.
:::

::: exercise exr:mtop-open-sets-of-r {level=3}
Let $U$ be an open set of $\mathbb{R}$.

1. For $x \in U$, let $I_x$ be the union of all open intervals that contain $x$ and lie in $U$. Show that $I_x$ is an open interval, possibly unbounded, and that two such intervals are equal or disjoint.
2. Show that each interval $I_x$ contains a rational number, and deduce that $U$ is the union of countably many disjoint open intervals.
3. Is the same true for open sets of $\mathbb{R}^2$ with open discs in place of intervals?
:::

::: exercise exr:mtop-sequences-c0 {level=3}
Let $c_0$ be the set of the real sequences that converge to 0.

1. Show that $c_0$ is a closed subset of $\ell^\infty$.
2. Show that $c_0$ is separable.
3. For an infinite set $X$, show that the space $B(X)$ of the bounded functions with the uniform distance is not separable.
:::

::: exercise exr:mtop-cantor-set {level=3}
Let $C_0 = [0, 1]$, and let $C_{n+1}$ be the set left when the open middle third of each interval of $C_n$ is removed. The Cantor set is $C = \bigcap_n C_n$.

1. Show that $C$ is closed and has empty interior.
2. Show that $C$ has no isolated points.
3. Show that $C$ is the set of the numbers $\sum_{k \ge 1} a_k 3^{-k}$ with each $a_k \in \{0, 2\}$, and deduce that $C$ is uncountable.
:::

::: exercise exr:mtop-derived-sets {level=3}
Let $A'$ be the derived set of $A$, as in @exr:mtop-derived-closed, and let $A^{(2)} = (A')'$, and so on.

1. For $A = \{ \tfrac1m + \tfrac1n : m, n \ge 1 \}$, find $A'$, $A^{(2)}$ and $A^{(3)}$.
2. For each $k \ge 1$, find a set $A$ of $\mathbb{R}$ with $A^{(k)} = \{0\}$.
3. Find a set $A$ of $\mathbb{R}$ with $A^{(k)} \ne \emptyset$ for each $k$ and $\bigcap_k A^{(k)} = \emptyset$.
:::

::: exercise exr:mtop-cantor-bendixson {level=4 source=cantor1884}
A set $P$ is perfect when it is closed and has no isolated points. A point $x$ is a condensation point of $A \subseteq \mathbb{R}$ when each ball about $x$ contains uncountably many points of $A$. Let $F$ be a closed set of $\mathbb{R}$, and let $P$ be the set of the condensation points of $F$.

1. Show that $F \setminus P$ is countable. Each point of it lies in an interval with rational ends that meets $F$ in a countable set.
2. Show that $P \subseteq F$ and that $P$ is perfect.
3. Deduce that each closed set of $\mathbb{R}$ is the union of a perfect set and a countable set.
:::

::: exercise exr:mtop-perfect-uncountable {level=4 source=kechris1995}
Let $P$ be a nonempty perfect set of $\mathbb{R}$, as in @exr:mtop-cantor-bendixson.

1. To each finite word $s$ of 0s and 1s assign a closed interval $I_s$ of length at most $2^{-|s|}$, whose interior meets $P$, with $I_{s0}$ and $I_{s1}$ disjoint and inside $I_s$. Show that this can be done.
2. For $\sigma \in \{0, 1\}^{\mathbb{N}}$, show that the intervals $I_{\sigma_1 \dots \sigma_n}$ meet in one point $f(\sigma)$ of $P$, and that $f$ is injective.
3. Deduce that each nonempty perfect set is uncountable, and that each uncountable closed set of $\mathbb{R}$ contains a set in bijection with $\{0, 1\}^{\mathbb{N}}$.
:::
