---
title: Three definitions of an equivalence
---

An inverse with two homotopies can carry extra data, as @sec:eqvt-homotopies showed for $\mathrm{id}_A$. This section gives two more notions. A half adjoint equivalence adds one law that ties the two homotopies together. A contractible map asks that each fiber be contractible, and it has no homotopies to choose. We build each of the three kinds of data from each of the other two.

## The triangle law

Look again at $\mathrm{id}_A$ with $g := \mathrm{id}_A$, $\eta(x) := \mathrm{refl}_x$ and $\varepsilon := \ell$ for a family of loops $\ell : \prod_{x : A} (x = x)$. Both $\mathrm{ap}_{\mathrm{id}}(\eta(x))$ and $\varepsilon(\mathrm{id}(x))$ are loops at $x$. The first one is $\mathrm{refl}_x$ and the second one is $\ell(x)$. If we ask for a path between them for each $x$, then $\ell$ is $\mathrm{refl}$ up to a homotopy, and the extra data are gone. In general the two paths $\mathrm{ap}_f(\eta(x))$ and $\varepsilon(f(x))$ both go from $f(g(f(x)))$ to $f(x)$, and the new law asks for a path between them.

::: definition def:eqvt-half-adjoint (Half adjoint equivalence) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f : A \to B$. A **half adjoint equivalence** structure on $f$ is an element of
$$\mathrm{isHAE}(f) := \sum_{g : B \to A} \sum_{\eta : g \circ f \sim \mathrm{id}_A} \sum_{\varepsilon : f \circ g \sim \mathrm{id}_B} \prod_{x : A} \bigl(\mathrm{ap}_f(\eta(x)) = \varepsilon(f(x))\bigr).$$
We write $(g, \eta, \varepsilon, \tau)$ for its elements and call $\tau(x)$ the triangle law at $x$.
:::

@fig:eqvt-triangle draws the triangle law. An adjoint equivalence of categories has two triangle laws, and here we ask for one of them, hence the word "half". The other law follows from this one [@hottbook2013, Lemma 4.2.2].

::: figure fig:eqvt-triangle {fig=f11-eqvt-triangle width=0.75}
The triangle law at a point $x$. On the left, in $A$, the path $\eta(x)$ goes from $g(f(x))$ to $x$. On the right, in $B$, its image $\mathrm{ap}_f(\eta(x))$ and the path $\varepsilon(f(x))$ both go from $f(g(f(x)))$ to $f(x)$. The shaded region between them is the path $\tau(x)$ between the two paths.
:::

## Changing one homotopy

Each inverse with two homotopies can be made a half adjoint equivalence. We keep $g$ and $\eta$ and replace $\varepsilon$.

::: theorem thm:eqvt-adjointify (From an inverse to a half adjoint equivalence) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $(g, \eta, \varepsilon)$ be an inverse with two homotopies for $f : A \to B$. For $b : B$ put
$$\varepsilon'(b) := \varepsilon\bigl(f(g(b))\bigr)^{-1} \bullet \Bigl(\mathrm{ap}_f\bigl(\eta(g(b))\bigr) \bullet \varepsilon(b)\Bigr).$$
Then $\varepsilon' : f \circ g \sim \mathrm{id}_B$, and there is $\tau$ with $(g, \eta, \varepsilon', \tau) : \mathrm{isHAE}(f)$.
:::

::: proof
First the types. Write $b_1 := f(g(b))$ and $b_2 := f(g(b_1))$. Then $\varepsilon(b_1)^{-1} : b_1 = b_2$, next $\mathrm{ap}_f(\eta(g(b))) : b_2 = b_1$, and last $\varepsilon(b) : b_1 = b$. So $\varepsilon'(b) : f(g(b)) = b$.

Plan of the rest: we fix $x : A$, write $p := \mathrm{ap}_f(\eta(x))$ and $y := f(g(f(x)))$, and compute $\varepsilon'(f(x))$ in three steps until it becomes $p$. The inverse of this path is $\tau(x)$.

Step 1 (the corollary for $\eta$). The map $g \circ f : A \to A$ has the homotopy $\eta : g \circ f \sim \mathrm{id}_A$. So @cor:pths-homotopy-id gives $\eta(g(f(x))) = \mathrm{ap}_{g \circ f}(\eta(x))$.

Step 2 (the laws of ap). Apply $\mathrm{ap}_f$ to the path of Step 1. Part 3 of @prop:pths-ap-laws, used once forward and once backward, gives
$$\mathrm{ap}_f\bigl(\mathrm{ap}_{g \circ f}(\eta(x))\bigr) = \mathrm{ap}_{f \circ g \circ f}(\eta(x)) = \mathrm{ap}_{f \circ g}(p).$$
So $\mathrm{ap}_f(\eta(g(f(x)))) = \mathrm{ap}_{f \circ g}(p)$.

