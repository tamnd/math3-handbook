---
title: Maps act on paths
---

A continuous map sends a path to a path, and a homotopy between two maps gives a family of paths, one at each point. In type theory the first is $\mathrm{ap}$ of F7 (@prop:idty-ap), defined by path induction with $\mathrm{ap}_f(\mathrm{refl}_x) \equiv \mathrm{refl}_{f(x)}$. This section gives its laws, the dependent form $\mathrm{apd}$, and homotopies with their naturality square.

## The laws of ap

::: proposition prop:pths-ap-laws (Laws of ap) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f : A \to B$ and $g : B \to C$, and let $p : x = y$ and $q : y = z$ in $A$. There are paths

1. $\mathrm{ap}_f(p \bullet q) = \mathrm{ap}_f(p) \bullet \mathrm{ap}_f(q)$,
2. $\mathrm{ap}_f(p^{-1}) = \mathrm{ap}_f(p)^{-1}$,
3. $\mathrm{ap}_g(\mathrm{ap}_f(p)) = \mathrm{ap}_{g \circ f}(p)$,
4. $\mathrm{ap}_{\mathrm{id}_A}(p) = p$.
:::

::: proof
Parts 1 and 2 are in @prop:idty-ap. For part 1 we note how the proof goes with our $\bullet$. By based path induction on $q$ we take $q \equiv \mathrm{refl}_y$. Then the left side is $\mathrm{ap}_f(p)$, and the right side is $\mathrm{ap}_f(p) \bullet \mathrm{refl} \equiv \mathrm{ap}_f(p)$. So $\mathrm{refl}$ proves it. In parts 2, 3 and 4 we use path induction on $p$. For $p \equiv \mathrm{refl}_x$ both sides compute to $\mathrm{refl}$, so $\mathrm{refl}$ proves each of them.
:::

Parts 1 and 3 say that $\mathrm{ap}$ respects concatenation and the composition of functions.

## Dependent functions

Let $P : A \to \mathcal{U}$ be a family and $f : \prod_{x : A} P(x)$. For $p : x = y$ the two values $f(x) : P(x)$ and $f(y) : P(y)$ lie in different types. So a path $f(x) = f(y)$ has no meaning. We first move $f(x)$ along $p$ into $P(y)$, with the transport of F7 (@def:idty-transport), and then compare.

::: definition def:pths-apd (Dependent action on paths) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $P : A \to \mathcal{U}$, $f : \prod_{x : A} P(x)$ and $p : x = y$. The **dependent action on paths** of $f$ is the path
$$\mathrm{apd}_f(p) : \mathrm{transport}^P(p, f(x)) = f(y),$$
defined by based path induction on $p$ with $\mathrm{apd}_f(\mathrm{refl}_x) := \mathrm{refl}_{f(x)}$.
:::

The base case is well typed, because $\mathrm{transport}^P(\mathrm{refl}_x, u) \equiv u$ by the computation rule of transport. @sec:pths-transport reads $\mathrm{apd}_f(p)$ as a path over $p$.

## Homotopies

::: definition def:pths-homotopy (Homotopy) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $P : A \to \mathcal{U}$ and $f, g : \prod_{x : A} P(x)$. A **homotopy of functions** from $f$ to $g$ is an element of
$$f \sim g := \prod_{x : A} \bigl(f(x) = g(x)\bigr).$$
:::

A homotopy is a family of paths, one at each point. It is not a path $f = g$ in the function type. A path $h : f = g$ gives a homotopy: at $x$ take $\mathrm{ap}_{\mathrm{ev}_x}(h)$, where $\mathrm{ev}_x(k) := k(x)$. The converse is function extensionality, which is not a rule of the theory. Chapter 4 derives it from univalence.

Homotopies have the operations of paths, one point at a time: $x \mapsto \mathrm{refl}_{f(x)}$ is a homotopy $f \sim f$, and for $H : f \sim g$ and $K : g \sim k$ we get $x \mapsto H(x)^{-1}$ and $x \mapsto H(x) \bullet K(x)$.

The next result relates a homotopy to the action of the two functions on paths.

::: proposition prop:pths-naturality (Naturality of homotopies) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f, g : A \to B$, $H : f \sim g$ and $p : x = y$ in $A$. Then there is a path
$$H(x) \bullet \mathrm{ap}_g(p) = \mathrm{ap}_f(p) \bullet H(y).$$
:::

Both sides are paths from $f(x)$ to $g(y)$, the two ways around the square of @fig:pths-naturality.

::: figure fig:pths-naturality {fig=f11-pths-naturality width=0.6}
The naturality square of a homotopy $H : f \sim g$ over a path $p : x = y$. The top side is $\mathrm{ap}_f(p)$, the bottom side is $\mathrm{ap}_g(p)$, and the vertical sides are $H(x)$ and $H(y)$. The path $p$ is drawn below.
:::

::: proof
By based path induction on $p$ we may take $y \equiv x$ and $p \equiv \mathrm{refl}_x$. Then $\mathrm{ap}_f(p) \equiv \mathrm{refl}$ and $\mathrm{ap}_g(p) \equiv \mathrm{refl}$. The left side is $H(x) \bullet \mathrm{refl} \equiv H(x)$, and the right side is $\mathrm{refl} \bullet H(x)$. So $\mathrm{lu}_{H(x)}^{-1}$ proves the goal.
:::

The two sides are not symmetric here: the left side computes, and the right side needs $\mathrm{lu}$. With the concatenation of the book of 2013, both sides need a unit law.

Chapter 3 uses the case in which $g$ is the identity.

::: corollary cor:pths-homotopy-id (A homotopy to the identity) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $f : A \to A$ and $H : f \sim \mathrm{id}_A$. Then for each $x : A$ there is a path $H(f(x)) = \mathrm{ap}_f(H(x))$.
:::

::: proof
Apply @prop:pths-naturality with $g := \mathrm{id}_A$ and the path $p := H(x) : f(x) = x$. It gives a path
$$H(f(x)) \bullet \mathrm{ap}_{\mathrm{id}}(H(x)) = \mathrm{ap}_f(H(x)) \bullet H(x).$$
By @prop:pths-ap-laws part 4 there is a path $\mathrm{ap}_{\mathrm{id}}(H(x)) = H(x)$, and $\mathrm{ap}$ of $t \mapsto H(f(x)) \bullet t$ on it turns the left side into $H(f(x)) \bullet H(x)$. Now both sides end with $H(x)$, and part 2 of @prop:pths-cancel gives $H(f(x)) = \mathrm{ap}_f(H(x))$.
:::

::: check chk:pths-action
1. Let $f : A \to B$ and $p : x = y$. What is the type of $\mathrm{ap}_f(p^{-1}) \bullet \mathrm{ap}_f(p)$?
2. For $P$ the constant family with value $B$, what is the type of $\mathrm{apd}_f(p)$?
3. In @prop:pths-naturality, take $f \equiv g$ and $H(x) := \mathrm{refl}_{f(x)}$. What does the path say?
:::
