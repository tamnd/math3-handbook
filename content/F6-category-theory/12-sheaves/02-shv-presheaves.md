---
title: Presheaves on a space
---

This section defines presheaves on a topological space as presheaves on its category of open sets. It gives the presheaves of functions, of constants, of sections and of open subsets, and stores presheaves on finite spaces in a program.

## The category of open sets

The open sets of a space are ordered by inclusion, and an order is a category (@ex:cat-preorder-category).

::: definition def:shv-open-sets (Category of open sets)
Let $X$ be a [[topological-space|topological space]]. The **category of open sets** $\mathsf{Open}(X)$ has the open sets of $X$ as objects and exactly one morphism $U \to V$ when $U \subseteq V$, and none otherwise.
:::

::: lean def:shv-open-sets
:::

Composition is the transitivity of inclusion, and the identity of $U$ is $U \subseteq U$. The empty set is an initial object and $X$ is a terminal object. Two open sets $U$ and $V$ have the product $U \cap V$ and the coproduct $U \cup V$, since an open set lies inside both exactly when it lies inside $U \cap V$, and contains both exactly when it contains $U \cup V$.

::: example ex:shv-open-sets (Three categories of open sets)
1. *The line.* In $\mathsf{Open}(\mathbb{R})$ there are morphisms $(0, 1) \to (0, 2) \to \mathbb{R}$ and none from $(0, 2)$ to $(0, 1)$. Each family of open sets has a coproduct, its union. The intervals $(-1/n, 1/n)$ have the intersection $\{0\}$, which is not open, and their product in $\mathsf{Open}(\mathbb{R})$ is $\varnothing$, the largest open set inside all of them.
2. *A discrete space.* For the discrete space $\{p, q\}$, each subset is open, so $\mathsf{Open}(\{p, q\})$ is the category of the power set. It has $4$ objects and $9$ morphisms, one for each pair $U \subseteq V$.
3. *The Sierpiński space.* The space $S = \{0, 1\}$ with the open sets $\varnothing$, $\{1\}$ and $S$ (@ex:tmap-sierpinski) has the category $\varnothing \to \{1\} \to S$, with $3$ objects and $6$ morphisms.
:::

In a finite space each point $x$ lies in a smallest open set $U_x$, the intersection of the finitely many open sets that contain $x$. The open sets are then the unions of the sets $U_x$. The *span space* is the set $X = \{a, b, c\}$ with the open sets $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ and $X$, so $U_a = \{a\}$, $U_b = \{b\}$ and $U_c = X$. @fig:shv-open-sets draws it with its category of open sets. The space has its name from @prop:shv-finite, where its sheaves turn out to be spans of sets.

::: figure fig:shv-open-sets {fig=f6-shv-open-sets width=0.95}
The span space and its category of open sets. Left: the set $X = \{a, b, c\}$ with the open sets $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ and $X$. The smallest open set that contains $c$ is $X$. Right: the category $\mathsf{Open}(X)$, with one arrow $U \to V$ for each inclusion $U \subseteq V$. The figure draws the $5$ arrows that are not composites. With the $5$ identities and the $4$ composites, there are $14$ morphisms.
:::

## Presheaves

::: definition def:shv-presheaf (Presheaf on a space)
A presheaf on a space $X$ is a [[presheaf|presheaf]] on $\mathsf{Open}(X)$ (@def:yon-presheaf), a functor $F \colon \mathsf{Open}(X)^{\mathrm{op}} \to \mathsf{Set}$. An element $s \in F(U)$ is a **section of a presheaf** $F$ over $U$, and an element of $F(X)$ is a global section. For open sets $V \subseteq U$, the map $F(U) \to F(V)$ is the **restriction map**, written $s \mapsto s|_V$. A morphism $\varphi \colon F \to G$ of presheaves is a natural transformation. The presheaves on $X$ form the category $\mathsf{PSh}(X)$.
:::

::: lean def:shv-presheaf
:::