Step 3 (naturality of $\varepsilon$). Apply @prop:pths-naturality to $\varepsilon : f \circ g \sim \mathrm{id}_B$ and the path $p : y = f(x)$. It gives $\varepsilon(y) \bullet \mathrm{ap}_{\mathrm{id}}(p) = \mathrm{ap}_{f \circ g}(p) \bullet \varepsilon(f(x))$, and part 4 of @prop:pths-ap-laws turns $\mathrm{ap}_{\mathrm{id}}(p)$ into $p$.

Now we chain the steps. Each step changes one part of a concatenation, by $\mathrm{ap}$ of the map that fills in the rest:
$$\begin{aligned} \varepsilon'(f(x)) &\equiv \varepsilon(y)^{-1} \bullet \bigl(\mathrm{ap}_f(\eta(g(f(x)))) \bullet \varepsilon(f(x))\bigr) \\ &= \varepsilon(y)^{-1} \bullet \bigl(\mathrm{ap}_{f \circ g}(p) \bullet \varepsilon(f(x))\bigr) \\ &= \varepsilon(y)^{-1} \bullet \bigl(\varepsilon(y) \bullet p\bigr) \\ &= \bigl(\varepsilon(y)^{-1} \bullet \varepsilon(y)\bigr) \bullet p = \mathrm{refl} \bullet p = p. \end{aligned}$$
The second line uses Steps 1 and 2, and the third line uses Step 3. The last line uses associativity, the inverse law and the unit law $\mathrm{lu}_p$ of @def:pths-concatenation. The inverse of the whole path is $\tau(x) : \mathrm{ap}_f(\eta(x)) = \varepsilon'(f(x))$.
:::

For $\mathrm{id}_A$ with $\eta := \lambda x.\, \mathrm{refl}_x$ and $\varepsilon := \ell$, the new homotopy is $\varepsilon'(b) \equiv \ell(b)^{-1} \bullet (\mathrm{refl} \bullet \ell(b))$. By $\mathrm{lu}$ and the inverse law this is $\mathrm{refl}_b$ up to a path. So the change removes the loops $\ell$, as the triangle law asks.

::: example ex:eqvt-swap (The swap of 2)
Let $s : \mathbf{2} \to \mathbf{2}$ be the swap, with $s(0_{\mathbf{2}}) := 1_{\mathbf{2}}$ and $s(1_{\mathbf{2}}) := 0_{\mathbf{2}}$. Then $s(s(x)) \equiv x$ for $x \equiv 0_{\mathbf{2}}$ and for $x \equiv 1_{\mathbf{2}}$, but not for a variable $x$. Define $\eta(x) : s(s(x)) = x$ by case analysis on $x$, with $\eta(0_{\mathbf{2}}) := \mathrm{refl}$ and $\eta(1_{\mathbf{2}}) := \mathrm{refl}$. Then $(s, \eta, \eta)$ is an inverse with two homotopies for $s$. The new homotopy at $0_{\mathbf{2}}$ computes to
$$\varepsilon'(0_{\mathbf{2}}) \equiv \eta(0_{\mathbf{2}})^{-1} \bullet \bigl(\mathrm{ap}_s(\eta(1_{\mathbf{2}})) \bullet \eta(0_{\mathbf{2}})\bigr) \equiv \mathrm{refl}^{-1} \bullet (\mathrm{refl} \bullet \mathrm{refl}) \equiv \mathrm{refl},$$
since $\mathrm{refl}^{-1} \equiv \mathrm{refl}$ and $q \bullet \mathrm{refl} \equiv q$. The same holds at $1_{\mathbf{2}}$. So on both points $\varepsilon'$ agrees with $\eta$ by a judgement, and $\tau(0_{\mathbf{2}})$ and $\tau(1_{\mathbf{2}})$ can be $\mathrm{refl}$. Here the change does nothing, because every path in the data is $\mathrm{refl}$ at the closed points. For $\mathrm{id}_A$ with a loop family $\ell$ it removes the loops.
:::

## Contractible maps

A map of finite sets is a bijection exactly when each point of the target has exactly one preimage. The map of @ex:eqvt-fin-fibres fails twice: the fiber over $1$ is empty, and the fiber over $0$ has three points. The type theory form of "exactly one preimage" is a contractible fiber.

::: definition def:eqvt-contractible-map (Contractible map) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
A map $f : A \to B$ is a **contractible map** if we give an element of
$$\mathrm{isContrMap}(f) := \prod_{b : B} \mathrm{isContr}\bigl(\mathrm{fib}_f(b)\bigr).$$
:::

An element gives, for each $b$, a center $c_b$ of the fiber over $b$ and a contraction $k_b$. There is no inverse map and no homotopy in the data. They come out of the centers and contractions, as the next theorem shows.

::: theorem thm:eqvt-contractible-fibres (Equivalences have contractible fibers) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f : A \to B$.

