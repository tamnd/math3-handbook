---
title: The theorem of Conley and Zehnder
---

The discrete action is a quadratic form plus a bounded function on a torus times a vector space. This section shows that such a function has critical points for topological reasons. Conley and Zehnder proved the theorem on fixed points in 1983 [@conleyzehnder1983]. Chaperon gave a proof with functions on spaces of finite dimension [@chaperon1984], and we follow this way.

## Functions that are quadratic far away

::: definition def:genf-at-infinity (Quadratic at infinity) {lean="none: Mathlib has no such class of functions"}
Let $m \ge 1$, $k \ge 0$ and $X = T^m \times \mathbb{R}^k$ with the points $(u, \xi)$. A smooth function $E$ on $X$ is a **generating function quadratic at infinity** if $E(u, \xi) = Q(\xi) + g(u, \xi)$, where $Q$ is a quadratic form without kernel and $g$ and its first derivatives are bounded. The number $r$ of negative squares of $Q$ is the *index* of $Q$. The cases $k = 0$, $r = 0$ and $r = k$ are allowed.
:::

By @prop:genf-critical-fixed the discrete action is such a function with $m = 2n$, $k = 2n(N - 1)$ and $r = n(N - 1)$. After a linear change of $\xi$ we have $Q = |\xi^+|^2 - |\xi^-|^2$ with $\xi^- \in \mathbb{R}^r$. We fix a constant $C > 0$ with $|g| \le C$ and $|\nabla g| \le C$, and we write
$$ X^b = \{ E < b \} , \qquad X_Q^b = \{ Q < b \} , \qquad X^\infty = X . $$
These sets are open. @fig:genf-quadratic shows that $X^b$ is like $X_Q^b$ if $|b|$ is large. For small $|b|$ the function $g$ decides. All cohomology groups in this section and the next one have coefficients in $\mathbb{F}_2$, and we write $\alpha\beta$ for $\alpha \smile \beta$.

::: figure fig:genf-quadratic {fig=g16-genf-quadratic width=0.95}
Level lines in the plane of $\xi$ for $k = 2$. (a) The form $Q = \xi_1^2 - \xi_2^2$. (b) The function $Q + g$ with the bounded function $g = 1.2\cos 3\xi_1\cos 3\xi_2$. The set where the function is less than $-3$ is shaded. Far from the origin the two pictures look the same.
:::

::: lemma lem:genf-flow (The gradient flow) {lean="none: Mathlib has no singular cohomology of pairs"}
1. The flow $\varphi_t$ of $-\nabla E$ exists for all times. The critical points of $E$ form a compact set.
2. Let $[a, b]$ contain no critical value. Then there is a $T \ge 0$ with $\varphi_T(X^b) \subseteq X^a$, and $H^*(X^b, X^a) = 0$.
3. Let $K$ be the set of the critical points with the value $\gamma$, and let $P \supseteq K$ be open. For each small $\varepsilon > 0$ there is a $T \ge 0$ with $\varphi_T(X^{\gamma + \varepsilon}) \subseteq X^{\gamma - \varepsilon} \cup P$.
:::

::: proof
*Part 1.* We have $|\nabla E| \le 2|\xi| + C$, so @prop:exu-linear-growth applies to the lift of the field to $\mathbb{R}^m \times \mathbb{R}^k$. Also $|\nabla E| \ge 2|\xi| - C$. So $|\nabla E| \ge 1$ for $|\xi| \ge R = C + 1$, and all critical points lie in the compact set $|\xi| \le R$.

*Part 2.* On $\{ a \le E \le b \}$ we have $|\nabla E| \ge \kappa$ with some $\kappa > 0$: for $|\xi| \ge R$ by part 1, and for $|\xi| \le R$ since the set is compact and has no critical point. Along the flow, $\frac{d}{dt}E = -|\nabla E|^2$. A point of $X^b$ that stays in $E \ge a$ up to the time $T$ has lost at least $\kappa^2T$. This is impossible if $\kappa^2T > b - a$. So $\varphi_T(X^b) \subseteq X^a$. The maps $\varphi_t$ with $0 \le t \le T$ map $X^b$ and $X^a$ into themselves. So $\varphi_T$ is homotopic to the identity as a map of the pair $(X^b, X^a)$. But it goes through the pair $(X^a, X^a)$, whose cohomology is $0$.

