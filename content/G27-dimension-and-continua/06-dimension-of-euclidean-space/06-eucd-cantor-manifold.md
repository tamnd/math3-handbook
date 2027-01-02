---
title: Cantor-manifolds
---

A square cannot be cut in two by a closed set of dimension $0$. We name this property, and we show that each $n$-dimensional compactum contains a piece that has it.

## Definition

Let $X$ be a space and $L \subseteq X$. We say that $L$ *separates* $X$ when $X \setminus L = U \cup W$ for some disjoint nonempty sets $U$ and $W$ that are open in $X$. So $L$ separates $X$ exactly when $X \setminus L$ is not connected. The empty set separates $X$ exactly when $X$ is not connected.

::: definition def:eucd-cantor-manifold (Cantor-manifold) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $n \ge 1$. An $n$-dimensional **Cantor-manifold** is a compactum $X$ with $\dim X = n$ such that no closed set $L \subseteq X$ with $\dim L \le n - 2$ separates $X$.
:::

This is Urysohn's notion, in the form of [@engelking1978, Definition 1.9.5], where $\operatorname{ind}$ stands in place of $\dim$. For compacta the two agree (@thm:indd-coincidence). Since $\dim \varnothing = -1 \le n - 2$, a Cantor-manifold is connected. For $n = 1$ only $L = \varnothing$ is tested, so the $1$-dimensional Cantor-manifolds are the $1$-dimensional continua. For $n \ge 2$ the condition says more: no closed set of dimension $n - 2$ or less cuts $X$ into two parts.

::: proposition prop:eucd-cantor-unions (Cantor-manifolds by unions) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $X$ be a compactum with $\dim X = n \ge 1$. Then $X$ is a Cantor-manifold exactly when there are no closed sets $M_1, M_2 \subsetneq X$ with $X = M_1 \cup M_2$ and $\dim (M_1 \cap M_2) \le n - 2$.
:::

::: proof
Let $L$ be closed with $\dim L \le n - 2$, and let $X \setminus L = U \cup W$ with $U$ and $W$ open, disjoint and nonempty. Put $M_1 = X \setminus W = U \cup L$ and $M_2 = X \setminus U = W \cup L$. They are closed, proper since $W$ and $U$ are not empty, their union is $X$, and $M_1 \cap M_2 = L$.

Conversely, let $X = M_1 \cup M_2$ with $M_1$ and $M_2$ closed and proper, and put $L = M_1 \cap M_2$. Then $U = X \setminus M_2$ and $W = X \setminus M_1$ are open and disjoint. They are not empty because $M_2$ and $M_1$ are proper, and $U \cup W = X \setminus L$. So $L$ separates $X$, and $L$ is closed.

So the closed sets $L$ with $\dim L \le n - 2$ that separate $X$ are exactly the sets $M_1 \cap M_2$ of such unions, and the proposition follows from the definition.
:::

::: example ex:eucd-two-discs (Two discs)
Let $X \subseteq \mathbb{R}^2$ be the union of two closed discs $D_1$ and $D_2$ of radius $1$ that touch at one point $p$, so $D_1 \cap D_2 = \{ p \}$ (@fig:eucd-cantor-manifold, right). It is a compactum, and $\dim X = 2$. It is at most $2$ by the sum theorem (@thm:covd-countable-sum) and @thm:eucd-fundamental. It is at least $2$ by @prop:covd-closed, since $D_1$ is closed in $X$ and is a copy of $I^2$ (@lem:eucd-cube-ball). The closed set $L = \{ p \}$ has dimension $0 = n - 2$. The sets $D_1 \setminus \{ p \} = X \setminus D_2$ and $D_2 \setminus \{ p \} = X \setminus D_1$ are open in $X$, disjoint and nonempty, so $\{ p \}$ separates $X$. So $X$ is not a Cantor-manifold.

If the two discs are disjoint, then $X$ is not connected, the empty set separates it, and again $X$ is not a Cantor-manifold. So neither union is a Cantor-manifold. In both cases each point of $X$ has small neighbourhoods of dimension $2$: the property is global, not local. Each single disc is a Cantor-manifold, by @prop:eucd-cube-cantor below and @lem:eucd-cube-ball.
:::

::: figure fig:eucd-cantor-manifold {fig=g27-eucd-cantor-manifold width=0.8}
Left: a circle $L$ of dimension $1$ separates the square into the inside $U$ and the outside $W$. No closed set of dimension $0$ does this. Right: two discs that touch at the point $p$. The single point $p$ separates them, so their union is not a Cantor-manifold.
:::

