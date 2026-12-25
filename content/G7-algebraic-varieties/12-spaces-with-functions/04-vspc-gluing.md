---
title: Gluing
---

## Prevarieties

::: definition def:vspc-prevariety (Prevariety) {lean="none: the Lean files define spaces with functions, but Mathlib has no affine open subsets of them as affine varieties, so prevarieties have no statement there"}
A **prevariety** is a space with functions that is a union of finitely many affine open subsets.
:::

An open subset is called affine if it is an affine variety with the functions of the whole space. Every quasi-projective variety is a prevariety: it has a finite cover by affine open sets.

::: lemma lem:vspc-prevariety (First properties) {lean="none: Mathlib has no prevarieties as spaces with functions, so these first properties have no statement there"}
Let $X$ be a prevariety.

1. The affine open sets are a basis of the topology of $X$, and points are closed.
2. Open subsets and closed subsets of $X$ are prevarieties.
3. Every strictly decreasing chain of closed subsets of $X$ is finite. So $X$ has finitely many irreducible components.
:::

::: proof
Let $X = X_1 \cup \dots \cup X_r$ with affine open sets $X_i$.

1. An open set $W$ is the union of the sets $W \cap X_i$, and each of these is a union of principal open sets of $X_i$, which are affine. The set $\{ p \} \cap X_i$ is closed in $X_i$ for each $i$, so $\{ p \}$ is closed.
2. An open subset of $X_i$ is a union of finitely many principal open sets of $X_i$. This proves the statement for open sets. A closed subset $Z$ is the union of the closed subsets $Z \cap X_i$ of the $X_i$, and these are affine and open in $Z$.
3. A decreasing chain in $X$ gives a decreasing chain in each $X_i$, and each of these becomes constant (@thm:avar-dictionary and Hilbert's basis theorem). The components are found as in Chapter 1.
:::

So the *dimension* of a prevariety, *dense* sets and *irreducible* prevarieties are defined as for quasi-projective varieties. Let $X$ be irreducible and $U \subseteq X$ open, affine and nonempty. The function field $k(X)$ is the field $k(U)$. It does not depend on $U$, because two nonempty open sets meet. The local ring $\mathcal{O}_{X,p}$ and the smooth points are defined by an affine open neighbourhood of $p$.

## The gluing theorem

The data for a gluing are finitely many affine varieties $X_1, \dots, X_r$, open subsets $U_{ij} \subseteq X_i$ with $U_{ii} = X_i$, and isomorphisms $\varphi_{ij} : U_{ij} \to U_{ji}$. The map $\varphi_{ij}$ says which point of page $j$ is the same as a given point of page $i$. For all $i, j, l$ we demand

$$ \varphi_{ii} = \mathrm{id} , \qquad \varphi_{ji} = \varphi_{ij}^{-1} , $$ {#eq:vspc-inverse}
$$ \varphi_{ij}(U_{ij} \cap U_{il}) = U_{ji} \cap U_{jl} \quad \text{and} \quad \varphi_{il} = \varphi_{jl} \circ \varphi_{ij} \ \text{ on } U_{ij} \cap U_{il} . $$ {#eq:vspc-triple}

The condition @eq:vspc-triple says that the way from page $i$ to page $l$ over page $j$ gives the same point as the direct way. The **gluing of varieties** along these data is the prevariety of the next theorem.

::: theorem thm:vspc-gluing (Gluing) {lean="none: Mathlib has gluing of schemes, but not of prevarieties as spaces with functions with the data of the book"}
Let gluing data with @eq:vspc-inverse and @eq:vspc-triple be given.

1. There are a prevariety $X$ and maps $\psi_i : X_i \to X$ such that each $\psi_i$ is an isomorphism onto an open subset of $X$, the sets $\psi_i(X_i)$ cover $X$, $\psi_i(U_{ij}) = \psi_i(X_i) \cap \psi_j(X_j)$, and $\psi_i = \psi_j \circ \varphi_{ij}$ on $U_{ij}$.
2. Let $Y$ be a space with functions, and let $\beta_i : X_i \to Y$ be morphisms with $\beta_i = \beta_j \circ \varphi_{ij}$ on $U_{ij}$ for all $i, j$. Then there is exactly one morphism $\beta : X \to Y$ with $\beta \circ \psi_i = \beta_i$ for all $i$.
3. If $X'$ and the maps $\psi_i'$ have the properties of part 1 too, then there is exactly one isomorphism $\theta : X \to X'$ with $\theta \circ \psi_i = \psi_i'$ for all $i$.
:::

::: proof
1. *The set.* On the disjoint union of the $X_i$ let $p \in X_i$ and $q \in X_j$ be equivalent if $p \in U_{ij}$ and $q = \varphi_{ij}(p)$. By @eq:vspc-inverse this relation is reflexive and symmetric. Let $p \sim q$ and $q \sim q'$ with $q' \in X_l$. Then $q \in U_{ji} \cap U_{jl} = \varphi_{ij}(U_{ij} \cap U_{il})$, and since $\varphi_{ij}$ is injective, $p \in U_{il}$. By @eq:vspc-triple $\varphi_{il}(p) = \varphi_{jl}(q) = q'$, so $p \sim q'$. Let $X$ be the set of the classes and $\psi_i : X_i \to X$ the map to the class. It is injective because $\varphi_{ii} = \mathrm{id}$. The two formulas for $\psi_i$ hold by the definition of the relation.

   *The structure.* Call $W \subseteq X$ open if $\psi_i^{-1}(W)$ is open in $X_i$ for all $i$. Call $f : W \to k$ regular if $f \circ \psi_i$ is regular on $\psi_i^{-1}(W)$ for all $i$. The conditions of a topology and the three conditions of @def:vspc-space hold for $X$, since they hold for each $X_i$. The maps $\psi_i$ are morphisms.

   *The pieces.* Let $V \subseteq X_i$ be open. Then $\psi_j^{-1}(\psi_i(V)) = \varphi_{ij}(V \cap U_{ij})$ is open in $U_{ji}$, and so in $X_j$. Hence $\psi_i(V)$ is open in $X$. Let $f$ be a function on $\psi_i(V)$ such that $f \circ \psi_i$ is regular on $V$. On $\varphi_{ij}(V \cap U_{ij})$ we have $f \circ \psi_j = (f \circ \psi_i) \circ \varphi_{ji}$, and this is regular. So $f$ is regular on $\psi_i(V)$. This shows that $\psi_i$ is an isomorphism from $X_i$ to the open subset $\psi_i(X_i)$. In particular $X$ is a prevariety.
2. The only possible map is $\beta(\psi_i(p)) = \beta_i(p)$. It is well defined, because equivalent points have the same image. On the open set $\psi_i(X_i)$ it is the morphism $\beta_i \circ \psi_i^{-1}$. So $\beta$ is a morphism.
3. Since $\psi_i' = \psi_j' \circ \varphi_{ij}$ on $U_{ij}$, part 2 gives a unique morphism $\theta : X \to X'$ with $\theta \circ \psi_i = \psi_i'$. The proof of part 2 works for $X'$ as well, and it gives a morphism $\theta' : X' \to X$. The composites fix the images of all $\psi_i$ and $\psi_i'$, so they are identity maps.
:::

The proof used only that each $X_i$ is a prevariety, so prevarieties can be glued in the same way.

::: example ex:vspc-atlas (The plane from three pages)
The projective plane has three affine pieces with $x_i \ne 0$, each a copy of $\mathbb{A}^2$. Let $(u, v) = (x_1/x_0, x_2/x_0)$ be the coordinates on the first page and $(u', v') = (x_0/x_1, x_2/x_1)$ on the second one. The overlap is $u \ne 0$ on the first page and $u' \ne 0$ on the second one, and
$$ \varphi_{01}(u, v) = \Bigl( \frac{1}{u}, \frac{v}{u} \Bigr) . $$ {#eq:vspc-atlas}
On the third page we use $(u'', v'') = (x_0/x_2, x_1/x_2)$. Then $\varphi_{12}(u', v') = (u'/v', 1/v')$ and $\varphi_{02}(u, v) = (1/v, u/v)$. The condition @eq:vspc-triple is a computation: $\varphi_{12}(1/u, v/u) = (1/v, u/v)$. The points that are missing on the first page form the line $x_0 = 0$. On the second page this line is $u' = 0$ (@fig:vspc-atlas).
:::

::: figure fig:vspc-atlas {fig=g7-vspc-atlas width=0.95}
The three pages of $\mathbb{P}^2$, drawn with real points. Each page misses one line of the plane, and it shows a part of the other two lines as its axes. The marked point is on all three pages.
:::

## Products

A product of affine varieties is an affine variety, and its closed sets are more than the products of closed sets. For prevarieties we glue products of affine pieces.

::: proposition prop:vspc-products (Products of prevarieties) {lean="none: Mathlib has products of schemes, but not of prevarieties as spaces with functions with the universal property of the book"}
Let $X$ and $Y$ be prevarieties. There is exactly one structure of a prevariety on the set $X \times Y$ of pairs with the following property. The projections to $X$ and $Y$ are morphisms, and for any morphisms $\alpha : T \to X$ and $\beta : T \to Y$ of a space with functions $T$ the map $(\alpha, \beta) : T \to X \times Y$ is a morphism. If $U \subseteq X$ and $V \subseteq Y$ are affine open sets, then $U \times V$ is an affine open subset with the ring $k[U] \otimes_k k[V]$. If $X$ and $Y$ are irreducible, then $X \times Y$ is irreducible.
:::

::: proof
*Uniqueness.* If two structures have the property, then the identity map is a morphism in both directions, because its components are the projections.

*The affine case.* Let $X \subseteq \mathbb{A}^n$ and $Y \subseteq \mathbb{A}^m$ be closed. Take the affine variety $X \times Y \subseteq \mathbb{A}^{n + m}$ of @def:avar-product. By part 1 of @prop:vspc-to-affine, a map to $X$, to $Y$ or to $X \times Y$ is a morphism if and only if its coordinates are regular functions. So the property holds. The ring is the tensor product by @prop:avar-product-ring.

The general case is @exr:vspc-products. The products $X_i \times Y_j$ of affine pieces are glued, and the property shows that they agree on the overlaps.
:::

For quasi-projective $X$ and $Y$ this is the product of Chapter 3. That product $P$ is quasi-projective, its projections are morphisms, and each $U \times V$ with affine open $U$ and $V$ is quasi-projective too. By the property, the identity $P \to X \times Y$ is a morphism. By part 3 of @prop:mrat-product, the identity $U \times V \to P$ is a morphism for all $U$ and $V$, so the identity $X \times Y \to P$ is one too.

## The good gluings

On the line with two origins, the two inclusions of $\mathbb{A}^1$ agree outside $t = 0$, but not at $0$. So two morphisms can agree on a dense set and be different. The next definition excludes this.

::: definition def:vspc-variety (Variety) {lean="none: Mathlib has no products of prevarieties as spaces with functions, which separated prevarieties need"}
A prevariety $X$ is a **separated prevariety** if the diagonal $\Delta_X = \{ (p, p) : p \in X \}$ is a closed subset of $X \times X$. An **abstract variety**, or shortly a variety, is a separated prevariety.
:::

::: proposition prop:vspc-separated (What separation gives) {lean="none: Mathlib has no products of prevarieties and no separated prevarieties, so these statements have no statement there"}
1. Let $X$ be a variety, $T$ a space with functions, and $\alpha, \beta : T \to X$ morphisms. The set where $\alpha = \beta$ is closed in $T$. If $T$ is a prevariety, then the graph of $\alpha$ is closed in $T \times X$.
2. Let $X$ be the gluing of $X_1, \dots, X_r$. Then $X$ is separated if and only if for all $i, j$ the set
$$ \Gamma_{ij} = \{ (p, \varphi_{ij}(p)) : p \in U_{ij} \} $$ {#eq:vspc-graph}
is closed in $X_i \times X_j$.
3. Quasi-projective varieties are varieties. Open subsets, closed subsets and products of varieties are varieties.
:::

::: proof
1. The set where $\alpha = \beta$ is the preimage of $\Delta_X$ under the morphism $(\alpha, \beta) : T \to X \times X$. The graph is the set in $T \times X$ where the morphisms $(p, x) \mapsto \alpha(p)$ and $(p, x) \mapsto x$ agree.
2. The products $X_i \times X_j$ are an open cover of $X \times X$. A pair $(p, q) \in X_i \times X_j$ lies on the diagonal exactly when $q = \varphi_{ij}(p)$. So $\Gamma_{ij}$ is the part of $\Delta_X$ in $X_i \times X_j$.
3. For quasi-projective $X$ this is part 1 of @prop:mrat-graph. Let $Z$ be a subset of a variety $X$, open or closed. The inclusion $Z \times Z \to X \times X$ is a morphism, and $\Delta_Z$ is the preimage of $\Delta_X$. In $X \times Y$ the diagonal is the set where the two morphisms $(X \times Y)^2 \to X$ agree and the two morphisms $(X \times Y)^2 \to Y$ agree.
:::

::: example ex:vspc-diagonal (The test for the two gluings)
For the gluing by $s = 1/t$ the set $\Gamma_{12}$ is the hyperbola $ts = 1$, a closed subset of $\mathbb{A}^2$. So $\mathbb{P}^1$ is separated, as we know. For the gluing by $s = t$ the set $\Gamma_{12}$ is the line $s = t$ without the origin. It is not closed in $\mathbb{A}^2$, since its closure contains $(0, 0)$. This point is the pair $(o_1, o_2)$ (@fig:vspc-diagonal). So the line with two origins is a prevariety and not a variety. By part 3 it is not quasi-projective.
:::

::: figure fig:vspc-diagonal {fig=g7-vspc-diagonal width=0.95}
The part of the diagonal in the piece $X_1 \times X_2$, with real points. On the left, for $s = 1/t$, it is closed. On the right, for $s = t$, it lacks the point $(0, 0)$ of its closure.
:::

If $T$ is irreducible and $\alpha = \beta$ on a nonempty open set, then $\alpha = \beta$ everywhere for a separated target. We shall use this in the next section. In a variety the intersection of two affine open sets is affine (@exr:vspc-affine-intersection). The plane with two origins shows that this can fail in a prevariety (@exr:vspc-plane-two-origins).

::: check chk:vspc-gluing
1. Write $\varphi_{20}$ in @ex:vspc-atlas, and check that it is the inverse of $\varphi_{02}$.
2. Glue two copies of $\mathbb{A}^1$ along the empty set. Is the result separated? Is it affine?
3. Where do we need in the proof of @thm:vspc-gluing that the sets $U_{ij}$ are open?
:::
