---
title: Exercises
---

::: exercise exr:cpt-which-compact {level=1}
Decide which of these sets are compact, with the usual metrics.

1. In $\mathbb{R}$: $[0, 1] \cup [2, 3]$, $\mathbb{Q} \cap [0, 1]$, $[0, \infty)$, and $\{ (-1)^n + 1/n : n \ge 1 \}$.
2. In $\mathbb{R}^2$: the unit circle, the arc $\{ (x, x^2) : |x| \le 1 \}$, the open unit disc, the closed triangle with corners $(0, 0)$, $(1, 0)$ and $(0, 1)$, and the set $\{ (x, y) : xy \ge 1 \}$.
3. For each set of part 1 that is not compact, find the smallest compact set that contains it, if there is one.
:::

::: exercise exr:cpt-finite-subcover {level=1}
1. Show that the interval $(-1, \tfrac12)$ and the intervals $(1/n, 2)$ with $n \ge 1$ form an open cover of $[0, 1]$, and find a finite subcover with two members.
2. Show that the intervals $(-1, 1 - 1/n)$ with $n \ge 1$ cover $[0, 1)$, and that no finite subfamily covers it.
3. For each $x \in [0, 1]$ let $r(x) = 0.06 + 0.08x$, as in @fig:cpt-opening. Put $x_0 = 0$ and $x_{j+1} = x_j + r(x_j)$. Show that the intervals $(x_j - r(x_j), x_j + r(x_j))$ for $j = 0, 1, \dots$ cover $[0, x_J]$ for each $J$. Show that $x_j \ge 0.06j$, and find the least $J$ with $x_J + r(x_J) > 1$.
:::

::: exercise exr:cpt-ternary-quarter {level=1}
1. Find the ternary digits of $\tfrac14$ and of $\tfrac34$, and deduce that both numbers lie in the Cantor set.
2. Show that the ends of the intervals of the stages $C_n$ are the numbers $k/3^n$ in $C$. Show that $\tfrac14$ is not an end of any of these intervals.
:::

::: exercise exr:cpt-union {level=2}
Let $X$ be a metric space.

1. Show that a union of finitely many compact sets of $X$ is compact, with open covers.
2. Show that the intersection of any nonempty family of compact sets of $X$ is compact.
3. Give countably many compact sets of $\mathbb{R}$ whose union is not compact.
4. Let $K$ be compact and $F$ closed in $X$. Show that $K \cap F$ is compact.
:::

::: exercise exr:cpt-separable {level=2}
1. Show that each totally bounded metric space is separable.
2. Show that $\mathbb{R}$ is separable but not totally bounded.
3. Show that the closed unit ball of $\ell^\infty$ contains uncountably many points at pairwise distance $1$. Deduce that it is not totally bounded, and so not compact.
:::

::: exercise exr:cpt-cantor-uncountable {level=2}
1. Use the bijection $\varphi$ of @eq:cpt-cantor-map and @thm:cantor-diagonal to give a second proof that the Cantor set is uncountable.
2. Show that the set of the ends of the intervals of all the stages $C_n$ is countable. Deduce that most points of $C$ are not such ends.
:::

::: exercise exr:cpt-l1-ball {level=2}
Let $B$ be the closed unit ball of $\ell^1$.

1. Show that $B$ is not compact, with the unit vectors.
2. Let $U_0$ be the set of the $x \in \ell^1$ with $|x_k| < \tfrac12$ for all $k$, and let $U_n$ be the set of the $x$ with $|x_n| > \tfrac13$. Show that these sets are open in $\ell^1$ and cover $B$, and that no finite subfamily covers $B$.
3. Show that the set of the $x \in \ell^1$ with $|x_n| \le 2^{-n}$ for each $n$ is compact.
:::

::: exercise exr:cpt-discrete {level=2}
1. Show that a metric space with the discrete metric is compact exactly when it is finite.
2. Let $K$ be a compact set of a metric space in which each point is an isolated point of $K$. Show that $K$ is finite.
3. Show that an infinite compact metric space has a point that is not isolated.
:::

::: exercise exr:cpt-compact-lean {level=2 lean=true}
In Mathlib, `IsCompact s` says that each open cover of the set `s` has a finite subcover, and `Bornology.IsBounded s` says that `s` is bounded. Prove in Lean that `Set.Icc (0 : ℝ) 1` is compact, with `isCompact_Icc`. Then show that a compact set of a metric space is closed and bounded, with `IsCompact.isClosed` and `IsCompact.isBounded`, and that a closed bounded set of $\mathbb{R}$ is compact, with `Metric.isCompact_of_isClosed_isBounded`.
:::

::: lean exr:cpt-compact-lean
:::

::: exercise exr:cpt-lebesgue-fails {level=2}
1. Show that the cover of $(0, 1]$ by the intervals $(1/n, 2)$ has no Lebesgue number.
2. Let $A = \{ n : n \ge 2 \} \cup \{ n + 1/n : n \ge 2 \}$ in $\mathbb{R}$. Show that $A$ is closed. Cover each point of $A$ by an open interval that contains no other point of $A$, and show that this cover has no Lebesgue number.
3. Let $X$ be a totally bounded metric space in which each open cover has a Lebesgue number. Show that $X$ is compact.
:::

::: exercise exr:cpt-tb-cauchy-subsequence {level=3}
1. Show that a set $A$ of a metric space is totally bounded exactly when each sequence in $A$ has a subsequence that is a Cauchy sequence.
2. Deduce that a metric space is totally bounded exactly when its completion (@def:cmpl-completion) is compact.
3. Show that $\mathbb{Q} \cap [0, 1]$ is totally bounded, and find its completion.
:::