## Maps into spheres

Chapter 4 characterized $\dim X \le n$ by extension of maps into $S^n$ (@thm:covd-spheres). There $S^{n-1}$ is the boundary of the cube $[-1, 1]^n$. The map $y \mapsto y / \lvert y \rvert$ carries it homeomorphically onto the round sphere, with the inverse $y \mapsto y / \lVert y \rVert_\infty$. Composing with these maps turns extensions into extensions, so @thm:covd-spheres holds for the round sphere $S^{n-1}$ too. For a separable metric space, @thm:indd-coincidence gives the same statement with $\operatorname{ind}$; this is [@engelking1978, Theorem 1.9.3]. We use it for compacta, with the sphere $S^{n-1}$. Two facts about such maps come first. Recall that a map is a continuous function.

::: lemma lem:eucd-neighbourhood (Extension to a neighbourhood) {lean="none: Mathlib has the Tietze extension theorem but not this corollary; not yet tied"}
Let $X$ be a metric space, $n \ge 1$, $C \subseteq X$ closed and $f \colon C \to S^{n-1}$ a map. Then $f$ extends to a map $V \to S^{n-1}$ on some open set $V \supseteq C$.
:::

::: proof
The space $X$ is normal (@thm:sax-metric-normal). View $f$ as a map into $\mathbb{R}^n$. By @thm:ury-tietze-unbounded, applied to each coordinate, $f$ extends to a map $g \colon X \to \mathbb{R}^n$. The set $V = \{ x : g(x) \ne 0 \}$ is open, and it contains $C$ since $\lvert f \rvert = 1$ on $C$. The map $x \mapsto g(x) / \lvert g(x) \rvert$ on $V$ extends $f$.
:::

The second fact glues two extensions. Its proof has two steps. First, two extensions that differ only on a set of dimension at most $n - 2$ can be joined by a homotopy. Second, a homotopy lets us move an extension from one map to the other.

::: lemma lem:eucd-glue (Gluing extensions into spheres) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $X$ be a compactum, $n \ge 1$, $A \subseteq X$ closed and $f \colon A \to S^{n-1}$ a map. Let $M_1, M_2 \subseteq X$ be closed with $\dim (M_1 \cap M_2) \le n - 2$. If $f$ extends over $A \cup M_1$ and over $A \cup M_2$, then $f$ extends over $A \cup M_1 \cup M_2$.
:::

::: proof
Let $f_1$ and $f_2$ be extensions of $f$ over $X_1 = A \cup M_1$ and $X_2 = A \cup M_2$. Put $L = M_1 \cap M_2$ and $B = X_1 \cap X_2 = A \cup L$. The maps $f_1$ and $f_2$ agree on $A$, but they may differ on $L$.

*The case $L = \varnothing$.* Then $B = A$, and the map equal to $f_1$ on $X_1$ and to $f_2$ on $X_2$ is well defined. It is continuous by @thm:tmap-pasting, since $X_1$ and $X_2$ are closed. It extends $f$.

*The case $L \ne \varnothing$.* Then $0 \le \dim L \le n - 2$, so $n \ge 2$.

Step 1: a homotopy on $B$. We build a map $H \colon B \times I \to S^{n-1}$ with $H(x, 0) = f_2(x)$ and $H(x, 1) = f_1(x)$ for $x \in B$, and $H(x, t) = f(x)$ for $x \in A$. On the closed subset $T = (L \times \{ 0, 1 \}) \cup ((L \cap A) \times I)$ of $L \times I$, these conditions define a map $h$, because $f_1 = f_2 = f$ on $L \cap A$. The space $L \times I$ is a compactum, and $\dim (L \times I) \le (n - 2) + 1 = n - 1$ by @prop:covd-product and $\dim I = 1$. Since $n - 1 \ge 0$, @thm:covd-spheres extends $h$ to a map $H_L \colon L \times I \to S^{n-1}$. On $(A \times I) \cup (B \times \{ 0, 1 \})$ the conditions define a map as well. The two closed sets $L \times I$ and $(A \times I) \cup (B \times \{ 0, 1 \})$ cover $B \times I$, and the two maps agree on their intersection, which lies in $T$. By @thm:tmap-pasting they form the map $H$.

