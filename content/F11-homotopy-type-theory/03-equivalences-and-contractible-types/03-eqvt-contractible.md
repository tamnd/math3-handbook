---
title: Contractible types
---

A contractible space is a space that can be shrunk to a point, such as the letter Y. F7 gave the definition for types (@def:idty-contractible). A type $A$ is contractible when we give an element of
$$\mathrm{isContr}(A) := \sum_{c : A} \prod_{x : A} (c = x).$$
The element $c$ is the *center*, and the family $K : \prod_{x : A} (c = x)$ is the *contraction*. This section gives the first contractible types and three ways to make new ones.

## First examples

The type $\mathbf{1}$ is contractible. The center is $\star$. For the contraction we need $\prod_{x : \mathbf{1}} (\star = x)$, and the eliminator of $\mathbf{1}$ gives it with the motive $x \mapsto (\star = x)$ and the case $\mathrm{refl}_\star$, as in @exr:mltt-unit-eliminator.

The type $\mathbf{0}$ is not contractible, since a center would be an element of $\mathbf{0}$. The type $\mathbf{2}$ is not contractible either. Let $(c, K)$ be a center and a contraction. Then $K(0_{\mathbf{2}})^{-1} \bullet K(1_{\mathbf{2}})$ is a path $0_{\mathbf{2}} = 1_{\mathbf{2}}$, and @prop:mltt-true-false turns it into an element of $\mathbf{0}$. So we have a map $\mathrm{isContr}(\mathbf{2}) \to \mathbf{0}$.

The same step works in each contractible type. For $x, y : A$ the path $K(x)^{-1} \bullet K(y)$ goes from $x$ to $y$. So a contractible type is a proposition in the sense of @def:idty-contractible: any two of its elements have a path between them.

The paths of a contractible type form contractible types again. Let $(c, K)$ be a center and a contraction of $A$, and let $x, y : A$. The path $K(x)^{-1} \bullet K(y)$ is a center of $x = y$. For the contraction we need $K(x)^{-1} \bullet K(y) = p$ for each $p : x = y$. By based path induction on $p$ we take $y \equiv x$ and $p \equiv \mathrm{refl}_x$, and the inverse law $K(x)^{-1} \bullet K(x) = \mathrm{refl}$ of @def:pths-concatenation proves the goal. For example, the type $\star = \star$ in $\mathbf{1}$ is contractible.

## Paths with one free end

Fix $a : A$. A path from $a$ to $a$ need not be $\mathrm{refl}_a$, and Chapters 6 and 8 build a type with a loop that is not $\mathrm{refl}$. But if the end point of the path is free to move, each path can be pulled back to $\mathrm{refl}_a$, as @fig:eqvt-singleton shows. The type of paths with a free end is the **singleton type** of $a$,
$$\mathrm{singl}(a) := \sum_{x : A} (a = x).$$
Its elements are pairs $(x, p)$ of an end point $x$ and a path $p : a = x$.

::: figure fig:eqvt-singleton {fig=f11-eqvt-singleton width=0.7}
Paths from a fixed point $a$ to free end points $x_1$, $x_2$ and $x_3$, and a loop $\ell$ at $a$. The arrows show each end point move back along its own path to $a$. At the end each pair $(x_i, p_i)$ becomes $(a, \mathrm{refl}_a)$, and so does the pair $(a, \ell)$, whose end point goes once around the loop.
:::

::: proposition prop:eqvt-singleton (The singleton type is contractible) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $a : A$. Then $\mathrm{singl}(a)$ is contractible, with the center $(a, \mathrm{refl}_a)$ and a contraction $K$ such that $K((a, \mathrm{refl}_a)) \equiv \mathrm{refl}$.
:::

::: proof
We need $K : \prod_{w : \mathrm{singl}(a)} ((a, \mathrm{refl}_a) = w)$. By the elimination rule of Σ-types it is enough to give $K((x, p))$ for $x : A$ and $p : a = x$. We use based path induction (@thm:mltt-based-induction) with the motive $C(x, p) := ((a, \mathrm{refl}_a) = (x, p))$ and the case $\mathrm{refl}_{(a, \mathrm{refl}_a)} : C(a, \mathrm{refl}_a)$. The computation rule of based path induction gives $K((a, \mathrm{refl}_a)) \equiv \mathrm{refl}$. This is the path $h(a, x, p)$ of @eq:mltt-h, with based induction in place of J.
:::

