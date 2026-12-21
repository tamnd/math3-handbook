---
title: Exercises
---

::: exercise exr:spq-subspace-examples {level=1}
1. Show that $\mathbb{Z}$, as a subspace of $\mathbb{R}$, has the discrete topology.
2. Let $A = [0, 1] \cup \{ 2 \}$, a subspace of $\mathbb{R}$. Show that $\{ 2 \}$ and $[0, 1]$ are both open and closed in $A$. Is $\{ 1 \}$ open in $A$?
:::

::: exercise exr:spq-open-subspace {level=1}
Let $B \subseteq A \subseteq X$ with $A$ open in $X$. Show that $B$ is open in $A$ exactly when $B$ is open in $X$. Give an example to show that this fails when $A$ is not open.
:::

::: exercise exr:spq-three-factors {level=1}
1. Describe the basic open sets of the product $X \times Y \times Z$ of three spaces.
2. Show that $(x, y, z) \mapsto ((x, y), z)$ is a homeomorphism from $X \times Y \times Z$ onto $(X \times Y) \times Z$.
:::

::: exercise exr:spq-edge-words {level=1}
For a square with an edge word, the number $V - E + F$ counts the classes of corners $V$, the pairs of glued edges and free edges $E$, and one face, $F = 1$.

1. Find $V$ and $V - E + F$ for the four squares of @fig:spq-gluing-words.
2. Draw the square with the word $a a^{-1} b b^{-1}$ and find $V - E + F$. Glue the edges $a$, as you would close a zip, and then the edges $b$. Which surface do you get?
:::

::: exercise exr:spq-product-closure {level=2}
Prove @prop:spq-product-closure. Show first that a point $x$ lies in the closure of a set $S$ exactly when each basic open set about $x$ meets $S$.
:::

::: exercise exr:spq-subspace-of-subspace {level=2}
Let $B \subseteq A \subseteq X$. Show that the topology of $B$ as a subspace of the subspace $A$ is the topology of $B$ as a subspace of $X$. Use the universal property @thm:spq-subspace-universal, or the traces of open sets.
:::

::: exercise exr:spq-hausdorff-product {level=2}
Call a space Hausdorff when two different points have disjoint open neighbourhoods. Chapter 5 studies these spaces.

1. Show that a subspace of a Hausdorff space is Hausdorff.
2. Show that a product of Hausdorff spaces is Hausdorff.
3. Show that $X$ is Hausdorff exactly when the diagonal $\{ (x, x) : x \in X \}$ is closed in $X \times X$.
:::

::: exercise exr:spq-r-mod-q {level=2}
The group $\mathbb{Q}$ acts on $\mathbb{R}$ by translations, and $\mathbb{R}/\mathbb{Q}$ is the set of the cosets $x + \mathbb{Q}$. Show that the only open sets of $\mathbb{R}/\mathbb{Q}$ are $\varnothing$ and the whole space. Use that $\mathbb{Q}$ is dense in $\mathbb{R}$.
:::

::: exercise exr:spq-cone-suspension {level=2}
1. Show that the cone $C S^1$ is homeomorphic to the closed disc $D^2$, with the map $(p, t) \mapsto (1 - t) p$.
2. Show that the suspension $S S^1$ is homeomorphic to the sphere $S^2$.
:::

::: exercise exr:spq-translations {level=2}
Let $G$ be a topological group.

1. Show that the right translations $x \mapsto x g$ and the inverse $x \mapsto x^{-1}$ are homeomorphisms of $G$.
2. Show that the closure of a subgroup $H$ is a subgroup. Use the map $(x, y) \mapsto x y^{-1}$ and @prop:spq-product-closure.
:::

::: exercise exr:spq-lean {level=2 lean=true}
In Lean with Mathlib, the product of a family of spaces `X : ι → Type*` is the type `∀ i, X i` with the product topology. The quotient of a type by a relation `r` is `Quot r` with the quotient topology. Prove these two facts, one for each universal property:

1. A map `f : Z → ∀ i, X i` is continuous exactly when each map `fun z => f z i` is continuous.
2. The map `Quot.mk r : X → Quot r` is continuous.
:::

::: lean exr:spq-lean
:::

::: exercise exr:spq-quotient-universal {level=3}
Prove @thm:spq-quotient-universal. For the last part, apply the first part twice, once to $f$ and $g$ and once to $g$ and $f$.
:::

::: exercise exr:spq-box-fails {level=3}
Let $x_k = (1/k, 1/k, 1/k, \dots)$ in $\mathbb{R}^\omega$.

1. Show that $x_k \to 0$ in the product topology. More generally, show that a sequence converges in the product topology exactly when it converges in each coordinate.
2. Show that $(x_k)$ does not converge to $0$ in the box topology, and that it has no limit there.
:::

::: exercise exr:spq-projective-plane {level=3}
Let $D^2$ be the closed unit disc, with $x \sim -x$ for $x$ on its boundary circle and no other gluing. Show that $D^2/{\sim}$ is homeomorphic to $\mathbb{R}P^2$. Use the map $(u, v) \mapsto (u, v, \sqrt{1 - u^2 - v^2})$ from $D^2$ onto the upper half of $S^2$. Then explain why $D^2/{\sim}$ is the square with the word $a b a b$.
:::

::: exercise exr:spq-closed-subgroup {level=3}
Let $H$ be a subgroup of a topological group $G$.

1. Show that the set $R = \{ (x, y) \in G \times G : x^{-1} y \in H \}$ is closed when $H$ is closed.
2. Let $q \colon G \to G/H$ be the quotient map. Show that $q \times q \colon G \times G \to G/H \times G/H$ is open.
3. Deduce that two different points of $G/H$ have disjoint open neighbourhoods when $H$ is closed.
:::

::: exercise exr:spq-two-origins {level=4 source=munkres2000}
A space is locally Euclidean of dimension $n$ when each point has an open neighbourhood homeomorphic to $\mathbb{R}^n$. Manifolds are defined as Hausdorff spaces with a countable basis that are locally Euclidean.

1. Show that the line with two origins $L$ is locally Euclidean of dimension $1$ and has a countable basis.
2. Show that $L$ is not Hausdorff, so it is not a manifold.
3. Show that the two maps $\mathbb{R} \to L$ that send $x$ to $q(x, 1)$ and to $q(x, 2)$ are continuous, agree on the dense set $\mathbb{R} \setminus \{ 0 \}$, and differ at $0$. Why can this not happen for maps into a Hausdorff space?
:::

::: exercise exr:spq-tychonoff {level=4 source=tychonoff1930}
In 1930 Tychonoff studied products $I^S$ of copies of $I = [0, 1]$, one for each element of a set $S$, with the topology in which a basic open set restricts finitely many coordinates. This is the product topology.

1. Show that a sequence $(f_k)$ of points of $I^S$, that is of maps $S \to I$, converges to $f$ in the product topology exactly when $f_k(s) \to f(s)$ for each $s \in S$.
2. Let $S = I$. Show that the set of continuous maps $I \to I$ is not closed in $I^I$: find continuous maps $f_k$ that converge at each point to a map that is not continuous.
3. Show that with the box topology on $I^{\mathbb{N}}$ the sequence $f_k(n) = 1/k$ has no limit, although it converges at each point. Why does this make the product topology the topology of convergence at each point?
:::
