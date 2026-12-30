---
title: Peano continua and arcs
---

Which spaces are continuous images of $I$? This section finds the necessary conditions and proves the main tool for the converse: in such a space, any two points are joined by an arc.

::: definition def:pean-peano-continuum (Peano continuum) {lean="none: Mathlib has no name for it; the tie waits for Math3/G27/Ch01Peano.lean"}
A **Peano continuum** is a locally connected continuum, that is, a nonempty, compact, connected and locally connected metric space.
:::

::: definition def:pean-arc (Topological arc) {lean="none: Mathlib has no name for it; the tie waits for Math3/G27/Ch01Peano.lean"}
A **topological arc** is a space $A$ homeomorphic to $I$. If $h \colon I \to A$ is a homeomorphism, then $h(0)$ and $h(1)$ are the end points of $A$. A space $X$ is **arcwise connected** when any two distinct points of $X$ are the end points of a topological arc in $X$.
:::

The end points do not depend on $h$: they are the points $p$ of $A$ with $A \setminus \{ p \}$ connected. A topological arc is a path whose map is injective, so an arcwise connected space is path-connected. The converse fails: the line with two origins (the real line with the point $0$ doubled) is path-connected and not arcwise connected, and it is not Hausdorff. We show that the converse holds in Peano continua.

## Images of compact metric spaces

::: proposition prop:pean-hausdorff-image (Hausdorff images of compacta) {lean="none: this library has not stated it yet"}
Let $X$ be a compact metric space, let $Y$ be a Hausdorff space, and let $f \colon X \to Y$ be a continuous surjection.

1. The space $Y$ is metrizable.
2. If $X$ is locally connected, then so is $Y$.

In particular, a Hausdorff space that is a continuous image of $I$ is a Peano continuum.
:::

::: proof
The map $f$ is closed by @thm:tcpt-homeomorphism, so it is a quotient map by @prop:spq-closed-surjection.

*Part 1.* The compact metric space $X$ has a countable base $\mathcal{B}$. For each finite union $W$ of members of $\mathcal{B}$, the set $f(X \setminus W)$ is compact, so it is closed in $Y$, and $O_W = Y \setminus f(X \setminus W)$ is open. These countably many sets form a base of $Y$. Let $y \in O$ with $O$ open. The compact set $f^{-1}(y)$ lies in the open set $f^{-1}(O)$, so finitely many members of $\mathcal{B}$ inside $f^{-1}(O)$ cover it; let $W$ be their union. No point of $X \setminus W$ maps to $y$, so $y \in O_W$. A point $z \notin O$ has a preimage, and all its preimages lie outside $f^{-1}(O) \supseteq W$, so $z \notin O_W$. Hence $y \in O_W \subseteq O$. The space $Y$ is compact and Hausdorff, so it is normal by @thm:sax-compact-normal, hence regular. By @thm:metz-urysohn it is metrizable.

*Part 2.* Let $U$ be open in $Y$ and let $E$ be a component of $U$. If $x \in f^{-1}(E)$ and $D$ is the component of $f^{-1}(U)$ that contains $x$, then $f(D)$ is connected, lies in $U$ and meets $E$, so $f(D) \subseteq E$. So $f^{-1}(E)$ is a union of components of the open set $f^{-1}(U)$, which are open by @thm:tcon-open-path-connected. So $f^{-1}(E)$ is open, $E$ is open because $f$ is a quotient map, and $Y$ is locally connected by @thm:tcon-open-path-connected.

The interval is a locally connected continuum, so the last claim follows.
:::

So the topologist's sine curve of @prop:mcon-sine-curve is not an image of $I$: it is not locally connected at the points of $J$.

## Small paths

::: lemma lem:pean-small-paths (Small paths in a Peano continuum) {lean="none: this library has not stated it yet"}
Let $X$ be a Peano continuum and $\varepsilon > 0$. There is $\delta > 0$ such that any two points of $X$ at distance less than $\delta$ are joined by a path of diameter less than $\varepsilon$.
:::

