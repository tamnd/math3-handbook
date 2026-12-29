---
title: The Hahn-Mazurkiewicz theorem
---

Hahn [@hahn1914] and Mazurkiewicz [@mazurkiewicz1920] found which spaces are continuous images of $I$. Section 1.4 proved that such a space is a Peano continuum. Here we prove the converse. The two directions together form the **Hahn-Mazurkiewicz theorem**. The proof uses the map of the Cantor set from Section 1.3 and the small arcs from Section 1.4. The map follows $\varphi$ on $C$ and crosses each gap of $C$ along an arc.

::: theorem thm:pean-hahn-mazurkiewicz (Hahn-Mazurkiewicz) {lean="none: Mathlib has no Peano continua; the tie waits for Math3/G27/Ch01Peano.lean"}
A Hausdorff space $Y$ is a continuous image of $I$ if and only if $Y$ is a Peano continuum.
:::

::: proof
If $Y$ is an image of $I$, then it is a Peano continuum by @prop:pean-hausdorff-image.

For the converse we follow a plan in three steps. First we take a map $\varphi$ of $C$ onto $X$. Then we join the images of the end points of each gap by an arc of small diameter. Last we check continuity inside the gaps, at their end points and at the other points of $C$.

Let $X$ be a Peano continuum. By @thm:pean-alexandroff-hausdorff there is a map $\varphi$ of $C$ onto $X$. The set $I \setminus C$ is the union of countably many disjoint open intervals $(a, b)$ with $a, b \in C$, the gaps of $C$. Their total length is at most $1$, so for each $\delta > 0$ only finitely many gaps are longer than $\delta$. If $\varphi(a) = \varphi(b)$, let $p_{ab}$ be the constant path at this point. Otherwise some topological arcs in $X$ have the end points $\varphi(a)$ and $\varphi(b)$, by @thm:pean-arcwise. Let $\eta(a, b)$ be the infimum of their diameters, choose such an arc $A_{ab}$ with diameter less than $\eta(a, b) + (b - a)$, and let $p_{ab} \colon I \to A_{ab}$ be a homeomorphism with $p_{ab}(0) = \varphi(a)$ and $p_{ab}(1) = \varphi(b)$. Define $F \colon I \to X$ by

$$ F(t) = \varphi(t) \ \text{ for } t \in C, \qquad F(t) = p_{ab} \Big( \frac{t - a}{b - a} \Big) \ \text{ for } t \in (a, b) . $$

Short gaps get small arcs. Let $\varepsilon > 0$, and take $\delta$ for $\varepsilon$ as in @lem:pean-small-arcs. The map $\varphi$ is uniformly continuous on the compact set $C$, so there is $\delta' > 0$ with $d(\varphi(s), \varphi(t)) < \delta$ for $s, t \in C$ with $\lvert s - t \rvert < \delta'$. A gap with $b - a < \min \{ \delta', \varepsilon \}$ has $p_{ab}$ constant or $\eta(a, b) < \varepsilon$, so $p_{ab}$ has diameter less than $2 \varepsilon$.

The map $F$ is continuous on each gap, which is open. Let $c \in C$ and $t_n \to c$. It suffices to find, in each subsequence, a further subsequence with $F(t_n) \to F(c)$. If infinitely many $t_n$ lie in $C$, we use the continuity of $\varphi$ on $C$. If infinitely many lie in one gap $(a, b)$, then $c$ is $a$ or $b$. The map $p_{ab}$ is continuous at $0$ and $1$, with $p_{ab}(0) = \varphi(a)$ and $p_{ab}(1) = \varphi(b)$, so $F(t_n) \to F(c)$ at these end points too. Otherwise a subsequence lies in distinct gaps $(a_n, b_n)$, so $b_n - a_n \to 0$ and $a_n \to c$. Then

$$ d(F(t_n), F(c)) \le \operatorname{diam} p_{a_n b_n}(I) + d(\varphi(a_n), \varphi(c)) \to 0 . $$

So $F$ is a continuous map of $I$ onto $X$.
:::

::: corollary cor:pean-images-of-interval (Cubes are images of the interval) {lean="none: this library has not stated it yet"}
For each $n \ge 1$, the cube $I^n$ is a continuous image of $I$, and so is the Hilbert cube $Q$. The topologist's sine curve is not.
:::

::: proof
The cube $I^n$ is compact, and its balls are convex. A ball of $Q$ is convex too, because the metric of $Q$ comes from the norm $\sum_n 2^{-n} \lvert s_n \rvert$ and $Q$ is convex. The space $Q$ is compact, since it is homeomorphic to the Hilbert cube $H$, which is compact by @prop:cpt-hilbert-cube. Convex sets are connected, so $I^n$ and $Q$ are connected and locally connected, and @thm:pean-hahn-mazurkiewicz applies. The sine curve is not locally connected at the points of $J$, so @prop:pean-hausdorff-image rules it out.
:::

::: example ex:pean-lebesgue-curve (Lebesgue's curve)
Let $\lambda \colon C \to I^2$ be the map of @eq:pean-lebesgue-map, and extend it linearly over each gap: for $t \in (a, b)$,

$$ L(t) = \frac{b - t}{b - a} \, \lambda(a) + \frac{t - a}{b - a} \, \lambda(b) . $$

The segment over the gap $(a, b)$ has length $\lvert \lambda(a) - \lambda(b) \rvert$, which tends to $0$ with $b - a$ by uniform continuity, so the proof above shows that $L$ is continuous. It maps $I$ onto $I^2$, and it is linear on each gap, so it is differentiable at every point of $I \setminus C$. Lebesgue gave this curve in 1904 [@lebesgue1904, pp. 44-45]. @fig:pean-lebesgue draws the first two stages.
:::

::: figure fig:pean-lebesgue {fig=g27-pean-lebesgue width=0.9}
Lebesgue's curve for $n = 2$ and $n = 4$. On each interval of $C_n$ the curve fills a dyadic square, and the squares are numbered in the order of the intervals on $I$. The segments over the gaps of $C_n$ are part of $L$. They are drawn as arrows a little beside the grid lines that they follow. Each one joins the upper right corner of a square to the lower left corner of the next square, along a line of the grid.
:::

::: check chk:pean-hahn-mazurkiewicz
1. Where does the proof of the converse use that $X$ is locally connected?
2. Why do we allow the slack $b - a$ in the choice of $p_{ab}$?
3. Let $G$ be the closure in $\mathbb{R}^2$ of the graph of $x \sin(1/x)$ for $0 < x \le 1$. Is $G$ a continuous image of $I$?
:::
