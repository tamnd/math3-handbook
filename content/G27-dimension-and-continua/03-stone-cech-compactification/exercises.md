---
title: Exercises
---

::: exercise exr:stch-zero-g-delta {level=1}
Let $f \colon X \to \mathbb{R}$ be continuous. Show that $Z(f)$ is closed and is the intersection of the open sets $\{ x : \lvert f(x) \rvert < \frac1n \}$, $n \ge 1$. So each zero set is a closed $G_\delta$ set, and each cozero set is an open set that is a countable union of closed sets.
:::

::: exercise exr:stch-metric-zero {level=1}
Let $(X, d)$ be a metric space and $F \subseteq X$ closed and not empty. Show that $x \mapsto d(x, F) = \inf_{y \in F} d(x, y)$ is continuous and that its zero set is $F$. Deduce that each closed set of a metric space is a zero set, and that two disjoint closed sets $A, B$ are completely separated, with $h(x) = d(x, A) / (d(x, A) + d(x, B))$ when both are not empty.
:::

::: exercise exr:stch-compact {level=1}
Let $X$ be a compact Hausdorff space. Show that $(X, \mathrm{id})$ is a Stone-Čech compactification of $X$, and that each compactification $(K, e)$ of $X$ has $e(X) = K$. So a compact Hausdorff space has, up to equivalence, only one compactification, and $\beta X = X$.
:::

::: exercise exr:stch-n-in-r {level=1}
Show that $\mathbb{N}$ is C-embedded in $\mathbb{R}$: each function $a \colon \mathbb{N} \to \mathbb{R}$ is the restriction of a continuous function on $\mathbb{R}$. Deduce that the closure of $\mathbb{N}$ in $\beta \mathbb{R}$ is a Stone-Čech compactification of $\mathbb{N}$.
:::

::: exercise exr:stch-discrete-z {level=2}
Let $X$ be a discrete space. Show that each subset of $X$ is a zero set, that the z-ultrafilters on $X$ are the ultrafilters, and that $p_x$ is the principal ultrafilter of $x$. Then show that the topology of @thm:stch-z-construction on $\beta_z \mathbb{N}$ is the topology of @thm:tych-beta-n: the two models of $\beta \mathbb{N}$ are the same space.
:::

::: exercise exr:stch-beta-q {level=2}
The inclusion $j \colon \mathbb{Q} \to \beta \mathbb{R}$ is the restriction to $\mathbb{Q}$ of the embedding of $\mathbb{R}$. Show that $(\beta \mathbb{R}, j)$ is a compactification of $\mathbb{Q}$ and that it is not a Stone-Čech compactification of $\mathbb{Q}$. Use the function $f(q) = 0$ for $q < \sqrt{2}$ and $f(q) = 1$ for $q > \sqrt{2}$.
:::

::: exercise exr:stch-wallman-n {level=2}
Let $\mathbb{N}$ be discrete. Show directly from @def:stch-wallman that $w \mathbb{N}$ is the set of the ultrafilters on $\mathbb{N}$, that $F^w = \hat{F}$, and that the topology of $w \mathbb{N}$ is the topology of @thm:tych-beta-n. So $w \mathbb{N} = \beta \mathbb{N}$, as @thm:stch-wallman, part 3, predicts.
:::

::: exercise exr:stch-countable-discrete {level=2}
1. Let $\mathbb{N} = P_1 \cup P_2 \cup \cdots$ be a partition into infinite sets, and choose $d_n \in \hat{P}_n \cap \mathbb{N}^*$. Show that $D = \{ d_1, d_2, \dots \}$ is a countably infinite discrete subspace of $\mathbb{N}^*$.
2. Let $D = \{ d_1, d_2, \dots \} \subseteq \mathbb{N}^*$ be any countably infinite subspace that is discrete, with $d_n \ne d_m$ for $n \ne m$. Show that the closure $\overline{D}$ in $\beta \mathbb{N}$, with the map $n \mapsto d_n$, is a Stone-Čech compactification of $\mathbb{N}$. First find disjoint sets $B_n \in d_n$.
3. Deduce that $\mathbb{N}^*$ contains a copy of $\beta \mathbb{N}$.
:::

::: exercise exr:stch-independent-kappa {level=2}
Let $\kappa$ be an infinite cardinal. Show that there is an independent family of $2^\kappa$ subsets of $\kappa$, and that $\kappa$ carries exactly $2^{2^\kappa}$ ultrafilters. Follow the proof of @thm:stch-beta-n-size with $\kappa$ in place of $\mathbb{N}$, and show first that $\kappa$ has exactly $\kappa$ finite subsets.
:::

::: exercise exr:stch-first-countable {level=2}
Show that $\beta \mathbb{N}$ is not first countable at any point $p$ of $\mathbb{N}^*$. Assume a countable base of neighbourhoods at $p$, make it a decreasing sequence of sets $\hat{A}_n$, and build a sequence of numbers that converges to $p$. Where is $\beta \mathbb{N}$ first countable?
:::

