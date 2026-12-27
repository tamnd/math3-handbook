---
title: "Link: representable functors"
---

F6 calls a functor representable when it is the set of maps into one fixed object. This section restates Section 9.7 in that language. The later chapters do not depend on it.

## Cohomology as maps into a space {#sec:coh-link-representable link=F6}

Let $\mathcal{H}$ be the category whose objects are the connected CW complexes and whose morphisms are the homotopy classes of maps. The functor $H^1(\cdot; \mathbb{Z})$, followed by the functor that forgets to sets, is a presheaf on $\mathcal{H}$ (@def:yon-presheaf). By @thm:coh-circle-maps the bijections $[X, S^1] \to H^1(X; \mathbb{Z})$, $[f] \mapsto f^* u$, are natural in $X$. So this presheaf is representable, with the circle as its representing object (@def:yon-representable) and $u$ as its universal element (@def:yon-universal-element).

By the Yoneda lemma (@thm:yon-lemma), the natural maps from this presheaf to itself correspond to the elements of $H^1(S^1; \mathbb{Z}) \cong \mathbb{Z}$. So each is multiplication by an integer $k$, and on maps it is the composite with the map $z \mapsto z^k$ of the circle.

The same holds in each degree. For each abelian group $G$ and $n \ge 1$ there is a CW complex with $\pi_n \cong G$ and all its other homotopy groups trivial, the Eilenberg-Mac Lane space of $G$ in degree $n$. Then $H^n(X; G)$ is the set of homotopy classes of maps from $X$ to it, naturally in $X$. Brown's representability theorem [@brown1962] is a converse. Let $F$ be a contravariant functor from the homotopy category of pointed connected CW complexes to pointed sets. Suppose that $F$ takes arbitrary wedge sums to products. Suppose also that it has the following Mayer-Vietoris property. Let $X = A \cup B$ for subcomplexes $A$ and $B$ such that $A$, $B$ and $A \cap B$ are connected and contain the base point. Then any elements of $F(A)$ and $F(B)$ that agree on $A \cap B$ are the restrictions of one element of $F(X)$. Then $F$ is representable.
