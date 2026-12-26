---
title: Limits from products and equalizers
---

There are as many shapes of diagrams as small categories, but two shapes are enough to build all limits. A product collects all the objects of a diagram, and an equalizer imposes all its morphisms. This section proves this, and uses it to decide which of the usual categories have all limits.

## Complete categories

::: definition def:lim-complete (Complete and cocomplete category)
A category $\mathcal{C}$ is a **complete category** when every diagram $D \colon J \to \mathcal{C}$ with $J$ small has a limit. It is a **cocomplete category** when every such diagram has a colimit. It has finite limits when every finite diagram has a limit.
:::

::: lean def:lim-complete
:::

The shape must be small, and the complete categories of interest are large. Chapter 7 shows that a small category with all small limits is a preorder.

## The construction

Let $D \colon J \to \mathcal{C}$ be a diagram. In $\mathsf{Set}$, a compatible family is an element of the product $\prod_i D(i)$ that satisfies one equation $D(u)(x_i) = x_j$ for each morphism $u \colon i \to j$. We can collect the equations into one equation between two elements of a second product, with one factor $D(j)$ for each morphism $u \colon i \to j$. Then the set of the compatible families is an equalizer. The same construction works in every category with products and equalizers.

::: theorem thm:lim-products-equalizers (Limits from products and equalizers)
Let $\mathcal{C}$ be a category with all products of families indexed by sets, and with all equalizers. Then $\mathcal{C}$ is complete. More precisely, let $D \colon J \to \mathcal{C}$ be a diagram with $J$ small, and let
$$ s, t \colon \prod_{i} D(i) \to \prod_{u \colon i \to j} D(j) $$
be the morphisms with $\pi_u \circ s = \pi_j$ and $\pi_u \circ t = D(u) \circ \pi_i$ for each morphism $u \colon i \to j$ of $J$. Here $\pi$ denotes the projections of the two products. If $e \colon L \to \prod_i D(i)$ is an equalizer of $s$ and $t$, then $L$ with the morphisms $p_i = \pi_i \circ e$ is a limit of $D$. If $\mathcal{C}$ has finite products and equalizers, it has finite limits.
:::

::: proof
The morphisms $s$ and $t$ exist by the property of the second product, one component at a time. The first product is indexed by the set of the objects of $J$, and the second by the set of its morphisms. These are sets, since $J$ is small.

The morphisms $p_i$ form a cone. For $u \colon i \to j$,
$$ D(u) \circ p_i = D(u) \circ \pi_i \circ e = \pi_u \circ t \circ e = \pi_u \circ s \circ e = \pi_j \circ e = p_j . $$

Let $(T, q)$ be a cone over $D$. By the property of the first product there is exactly one $h \colon T \to \prod_i D(i)$ with $\pi_i \circ h = q_i$ for all $i$. For each $u \colon i \to j$,
$$ \pi_u \circ s \circ h = q_j = D(u) \circ q_i = \pi_u \circ t \circ h . $$
Two morphisms into a product with the same components are equal, so $s \circ h = t \circ h$. So there is exactly one $m \colon T \to L$ with $e \circ m = h$, and then $p_i \circ m = \pi_i \circ h = q_i$.

For uniqueness, let $m' \colon T \to L$ satisfy $p_i \circ m' = q_i$ for all $i$. Then $e \circ m'$ has the components $q_i$, so $e \circ m' = h$. Since $e$ is a monomorphism, $m' = m$. For a finite diagram both products are finite, which proves the last claim.
:::

::: lean thm:lim-products-equalizers
:::

@fig:lim-construction draws the two parallel morphisms.

::: figure fig:lim-construction {fig=f6-lim-construction width=0.8}
A limit as an equalizer of two morphisms between products. For a diagram $D \colon J \to \mathcal{C}$, the limit $L$ is the equalizer $e$ of $s, t \colon \prod_i D(i) \to \prod_{u \colon i \to j} D(j)$. The component of $s$ at $u \colon i \to j$ is the projection to $D(j)$, and the component of $t$ at $u$ is $D(u)$ after the projection to $D(i)$. The program takes $300$ random diagrams of finite sets on each of the cospan and the parallel pair. It computes the limit as the set of the compatible families and as this equalizer, and checks that the two sets are equal.
:::