Step 2: the homotopy moves the extension $f_2$. Define $\Phi$ on the closed set $(X_2 \times \{ 0 \}) \cup (B \times I)$ of $X_2 \times I$ by $\Phi(x, 0) = f_2(x)$ and $\Phi(x, t) = H(x, t)$. The two parts agree on $B \times \{ 0 \}$, so $\Phi$ is a map. By @lem:eucd-neighbourhood, $\Phi$ extends to a map $\Phi'$ on an open set $W \supseteq (X_2 \times \{ 0 \}) \cup (B \times I)$ of $X_2 \times I$. Use the metric $\rho((x, t), (y, s)) = \max \{ d(x, y), \lvert t - s \rvert \}$ on $X_2 \times I$. The set $B \times I$ is compact, so it has a positive distance $\varepsilon$ from the closed set $(X_2 \times I) \setminus W$, or this set is empty and any $\varepsilon > 0$ serves. If $d(x, B) < \varepsilon$, then $d(x, b) < \varepsilon$ for some $b \in B$, and $(x, t)$ is within $\varepsilon$ of $(b, t)$, so $(x, t) \in W$ for each $t \in I$.

The set $B$ contains $L$, so it is not empty. Let $u(x) = \max \{ 0, 1 - d(x, B) / \varepsilon \}$ for $x \in X_2$. It is continuous, $u = 1$ on $B$, and $u(x) > 0$ only when $d(x, B) < \varepsilon$. So $(x, u(x)) \in W$ for each $x \in X_2$: either $u(x) > 0$ and the last paragraph applies, or $u(x) = 0$ and $(x, 0) \in X_2 \times \{ 0 \}$. The map $G(x) = \Phi'(x, u(x))$ is defined and continuous on $X_2$, and for $x \in B$
$$ G(x) = \Phi'(x, 1) = H(x, 1) = f_1(x) . $$

Step 3: glue. The maps $f_1$ on $X_1$ and $G$ on $X_2$ agree on $X_1 \cap X_2 = B$. By @thm:tmap-pasting they form a map on $A \cup M_1 \cup M_2$, and it extends $f$.
:::

Step 1 is [@engelking1978, Lemma 1.9.6] and Step 2 is Borsuk's homotopy extension theorem [@engelking1978, Lemma 1.9.7], both in the special form that we need.

## The Cantor-manifold theorem

::: theorem thm:eucd-cantor-manifold (The Cantor-manifold theorem) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $X$ be a compactum with $\dim X = n \ge 1$. Then $X$ contains an $n$-dimensional Cantor-manifold.
:::

