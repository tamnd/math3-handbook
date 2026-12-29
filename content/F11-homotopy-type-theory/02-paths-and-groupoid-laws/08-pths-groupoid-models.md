---
title: Small groupoids as examples
---

The laws of @sec:pths-concatenation hold up to paths. If we forget the higher paths and keep only the laws as equations, we get a structure from algebra. A category consists of objects, a set of arrows from each object to each object, and an associative composition with an identity arrow at each object. A groupoid is a category in which each arrow has an inverse. This section builds finite groupoids in sets and computes with them, as pictures of types. A finite model proves no theorem of type theory.

## The action groupoid

The dictionary is short. A point of a type becomes an object, a path $x = y$ becomes an arrow from $x$ to $y$. The path $\mathrm{refl}_x$ becomes the identity arrow, and $p \bullet q$ becomes the composite "first $p$, then $q$". Two objects lie in the same component when there is an arrow between them. The loop group at $x$ is the set of arrows from $x$ to $x$, with composition.

Groups that act on sets give the main examples. We use the [[group-action|actions]], [[orbit|orbits]] and [[stabilizer|stabilizers]] of A3 (@def:act-orbit, @def:act-stabilizer).

::: definition def:pths-action-groupoid (Action groupoid) {lean="none: Mathlib has it as CategoryTheory.ActionCategory; no tie in math3-lean yet"}
Let a group $G$ act on a set $X$. The action groupoid $X /\!\!/ G$ has the elements of $X$ as objects. An arrow from $x$ to $y$ is an element $g \in G$ with $g \cdot x = y$. The composite of $g$ from $x$ to $y$ and $h$ from $y$ to $z$ is $hg$, from $x$ to $z$. The identity arrow at $x$ is the unit $e$.
:::

::: proposition prop:pths-action-groupoid (Components and loop groups of an action groupoid) {lean="none: Mathlib has the action category, but not this count of its components and loop groups"}
Let a finite group $G$ act on a finite set $X$.

1. $X /\!\!/ G$ is a groupoid.
2. Its components are the orbits of $G$.
3. The loop group at $x$ is the stabilizer $G_x$. For an arrow $g$ from $x$ to $y$, the map $h \mapsto g h g^{-1}$ is an isomorphism $G_x \to G_y$. For $y$ in the orbit of $x$, there are exactly $|G_x|$ arrows from $x$ to $y$.
4. Choose one point $x_C$ in each component $C$. Then
$$\sum_{C} \frac{1}{|G_{x_C}|} = \frac{|X|}{|G|}.$$
:::

::: proof
1. If $g \cdot x = y$ and $h \cdot y = z$, then $(hg) \cdot x = h \cdot (g \cdot x) = z$, so the composite is an arrow from $x$ to $z$. The unit satisfies $e \cdot x = x$, and $eg = g = ge$. Composition is associative, since the product of $G$ is. The inverse of $g$ from $x$ to $y$ is $g^{-1}$, since $g^{-1} \cdot y = g^{-1} \cdot (g \cdot x) = x$.
2. There is an arrow from $x$ to $y$ exactly when $y = g \cdot x$ for some $g$, that is, when $y$ lies in the orbit $G \cdot x$.
3. The arrows from $x$ to $x$ are the $g$ with $g \cdot x = x$, which is $G_x$, and their composite is the product of $G$. Let $g \cdot x = y$ and $h \in G_x$. Then $(g h g^{-1}) \cdot y = g \cdot (h \cdot x) = g \cdot x = y$, so $g h g^{-1} \in G_y$. The map $h \mapsto g h g^{-1}$ respects products, and $k \mapsto g^{-1} k g$ is its inverse by the same computation. An element $k$ is an arrow from $x$ to $y$ exactly when $g^{-1} k \in G_x$, so the arrows from $x$ to $y$ form the coset $g G_x$, with $|G_x|$ elements.
4. By the orbit-stabilizer theorem (@thm:act-orbit-stabilizer), $|C| \cdot |G_x| = |G|$ for each $x$ in a component $C$. So $1 / |G_{x_C}| = |C| / |G|$. The orbits partition $X$ (@prop:act-orbits-partition), so the sum of the numbers $|C|$ is $|X|$.
:::