The dual statement builds colimits. A category with all coproducts and all coequalizers is cocomplete, with $\operatorname{colim} D$ the coequalizer of two morphisms $\coprod_{u \colon i \to j} D(i) \to \coprod_i D(i)$. On the summand of $u \colon i \to j$, the first is the inclusion of $D(i)$, and the second is $\iota_j \circ D(u)$. In $\mathsf{Set}$ this is the quotient of @prop:lim-set.

The function `ByEqualizer` of the package `finlim` follows the proof. It runs over the product of the sets $D(i)$, computes the two tuples $s(x)$ and $t(x)$, and keeps $x$ when they are equal.

```go file=examples/F6/finlim/finlim.go region=byequalizer
for _, x := range Tuples(d.Size) { // the product over the objects
    s := make([]int, C.Morphisms())
    t := make([]int, C.Morphisms())
    for f := range C.Src { // one entry for each morphism f: i → j
        s[f] = x[C.Tgt[f]]
        t[f] = d.Map[f][x[C.Src[f]]]
    }
    if equal(s, t) {
        out = append(out, x)
    }
}
```

The test `TestByEqualizer` takes $200$ random diagrams on each of the parallel pair, the cospan and the tower $X_2 \to X_1 \to X_0$. It checks that `ByEqualizer` and `Limit` return the same families. The identities of $J$ give factors in the second product too, but their equations $x_i = x_i$ always hold.

## Which categories are complete

::: theorem thm:lim-top (Limits and colimits of spaces)
The category $\mathsf{Top}$ is complete and cocomplete. Let $D \colon J \to \mathsf{Top}$ be a diagram with $J$ small, and let $(L, p)$ and $(S, s)$ be the limit and the colimit in $\mathsf{Set}$ of the underlying sets (@prop:lim-set). Give $L$ the initial topology of the maps $p_i$, and $S$ the final topology of the maps $s_i$. Then $(L, p)$ is a limit and $(S, s)$ is a colimit of $D$ in $\mathsf{Top}$.
:::

::: proof
With the [[initial-topology|initial topology]], each $p_i$ is continuous, so $(L, p)$ is a cone in $\mathsf{Top}$. Let $(T, t)$ be a cone of continuous maps. Its underlying cone of sets factors through $L$ by exactly one map $m$ with $p_i \circ m = t_i$. Each $p_i \circ m$ is continuous, so $m$ is continuous by the property of the initial topology (G1, @thm:tmap-initial-universal). So $m$ is the one morphism of $\mathsf{Top}$ that factors the cone.

The case of colimits is the same with the [[final-topology|final topology]]. A map out of $S$ is continuous exactly when each composite with $s_i$ is continuous (G1, @thm:tmap-final-universal).
:::

::: lean thm:lim-top
:::

For a product, the initial topology of the projections is the product topology. For an equalizer it is the subspace topology, and for a coequalizer the final topology of one map is the quotient topology. So @thm:lim-top contains the three universal properties of G1 that the earlier sections used.

The algebraic categories follow from @thm:lim-products-equalizers and its dual.

1. *Sets.* $\mathsf{Set}$ is complete and cocomplete, by @prop:lim-set.
2. *Groups.* $\mathsf{Grp}$ has products of families (the direct products, with the operations by coordinates) and equalizers (@ex:lim-equalizers), so it is complete. The free product of @ex:lim-coproducts works for a family $(G_i)$ as well, with the elements of $\coprod_i G_i$ as generators. With the coequalizers of @ex:lim-coequalizers, $\mathsf{Grp}$ is cocomplete.
3. *Abelian groups and modules.* $\mathsf{Ab}$ and $\mathsf{Mod}_R$ have products and kernels, so they are complete. Their coproducts are the direct sums, the families with finitely many nonzero terms, and their coequalizers are the quotients $B / \operatorname{im}(f - g)$. So they are cocomplete.
4. *Rings.* $\mathsf{Ring}$ and $\mathsf{CRing}$ have products and equalizers, so they are complete. They are also cocomplete. In $\mathsf{CRing}$ the coproduct of $A$ and $B$ is the tensor product $A \otimes_{\mathbb{Z}} B$ (@exr:lim-cring-coproduct). We do not build the coproducts of noncommutative rings.

## Posets