Since $\mathsf{Open}(X)$ has at most one morphism between two objects, the functor axioms say only that
$$ s|_U = s , \qquad (s|_V)|_W = s|_W \quad \text{for } W \subseteq V \subseteq U . $$ {#eq:shv-restriction}
A morphism $\varphi$ has a map $\varphi_U \colon F(U) \to G(U)$ for each open set $U$, and naturality says that $\varphi_U(s)|_V = \varphi_V(s|_V)$. By @thm:fnt-componentwise-iso, $\varphi$ is an isomorphism exactly when each $\varphi_U$ is a bijection. A presheaf of abelian groups has abelian groups $F(U)$ and group homomorphisms as restriction maps. Presheaves of rings or of vector spaces are defined in the same way.

::: example ex:shv-presheaves (Presheaves of functions, constants and sections)
1. *Continuous maps.* For a space $Y$, let $C(U, Y)$ be the set of the continuous maps $U \to Y$ (@def:tmap-continuous), with the restriction of maps. The functor axioms hold, since restricting twice is restricting once. For $Y = \mathbb{R}$ this is the presheaf $C$ of @sec:shv-opening, a presheaf of rings. The differentiable functions form a presheaf $D$ on $\mathbb{R}$ in the same way.
2. *Constants.* For a set $A$, the constant presheaf $P_A$ has $P_A(U) = A$ for each nonempty open set $U$ and a one-point set $P_A(\varnothing)$. Its restriction maps are the identity maps between nonempty open sets and the only maps to $P_A(\varnothing)$.
3. *Sections of a map.* For a continuous map $p \colon E \to X$, let $\Gamma(U, p)$ be the set of the continuous maps $s \colon U \to E$ with $p(s(x)) = x$ for each $x \in U$. These are the sections of $p$ over $U$, and they give the word section its meaning. For the projection $p \colon X \times Y \to X$, a section over $U$ is $x \mapsto (x, g(x))$ for exactly one continuous $g \colon U \to Y$, so $\Gamma(-, p) \cong C(-, Y)$.
:::

The presheaf of the next instance has finite sets on finite spaces, so a program can store it. Let $O(U)$ be the set of the open sets $W \subseteq U$, with the restriction $W \mapsto W \cap V$. The functor axioms hold, since $W \cap U = W$ and $(W \cap V) \cap W' = W \cap W'$ for $W' \subseteq V$. By @prop:yon-sierpinski, a continuous map $\chi \colon U \to S$ to the Sierpiński space corresponds to the open set $\chi^{-1}(1)$. The restriction $\chi|_V$ corresponds to $\chi^{-1}(1) \cap V$, so these bijections form an isomorphism $C(-, S) \cong O$. @fig:shv-presheaf draws $O$ on the span space.

::: figure fig:shv-presheaf {fig=f6-shv-presheaf width=0.95}
The presheaf of open subsets on the span space. Left: the presheaf $F$ with $F(U)$ the set of the open sets $W \subseteq U$, and the restriction $W \mapsto W \cap V$ for $V \subseteq U$. The arrows point from $F(U)$ to $F(V)$, against the inclusions, and the sets have $1$, $2$, $2$, $4$ and $5$ elements. Right: the restriction $F(X) \to F(\{a, b\})$ sends the $5$ open sets $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$, $X$ to $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$, $\{a, b\}$.
:::

Morphisms of presheaves come from maps that act open set by open set and commute with restriction.

::: example ex:shv-morphisms (Morphisms of presheaves)
1. A continuous map $g \colon Y \to Y'$ gives the morphism $C(-, Y) \to C(-, Y')$ with the components $h \mapsto g \circ h$. It is natural, since $(g \circ h)|_V = g \circ (h|_V)$.
2. On $\mathbb{R}$, each differentiable function is continuous, so the inclusions $D(U) \subseteq C(U)$ form a morphism $D \to C$. The derivative is not a morphism $D \to C$: the derivative of a differentiable function need not be continuous.
3. For a set $A$ with the discrete topology, the maps $P_A(U) \to C(U, A)$ that send $a$ to the constant map with the value $a$ form a morphism $P_A \to C(-, A)$. Its components are injective on nonempty open sets. On $U = (0, 1) \cup (2, 3)$ they are not surjective, since a continuous map $U \to A$ may take one value on each interval.
:::

## Presheaves on a finite space

The package `sheaf` stores a finite space by the sets $U_x$, as bit masks, like the package `finitetop` of G1 (@alg:tsp-count). The function `Opens` lists the open sets, the function `New` builds a presheaf, and the function `Check` tests @eq:shv-restriction.

::: algorithm alg:shv-presheaf (Store a presheaf on a finite space)
1. list the open sets of $X$, the subsets $U$ with $U_x \subseteq U$ for each $x \in U$
2. for each open set $U$, let $F(U)$ be the set $\{0, \dots, n_U - 1\}$
3. for each pair of open sets $V \subseteq U$
4. | store the restriction map $F(U) \to F(V)$ as the list of its $n_U$ values
5. check that each map from $U$ to $U$ is the identity, and that restricting from $U$ to $V$ and then to $W$ is restricting from $U$ to $W$
:::

::: lean alg:shv-presheaf
:::

```go file=examples/F6/sheaf/sheaf.go region=presheaf
for i, u := range p.Opens {
    p.Res[i] = make([][]int, n)
    for j, v := range p.Opens {
        if v&^u != 0 {
            continue // v is not a subset of u
        }
        p.Res[i][j] = make([]int, p.Size[i])
        for x := range p.Res[i][j] {
            p.Res[i][j][x] = res(u, v, x)
        }
    }
}
```

The mask `v&^u` is the set of the points of $V$ outside $U$, so it is zero exactly when $V \subseteq U$. For $m$ open sets with at most $n$ elements in each $F(U)$, line 5 takes $O(m^3 n)$ steps. The function `OpenSubsets` builds the presheaf $O$, and on the span space it gives the sets of $1$, $2$, $2$, $4$ and $5$ elements of @fig:shv-presheaf. The function `Constant` builds $P_A$ with $A = \{0, \dots, k - 1\}$.

::: check chk:shv-presheaves
1. How many morphisms does $\mathsf{Open}(X)$ have for the discrete space $X$ on $3$ points?
2. Is $U \mapsto \{0, 1\}$ for every open set $U$, including $\varnothing$, with identity restriction maps, a presheaf?
3. For the presheaf $O$ on the span space, which open sets $W \subseteq X$ restrict to $\{a\}$ on $\{a, b\}$?
:::
