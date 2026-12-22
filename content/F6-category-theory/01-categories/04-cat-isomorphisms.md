---
title: Isomorphisms and groupoids
---

Each earlier book had its own notion of sameness: a bijection of sets, an isomorphism of groups, a linear isomorphism, a homeomorphism. Each was a map with an inverse map of the same kind. This section states that notion once, with arrows only, and then looks at the categories in which every arrow is invertible.

## Isomorphisms

::: definition def:cat-isomorphism (Isomorphism)
Let $\mathcal{C}$ be a category. A morphism $f \colon X \to Y$ is an *isomorphism* when there is a morphism $g \colon Y \to X$ with $g \circ f = 1_X$ and $f \circ g = 1_Y$. Such a $g$ is an *inverse* of $f$. Two objects $X$ and $Y$ with an isomorphism $X \to Y$ are **isomorphic objects**, and we write $X \cong Y$.
:::

::: lean def:cat-isomorphism
:::

The two equations say that a pair of triangles commutes, one at $X$ and one at $Y$. Both are needed. In $\mathsf{Set}$ the inclusion $f \colon \{0\} \to \{0, 1\}$ and the constant map $g \colon \{0, 1\} \to \{0\}$ satisfy $g \circ f = 1_{\{0\}}$, but $f \circ g$ is not the identity.

::: proposition prop:cat-inverse-unique (Inverses are unique)
An isomorphism $f \colon X \to Y$ has exactly one inverse. We write it $f^{-1}$.
:::