In the category of a poset, there is at most one morphism between two objects, so every diagram commutes. So limits and colimits are bounds. Recall that a poset is a complete lattice when every subset has a least upper bound and a greatest lower bound.

::: proposition prop:lim-complete-lattice (Complete posets are complete lattices) {lean="none: this library has only some of the implications, not the equivalence of the four statements"}
Let $P$ be a poset, as a category. The following are equivalent.

1. $P$ is complete.
2. Every subset of $P$ has a greatest lower bound.
3. $P$ is a complete lattice.
4. $P$ is cocomplete.
:::

::: proof
A cone over a diagram $D \colon J \to P$ with apex $t$ exists exactly when $t$ is a lower bound of the set of values $\{D(i)\}$, and it is then unique. A morphism of cones from $t$ to $t'$ exists exactly when $t \le t'$. So a limit of $D$ is a greatest lower bound of the set of values. Each subset $A \subseteq P$ is the set of values of the discrete diagram on $A$. So 1 and 2 are equivalent.

Assume 2. Let $A \subseteq P$, and let $U$ be the set of its upper bounds. Let $b$ be the greatest lower bound of $U$. Each $a \in A$ is a lower bound of $U$, so $a \le b$, and $b$ is an upper bound of $A$. Each upper bound $c$ of $A$ lies in $U$, so $b \le c$. So $b$ is the least upper bound of $A$, and 3 holds. Condition 3 implies 2 by definition. The dual argument shows that 3 and 4 are equivalent, since colimits are least upper bounds.
:::

The subsets of a set, ordered by inclusion, form a complete lattice, with intersections and unions as the bounds. The open sets of a space form a complete lattice too, but its greatest lower bound is the interior of the intersection, not the intersection. The poset $\mathbb{R}$ is not complete, since $\mathbb{R}$ itself has no greatest lower bound. The extended line $[-\infty, \infty]$ is complete, by the [[least-upper-bound|least upper bound]] property of $\mathbb{R}$.

## Fields

Not every category of algebra has limits. Consider the category of fields, with the ring homomorphisms as morphisms. A ring homomorphism $f \colon K \to K'$ of fields is injective, since its kernel is an ideal of $K$ that does not contain $1$, so it is $\{0\}$. So $f$ sends the [[prime-field|prime field]] of $K$ onto the prime field of $K'$, and $K$ and $K'$ have the same characteristic.

::: proposition prop:lim-fields (Fields have few limits)
The category of fields has no product of $\mathbb{F}_2$ and $\mathbb{F}_3$, no coproduct of $\mathbb{F}_2$ and $\mathbb{F}_3$, no initial object and no terminal object.
:::

::: proof
A product $P$ of $\mathbb{F}_2$ and $\mathbb{F}_3$ has morphisms $P \to \mathbb{F}_2$ and $P \to \mathbb{F}_3$. So the characteristic of $P$ is $2$ and is $3$, which is impossible. A coproduct needs morphisms from $\mathbb{F}_2$ and $\mathbb{F}_3$ to it, and fails in the same way. An initial object has a morphism to $\mathbb{F}_2$ and one to $\mathbb{F}_3$, and a terminal object has a morphism from each of them, which fails again.
:::

::: lean prop:lim-fields
:::

The category of fields of one characteristic $p$ has an initial object, the prime field $\mathbb{F}_p$ (or $\mathbb{Q}$ for $p = 0$). It still has few products: @exr:lim-fields-square shows that $\mathbb{F}_4$ and $\mathbb{F}_4$ have no product. The trouble is that a field has no proper quotients, and a product of two fields is not a field. The category $\mathsf{CRing}$, which contains the fields as a full subcategory, has all limits, and the product $\mathbb{F}_2 \times \mathbb{F}_3$ there is the ring $\mathbb{Z}/6$, which is not a field.

::: check chk:lim-construction
1. Apply @thm:lim-products-equalizers to the parallel pair $f, g \colon X \to Y$ in $\mathsf{Set}$. What are the two products, and what is the equalizer of $s$ and $t$?
2. Find the greatest lower bound and the least upper bound of the set $\{(0, 1), (2, 3)\}$ in the lattice of the open subsets of $\mathbb{R}$.
3. Show that a homomorphism of fields $\mathbb{Q} \to K$ exists exactly when $K$ has characteristic $0$.
:::
