---
title: Rules for equivalences
---

This section proves the rules that make equivalences easy to use: composites, inverses, maps homotopic to an equivalence, the type formers $\Sigma$, $+$ and $\Pi$, and the action on paths. We give each inverse and each homotopy, since the data matter. By @sec:eqvt-adjoint we may start from any of the three kinds of data and end with any of them. Most proofs below start from an inverse with two homotopies and end with $\mathrm{biinv}$ by part 2 of @lem:eqvt-biinv-inverse.

## Two out of three

Start with $\mathrm{succ} \circ \mathrm{succ} : \mathbb{Z} \to \mathbb{Z}$. With $\eta$ and $\varepsilon$ of @ex:eqvt-successor, the map $\mathrm{pred} \circ \mathrm{pred}$ is an inverse, and
$$\mathrm{ap}_{\mathrm{pred}}\bigl(\eta(\mathrm{succ}(z))\bigr) \bullet \eta(z) : \mathrm{pred}(\mathrm{pred}(\mathrm{succ}(\mathrm{succ}(z)))) = z$$
is the first homotopy. The general rule has two more parts.

::: proposition prop:eqvt-two-of-three (Two out of three) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f : A \to B$ and $g : B \to C$. If two of the maps $f$, $g$ and $g \circ f$ are equivalences, then so is the third. Let $(f', \eta_f, \varepsilon_f)$, $(g', \eta_g, \varepsilon_g)$ and $(k, \eta_k, \varepsilon_k)$ be inverses with two homotopies for $f$, $g$ and $g \circ f$, as far as they are given. Then:

1. $f' \circ g'$ is an inverse of $g \circ f$;
2. $k \circ g$ is an inverse of $f$;
3. $f \circ k$ is an inverse of $g$;

with the homotopies of the proof.
:::

::: proof
Each equivalence that is given has an inverse with two homotopies by part 1 of @lem:eqvt-biinv-inverse. For each part we give the two homotopies and check their types. Part 2 of the lemma then gives $\mathrm{biinv}$.