::: exercise exr:cpt-hilbert-diagonal {level=3}
Let $H$ be the Hilbert cube of @def:cpt-hilbert-cube.

1. Show that a sequence $(x^{(k)})$ of $H$ converges to $x \in H$ for $d_2$ exactly when $x^{(k)}_n \to x_n$ for each $n$.
2. Deduce from @thm:cpt-countable-product a second proof that $H$ is compact.
3. Show that part 1 fails on the closed unit ball of $\ell^2$: find a sequence of it in which each term converges and which does not converge for $d_2$.
:::

::: exercise exr:cpt-l2-tails {level=3}
Let $K \subseteq \ell^2$. Say that $K$ has uniformly small tails when for each $\varepsilon > 0$ there is an $N$ with $\sum_{n > N} x_n^2 < \varepsilon^2$ for each $x \in K$.

1. Show that if $K$ is closed, bounded and has uniformly small tails, then $K$ is compact.
2. Show that a compact set of $\ell^2$ has uniformly small tails. Use a finite $\varepsilon$-net.
3. Let $c_n \ge 0$. Show that the set of the $x \in \ell^2$ with $|x_n| \le c_n$ for each $n$ is compact exactly when $\sum c_n^2$ converges.
:::

::: exercise exr:cpt-box-dimension {level=3}
Let $N(s)$ be the least number of intervals of length $s$ that cover the Cantor set $C$.

1. Show that $N(s)$ does not increase as $s$ grows. For $3^{-n-1} \le s \le 3^{-n}$, use @eq:cpt-cantor-boxes to bound $\log N(s) / \log(1/s)$ from both sides, and show that it tends to $\log 2 / \log 3$ as $s \to 0$.
2. Let $D_0 = [0, 1]$, and let $D_{n+1}$ keep the outer quarters of each interval of $D_n$, so that $D_1 = [0, \tfrac14] \cup [\tfrac34, 1]$. Show that $D = \bigcap_n D_n$ is compact and uncountable, and that the limit of part 1 for $D$ is $\tfrac12$.
:::

::: exercise exr:cpt-cantor-sum {level=3}
1. Show that each $z \in [0, 1]$ is $(x + y)/2$ for some $x, y \in C$. Write $z$ in base 3, and split each digit $0$, $1$ or $2$ as a half sum of two digits $0$ or $2$.
2. Deduce that $C + C = \{ x + y : x, y \in C \}$ is the interval $[0, 2]$.
3. Show that $C - C = \{ x - y : x, y \in C \}$ is $[-1, 1]$. Use that $1 - y \in C$ for $y \in C$.
:::

::: exercise exr:cpt-borel-countable {level=4 source=borel1895}
Borel's covering theorem says that if countably many open intervals $J_1, J_2, \dots$ cover a closed bounded interval $[a, b]$, then finitely many of them cover it. Prove it with the completeness of $\mathbb{R}$ and without @thm:cpt-heine-borel.

1. Suppose that no finite subfamily covers $[a, b]$, and let $K_n = [a, b] \setminus (J_1 \cup \dots \cup J_n)$. Show that each $K_n$ is a nonempty closed set and that $K_1 \supseteq K_2 \supseteq \cdots$.
2. Let $m_n$ be the least element of $K_n$. Show that $m_n$ exists, that the sequence $(m_n)$ does not decrease, and that its limit $m$ lies in each $K_n$.
3. Reach a contradiction from the interval $J_k$ that contains $m$.
4. Each open set of $\mathbb{R}$ is a union of open intervals with rational ends. Use this to derive from Borel's theorem that each open cover of $[a, b]$ has a finite subcover.
:::

::: exercise exr:cpt-cantor-image {level=4 source=kechris1995}
Let $K$ be a nonempty compact metric space. A map $f \colon C \to K$ is continuous when $x_k \to x$ in $C$ implies $f(x_k) \to f(x)$ in $K$. This exercise shows that some continuous map from $C$ onto $K$ exists.

1. Let $L$ be a nonempty compact set of $K$ and let $\varepsilon > 0$. Show that $L$ is the union of $2^m$ nonempty closed sets of diameter at most $\varepsilon$, for some $m$, where the sets may repeat.
2. Build nonempty closed sets $K_w \subseteq K$, one for each finite word $w$ of 0s and 1s, with $K_\emptyset = K$, with $K_w = K_{w0} \cup K_{w1}$, and with $\sup_{|w| = n} \operatorname{diam} K_w \to 0$ as $n \to \infty$. Use part 1 for blocks of letters.
3. For $\sigma \in \{0, 1\}^{\mathbb{N}}$, show that the sets $K_{\sigma_1 \dots \sigma_n}$ have exactly one common point $g(\sigma)$. Show that $g$ maps $\{0, 1\}^{\mathbb{N}}$ onto $K$, and that $g(\sigma)$ and $g(\tau)$ are close when $\sigma$ and $\tau$ agree on a long initial word.
4. Deduce that $f = g \circ \varphi^{-1}$, with $\varphi$ from @eq:cpt-cantor-map, is a continuous map from $C$ onto $K$.
:::

::: exercise exr:cpt-box-count {level=2 compute=true}
1. Write a program that lists the left ends of the $2^m$ intervals of $C_m$ as integers over $3^m$. For $m = 10$ and $n = 0, \dots, 10$, count the boxes $[j 3^{-n}, (j + 1) 3^{-n})$ that contain a left end, and check that the count is $2^n$.
2. For $m = 14$, count the boxes of side $2^{-n}$ that contain a left end, for $n = 4, \dots, 20$. Fit a line to the points $(n \log 2, \log N_n)$ and compare its slope with $\log 2 / \log 3$.
3. Repeat part 2 for the set $D$ of @exr:cpt-box-dimension, with left ends written in base 4 with digits 0 and 3.
:::