::: proof
*Step 1.* For each $\eta > 0$ there is $\lambda > 0$ such that two points at distance less than $\lambda$ lie in a connected set of diameter less than $\eta$. Indeed, each $x$ has a connected open $V_x \ni x$ inside the ball $B(x, \eta / 3)$, by local connectedness. Let $\lambda$ be a Lebesgue number of the cover $\{ V_x \}$ (@thm:cpt-lebesgue-number). A pair of points at distance less than $\lambda$ lies in one $V_x$.

*Step 2.* Let $\eta_k = \varepsilon \, 2^{-k-3}$, and take $\lambda_k$ for $\eta_k$ as in step 1, with $\lambda_k \le \eta_k$. Let $\delta = \lambda_0$, and let $d(x, y) < \delta$. We build finite sets $\{ 0, 1 \} = T_0 \subseteq T_1 \subseteq \dots$ of times and values $f(t)$ for $t \in T_k$, with $f(0) = x$ and $f(1) = y$, such that consecutive times $t < t'$ of $T_k$ have $d(f(t), f(t')) < \lambda_k$. Given $T_k$, take consecutive $t < t'$. By step 1, $f(t)$ and $f(t')$ lie in a connected set $A$ of diameter less than $\eta_k$. By @prop:mcon-epsilon-chain, a $\lambda_{k+1}$-chain $p_0 = f(t), p_1, \dots, p_m = f(t')$ in $A$ joins them; we repeat a point if needed, so that $m \ge 2$. We add the times $t + j (t' - t) / m$ with the values $p_j$. @fig:pean-chains shows two stages.

*Step 3.* Each stage cuts every interval into at least two equal parts, so the union $T$ of the $T_k$ is dense in $I$. A new value inside $[t, t']$ lies in $A$, within $\eta_k$ of $f(t)$. Repeating this at the later stages, each $s \in T \cap [t, t']$ has $d(f(s), f(t)) < \eta_k + \eta_{k+1} + \dots = 2 \eta_k$. Let $g_k$ be the shortest gap between times of $T_k$. Two times $s, s' \in T$ with $\lvert s - s' \rvert < g_k$ lie in one interval of $T_k$ or in two adjacent ones, so

