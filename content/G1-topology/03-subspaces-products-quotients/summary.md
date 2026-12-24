---
title: Summary
---

- The subspace topology on $A \subseteq X$ has the open sets $U \cap A$ with $U$ open in $X$ (@def:spq-subspace). Its closed sets are the traces of closed sets, and the closure of $B$ in $A$ is $\overline{B} \cap A$. A map into $A$ is continuous when it is continuous into $X$ (@thm:spq-subspace-universal), and an embedding is a homeomorphism onto a subspace.
- The product topology on $\prod_i X_i$ is the initial topology of the projections, with the basic open sets $\prod_i U_i$ that restrict finitely many coordinates (@def:spq-product). A map into a product is continuous when its coordinates are (@thm:spq-product-universal). The closure of a product is the product of the closures (@prop:spq-product-closure), and the projections are open (@prop:spq-projection-open).
- The box topology allows all products of open sets (@def:spq-box). For infinite products it is finer, and the map $t \mapsto (t, t, \dots)$ into $\mathbb{R}^\omega$ is not continuous for it (@prop:spq-box-fails).
- The quotient topology on $X/{\sim}$ makes a set of classes open when its union is open (@def:spq-quotient). A quotient map is a surjection with this property (@def:spq-quotient-map). A continuous map that is constant on the classes passes to the quotient (@thm:spq-quotient-universal). Continuous surjections that are open or closed are quotient maps (@prop:spq-closed-surjection).
- Gluing the ends of $[0, 1]$ gives the circle (@prop:spq-circle). Gluing the edges of a square gives the torus, the Klein bottle, the projective plane and the Möbius band, and collapsing the boundary of a disc gives the sphere.
- The wedge sum glues two spaces at a point (@def:spq-wedge), and an adjunction space glues along a map (@def:spq-adjunction). The line with two origins is a quotient of two lines in which a sequence has two limits (@prop:spq-two-origins).
- A topological group has continuous multiplication and inverse (@def:spq-topological-group). The orbit space of a group action is a quotient (@def:spq-orbit-space) whose quotient map is open (@prop:spq-orbit-open). Examples are $\mathbb{R}/\mathbb{Z} \cong S^1$ (@ex:spq-r-mod-z) and $\mathbb{R}P^n = S^n/\{ \pm 1 \}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\prod_i X_i$ | the product of the spaces $X_i$ | @sec:spq-products |
| $X/{\sim}$ | the quotient of $X$ by the relation $\sim$ | @sec:spq-quotients |
| $X/A$ | $X$ with the subset $A$ collapsed to a point | @sec:spq-quotients |
| $X \vee Y$ | the wedge sum of $X$ and $Y$ | @sec:spq-gluing |
| $X \sqcup Y$ | the disjoint union of $X$ and $Y$ | @sec:spq-gluing |
| $X/G$ | the orbit space of a group $G$ acting on $X$ | @sec:spq-groups |
| $\mathbb{R}P^n$ | the real projective space of dimension $n$ | @sec:spq-groups |