The proof does not say that $p = \mathrm{refl}_a$. It moves the pair $(x, p)$ as a whole, with its end point. A loop $\ell : a = a$ gives the element $(a, \ell)$, and the path $\mathrm{ap}_{\mathrm{pr}_1}(K((a, \ell)))$ is equal to $\ell$, by based path induction on the path in the pair. It is not $\mathrm{refl}_a$ in general.

## Retracts

The paths that end at $a$ form the type $\sum_{x : A} (x = a)$. The map $p \mapsto p^{-1}$ sends them to paths from $a$, and the same map sends them back. Going there and back gives $(p^{-1})^{-1}$, which is $p$ up to a path. We want to move contractibility along such a pair of maps.

A type $A$ is a *retract* of a type $B$ when we give maps $s : A \to B$ and $r : B \to A$ and a homotopy $H : r \circ s \sim \mathrm{id}_A$.

::: proposition prop:eqvt-retract-contractible (Retracts of contractible types) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $A$ be a retract of $B$ by $(s, r, H)$, and let $(c, K)$ be a center and a contraction of $B$. Then $A$ is contractible, with the center $r(c)$ and the contraction
$$x \mapsto \mathrm{ap}_r(K(s(x))) \bullet H(x).$$
:::

::: proof
For $x : A$ we have $K(s(x)) : c = s(x)$ in $B$, so $\mathrm{ap}_r(K(s(x))) : r(c) = r(s(x))$. Next $H(x) : r(s(x)) = x$. The concatenation is a path $r(c) = x$, as the contraction asks.
:::

For the paths that end at $a$, put $s((x, p)) := (x, p^{-1})$ and $r((x, q)) := (x, q^{-1})$. The law $(p^{-1})^{-1} = p$ of @def:pths-concatenation gives a path $e_p$, and $\mathrm{ap}$ of $t \mapsto (x, t)$ on $e_p$ is a path $(x, (p^{-1})^{-1}) = (x, p)$. This is the homotopy $H$. So $\sum_{x : A} (x = a)$ is contractible, with the center $(a, \mathrm{refl}_a^{-1}) \equiv (a, \mathrm{refl}_a)$.

The proposition also moves contractibility along an equivalence. Let $f : A \to B$ be bi-invertible with a left inverse $(g, \eta)$, and let $B$ be contractible. Then $(f, g, \eta)$ makes $A$ a retract of $B$, so $A$ is contractible. Only the left inverse is used.

## Sums over a contractible type

The product of two contractible types is contractible: the pair of the two centers is a center, and a path in a product is a pair of paths. The same holds for a family over a contractible type, with transport in the second component.

::: proposition prop:eqvt-sigma-contractible (Sums of contractible types) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Let $A$ be contractible with center $a_0$ and contraction $K$. Let $B : A \to \mathcal{U}$, and for each $x : A$ let $(c_x, k_x)$ be a center and a contraction of $B(x)$. Then $\sum_{x : A} B(x)$ is contractible, with the center $(a_0, c_{a_0})$.
:::

::: proof
Write $b_0 := c_{a_0}$. Let $(x, u) : \sum_{x : A} B(x)$. We need a path $(a_0, b_0) = (x, u)$, and by @thm:pths-sigma-paths it is enough to give a pair of a path $p : a_0 = x$ and a path $\mathrm{transport}^B(p, b_0) = u$ in $B(x)$. Take $p := K(x)$. The two elements $\mathrm{transport}^B(p, b_0)$ and $u$ lie in the contractible type $B(x)$, so the path
$$k_x(\mathrm{transport}^B(p, b_0))^{-1} \bullet k_x(u)$$
connects them, as in the first examples. The map $\mathrm{pair}^=$ of @thm:pths-sigma-paths turns the pair into the path we need.
:::

::: check chk:eqvt-contractible

1. Give a center and a contraction of $\mathbf{1} \times \mathbf{1}$.
2. In the proof of @prop:eqvt-singleton, why can we not use based path induction on a loop $p : a = a$ with the end point fixed?
3. Let $f : A \to B$ have a right inverse $(h, \varepsilon)$, and let $A$ be contractible. Use @prop:eqvt-retract-contractible to show that $B$ is contractible.
:::