This is [@engelking1978, Theorem 1.9.8]. The plan of the proof: a map $f$ into $S^{n-1}$ on a closed set $A$ does not extend over $X$. By [[zorn-lemma|Zorn's lemma]], we shrink $X$ to a smallest closed set $M$ such that $f$ still does not extend over $A \cup M$. If $M$ were split by a closed set of dimension at most $n - 2$, @lem:eucd-glue would give an extension over $A \cup M$.

::: proof
*A map that does not extend.* Since $\dim X > n - 1 \ge 0$, @thm:covd-spheres gives a closed set $A \subseteq X$ and a map $f \colon A \to S^{n-1}$ with no extension over $X$.

*A smallest set.* Let $\mathcal{C}$ be the family of the closed sets $C \subseteq X$ such that $f$ does not extend over $A \cup C$. It contains $X$. Order $\mathcal{C}$ by reverse inclusion. Let $\mathcal{C}_0 \subseteq \mathcal{C}$ be a nonempty chain, and let $C_0 = \bigcap \mathcal{C}_0$, a closed set. We claim that $C_0 \in \mathcal{C}$. Suppose that $f$ extends over $A \cup C_0$. By @lem:eucd-neighbourhood, $f$ extends over an open set $V \supseteq A \cup C_0$. The closed sets $C \setminus V$, $C \in \mathcal{C}_0$, have empty intersection. The space $X$ is compact, so finitely many of them already have empty intersection (@thm:tcpt-fip). Say $C_1 \cap \dots \cap C_k \subseteq V$. The $C_i$ form a chain, so one of them, say $C_j$, is contained in all the others, and $C_j \subseteq V$. Then $f$ extends over $A \cup C_j \subseteq V$, against $C_j \in \mathcal{C}$. So $C_0 \in \mathcal{C}$, and it is an upper bound of the chain. The empty chain has the upper bound $X$. By Zorn's lemma (@thm:cho-zorn), $\mathcal{C}$ has a maximal element $M$. So $M$ is closed, $f$ does not extend over $A \cup M$, and $f$ extends over $A \cup M'$ for each closed $M' \subsetneq M$.

*The dimension of $M$.* The set $M$ is a compactum, and $\dim M \le \dim X = n$ (@prop:covd-closed). Suppose that $\dim M \le n - 1$. Since $n - 1 \ge 0$, @thm:covd-spheres extends the restriction of $f$ to the closed set $A \cap M$ to a map $g \colon M \to S^{n-1}$. The maps $f$ on $A$ and $g$ on $M$ agree on $A \cap M$, so they form an extension of $f$ over $A \cup M$ (@thm:tmap-pasting). This is impossible, so $\dim M = n$.

*$M$ is a Cantor-manifold.* Suppose that $M = M_1 \cup M_2$ with $M_1$ and $M_2$ closed and proper and $\dim (M_1 \cap M_2) \le n - 2$. By the minimality of $M$, $f$ extends over $A \cup M_1$ and over $A \cup M_2$. By @lem:eucd-glue it extends over $A \cup M$, which is impossible. By @prop:eucd-cantor-unions, $M$ is an $n$-dimensional Cantor-manifold.
:::

The proof uses Zorn's lemma only to find the smallest set $M$. Compactness enters twice: in the chain step, and through @prop:covd-product in @lem:eucd-glue. The theorem fails for separable metric spaces that are not compact: Engelking notes spaces of dimension $n$ with no compact subspace of dimension $n$ at all [@engelking1978, Section 1.9].

## The cube

The proof of the theorem gives a test. If $f \colon A \to S^{n-1}$ extends over $A \cup M'$ for each proper closed $M' \subsetneq X$, but not over $X$, then the last two steps show that $X$ is a Cantor-manifold, provided $\dim X = n$.

::: proposition prop:eucd-cube-cantor (The cube is a Cantor-manifold) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $n \ge 1$. The cube $I^n$ is an $n$-dimensional Cantor-manifold.
:::

::: proof
Let $\varphi \colon I^n \to D^n$ be the homeomorphism of @lem:eucd-cube-ball, and let $f \colon \partial I^n \to S^{n-1}$ be its restriction. If $F \colon I^n \to S^{n-1}$ extended $f$, then $\varphi^{-1} \circ F$ would be a retraction of $I^n$ onto $\partial I^n$. So $f$ does not extend over $I^n$.

Let $M' \subsetneq I^n$ be closed. Its complement is open and not empty, so it meets the dense set $(0, 1)^n$. Choose $p \in (0, 1)^n \setminus M'$. For $v \in \mathbb{R}^n$ put
$$ \mu(v) = \max_{1 \le i \le n} \max \Bigl\{ \frac{v_i}{1 - p_i}, \; \frac{-v_i}{p_i} \Bigr\} . $$
This function is continuous, $\mu(v) > 0$ for $v \ne 0$, and $\mu(s v) = s \mu(v)$ for $s > 0$. A point $x$ lies in $I^n$ exactly when $\mu(x - p) \le 1$, and in $\partial I^n$ exactly when $\mu(x - p) = 1$. So the map $\pi(x) = p + (x - p) / \mu(x - p)$ sends $I^n \setminus \{ p \}$ into $\partial I^n$, and it fixes each point of $\partial I^n$. The map $f \circ \pi$, restricted to $\partial I^n \cup M'$, extends $f$.

By @thm:eucd-fundamental, $\dim I^n = n$. Suppose that $I^n = M_1 \cup M_2$ with $M_1$ and $M_2$ closed and proper and $\dim (M_1 \cap M_2) \le n - 2$. By the last paragraph, $f$ extends over $\partial I^n \cup M_1$ and over $\partial I^n \cup M_2$. By @lem:eucd-glue, it extends over $I^n$, which is impossible. By @prop:eucd-cantor-unions, $I^n$ is a Cantor-manifold.
:::

The disc $D^n$ is homeomorphic to $I^n$, so it is a Cantor-manifold too.

::: example ex:eucd-square-cantor (The square)
By @prop:eucd-cube-cantor, no closed set of dimension at most $0$ separates $I^2$. For instance the Cantor set $C \times \{ \frac12 \}$ does not separate it, nor does any finite set. The bound is sharp: the circle $L$ of radius $\frac14$ about $(\frac12, \frac12)$ has dimension $1$, and it separates $I^2$ into the open disc inside it and the rest of the square outside it (@fig:eucd-cantor-manifold).
:::

::: check chk:eucd-cantor-manifold
1. Is the circle $S^1$ a Cantor-manifold? Is the figure eight, the union of two circles with one common point?
2. Let $X$ be the union of $I^2$ and the segment from $(1, 1)$ to $(2, 2)$. Is $X$ a Cantor-manifold?
3. Where does the proof of @thm:eucd-cantor-manifold use the compactness of $X$?
:::