1. Let $(g, \eta, \varepsilon, \tau) : \mathrm{isHAE}(f)$. Then $f$ is a contractible map, and the center of $\mathrm{fib}_f(b)$ is $(g(b), \varepsilon(b))$.
2. Let $(c_b, k_b)$ be a center and a contraction of $\mathrm{fib}_f(b)$ for each $b : B$. Put $g(b) := \mathrm{pr}_1(c_b)$ and $\varepsilon(b) := \mathrm{pr}_2(c_b)$, and let $\eta(x)$ be $\mathrm{ap}_{\mathrm{pr}_1}$ of the path $k_{f(x)}((x, \mathrm{refl}_{f(x)}))$. Then $(g, \eta, \varepsilon)$ is an inverse with two homotopies for $f$, so $f$ is bi-invertible.
:::

::: proof
Part 1. We need a path $(g(b), \varepsilon(b)) = (x, p)$ for each $b : B$ and $(x, p) : \mathrm{fib}_f(b)$. Here $b$ is a fixed end of $p : f(x) = b$, so we prove the statement for all $b$ at once. We fix $x$ and use based path induction on $p$, which starts at $f(x)$, with $b$ free. In the case $b \equiv f(x)$ and $p \equiv \mathrm{refl}_{f(x)}$ the goal is
$$\bigl(g(f(x)), \varepsilon(f(x))\bigr) = \bigl(x, \mathrm{refl}_{f(x)}\bigr) \quad \text{in } \mathrm{fib}_f(f(x)).$$
We use @lem:eqvt-fibre-paths with $\gamma := \eta(x) : g(f(x)) = x$. It asks for a path $\theta : \varepsilon(f(x)) = \mathrm{ap}_f(\eta(x)) \bullet \mathrm{refl}_{f(x)}$. The right side is $\mathrm{ap}_f(\eta(x))$ by a judgement, so $\theta := \tau(x)^{-1}$ fits. This is the only use of the triangle law.

Part 2. For $b : B$ we have $c_b : \mathrm{fib}_f(b)$, so $g(b) : A$ and $\varepsilon(b) : f(g(b)) = b$. So $\varepsilon : f \circ g \sim \mathrm{id}_B$. For $x : A$ the pair $(x, \mathrm{refl}_{f(x)})$ lies in $\mathrm{fib}_{f}(f(x))$, and $k_{f(x)}((x, \mathrm{refl}_{f(x)}))$ is a path from $c_{f(x)}$ to it. Its image under $\mathrm{ap}_{\mathrm{pr}_1}$ goes from $\mathrm{pr}_1(c_{f(x)}) \equiv g(f(x))$ to $x$. So $\eta : g \circ f \sim \mathrm{id}_A$. Part 2 of @lem:eqvt-biinv-inverse gives $\mathrm{biinv}(f)$.
:::

## The three definitions give each other

We now have a cycle of maps, drawn in @fig:eqvt-three. Each arrow names the data it makes.

1. From $((g, \eta), (h, \varepsilon)) : \mathrm{biinv}(f)$, part 1 of @lem:eqvt-biinv-inverse makes an inverse with two homotopies $(g, \eta, \varepsilon_1)$.
2. From $(g, \eta, \varepsilon_1)$, @thm:eqvt-adjointify makes $(g, \eta, \varepsilon_1', \tau) : \mathrm{isHAE}(f)$.
3. From an element of $\mathrm{isHAE}(f)$, part 1 of @thm:eqvt-contractible-fibres makes $\mathrm{isContrMap}(f)$, with the centers $(g(b), \varepsilon_1'(b))$.
4. From an element of $\mathrm{isContrMap}(f)$, part 2 of @thm:eqvt-contractible-fibres makes an inverse with two homotopies, and part 2 of @lem:eqvt-biinv-inverse makes $\mathrm{biinv}(f)$.

So from any one of $\mathrm{biinv}(f)$, $\mathrm{isHAE}(f)$ and $\mathrm{isContrMap}(f)$ we get the other two. This is a statement about maps between the three types. It does not say that the maps are inverse to each other. For the type of inverses with two homotopies, which the cycle passes through, they need not be, as @sec:eqvt-homotopies showed. Chapter 4 proves, with function extensionality, that for a fixed $f$ each of the three types has at most one element up to paths. Then the maps between these three types are equivalences. The type of inverses with two homotopies stays different. From now on we prove that a map is an equivalence with whichever of the three forms is the most convenient.

::: figure fig:eqvt-three {fig=f11-eqvt-three width=0.8}
The three definitions of an equivalence at the corners of a triangle, with an inverse with two homotopies in the middle. The arrows are the maps of this section: one inverse from two, two inverses from one, the change of one homotopy, the centers $(g(b), \varepsilon(b))$ of the fibers, and the inverse made from the centers. No arrow is claimed to be an inverse of another.
:::

::: check chk:eqvt-adjoint

1. Write the types of both sides of the triangle law $\tau(x)$.
2. In @thm:eqvt-adjointify, which of $g$, $\eta$ and $\varepsilon$ change?
3. Let $s : \mathbf{2} \to \mathbf{2}$ be the swap of @ex:eqvt-swap. Give the centers of its two fibers, as in part 1 of @thm:eqvt-contractible-fibres.
4. Why does part 2 of @thm:eqvt-contractible-fibres use the contraction only at the points $(x, \mathrm{refl}_{f(x)})$?
:::