*Part 3.* Choose $\delta > 0$ such that $P$ contains all points at a distance less than $2\delta$ from $K$, and let $D$ be the set of the points at a distance less than $\delta$. Then there are $\varepsilon_0 > 0$ and $\kappa > 0$ with $|\nabla E| \ge \kappa$ on $\{ |E - \gamma| \le \varepsilon_0 \} \setminus D$. Otherwise a sequence outside $D$ with $E \to \gamma$ and $\nabla E \to 0$ would have a limit in $K$. Let $\varepsilon \le \varepsilon_0$, $2\varepsilon < \kappa\delta$ and $\kappa^2T > 2\varepsilon$.

Let $p \in X^{\gamma + \varepsilon}$ with $E(\varphi_T(p)) \ge \gamma - \varepsilon$. On the whole path from $p$ to $\varphi_T(p)$ the value lies in $[\gamma - \varepsilon, \gamma + \varepsilon)$, so it falls by at most $2\varepsilon$. As in part 2 the path cannot stay outside $D$. If $\varphi_T(p) \notin P$, then after its last point in the closure of $D$ the path has a length of at least $\delta$. There $|\nabla E|^2 \ge \kappa|\nabla E|$, and the integral of $|\nabla E|$ is the length. So $E$ falls by at least $\kappa\delta > 2\varepsilon$, a contradiction.
:::

## Classes from the torus

A class $\alpha \in H^*(T^m)$ defines a class on $X$ by the projection, and we use the same letter. By @eq:cup-relative it multiplies the classes in $H^*(X^b, X^a)$.

::: lemma lem:genf-classes (The classes of the sublevel sets) {lean="none: Mathlib has no singular cohomology of pairs"}
Let $a < -C$, and let $b > C$ or $b = \infty$. There is a class $w \in H^r(X^b, X^a)$ such that $\alpha w \ne 0$ for each $\alpha \ne 0$ in $H^*(T^m)$.
:::

::: proof
*The form $Q$.* Let $s > 0$. We claim that there is a class $v \in H^r(X, X_Q^{-s})$ such that $\alpha \mapsto \alpha v$ is an isomorphism from $H^*(T^m)$ to $H^*(X, X_Q^{-s})$. If $r = 0$, then $X_Q^{-s}$ is empty, and $v = 1$ has this property, since we can contract $\xi$. Let $r \ge 1$. The homotopy $\xi^+ \mapsto (1 - t)\xi^+$ keeps $X_Q^{-s}$, so we can replace the pair by
$$ (T^m \times \mathbb{R}^r, \; T^m \times \{ |\xi^-| > \sqrt s \}) . $$
Add a point $\infty$ to $\mathbb{R}^r$. This gives the sphere $S^r$ and the open ball $B = \{ |\xi^-| > \sqrt s \} \cup \{ \infty \}$. By excision of $T^m \times \{ \infty \}$ we can replace the pair by $(T^m \times S^r, T^m \times B)$. The restriction from $H^*(T^m \times S^r)$ to $H^*(T^m \times B) = H^*(T^m)$ is onto, because the projection to $T^m$ gives an inverse from the right. So by the sequence of the pair (@thm:coh-cohomology-axioms) the relative group is the kernel of this restriction. By @thm:cup-kunneth each class on $T^m \times S^r$ is $\alpha + \beta\sigma$ with unique $\alpha, \beta \in H^*(T^m)$, where $\sigma \ne 0$ is the class of $H^r(S^r)$. Its restriction is $\alpha$. So the kernel consists of the classes $\beta\sigma$. Let $v$ be the relative class that goes to $\sigma$.