::: exercise exr:stch-patterns-compute {level=2 compute=true}
The function `Pairs(n)` of examples/G27/independent lists, for $0 \le n \le 3$, all pairs $(F, \mathcal{A})$ of Section 3.5 with $F \subseteq \{ 0, \dots, n - 1 \}$. The function `Patterns(sets, pairs)` takes a list of sets $A$ and a list of pairs, and counts the different patterns: the pattern of a pair is the list of the answers to the questions "is the pair in $X_A$?". The function `Witness(in, out)` returns the pair $(F_0, \mathcal{A})$ of the proof of @thm:stch-beta-n-size, part 1.

1. Run `Pairs(n)` for $n = 0, 1, 2, 3$, and explain the numbers of pairs by the formula $\sum_{k} \binom{n}{k} 2^{2^k}$.
2. Run `Patterns` with all $2^n$ subsets $A$ of $\{ 0, \dots, n - 1 \}$ and the pairs of `Pairs(n)`. The program finds all $2^{2^n}$ patterns. Explain this by hand: which pair realizes a given pattern?
3. Find `Witness` for $A = \{ 0 \}$ and $B = \{ 1 \}$ inside and $C = \{ 0, 1 \}$ outside, and check it by hand.
4. Show that a finite set with an independent family of $m$ sets has at least $2^m$ points, and that $2^m$ points are enough. Compare with the $318$ pairs that carry the $8$ sets of part 2 for $n = 3$.
:::

::: exercise exr:stch-two-components {level=2}
Let $\mathbb{R}^* = \beta \mathbb{R} \setminus \mathbb{R}$. Show that $\mathbb{R}^*$ has exactly two components: the closures of $[1, \infty)$ and of $(-\infty, -1]$ meet $\mathbb{R}^*$ in two disjoint sets, and each is a copy of $H^*$.
:::

::: exercise exr:stch-connected {level=3}
Let $X$ be a Tychonoff space.

1. Show that $\beta X$ is connected exactly when $X$ is connected. For the hard direction, extend the indicator function of a set that is open and closed.
2. Show that for each compactification $(K, e)$ of $X$, if $X$ is connected, then $K$ is connected.
3. Find a space $X$ that is not connected and a compactification of $X$ that is connected. Why does the argument of part 1 fail for it?
:::

::: exercise exr:stch-no-g-delta {level=3}
Let $G = U_1 \cap U_2 \cap \cdots$ be a nonempty intersection of open sets of $\mathbb{N}^*$. Show that $G$ contains a nonempty open set of $\mathbb{N}^*$ with at least two points. Choose a decreasing sequence $A_1 \supseteq A_2 \supseteq \cdots$ of sets with $\hat{A}_n \cap \mathbb{N}^* \subseteq U_n$, and an infinite set $B$ with $B \setminus A_n$ finite for each $n$. Deduce that no point of $\mathbb{N}^*$ is a $G_\delta$ set of $\mathbb{N}^*$ or of $\beta \mathbb{N}$.
:::

::: exercise exr:stch-sine-fibres {level=3}
Let $H = [0, \infty)$, $f(t) = \sin t$, and $\bar{f} \colon \beta H \to [-1, 1]$ its extension. Show that for each $r \in [-1, 1]$ the set $\bar{f}^{-1}(r) \cap H^*$ contains a closed subspace of $H^*$ homeomorphic to $\mathbb{N}^*$. Deduce that $H^*$ is the union of $\mathfrak{c}$ disjoint nonempty closed sets, and that each of them has $2^{\mathfrak{c}}$ points.
:::

::: exercise exr:stch-extend-lean {level=2 lean=true}
A bounded sequence $a$ of real numbers with values in $[-M, M]$ is a map from $\mathbb{N}$ to a compact Hausdorff space. So it extends to `StoneCech ℕ`. Prove in Lean that the extension takes the value $a_n$ at the point $n$.

```lean
import Mathlib

example (M : ℝ) (a : ℕ → Set.Icc (-M) M) (n : ℕ) :
    stoneCechExtend (continuous_of_discreteTopology (f := a)) (stoneCechUnit n) = a n := by
  sorry
```

Look for the lemma that says that `stoneCechExtend` agrees with the map on the image of `stoneCechUnit`.
:::

## Talk about it

- The one-point compactification adds one point, and $\beta \mathbb{N}$ adds $2^{\mathfrak{c}}$ points. Explain to a friend why a bounded sequence needs so many limits, using the sequence $(-1)^n$ and the sequence of the bits of $n$.
- A z-ultrafilter of $(0, 1]$ that contains the sets $(0, \frac1n]$ is a point "at $0$". Why is it not enough to say "at $0$", and what more does the z-ultrafilter know?
- The Wallman space of the Moore plane is compact and $T_1$, and not a Hausdorff space. Which step of the proof of @thm:stch-wallman, part 2, needs normality, and where does the Moore plane fail it?
- *Teach it.* Draw the eight pairs of @fig:stch-independent on a board. Then let the class choose a fourth set $D \subseteq \mathbb{N}$, and find together a pair that is in two of the four sets and not in the other two.
- Project: Extend `Pairs` of examples/G27/independent to $n = 4$, where the window $F = \{ 0, 1, 2, 3 \}$ alone has $2^{16}$ families. Check that the $16$ sets $X_A$, $A \subseteq \{ 0, 1, 2, 3 \}$, realize all $2^{16}$ patterns, and measure the time and the memory that the check needs.