Part 1. For $x : A$ the path $\eta_g(f(x))$ goes from $g'(g(f(x)))$ to $f(x)$. So
$$\mathrm{ap}_{f'}\bigl(\eta_g(f(x))\bigr) \bullet \eta_f(x) : f'(g'(g(f(x)))) = x.$$
For $c : C$ the path $\varepsilon_f(g'(c))$ goes from $f(f'(g'(c)))$ to $g'(c)$. So
$$\mathrm{ap}_{g}\bigl(\varepsilon_f(g'(c))\bigr) \bullet \varepsilon_g(c) : g(f(f'(g'(c)))) = c.$$

We leave out the brackets in a concatenation of three paths and read it from the left. By $\mathrm{assoc}$ the other choice gives an equal path.

Part 2. Here $g$ and $g \circ f$ are equivalences, and $h := k \circ g : B \to A$. First, $h(f(x)) \equiv k(g(f(x)))$, and $\eta_k(x)$ is a path from it to $x$. Second, for $b : B$ we need $f(h(b)) = b$. We go up into $C$ with $g$ and come back with $g'$:
$$\eta_g(f(h(b)))^{-1} \bullet \mathrm{ap}_{g'}\bigl(\varepsilon_k(g(b))\bigr) \bullet \eta_g(b).$$
The first path goes from $f(h(b))$ to $g'(g(f(h(b))))$, and $g(f(h(b))) \equiv (g \circ f)(k(g(b)))$. The second path goes from there to $g'(g(b))$, since $\varepsilon_k(g(b)) : (g \circ f)(k(g(b))) = g(b)$. The third path goes from $g'(g(b))$ to $b$.

Part 3. Here $f$ and $g \circ f$ are equivalences, and $h := f \circ k : C \to B$. First, $g(h(c)) \equiv (g \circ f)(k(c))$, and $\varepsilon_k(c)$ is a path from it to $c$. Second, for $b : B$ we need $h(g(b)) = b$. We replace $b$ by $f(f'(b))$ and use $\eta_k$:
$$\mathrm{ap}_{h \circ g}\bigl(\varepsilon_f(b)\bigr)^{-1} \bullet \mathrm{ap}_f\bigl(\eta_k(f'(b))\bigr) \bullet \varepsilon_f(b).$$
The first path goes from $h(g(b))$ to $h(g(f(f'(b)))) \equiv f(k((g \circ f)(f'(b))))$. The second path goes from there to $f(f'(b))$, since $\eta_k(f'(b)) : k((g \circ f)(f'(b))) = f'(b)$. The third path goes from $f(f'(b))$ to $b$.
:::

The relation $\simeq$ behaves as an equality of types should, with explicit data.

- Reflexive: $\mathrm{id}_A$ with the inverse $\mathrm{id}_A$ and the homotopies $x \mapsto \mathrm{refl}_x$ twice.
- Symmetric: if $(g, \eta, \varepsilon)$ is an inverse with two homotopies for $f$, then $(f, \varepsilon, \eta)$ is one for $g$.
- Transitive: part 1 of @prop:eqvt-two-of-three.

A map that agrees with an equivalence up to a homotopy is an equivalence too.

::: lemma lem:eqvt-homotopic-equivalence (Homotopic maps) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $(g, \eta, \varepsilon)$ be an inverse with two homotopies for $f : A \to B$, and let $H : f \sim f'$. Then $g$ is an inverse of $f'$ with the homotopies
$$\eta'(x) := \mathrm{ap}_g(H(x))^{-1} \bullet \eta(x), \qquad \varepsilon'(b) := H(g(b))^{-1} \bullet \varepsilon(b).$$
:::

::: proof
The path $\mathrm{ap}_g(H(x))^{-1}$ goes from $g(f'(x))$ to $g(f(x))$, and $\eta(x)$ goes on to $x$. The path $H(g(b))^{-1}$ goes from $f'(g(b))$ to $f(g(b))$, and $\varepsilon(b)$ goes on to $b$.
:::

## Type formers

Equivalences act on the type formers. For $\Sigma$ in the base and for $\Pi$ the proof uses the triangle law, so we start from half adjoint data.

::: proposition prop:eqvt-type-formers (Equivalences and type formers) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $e : A \to A'$ with $(g, \eta, \varepsilon, \tau) : \mathrm{isHAE}(e)$, and let $B : A' \to \mathcal{U}$.

1. The map $(x, u) \mapsto (e(x), u)$ from $\sum_{x : A} B(e(x))$ to $\sum_{y : A'} B(y)$ is an equivalence, with the inverse $(y, v) \mapsto (g(y), \mathrm{transport}^B(\varepsilon(y)^{-1}, v))$.
2. Let $e' : D \to D'$ have an inverse with two homotopies $(g', \eta', \varepsilon')$. The map $e + e' : A + D \to A' + D'$, with $\mathrm{inl}(x) \mapsto \mathrm{inl}(e(x))$ and $\mathrm{inr}(z) \mapsto \mathrm{inr}(e'(z))$, is an equivalence with the inverse $g + g'$.
3. Let $\Phi(s) := s \circ e$ for $s : \prod_{y : A'} B(y)$, and $\Psi(t) := \lambda y.\, \mathrm{transport}^B(\varepsilon(y), t(g(y)))$ for $t : \prod_{x : A} B(e(x))$. For each $s$ and $y$ there is a path $\Psi(\Phi(s))(y) = s(y)$, and for each $t$ and $x$ there is a path $\Phi(\Psi(t))(x) = t(x)$.
:::

::: proof
We write $u_*$ for transport in the family that the types show.

Part 1. Call the two maps $\sigma$ and $\rho$. For $(y, v)$ we have $\sigma(\rho(y, v)) \equiv (e(g(y)), \varepsilon(y)^{-1}_*(v))$. By @thm:pths-sigma-paths a path to $(y, v)$ is a pair of $\varepsilon(y) : e(g(y)) = y$ and a path $\varepsilon(y)_*(\varepsilon(y)^{-1}_*(v)) = v$. Part 2 of @prop:pths-transport-laws gives the second path. For $(x, u)$ we have $\rho(\sigma(x, u)) \equiv (g(e(x)), \varepsilon(e(x))^{-1}_*(u))$. A path to $(x, u)$ is a pair of $\eta(x)$ and a path $\mathrm{transport}^{B \circ e}(\eta(x), \varepsilon(e(x))^{-1}_*(u)) = u$. Part 3 of @prop:pths-transport-laws turns the left side into transport in $B$ along $\mathrm{ap}_e(\eta(x))$. By $\tau(x)$ this path is $\varepsilon(e(x))$, and $\mathrm{ap}$ of $q \mapsto q_*(w)$ on $\tau(x)$ makes the change. Then part 2 of @prop:pths-transport-laws finishes. So $\rho$ is an inverse with two homotopies for $\sigma$.

Part 2. Define the homotopies by case analysis: at $\mathrm{inl}(x)$ take $\mathrm{ap}_{\mathrm{inl}}(\eta(x))$, and at $\mathrm{inr}(z)$ take $\mathrm{ap}_{\mathrm{inr}}(\eta'(z))$. The other homotopy is the same with $\varepsilon$ and $\varepsilon'$. The types check, since $(g + g')((e + e')(\mathrm{inl}(x))) \equiv \mathrm{inl}(g(e(x)))$, and the same for $\mathrm{inr}$.

Part 3. First, $\Psi(\Phi(s))(y) \equiv \varepsilon(y)_*(s(e(g(y))))$, and $\mathrm{apd}_s(\varepsilon(y))$ of @def:pths-apd is a path from it to $s(y)$. Second, $\Phi(\Psi(t))(x) \equiv \varepsilon(e(x))_*(t(g(e(x))))$. By $\tau(x)$ we may transport along $\mathrm{ap}_e(\eta(x))$ instead. Part 3 of @prop:pths-transport-laws turns this into transport in $B \circ e$ along $\eta(x)$, and $\mathrm{apd}_t(\eta(x))$ is a path from the result to $t(x)$.
:::

Part 3 does not say that $\Phi$ is an equivalence. It gives, for each $s$, a homotopy $\Psi(\Phi(s)) \sim s$, and for each $t$, a homotopy $\Phi(\Psi(t)) \sim t$. An inverse with two homotopies for $\Phi$ needs paths $\Psi(\Phi(s)) = s$ in the function type. With function extensionality as a named hypothesis, each of these homotopies gives such a path, and then $\Phi$ is an equivalence. Chapter 4 proves function extensionality from univalence.

## Equivalences act on paths

For the swap $s$ of $\mathbf{2}$, the map $\mathrm{ap}_s$ sends paths $0_{\mathbf{2}} = 1_{\mathbf{2}}$ to paths $1_{\mathbf{2}} = 0_{\mathbf{2}}$. Both types are empty, by @prop:mltt-true-false, so here $\mathrm{ap}_s$ is an equivalence for a trivial reason. In general an equivalence preserves the type of paths between any two points.

::: theorem thm:eqvt-ap-equivalence (Equivalences act on paths) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $e : A \to B$ be an equivalence and $x, y : A$. Then $\mathrm{ap}_e : (x = y) \to (e(x) = e(y))$ is an equivalence.
:::

::: proof
By @sec:eqvt-adjoint we have $(g, \eta, \varepsilon, \tau) : \mathrm{isHAE}(e)$. For all $x, y$ and $q : e(x) = e(y)$ put
$$\psi_{x,y}(q) := \bigl(\eta(x)^{-1} \bullet \mathrm{ap}_g(q)\bigr) \bullet \eta(y).$$
It goes from $x$ to $g(e(x))$, then to $g(e(y))$, then to $y$. We give two homotopies.

First, $\psi_{x,y}(\mathrm{ap}_e(p)) = p$ for each $p : x = y$. We use path induction on $p$, with the motive in all $x$ and $y$. In the case $p \equiv \mathrm{refl}_x$ the left side computes to $(\eta(x)^{-1} \bullet \mathrm{refl}) \bullet \eta(x) \equiv \eta(x)^{-1} \bullet \eta(x)$, and the inverse law gives $\mathrm{refl}$.

Second, $\mathrm{ap}_e(\psi_{x,y}(q)) = q$ for each $q : e(x) = e(y)$. We cannot induct on $q$, since its ends are not free. We compute instead, up to associativity:
$$\begin{aligned} \mathrm{ap}_e(\psi_{x,y}(q)) &= \mathrm{ap}_e(\eta(x))^{-1} \bullet \mathrm{ap}_{e \circ g}(q) \bullet \mathrm{ap}_e(\eta(y)) \\ &= \varepsilon(e(x))^{-1} \bullet \mathrm{ap}_{e \circ g}(q) \bullet \varepsilon(e(y)) \\ &= \varepsilon(e(x))^{-1} \bullet \varepsilon(e(x)) \bullet q = q. \end{aligned}$$
The first line uses parts 1, 2 and 3 of @prop:pths-ap-laws. The second line uses $\tau(x)$ and $\tau(y)$. The third line uses @prop:pths-naturality for $\varepsilon : e \circ g \sim \mathrm{id}_B$ at $q$, with part 4 of @prop:pths-ap-laws, and then the inverse law and $\mathrm{lu}_q$. So $\psi_{x,y}$ is an inverse with two homotopies for $\mathrm{ap}_e$.
:::

For $e := \mathrm{succ}$ on $\mathbb{Z}$ the theorem gives $(z = w) \simeq (\mathrm{succ}(z) = \mathrm{succ}(w))$ for all $z, w$. The second line of the proof is where the triangle law is needed. With an arbitrary inverse with two homotopies, the two paths $\mathrm{ap}_e(\eta(x))$ and $\varepsilon(e(x))$ need not agree.

::: check chk:eqvt-calculus

1. Give an inverse of $\mathrm{succ} \circ \mathrm{pred}$ with both homotopies, by part 1 of @prop:eqvt-two-of-three.
2. In part 3 of @prop:eqvt-type-formers, why do the two paths not give an inverse with two homotopies for $\Phi$?
3. Let $e$ be an equivalence. Why does a path $e(x) = e(y)$ give a path $x = y$?
:::