::: proof
Let $g$ and $g'$ be inverses of $f$. Then
$$ g = g \circ 1_Y = g \circ (f \circ g') = (g \circ f) \circ g' = 1_X \circ g' = g' . $$
:::

::: lean prop:cat-inverse-unique
:::

The proof uses only the axioms, so it holds in every category. The proof in A3 that an element of a group has one inverse is the case of $\mathsf{B}G$. The same kind of calculation gives the rules for composites.

::: proposition prop:cat-iso-compose (Composites of isomorphisms)
Let $f \colon X \to Y$ and $g \colon Y \to Z$ be isomorphisms. Then $1_X$ is an isomorphism, $f^{-1}$ is an isomorphism with inverse $f$, and $g \circ f$ is an isomorphism with inverse $f^{-1} \circ g^{-1}$. So $\cong$ is an equivalence relation on the objects of $\mathcal{C}$.
:::

::: proof
The identity is its own inverse, since $1_X \circ 1_X = 1_X$. The equations for $f^{-1}$ are the equations for $f$ read the other way. For the composite,
$$ (f^{-1} \circ g^{-1}) \circ (g \circ f) = f^{-1} \circ (g^{-1} \circ g) \circ f = f^{-1} \circ f = 1_X , $$
and in the same way $(g \circ f) \circ (f^{-1} \circ g^{-1}) = 1_Z$.
:::

::: lean prop:cat-iso-compose
:::

## Isomorphisms in the categories of the earlier books

::: example ex:cat-iso-concrete (Isomorphisms of sets with structure)
1. In $\mathsf{Set}$ the isomorphisms are the bijections, since a function has an inverse function exactly when it is bijective (F1).
2. In $\mathsf{Grp}$ the isomorphisms are the bijective homomorphisms. The inverse function of a bijective homomorphism $f$ is again a homomorphism (A3): $f^{-1}(ab) = f^{-1}(f(f^{-1}(a)) f(f^{-1}(b))) = f^{-1}(a) f^{-1}(b)$. The same holds in $\mathsf{Ring}$, in $\mathsf{Vect}_K$ and in $\mathsf{Mod}_R$.
3. In $\mathsf{Top}$ the isomorphisms are the homeomorphisms (G1, @def:tmap-homeomorphism).
4. In $\mathrm{Mat}_K$ the isomorphisms are the invertible square matrices. A matrix $A \colon m \to n$ with an inverse has $m = n$, since it gives a linear isomorphism $K^m \to K^n$, so $m \cong n$ only when $m = n$.
5. In $\mathsf{B}M$ the isomorphisms are the invertible elements of the monoid $M$. In $\mathsf{B}(\mathbb{N}, +)$ only $0$ is an isomorphism, and in $\mathsf{B}(\mathbb{Z}, \cdot)$ only $1$ and $-1$ are.
:::

Items 1 and 2 hide a difference. In $\mathsf{Grp}$ a morphism is an isomorphism exactly when it is bijective. In $\mathsf{Top}$ this fails.

::: pitfall pit:cat-bijective-not-iso (A bijective morphism need not be an isomorphism)
In $\mathsf{Top}$ the map $w(t) = (\cos 2\pi t, \sin 2\pi t)$ from $[0, 1)$ to the circle $S^1$ is a continuous bijection, but its inverse is not continuous (G1, @ex:tmap-wrap). So $w$ is not an isomorphism of $\mathsf{Top}$. In $\mathsf{Pos}$ the identity map from the set $\{0, 1\}$ with only $0 \le 0$ and $1 \le 1$ to the chain $0 < 1$ is monotone and bijective, but its inverse is not monotone. Being an isomorphism is a property of the morphism in its category. It is not a property of the underlying function.
:::

In a thin category the inverse comes free whenever an arrow back exists.

::: proposition prop:cat-poset-iso (Isomorphisms in a preorder)
In the category of a preorder, $x \cong y$ exactly when $x \le y$ and $y \le x$. In the category of a partial order, the only isomorphisms are the identities.
:::

::: proof
If $x \le y$ and $y \le x$, then the composites of the two arrows are arrows $x \to x$ and $y \to y$. In a thin category these are the identities, so the arrows are inverse to each other. Conversely an isomorphism $x \to y$ and its inverse give $x \le y$ and $y \le x$. In a partial order these two relations give $x = y$ by antisymmetry, and the only arrow $x \to x$ is $1_x$.
:::

::: lean prop:cat-poset-iso
:::

So in the divisors of $12$ the only isomorphisms are the $6$ identities. The test `TestDivisorsOf12` checks this with the function `Inverse` of `fincat`, which searches the hom-set back for a morphism that satisfies both equations of @def:cat-isomorphism. In the divisibility preorder on $\mathbb{Z}$, the objects $n$ and $-n$ are isomorphic objects and not equal.

## Groupoids

::: definition def:cat-groupoid (Groupoid)
A **groupoid** is a category in which every morphism is an isomorphism.
:::

::: lean def:cat-groupoid
:::

::: example ex:cat-groupoids (Groupoids)
1. For a group $G$, the category $\mathsf{B}G$ is a groupoid, since each element has an inverse. Conversely, if $\mathsf{B}M$ is a groupoid, then the monoid $M$ is a group. A groupoid with one object is a group.
2. Every discrete category is a groupoid, since identities are isomorphisms.
3. An equivalence relation $\sim$ on a set is a preorder, and its category is a groupoid by @prop:cat-poset-iso, since $x \sim y$ gives $y \sim x$.
4. The finite sets and the bijections between them form a groupoid. Two finite sets are isomorphic objects in it exactly when they have the same number of elements, so its classes of isomorphic objects are the natural numbers.
5. For any category $\mathcal{C}$, the objects of $\mathcal{C}$ and its isomorphisms form a groupoid, by @prop:cat-iso-compose. It is the *core* of $\mathcal{C}$. The groupoid of item 4 is the core of the category of finite sets.
:::

The test `TestCyclicGroup` builds $\mathsf{B}(\mathbb{Z}/3)$ of @fig:cat-monoid and finds an inverse for each of its three morphisms.

A groupoid is a group with many objects. In a groupoid, each object $X$ has the group $\mathcal{C}(X, X)$ of its isomorphisms to itself, its *automorphism group*. If $f \colon X \to Y$ is an isomorphism, then $g \mapsto f \circ g \circ f^{-1}$ is an isomorphism of groups from $\mathcal{C}(X, X)$ to $\mathcal{C}(Y, Y)$. So in a groupoid in which all objects are isomorphic, all the automorphism groups are isomorphic, as the conjugate subgroups of a group are.

Groupoids appear in topology. The points of a space and the paths between them, taken up to homotopy (G1, @def:fsp-homotopy), form a groupoid, the fundamental groupoid. The automorphism group of a point is the fundamental group at that point.

::: check chk:cat-isomorphisms
1. In $\mathsf{B}(\mathbb{Z}/6, \cdot)$, the category of the multiplicative monoid of $\mathbb{Z}/6$, which morphisms are isomorphisms?
2. Is the map $x \mapsto x^3$ an isomorphism of $\mathsf{Set}$ from $\mathbb{R}$ to $\mathbb{R}$? Of $\mathsf{Top}$? Of $\mathsf{Vect}_{\mathbb{R}}$?
3. Give a morphism $f$ and a morphism $g$ with $g \circ f = 1$ but $f \circ g \neq 1$ in $\mathsf{B}\,\mathsf{Set}(\mathbb{N}, \mathbb{N})$.
:::