Two arrows from $x$ to $y$ can give different isomorphisms $G_x \to G_y$. In the same way, two paths $p, q : x = y$ give two equivalences $(x = x) \simeq (y = y)$: the transports along $p$ and along $q$ in the family $z \mapsto z = z$, which are conjugations by @thm:pths-transport-paths part 4.

## Two actions of the symmetric group

::: example ex:pths-s3-points (The symmetric group on three points)
Let $S_3$ act on $\{1, 2, 3\}$. The action is transitive, so $X /\!\!/ S_3$ has one component. The stabilizer of $1$ is $\{e, (2\,3)\}$, so each loop group has $2$ elements. From $1$ to $2$ there are two arrows, $(1\,2)$ and $(1\,2\,3)$. The sum of part 4 is $\frac{1}{2} = \frac{3}{6}$.
:::

::: example ex:pths-s3-conjugation (The symmetric group by conjugation)
Let $S_3$ act on itself by $g \cdot x := g x g^{-1}$. The orbits are the conjugacy classes: $\{e\}$, the three transpositions, and the two cycles of length 3. The stabilizer of $x$ is the centralizer of $x$. So the loop groups have the orders $6$, $2$ and $3$: the whole group at $e$, the group $\{e, (1\,2)\}$ at $(1\,2)$, and the cyclic group of order $3$ at $(1\,2\,3)$. The sum of part 4 is $\frac{1}{6} + \frac{1}{2} + \frac{1}{3} = 1 = \frac{6}{6}$. @fig:pths-action draws this groupoid.
:::

::: figure fig:pths-action {fig=f11-pths-action width=0.9}
The action groupoid of $S_3$ acting on itself by conjugation. It has three components: the identity $e$, the three transpositions, and the two cycles of length 3. Each line between two objects stands for the arrows between them: two in each direction between transpositions, and three in each direction between the two cycles. The number at each object is the order of its loop group: $6$, $2$ and $3$.
:::

The program in examples/F11/groupoids builds the action groupoid from the action, as in the definition.

```go file=examples/F11/groupoids/groupoids.go region=groupoid
// Arrows returns the arrows from x to y of the action groupoid: the elements g of the group with g·x = y.
func (a Action) Arrows(x, y int) []Perm {
    var out []Perm
    for _, g := range a.Group {
        if a.Act(g, x) == y {
            out = append(out, g)
        }
    }
    return out
}

// LoopGroup returns the loop group at x: the arrows from x to x, which form the stabilizer of x.
func (a Action) LoopGroup(x int) []Perm {
    return a.Arrows(x, x)
}
```

Its tests compute the components and the loop groups of both actions of $S_3$. They check part 3 for both actions of $S_3$ and for $S_4$ on four points, and the sum of part 4 for both actions of $S_n$ with $n \le 4$.

## Groupoids as models of types

Hofmann and Streicher read each type as a groupoid and each identity type as a set of arrows [@hofmann1998]. This is the [[groupoid-model]] of F7 (@thm:idty-hofmann-streicher). In it the type $x = y$ is a set, so two paths $p, q : x = y$ are equal or not, and there is nothing above them. Each law of this chapter becomes an equation between arrows, and each law between laws holds since there is nothing above the arrows. A groupoid with a loop group of more than one element gives a loop $\ell \ne \mathrm{refl}$, so uniqueness of identity proofs is not provable.

The model loses the higher paths, and the type theory has them. Lumsdaine [@lumsdaine2010] and van den Berg and Garner [@vandenberg2011] proved that each type carries the structure of a weak $\omega$-groupoid. This uses the identity types at every level. No proof in this volume uses their theorem. For models with higher structure, Awodey and Warren read identity types as path objects in homotopy theory [@awodey2009]. Chapter 12 comes back to the models.

::: check chk:pths-groupoid-models
1. In $X /\!\!/ S_3$ for the action on three points, how many arrows go from $2$ to $3$?
2. Let $\mathbb{Z}/4$ act on itself by addition. How many components and how many arrows from $0$ to $0$ does the action groupoid have?
3. In the groupoid model, what is the type $\ell = \ell$ for a loop $\ell$?
:::
