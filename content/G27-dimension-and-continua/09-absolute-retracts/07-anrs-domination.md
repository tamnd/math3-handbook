---
title: Domination and fixed points
---

A compact ANR behaves like a finite polyhedron up to homotopy. A compact AR behaves like a disc for fixed points.

A space $Y$ is dominated by a space $P$ when there are maps $\varphi \colon Y \to P$ and $\psi \colon P \to Y$ with $\psi \circ \varphi \simeq \mathrm{id}_Y$.

::: theorem thm:anrs-domination (Domination by a polyhedron) {lean="none: Mathlib has no absolute neighbourhood retracts or nerves; the tie waits for Math3/G27/Ch09Retracts.lean"}
Each nonempty compact ANR $Y$ is dominated by a finite polyhedron.
:::

::: proof
Take $Y \subseteq W \subseteq C$ and $r \colon W \to Y$ as in @sec:anrs-examples, with a metric on $Y$. If $W = C$, put $\eta = 1$. Otherwise the function $y \mapsto d(y, C \setminus W)$ is continuous and positive on the compact set $Y$, so it has a minimum $\eta > 0$. In both cases $B_C(y, \eta) \subseteq W$ for each $y \in Y$. Let $\delta = \eta / 2$.

By compactness there are points $y_1, \dots, y_n$ of $Y$ such that the sets $U_i = Y \cap B_C(y_i, \delta)$ cover $Y$. Take a partition of unity $(\varphi_i)$ dominated by this cover (@thm:metz-partition), let $K$ be the nerve of the cover (@def:pcpt-nerve), and let $\varphi \colon Y \to |K|$ be the canonical map $y \mapsto (\varphi_1(y), \dots, \varphi_n(y))$. It is continuous by @thm:pcpt-nerve-map, and $K$ is finite. Let $\tilde\psi(t) = \sum_i t_i y_i$ for $t \in |K|$, a continuous map into the vector space of $C$.

Let $t \in |K|$. Its support is a simplex of $K$, so the sets $U_i$ with $t_i > 0$ have a common point $z$. Then $\lVert y_i - z \rVert < \delta$ for these $i$, and so $\lVert \tilde\psi(t) - z \rVert < \delta$. Hence $\tilde\psi(t) \in B_C(z, \eta) \subseteq W$, and $\psi = r \circ \tilde\psi$ is a map $|K| \to Y$.

Let $y \in Y$. If $\varphi_i(y) > 0$, then $y \in U_i$, so $\lVert y_i - y \rVert < \delta$. So $\lVert \tilde\psi(\varphi(y)) - y \rVert < \delta$, and the segment from $y$ to $\tilde\psi(\varphi(y))$ lies in the convex ball $B_C(y, \eta) \subseteq W$. Thus $H(y, s) = r((1 - s) y + s \tilde\psi(\varphi(y)))$ is a homotopy from $\mathrm{id}_Y$ to $\psi \circ \varphi$.
:::

So the homotopy invariants of a compact ANR are retracts of those of a finite polyhedron, as @exr:anrs-homology shows for homology. Borsuk asked whether each compact ANR has the homotopy type of a finite polyhedron. West proved that each compact ANR is homotopy equivalent to a finite CW complex [@west1977]. His proof uses manifolds modelled on $Q$, the subject of a later chapter on the Hilbert cube.

A space $Y$ has the fixed point property when each map $Y \to Y$ has a fixed point. This property passes to homeomorphic spaces.

::: proposition prop:anrs-fixed-point (Fixed points) {lean="none: Mathlib has no Brouwer fixed point theorem; the tie waits for Math3/G27/Ch09Retracts.lean"}
1. The Hilbert cube $Q$ has the fixed point property.
2. Each compact AR has the fixed point property.
:::

::: proof
*Part 1.* Let $f \colon Q \to Q$ be a map. For $n \ge 1$ let $p_n \colon Q \to I^n$ keep the coordinates $0, \dots, n - 1$, and let $i_n \colon I^n \to Q$ put zeros after them. The map $p_n \circ f \circ i_n \colon I^n \to I^n$ has a fixed point $x^{(n)}$ by Brouwer's theorem (@cor:exc-brouwer, which holds for $I^n \cong D^n$). Put $q_n = i_n(x^{(n)})$. Then $f(q_n)_k = (q_n)_k$ for $k < n$.

The space $Q$ is compact and metrizable, so a subsequence $q_{n_l}$ tends to a point $q$. Fix $k$. For $n_l > k$ we have $f(q_{n_l})_k = (q_{n_l})_k$. Both sides are continuous functions of the point, so in the limit $f(q)_k = q_k$. This holds for each $k$, so $f(q) = q$.

*Part 2.* Let $Y$ be a compact AR. It is not empty, and it is second countable, being compact and metrizable. By @cor:metz-separable there is an embedding $e \colon Y \to Q$. The set $Y' = e(Y)$ is compact, so it is closed, and there is a retraction $\rho \colon Q \to Y'$. Let $g \colon Y' \to Y'$ be a map. By part 1, $g \circ \rho$ has a fixed point $q$. Then $q = g(\rho(q)) \in Y'$, so $\rho(q) = q$ and $g(q) = q$. So $Y'$, and with it $Y$, has the fixed point property.
:::

The rotation $x \mapsto -x$ of $S^1$ has no fixed point. So a compact ANR need not have the fixed point property, and part 2 needs an AR.

::: check chk:anrs-domination
1. Could the proof of @thm:anrs-domination take $\delta = \eta$?
2. Show that part 2 of @prop:anrs-fixed-point fails for the AR $\mathbb{R}$, which is not compact.
3. Does the comb space have the fixed point property by @prop:anrs-fixed-point?
:::