$$ d(f(s), f(s')) < 2 \eta_k + \lambda_k + 2 \eta_k \le 5 \eta_k . $$

So $f$ is uniformly continuous on $T$. As $X$ is complete, $f$ extends to a map $f \colon I \to X$ by @thm:cmpl-extension. Every value lies within $2 \eta_0 = \varepsilon / 4$ of $x$, so the path $f$ has diameter at most $\varepsilon / 2$.
:::

::: figure fig:pean-chains {fig=g27-pean-chains width=0.9}
The first three stages of the proof of @lem:pean-small-paths. Stage 0 joins $x$ to $y$. Stage 1 puts a chain of close points between them inside a connected set of small diameter (grey), and stage 2 does the same between each pair of consecutive points. The limit of the polygons is a path.
:::

::: corollary cor:pean-locally-path-connected (Peano continua are locally path-connected) {lean="none: this library has not stated it yet"}
A Peano continuum is locally path-connected, and each of its open connected subsets is path-connected.
:::

::: proof
Let $N$ be a neighbourhood of $x$, with $B(x, r) \subseteq N$. Let $V$ be the set of points joined to $x$ by a path in $B(x, r)$. It is path-connected and contains $x$. Let $y \in V$ and take $r' > 0$ with $B(y, r') \subseteq B(x, r)$, and $\delta$ for $r'$ by @lem:pean-small-paths. A point $z$ with $d(y, z) < \delta$ is joined to $y$ by a path of diameter less than $r'$, which stays in $B(y, r')$. So $z \in V$, and $V$ is open. So the space is locally path-connected (@def:tcon-locally-path-connected), and the second claim is @thm:tcon-open-path-connected.
:::

## From paths to arcs

::: lemma lem:pean-arc-in-path (Cutting out the loops of a path) {lean="none: this library has not stated it yet"}
Let $X$ be a metric space and $f \colon I \to X$ a path. There is a map $g \colon I \to X$ with $g(0) = f(0)$, $g(1) = f(1)$ and $g(I) \subseteq f(I)$, such that each nonempty fibre $g^{-1}(z)$ is a closed interval or a point.
:::

::: proof
Let $\mathcal{K}$ be the family of closed sets $K \subseteq I$ with $0, 1 \in K$ such that $f(a) = f(b)$ for each component $(a, b)$ of $I \setminus K$. We call these components the gaps of $K$. The family contains $I$, and we order it by inclusion.

Let $\mathcal{C}$ be a chain in $\mathcal{K}$ and $K^* = \bigcap \mathcal{C}$. It is closed and contains $0$ and $1$. Let $(a, b)$ be a gap of $K^*$ and $a < a' < b' < b$. The open sets $I \setminus K$ with $K \in \mathcal{C}$ form an increasing family that covers the compact set $[a', b']$, so one of them contains it. Then $[a', b']$ lies in a gap $(\alpha, \beta)$ of this $K$, and $a \le \alpha \le a'$, $b' \le \beta \le b$, because $a, b \in K$. As $f(\alpha) = f(\beta)$, letting $a' \to a$ and $b' \to b$ gives $f(a) = f(b)$. So $K^* \in \mathcal{K}$. By Zorn's lemma, which we use here, $\mathcal{K}$ has a minimal member $K_0$.

If $s < t$ lie in $K_0$ and $f(s) = f(t)$, then $(s, t)$ contains no point of $K_0$. Otherwise $K_0 \setminus (s, t)$ would be a smaller member of $\mathcal{K}$: its new gap is $(s, t)$, and the other gaps are gaps of $K_0$.

Let $g = f$ on $K_0$, and let $g$ have the constant value $f(a) = f(b)$ on each gap $(a, b)$ of $K_0$. Then $g(I) = f(K_0)$. For continuity at $t$, it suffices that every sequence $t_n \to t$ has a subsequence with $g(t_n) \to g(t)$. This is clear if infinitely many $t_n$ lie in $K_0$ or in one gap. Otherwise we pass to a subsequence with $t_n$ in distinct gaps $(a_n, b_n)$. Their lengths tend to $0$, since the gaps are disjoint, so $a_n \to t$ and $g(t_n) = f(a_n) \to f(t) = g(t)$, with $t \in K_0$.

Let $z \in g(I)$. The set $g^{-1}(z) \cap K_0$ is closed and nonempty, since a value on a gap is a value at its ends. Let $s$ and $t$ be its least and largest points. If $s < t$, then $(s, t)$ is a gap and $g = z$ on $[s, t]$. A gap on which $g = z$ has its ends in $[s, t]$. So $g^{-1}(z) = [s, t]$.
:::

::: lemma lem:pean-monotone-arc (Maps with interval fibres) {lean="none: this library has not stated it yet"}
Let $X$ be a metric space and $g \colon I \to X$ a map whose nonempty fibres are closed intervals or points, with $g(0) \ne g(1)$. Then $g(I)$ is a topological arc with end points $g(0)$ and $g(1)$.
:::

::: proof
Let $Y = g(I)$. Since the fibres are intervals, if $u \le s \le s'$ and $g(u) = g(s')$, then $g(s) = g(s')$. Let $z_1, z_2, \dots$ be dense in $Y \setminus \{ g(0) \}$, which is nonempty and separable, as a subspace of the compact metric space $Y$. For $z \in Y$ and $s \in I$ let $l_z(s) = \min \{ d(g(u), z) : 0 \le u \le s \}$, and let

$$ \psi(s) = \sum_{k \ge 1} 2^{-k} \Big( 1 - \frac{l_{z_k}(s)}{l_{z_k}(0)} \Big) . $$

Each $l_z$ is continuous and nonincreasing, so $\psi$ is continuous and nondecreasing, with $\psi(0) = 0$. Let $s < s'$. If $g(s) = g(s')$, then $g$ is constant on $[s, s']$, so $g([0, s']) = g([0, s])$ and $\psi(s') = \psi(s)$. If $g(s) \ne g(s')$, then $x = g(s')$ is not in $g([0, s])$, by the first remark. Let $r > 0$ be its distance from this compact set, and take $z_k$ with $d(z_k, x) < r / 2$. Then $l_{z_k}(s') < r / 2 < l_{z_k}(s)$, so $\psi(s') > \psi(s)$.

So $\psi(s) = \psi(s')$ exactly when $g(s) = g(s')$. Let $\varphi = \psi / \psi(1)$. It maps $I$ onto $I$, by the intermediate value theorem. Define $h \colon I \to Y$ by $h(\varphi(s)) = g(s)$. It is well defined and bijective by what we showed. The map $\varphi$ is a closed surjection, hence a quotient map by @prop:spq-closed-surjection, and $h \circ \varphi = g$ is continuous, so $h$ is continuous. By @thm:tcpt-homeomorphism, $h$ is a homeomorphism, with $h(0) = g(0)$ and $h(1) = g(1)$.
:::

::: theorem thm:pean-arcwise (Peano continua are arcwise connected) {lean="none: this library has not stated it yet"}
Let $X$ be a Peano continuum. Every open connected subset $U$ of $X$ is arcwise connected. In particular, $X$ is arcwise connected.
:::

::: proof
Let $x \ne y$ in $U$. By @cor:pean-locally-path-connected a path $f$ in $U$ joins $x$ to $y$. Let $g$ be the map of @lem:pean-arc-in-path for $f$. By @lem:pean-monotone-arc, $g(I) \subseteq f(I) \subseteq U$ is a topological arc with end points $x$ and $y$.
:::

For the uniform form of the theorem, we combine the lemmas in the same way.

::: lemma lem:pean-small-arcs (Small arcs in a Peano continuum) {lean="none: this library has not stated it yet"}
Let $X$ be a Peano continuum and $\varepsilon > 0$. There is $\delta > 0$ such that any two distinct points of $X$ at distance less than $\delta$ are the end points of a topological arc of diameter less than $\varepsilon$.
:::

::: proof
Take $\delta$ for $\varepsilon$ as in @lem:pean-small-paths. Let $x \ne y$ with $d(x, y) < \delta$, and let $f$ be a path from $x$ to $y$ of diameter less than $\varepsilon$. Let $g$ be the map of @lem:pean-arc-in-path for $f$. By @lem:pean-monotone-arc, $g(I)$ is a topological arc with end points $x$ and $y$. It lies in $f(I)$, so its diameter is less than $\varepsilon$.
:::

We follow the route of Dudák and Vejnar [@dudak2023, Section 5]: a minimal closed set of times, then a map whose fibres are intervals, then an arc. Their paper quotes a book for the last step; @lem:pean-monotone-arc gives a direct proof. The theorem fails without local connectedness, in both directions. The topologist's sine curve is not even path-connected, and @exr:pean-warsaw-circle gives an arcwise connected continuum that is not locally connected.

::: check chk:pean-peano-continua
1. Let $f \colon I \to \mathbb{R}$ be linear on $[0, \tfrac13]$, $[\tfrac13, \tfrac23]$ and $[\tfrac23, 1]$, with $f(0) = 0$, $f(\tfrac13) = 1$, $f(\tfrac23) = \tfrac12$ and $f(1) = 2$. Find a minimal $K_0$ as in @lem:pean-arc-in-path, and the map $g$. Is $K_0$ unique?
2. Why does the proof of @lem:pean-monotone-arc need $g(0) \ne g(1)$?
3. Is the circle arcwise connected? Is the union of two circles that meet in one point?
:::
