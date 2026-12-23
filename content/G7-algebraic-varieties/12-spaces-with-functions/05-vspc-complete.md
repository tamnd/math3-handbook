---
title: Completeness
---

## Complete varieties

The definition of Chapter 3 needs only products, so it works for every variety. A variety $X$ is *complete* if for every variety $Y$ the projection $X \times Y \to Y$ sends closed sets to closed sets. It is enough to test affine varieties $Y$: a subset of $Y$ is closed if its intersection with each set of an affine open cover is closed in that set. So for quasi-projective $X$ this is the old definition, and projective varieties are complete (@thm:mrat-complete).

::: proposition prop:vspc-complete (Images of complete varieties) {lean="none: Mathlib has no complete varieties as spaces with functions, so their closed subsets and images have no statement there"}
Let $X$ be a complete variety.

1. Every closed subset of $X$ is complete.
2. If $\varphi : X \to Y$ is a morphism to a variety $Y$, then $\varphi(X)$ is closed in $Y$, and $\varphi(X)$ is complete.
3. If $X$ is irreducible, then every regular function on $X$ is constant.
:::

::: proof
1. If $Z$ is closed in $X$, then a closed subset of $Z \times Y$ is closed in $X \times Y$.
2. The set $\varphi(X)$ is the image of the graph of $\varphi$ under the projection $X \times Y \to Y$. The graph is closed by @prop:vspc-separated, so its image is closed. Let $T$ be a variety and $C \subseteq \varphi(X) \times T$ closed. The preimage of $C$ in $X \times T$ is closed, and it has the same image in $T$ as $C$. So this image is closed.
3. A regular function is a morphism $X \to \mathbb{A}^1 \subseteq \mathbb{P}^1$. By part 2 its image is closed in $\mathbb{P}^1$. It is irreducible and does not contain $\infty$, so it is a point.
:::

## How far are varieties from projective ones?

Heisuke Hironaka found complete smooth varieties of dimension $3$ that are not projective, and @exr:vspc-hironaka constructs one by gluing. But two theorems, which we do not prove, say that the difference is not large.

*Chow's lemma* [@hartshorne1977, Exercise II.4.10]. Let $X$ be a complete irreducible variety. There are an irreducible projective variety $X'$ and a surjective morphism $X' \to X$ that is an isomorphism over a nonempty open subset of $X$.

*Nagata's theorem* [@nagata1962b]. Every variety is isomorphic to an open subset of a complete variety.

For smooth curves there is no difference at all.

::: proposition prop:vspc-curves (Complete smooth curves are projective) {lean="none: Mathlib has no complete varieties as spaces with functions and no smooth projective curves as such varieties, so this statement is not there"}
Let $C$ be a complete irreducible smooth variety of dimension $1$. Then $C$ is isomorphic to a smooth projective curve.
:::

::: proof
Let $K = k(C)$. It is a finitely generated field of transcendence degree $1$ over $k$. By @thm:cdiv-model there is a smooth projective curve $C'$ with $k(C') \cong K$. We regard this isomorphism as an equality.

*A morphism $\varphi : C \to C'$.* Let $U_1, \dots, U_r$ be nonempty affine open sets that cover $C$. Each $U_i$ is irreducible, smooth and of dimension $1$, and $k(U_i) = K = k(C')$. By @thm:mrat-function-fields the equality of the fields belongs to a birational map $U_i \dashrightarrow C'$, and by @prop:cdiv-extend this map is a morphism $\varphi_i : U_i \to C'$. On $U_i \cap U_j$ the morphisms $\varphi_i$ and $\varphi_j$ belong to the same homomorphism of fields, so they agree on a nonempty open set. Since $C'$ is separated, they agree on $U_i \cap U_j$. Together they give a morphism $\varphi : C \to C'$. Its image is dense, and it is closed by @prop:vspc-complete, so $\varphi$ is surjective.

*Local rings.* Let $p \in C$ and $q = \varphi(p)$. Then $\mathcal{O}_{C',q} \subseteq \mathcal{O}_{C,p} \subsetneq K$. The ring $\mathcal{O}_{C',q}$ is a discrete valuation ring of $K$. The last step in the proof of @prop:cdiv-points shows that no ring lies strictly between a discrete valuation ring and its field. So $\mathcal{O}_{C,p} = \mathcal{O}_{C',q}$.

*A local inverse.* Let $U$ be an affine open neighbourhood of $p$, and let $a_1, \dots, a_n$ generate the ring $k[U]$. These functions lie in $\mathcal{O}_{C,p} = \mathcal{O}_{C',q}$, so they are regular on an open neighbourhood $W$ of $q$. They satisfy the equations of $U$, because this can be tested in $K$. So they define a morphism $\beta : W \to U \subseteq C$. An element of $k[U]$ vanishes at $\beta(q)$ if and only if it is in the maximal ideal of $\mathcal{O}_{C',q} = \mathcal{O}_{C,p}$, and this means that it vanishes at $p$. Hence $\beta(q) = p$. The morphisms $\varphi \circ \beta$ and $\mathrm{id}_W$ belong to the identity of $K$, so they agree on a nonempty open set, and then on $W$.

*The end.* Suppose that $\varphi(p) = \varphi(p') = q$, and let $\beta$ and $\beta'$ be local inverses with $\beta(q) = p$ and $\beta'(q) = p'$. Near $q$ both belong to the identity of $K$, so they agree on a nonempty open set. Since $C$ is separated, they agree near $q$, and $p = \beta(q) = \beta'(q) = p'$. So $\varphi$ is bijective. Its inverse is $\beta$ near each point $q$, and $\beta$ is a morphism.
:::

Both conditions on $C$ were used. For the line $\mathbb{A}^1$, which is not complete, $\varphi$ is the inclusion into $\mathbb{P}^1$. If we glue two copies of $\mathbb{P}^1$ outside one point, we get a smooth prevariety that maps onto $\mathbb{P}^1$, and two points go to the same point.

::: check chk:vspc-complete
1. Let $X$ be a complete variety that is also affine and irreducible. Show that $X$ is a point.
2. Let $X$ and $Y$ be complete varieties. Show that $X \times Y$ is complete.
3. Let $C$ be a complete irreducible smooth curve and $p \in C$. Why is there a nonconstant $f \in k(C)$ that is regular on $C \setminus \{ p \}$?
:::
