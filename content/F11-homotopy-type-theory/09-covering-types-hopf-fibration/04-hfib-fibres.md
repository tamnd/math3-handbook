---
title: Fibers of fibers
---

Take the map $\mathbf{1} \to S^1$ with the value $\mathrm{base}$. Its fiber over $\mathrm{base}$ is $\sum_{t : \mathbf{1}} (\mathrm{base} = \mathrm{base})$, which is the loop space $\Omega S^1$. So a fiber of a map can be a loop space of its target. This section shows that this happens for each pointed map, one step to the left: the fiber of the inclusion of a fiber is a loop space. The result gives a sequence of maps in which each map is the fiber inclusion of the next one.

## Pointed maps

Let $(g, g_0)$ and $(g', g'_0)$ be pointed maps $(X, x_0) \to (Y, y_0)$ as in @def:pths-pointed. A pointed homotopy between them is a homotopy $H : g \sim g'$ with a path $H(x_0) \bullet g'_0 = g_0$. We compose pointed maps as in part 4 of @prop:scir-groups, and we point $\mathrm{inv} : \Omega(Y, y_0) \to \Omega(Y, y_0)$, $q \mapsto q^{-1}$, by $\mathrm{refl}^{-1} \equiv \mathrm{refl}$.

Many facts below are about a pointed map $(g, g_0)$ with $g$ fixed and $y_0$ free. For such a fact, based path induction on $g_0$ reduces it to the case $y_0 \equiv g(x_0)$ and $g_0 \equiv \mathrm{refl}$. We say that we reduce to $g_0 \equiv \mathrm{refl}$.

::: lemma lem:hfib-pointed-maps (Pointed homotopies and loop maps) {lean="none: Lean's Eq is a Prop with proof irrelevance, so loop spaces and pointed homotopies have no content there"}
Let $(g, g_0) : (X, x_0) \to (Y, y_0)$ and $(h, h_0) : (Y, y_0) \to (Z, z_0)$ be pointed maps.

1. A pointed homotopy between $(g, g_0)$ and $(g', g'_0)$ gives a path $(g, g_0) = (g', g'_0)$ in the type $\sum_{k : X \to Y} (k(x_0) = y_0)$.
2. There is a path $\Omega(h \circ g) = \Omega(h) \circ \Omega(g)$ of pointed maps.
3. If $g$ is an equivalence, then $\Omega(g)$ is an equivalence.

Parts 1 and 2 use function extensionality.
:::

::: proof
Part 1. Let $H$ be the homotopy. By @thm:pths-sigma-paths a path is a pair of a path $\varphi : g = g'$ and a path from $\mathrm{transport}(\varphi, g_0)$ to $g'_0$. Take $\varphi := \mathrm{funext}(H)$. By part 1 of @thm:pths-transport-paths with the evaluation at $x_0$ and a constant map, $\mathrm{transport}(\varphi, g_0) = H(x_0)^{-1} \bullet g_0$. This is $g'_0$ by the condition on $H$.

Part 2. Reduce to $g_0 \equiv \mathrm{refl}$ and $h_0 \equiv \mathrm{refl}$. Then $\Omega(h \circ g)(r) \equiv \mathrm{refl} \bullet \mathrm{ap}_{h \circ g}(r)$ and $\Omega(h)(\Omega(g)(r)) \equiv \mathrm{refl} \bullet \mathrm{ap}_h(\mathrm{refl} \bullet \mathrm{ap}_g(r))$. Part 3 of @prop:pths-ap-laws and the unit law give a homotopy between them. At $r \equiv \mathrm{refl}$ each path in it is $\mathrm{refl}$, and both maps are pointed by $\mathrm{refl}$. So the homotopy is pointed, and part 1 applies.

Part 3. $\Omega(g)$ is $\mathrm{ap}_g$ followed by concatenation with $g_0^{-1}$ on the left and with $g_0$ on the right. The first map is an equivalence by @thm:eqvt-ap-equivalence. Each concatenation is an equivalence, with concatenation by the inverse path as its inverse.
:::

By induction on $k$, with $\Omega^{k+1}(g) \equiv \Omega^k(\Omega(g))$, parts 2 and 3 hold for $\Omega^k$ in place of $\Omega$. By part 1, $\Omega^k$ sends pointed homotopic maps to equal maps.

## The fiber of the fiber inclusion

Fix a pointed map $(f, f_0) : (E, e_0) \to (B, b_0)$. Let $F := \mathrm{fib}_f(b_0)$, pointed at $(e_0, f_0)$, and let $i := \mathrm{pr}_1 : F \to E$, pointed by $\mathrm{refl}_{e_0}$.

::: definition def:hfib-fibre-sequence (Fiber sequence) {lean="none: Lean's Eq is a Prop with proof irrelevance, so homotopy fibers and pointed equivalences have no content there"}
A **fiber sequence** $F' \to E \to B$ is a pointed map $f : E \to B$ with a pointed type $F'$ and a pointed map $e : F' \to \mathrm{fib}_f(b_0)$ that is an equivalence. Its first map is $\mathrm{pr}_1 \circ e : F' \to E$.
:::

So $F \to E \to B$ is a fiber sequence with the identity as $e$ and with first map $i$. The next result names the fiber of $i$, and then the fiber of the next map. We put $\delta : \Omega(B, b_0) \to F$, $\delta(q) := (e_0, f_0 \bullet q)$, pointed by $\mathrm{refl}$, since $f_0 \bullet \mathrm{refl} \equiv f_0$.

::: proposition prop:hfib-fibre-of-fibre (The fiber of a fiber inclusion) {lean="none: Lean's Eq is a Prop with proof irrelevance, so homotopy fibers and loop spaces have no content there"}
With $f$, $F$, $i$ and $\delta$ as above:

1. The map $\alpha : \Omega(B, b_0) \to \mathrm{fib}_i(e_0)$, $\alpha(q) := ((e_0, f_0 \bullet q), \mathrm{refl}_{e_0})$, is an equivalence, pointed by $\mathrm{refl}$. For the first projection $j : \mathrm{fib}_i(e_0) \to F$ we have $j \circ \alpha \equiv \delta$. So $\Omega B \to F \to E$ is a fiber sequence with first map $\delta$.
2. Let $\alpha' : \Omega(E, e_0) \to \mathrm{fib}_j((e_0, f_0))$ be the map of part 1 for $(i, \mathrm{refl})$ in place of $(f, f_0)$, and let $j'$ be the first projection of $\mathrm{fib}_j((e_0, f_0))$. There is a pointed homotopy
$$ j' \circ \alpha' \ \sim \ \alpha \circ \mathrm{inv} \circ \Omega(f) . $$
So $\Omega E \to \Omega B \to F$ is a fiber sequence with first map $\mathrm{inv} \circ \Omega(f)$.
:::

::: proof
Part 1. Write $P(x) := (f(x) = b_0)$, so $F \equiv \sum_x P(x)$ and $i$ is the first projection. By @prop:eqvt-fibre-projection the map $\psi(u) := ((e_0, u), \mathrm{refl})$ is an equivalence $P(e_0) \to \mathrm{fib}_i(e_0)$, with the inverse $\varphi(((x, u), p)) := \mathrm{transport}^P(p, u)$. The map $c(q) := f_0 \bullet q$ is an equivalence $\Omega(B, b_0) \to P(e_0)$, with the inverse $u \mapsto f_0^{-1} \bullet u$. Now $\alpha \equiv \psi \circ c$, so $\alpha$ is an equivalence. Also $\alpha(\mathrm{refl}) \equiv ((e_0, f_0), \mathrm{refl})$, the base point, and $j(\alpha(q)) \equiv (e_0, f_0 \bullet q) \equiv \delta(q)$.

Part 2. By part 1 for $(i, \mathrm{refl})$, $\alpha'(r) \equiv (((e_0, f_0), \mathrm{refl} \bullet r), \mathrm{refl})$, so $j'(\alpha'(r)) \equiv ((e_0, f_0), \mathrm{refl} \bullet r)$. The inverse of $\alpha$ is $\alpha^{-1}(w) := f_0^{-1} \bullet \varphi(w)$. Part 3 of @prop:pths-transport-laws and part 3 of @thm:pths-transport-paths give $\mathrm{transport}^P(s, u) = \mathrm{ap}_f(s)^{-1} \bullet u$ for $s : e_0 = e_0$. So
$$ \alpha^{-1}\bigl(j'(\alpha'(r))\bigr) = f_0^{-1} \bullet \mathrm{ap}_f(\mathrm{refl} \bullet r)^{-1} \bullet f_0 = \bigl(f_0^{-1} \bullet \mathrm{ap}_f(r) \bullet f_0\bigr)^{-1} = \Omega(f)(r)^{-1} , $$
by the groupoid laws and @def:pths-loops. Apply $\alpha$ to both sides and use $\alpha \circ \alpha^{-1} \sim \mathrm{id}$. This gives the homotopy. It is pointed: reduce to $f_0 \equiv \mathrm{refl}$, and then at $r \equiv \mathrm{refl}$ every path in the chain is $\mathrm{refl}$, and both composites are pointed by $\mathrm{refl}$. By part 1 of @lem:hfib-pointed-maps the two pointed maps are equal. Finally, since $j \circ \alpha \equiv \delta$, part 1 of @prop:eqvt-type-formers gives an equivalence $\mathrm{fib}_\delta(y) \simeq \mathrm{fib}_j(y)$, $(q, u) \mapsto (\alpha(q), u)$. Composed with $\alpha'$ it gives the fiber sequence $\Omega E \to \Omega B \to F$, and its first map is $\alpha^{-1} \circ j' \circ \alpha' = \mathrm{inv} \circ \Omega(f)$.
:::

The result gives the sequence of @fig:hfib-sequence. Each map in it is, up to pointed equivalences, the fiber inclusion of the map to its right. The sign is not an accident of the proof: the map from $\Omega E$ to $\mathrm{fib}_i(e_0)$ that comes out is $\alpha \circ \mathrm{inv} \circ \Omega(f)$, and in general it is not $\alpha \circ \Omega(f)$. For $f := \mathrm{id}_{S^1}$ the two would agree only if $\mathrm{loop}^{-1} = \mathrm{loop}$, which is false by @thm:scir-loops. In @sec:hfib-long-exact the sign does no harm, since $\Omega(f)$ sends inverses to inverses, so $\Omega(f)$ and $\mathrm{inv} \circ \Omega(f)$ have the same image.

::: figure fig:hfib-sequence {fig=f11-hfib-sequence width=0.95}
The fiber sequence of a pointed map $f : E \to B$, read from right to left. Each bracket joins three consecutive types $X \to Y \to Z$ in which $X$ is the fiber of the map $Y \to Z$, up to a pointed equivalence. The map $\Omega E \to \Omega B$ is $\mathrm{inv} \circ \Omega(f)$, with the sign.
:::

::: check chk:hfib-fibres

1. Which result of Chapter 3 gives the equivalence $\psi$ in the proof of part 1?
2. Why is $\alpha(\mathrm{refl})$ the base point of $\mathrm{fib}_i(e_0)$ by a judgement?
3. Which map in the sequence carries a sign?
:::
