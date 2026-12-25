---
title: What a derived category forgets
---

## Morphisms that vanish on small sets

Sheaves can be glued: a morphism of sheaves is known when we know it on the sets of an open cover. Morphisms in derived categories do not have this property.

::: example ex:tdrf-gluing (Gluing fails)
Cover the circle by two open arcs $U$ and $V$. By @thm:dcat-ext
$$ \operatorname{Hom}_{\mathsf{D}(\mathsf{Sh}(S^1))}(\mathbb{Z}, \mathbb{Z}[1]) = H^1(S^1, \mathbb{Z}) \cong \mathbb{Z} . $$
Let $\varepsilon$ be a generator. On the arc $U$ it is an element of $H^1(U, \mathbb{Z}) = 0$, and in the same way on $V$. So $\varepsilon$ and $0$ are equal on $U$ and on $V$, but $\varepsilon \neq 0$.

Their cones differ too. The cone of $0$ is $(\mathbb{Z} \oplus \mathbb{Z})[1]$. The cone of $\varepsilon$ is $\mathcal{E}[1]$, where $0 \to \mathbb{Z} \to \mathcal{E} \to \mathbb{Z} \to 0$ is the extension with the class $-\varepsilon$ (@thm:dcat-ext). This sheaf is $\mathbb{Z}^2$ over each arc, and one turn around the circle acts by a matrix with the rows $(1, 1)$ and $(0, 1)$, up to a sign of the entry off the diagonal. So the two cones are isomorphic on $U$ and on $V$. They are not isomorphic on the circle, because $H^0(S^1, \mathbb{Z}^2) = \mathbb{Z}^2$ and $H^0(S^1, \mathcal{E}) = \mathbb{Z}$.
:::

@fig:tdrf-gluing shows the information that is lost.

::: figure fig:tdrf-gluing {fig=a10-tdrf-gluing width=0.9}
Morphisms $\mathbb{Z} \to \mathbb{Z}[1]$ on the circle. On each of the arcs $U$ and $V$ there is a homotopy from $\varepsilon$ to $0$. On the two parts of the overlap the homotopies differ by the integers $0$ and $1$, and this difference is what the derived category forgets.
:::

On each arc $\varepsilon$ is $0$ for a reason, namely a homotopy, and the derived category keeps only the fact. The cones that are not functorial (@prop:tria-cone-not-functor) are another form of the same loss.

## Enhancements

The information is still there in the complexes $\operatorname{Hom}^\bullet(A, B)$. A *dg category* $\mathcal{C}$ has objects, a complex $\operatorname{Hom}_{\mathcal{C}}(A, B)$ for each two objects, and associative compositions that are morphisms of complexes $\operatorname{Hom}_{\mathcal{C}}(B, C) \otimes \operatorname{Hom}_{\mathcal{C}}(A, B) \to \operatorname{Hom}_{\mathcal{C}}(A, C)$, with identities. Its homotopy category $H^0(\mathcal{C})$ has the same objects and the groups $H^0(\operatorname{Hom}_{\mathcal{C}}(A, B))$ as morphisms. If $\mathcal{C}$ has shifts and cones, then $H^0(\mathcal{C})$ is a triangulated category.

::: definition def:tdrf-enhancement (Enhancement) {lean="none: Mathlib has no dg categories and their enhancements"}
A **dg enhancement** of a triangulated category $\mathcal{T}$ is a dg category $\mathcal{C}$ with shifts and cones, together with an equivalence $H^0(\mathcal{C}) \simeq \mathcal{T}$ of triangulated categories.
:::

For example, take the K-injective complexes of $R$-modules, with the complexes $\operatorname{Hom}^\bullet_R$ between them. By @thm:dcat-unbounded they are an enhancement of $\mathsf{D}(R)$. In an enhancement the cone is a functor on closed morphisms of degree $0$, and gluing works when we keep the homotopies [@keller2006].

::: theorem thm:tdrf-lunts-orlov (Lunts and Orlov) {lean="none: the statement uses dg categories and their enhancements, which Mathlib does not have"}
Let $k$ be a field. The derived category $\mathsf{D}(A)$ of a $k$-algebra $A$ has a $k$-linear enhancement, and it is unique up to quasi-equivalence. For a quasi-projective scheme $X$ over $k$ the same holds for the derived category of quasi-coherent sheaves, for its perfect complexes, and for the bounded derived category of coherent sheaves.
:::

A *quasi-equivalence* is a functor of dg categories with two properties. It is a quasi-isomorphism on all complexes of morphisms, and an equivalence on $H^0$. Two enhancements are the same if a chain of such functors joins them. The proof is in [@luntsorlov2010]. We use the theorem only as information.

The theorem is not true for all triangulated categories. The category of @exr:tria-no-model has no enhancement. Rizzardo and Van den Bergh found a triangulated category over a field with two different enhancements [@rizzardovandenbergh2019].

## Newer forms

An enhancement is one form of a *stable infinity category*. Many modern texts take it as the first notion and get the triangulated category from it. The condensed mathematics of Clausen and Scholze works in this way. There the derived category of condensed abelian groups replaces a badly behaved category of topological groups [@scholze2022]. Its central theorem on liquid vector spaces says that certain groups $\operatorname{Ext}^i$ are $0$ [@scholze2021]. This theorem was checked in Lean in July 2022 [@commelin2022]. The project needed the long exact sequences and the $\operatorname{Ext}$ groups of this volume in Lean.

::: check chk:tdrf-beyond
1. Find two different endomorphisms of $\mathbb{Z} \oplus \mathbb{Z}[1]$ on the circle that are equal on $U$ and on $V$.
2. Which morphisms in a dg category give morphisms in $H^0(\mathcal{C})$?
3. Why does @ex:tdrf-gluing not contradict the gluing of sheaves?
:::
