---
title: Zero objects and zero morphisms
---

This section defines a zero object, an object that is both initial and terminal. A zero object gives a zero morphism between any two objects. Pointed sets, groups and modules have zero objects, and sets do not.

## Zero objects

In $\mathsf{Ab}$ the trivial group $0$ has exactly one homomorphism to each group $A$, the map $0 \mapsto 0$. It also has exactly one homomorphism from each group $A$, the map that sends every element to $0$. So $0$ is an [[initial-object|initial object]] and a [[terminal-object|terminal object]] (@def:lim-terminal). In $\mathsf{Set}$ these two roles go to two objects: the empty set is initial and a one-point set is terminal.

::: definition def:abc-zero (Zero object and zero morphism)
Let $\mathcal{C}$ be a category. A **zero object** of $\mathcal{C}$ is an object $0$ that is both initial and terminal. If $\mathcal{C}$ has a zero object $0$, then for objects $X$ and $Y$ the **zero morphism** $0_{X, Y} \colon X \to Y$ is the composite $X \to 0 \to Y$ of the unique morphism $X \to 0$ and the unique morphism $0 \to Y$.
:::

::: lean def:abc-zero
:::

We write $0$ for $0_{X, Y}$ when $X$ and $Y$ are clear. Two zero objects $0$ and $0'$ are isomorphic by a unique isomorphism $u \colon 0 \to 0'$, since both are initial. The composite $X \to 0' \to Y$ is $X \to 0 \xrightarrow{u} 0' \to Y$, because the morphisms into and out of $0'$ are unique. This is $X \to 0 \to Y$, so the zero morphism does not depend on the choice of the zero object. For morphisms $f \colon Y \to Z$ and $g \colon W \to X$,
$$ f \circ 0_{X, Y} = 0_{X, Z} , \qquad 0_{X, Y} \circ g = 0_{W, Y} . $$
Indeed $f \circ 0_{X, Y}$ is $X \to 0 \to Y \to Z$, and $0 \to Y \to Z$ is the unique morphism $0 \to Z$. The second equation is the dual. So a composite with a zero morphism on either side is a zero morphism.

Three instances follow.

1. *Pointed sets.* In the category $\mathsf{Set}_\ast$ of pointed sets $(X, x_0)$ and maps that keep the base points, a one-point set $\{\ast\}$ is a zero object. A map $\{\ast\} \to (X, x_0)$ must send $\ast$ to $x_0$. The zero morphism $(X, x_0) \to (Y, y_0)$ is the constant map with value $y_0$.
2. *Modules.* In $\mathsf{Ab}$, in $\mathsf{Mod}_R$ and in $\mathsf{Vect}_K$, the zero module $\{0\}$ is a zero object, and the zero morphism is the map $x \mapsto 0$. In the category $\mathrm{Mat}_K$ of matrices (@def:cat-matrices), the object $0$ is a zero object, and the zero morphism $m \to n$ is the zero $n \times m$ matrix.
3. *Groups.* In $\mathsf{Grp}$ the trivial group $\{e\}$ is a zero object, and the zero morphism $G \to H$ is the trivial homomorphism $g \mapsto e$. The same holds in the category of rings without unit. In the category of rings with unit the zero ring is terminal but not initial, since $\mathbb{Z}$ is initial.

The categories $\mathsf{Set}$ and $\mathsf{Top}$ have no zero object. A zero object $Z$ would be initial, so $Z$ is empty, and terminal, so $Z$ has one point. The posets give more examples: a poset has a zero object exactly when it has a least element that is also its greatest element, that is when it has one element.

## Morphisms that vanish

A zero morphism lets us say that a morphism "is zero" without elements. A homomorphism $f \colon A \to B$ of abelian groups vanishes on a subgroup $K$ exactly when $f \circ k = 0$ for the inclusion $k \colon K \to A$. The kernel of $f$ is the largest such subgroup. @sec:abc-kernels turns this into the definition of a kernel in any category with zero morphisms, and the kernel of a map of pointed sets is the preimage of the base point.

A category can have zero morphisms without a zero object. It suffices to choose, for all $X$ and $Y$, a morphism $0_{X, Y}$ such that the two equations above hold. Mathlib takes this as its notion of zero morphisms. In this chapter all the categories with zero morphisms have a zero object, and the zero morphisms are those of @def:abc-zero.

::: check chk:abc-zero
1. In $\mathsf{Set}_\ast$, describe the zero morphism from $(\{a, b\}, a)$ to $(\{c, d\}, d)$.
2. Does the category of fields have a zero object?
3. Let $0$ be a zero object of $\mathcal{C}$. Show that $1_0$ is the zero morphism $0 \to 0$, and that $1_X = 0_{X, X}$ only if $X$ is a zero object.
:::