*The function $E$.* Since $|E - Q| \le C$, we have
$$ (X_Q^{b - C}, X_Q^{a - C}) \subseteq (X^b, X^a) \subseteq (X, X_Q^{a + C}) . $$ {#eq:genf-sandwich}
Take $v$ for $s = -(a + C) > 0$, and let $w$ be its restriction to $(X^b, X^a)$. It is enough to show that the restriction from the third pair to the first one is an isomorphism. Then $\alpha v \ne 0$ gives $\alpha w \ne 0$. The inclusion $X_Q^{b - C} \subseteq X$ is a homotopy equivalence, since $b - C > 0$ and we can contract $\xi$ in both sets. The inclusion $X_Q^{a - C} \subseteq X_Q^{a + C}$ is one too. Here we move $\xi$ to $\lambda\xi$ with $\lambda$ from $1$ to $\sqrt{(a - C)/(a + C)}$, and this takes the larger set into the smaller one. So the claim follows from the sequences of the two pairs and @prop:exc-five-lemma.
:::

## Critical values of classes

Choose numbers $a < -C$ and $b_0 > C$ such that all critical values lie in $(a, b_0)$. For $v \ne 0$ in $H^*(X^{b_0}, X^a)$ let
$$ c(v) = \inf\{ b \in [a, b_0] : \text{the restriction of } v \text{ to } (X^b, X^a) \text{ is not } 0 \} . $$ {#eq:genf-minmax}
If the restriction to $(X^b, X^a)$ is not $0$, then it is not $0$ for larger $b$. So $c(v)$ is the level where the class appears. @fig:genf-classes shows an example.

::: figure fig:genf-classes {fig=g16-genf-classes width=0.98}
The function $E(u, \xi) = \cos 2\pi u - \xi^2$ on $S^1 \times \mathbb{R}$, with $r = 1$. The horizontal direction is $u$, and the left side of each picture is glued to the right side. The set $X^b$ is shaded. (a) For $b = -1.5$ it has two parts. (b) After the critical value $-1$ of the saddle there is a path from the lower to the upper part, and the class $w$ appears. (c) After the value $1$ of the maximum the last hole is closed, and $\alpha w$ appears for the class $\alpha$ of the circle.
:::

::: lemma lem:genf-lusternik (Products move up) {lean="none: Mathlib has no singular cohomology of pairs"}
Let $v \ne 0$ in $H^*(X^{b_0}, X^a)$.

1. The number $c(v)$ is a critical value of $E$.
2. Let $\alpha \in H^q(T^m)$ with $q \ge 1$ and $\alpha v \ne 0$. If $E$ has finitely many critical points with the value $c(v)$, then $c(\alpha v) > c(v)$.
:::

::: proof
We use the exact sequence of a triple $A \subseteq B \subseteq Y$ in cohomology,
$$ H^*(Y, B) \to H^*(Y, A) \to H^*(B, A) . $$ {#eq:genf-triple}
It comes from the exact sequence of the cochain complexes of the three pairs, as in @thm:exc-long-exact.

*Part 1.* Suppose that $\gamma = c(v)$ is not a critical value. The critical values form a compact set. So there is an $\varepsilon > 0$ with no critical value in $[\gamma - \varepsilon, \gamma + \varepsilon]$. Let $a_1 = \max(a, \gamma - \varepsilon)$ and $b_1 = \min(b_0, \gamma + \varepsilon)$. By @lem:genf-flow, $H^*(X^{b_1}, X^{a_1}) = 0$. So by @eq:genf-triple the restriction of classes from $(X^{b_1}, X^a)$ to $(X^{a_1}, X^a)$ is injective. The restriction of $v$ to the first pair is not $0$, so its restriction to the second one is not $0$. If $a_1 = a$, this is impossible. If $a_1 < \gamma$, it contradicts the definition of $\gamma$. One of the two cases holds.

*Part 2.* Let $\gamma = c(v)$, and let $P$ be a union of disjoint open balls around the critical points with the value $\gamma$. By @lem:genf-flow there are $\varepsilon > 0$ and $T$ with $\varphi_T(X^{\gamma + \varepsilon}) \subseteq X^{\gamma - \varepsilon} \cup P$, and we can take $\varepsilon$ so small that $a \le \gamma - \varepsilon$ and $\gamma + \varepsilon \le b_0$. Let
$$ Y = X^{\gamma + \varepsilon} , \qquad B = X^{\gamma - \varepsilon} , \qquad A = X^a , \qquad W = (P \cap Y) \cup B . $$
By definition of $\gamma$ the restriction of $v$ to $(B, A)$ is $0$. So by @eq:genf-triple the restriction of $v$ to $(Y, A)$ comes from a class $\tilde v \in H^*(Y, B)$. The restriction of $\alpha$ to $P$ is $0$, because $\alpha$ has positive degree and $P$ consists of balls. So the restriction of $\alpha$ to $Y$ comes from a class $\tilde\alpha \in H^q(Y, P \cap Y)$. The sets are open, so @eq:cup-relative gives a product
$$ \tilde\alpha\tilde v \in H^*(Y, W) , $$
and it goes to the restriction of $\alpha v$ to $(Y, A)$. Hence $\alpha v$ is $0$ on the pair $(W, A)$. The map $\varphi_T$ of the pair $(Y, A)$ to itself is homotopic to the identity, and its image lies in $(W, A)$. So the restriction of $\alpha v$ to $(Y, A)$ is $0$ too. This says $c(\alpha v) \ge \gamma + \varepsilon$.
:::

The reason in one sentence is this. If two classes $v$ and $\alpha v$ appear at the same level, then $\alpha$ is not zero near the critical points of this level. A finite set of points has a neighborhood where each class of positive degree is zero.

::: theorem thm:genf-cuplength (Critical points and the cup length) {lean="none: Mathlib has no singular cohomology of pairs"}
Let $E$ be a generating function quadratic at infinity on $T^m \times \mathbb{R}^k$. Then $E$ has at least $m + 1$ critical points. If it has finitely many, then it has at least $m + 1$ different critical values.
:::

::: proof
Let $E$ have finitely many critical points. The torus $T^m$ is a product of $m$ circles. Let $\alpha_i \in H^1(T^m)$ be the pullback of the class $\ne 0$ of the circle with the number $i$. By @thm:cup-kunneth the product $\alpha_1 \cdots \alpha_m$ is not $0$. Take $w$ from @lem:genf-classes for $a$ and $b_0$, and let $v_0 = w$ and $v_i = \alpha_iv_{i - 1}$. Since $\alpha_i \cdots \alpha_1 \ne 0$, no $v_i$ is $0$. By @lem:genf-lusternik
$$ c(v_0) < c(v_1) < \dots < c(v_m) , $$
and these are $m + 1$ critical values.
:::

::: remark rem:genf-compact (Closed manifolds)
Let $M$ be a closed connected manifold with a Riemannian metric, and let $f$ be a smooth function on $M$. The proofs work for $X = M$ with $k = 0$. For $a < \min f$ and $b_0 > \max f$ we have $X^a = \emptyset$ and $w = 1$. So $f$ has at least $\operatorname{cl}(M; \mathbb{F}_2) + 1$ critical points. Each function on $T^2$ has a maximum, a minimum and at least one more critical point. This was the promise of Chapter 4 and of @sec:genf-opening.
:::

## Fixed points of Hamiltonian maps of the torus

::: theorem thm:genf-arnold-torus (Conley and Zehnder) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Each Hamiltonian diffeomorphism of $T^{2n}$ has at least $2n + 1$ contractible fixed points.
:::

The proof has four steps, and each of them is done above. Cut the flow into small steps. Describe each step by a periodic function. Add these functions to the discrete action, whose critical points are the fixed points. Count the critical points with the cohomology of the torus.

::: proof
Let $\varphi = \varphi_H$ and $N \ge N_0$ as in @lem:genf-small-steps. By @prop:genf-critical-fixed the contractible fixed points of $\varphi$ correspond one to one to the critical points of the discrete action $\mathcal{A}$ on $X_N \cong T^{2n} \times \mathbb{R}^{2n(N - 1)}$, and $\mathcal{A}$ is a generating function quadratic at infinity. By @thm:genf-cuplength it has at least $2n + 1$ critical points.
:::

The theorem keeps the promise of @sec:hflw-opening: each Hamiltonian flow on $T^2$ has fixed points at the time $1$, and there are at least three. It gives a second proof that a translation is Hamiltonian only if it is the identity. The number $N$ depends on the size of $H$, but the bound does not. If $\varphi$ has finitely many contractible fixed points, then their orbits have at least $2n + 1$ different actions, by part 3 of @prop:genf-critical-fixed.

Where did we use the torus? The covering space $\mathbb{R}^{2n}$ is a vector space with global coordinates $x$ and $y$. So we could describe each small step by one function $V$, and join the steps by the products $\langle y_j, x_{j + 1} - x_j \rangle$. On another manifold there are no such coordinates.

::: check chk:genf-conley-zehnder
1. Find $w$, $c(w)$ and $c(\alpha w)$ for $E(u, \xi) = \cos 2\pi u + \xi^2$ on $S^1 \times \mathbb{R}$.
2. Where does the proof of @lem:genf-lusternik fail if $E$ is constant?
3. The function $E(u, \xi) = \xi$ on $S^1 \times \mathbb{R}$ has no critical point. Which hypothesis of @thm:genf-cuplength does it violate?
:::
