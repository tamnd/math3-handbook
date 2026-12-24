---
title: Summary
---

- The free group on $S$ is characterized by a bijection between the homomorphisms $F(S) \to G$ and the maps $S \to U(G)$, natural in $S$ and $G$ (@prop:adj-free-group). Free abelian groups, free modules and polynomial rings have the same form (@ex:adj-free-three).
- An adjunction $F \dashv G$ is a bijection $\mathcal{D}(F(X), Y) \cong \mathcal{C}(X, G(Y))$, natural in $X$ and $Y$ (@def:adj-adjunction). $F$ is the left adjoint and $G$ is the right adjoint.
- The unit $\eta \colon 1 \Rightarrow G F$ and the counit $\varepsilon \colon F G \Rightarrow 1$ satisfy the triangle identities, and such a pair determines the adjunction (@thm:adj-unit-counit). A left adjoint exists exactly when each object has a universal arrow to $G$ (@thm:adj-universal-arrows).
- Abelianization, the group ring, the discrete and the indiscrete spaces, the coproduct and the product, the exponential and the direct and inverse images of subsets are adjoints (@prop:adj-abelianization, @prop:adj-discrete-indiscrete, @prop:adj-exponential).
- A reflective subcategory is a full subcategory whose inclusion has a left adjoint (@def:adj-reflective). A right adjoint is fully faithful exactly when the counit is an isomorphism (@thm:adj-reflective). Abelian groups, torsion-free groups, Hausdorff spaces and compact Hausdorff spaces are reflective (@prop:adj-hausdorff, @prop:adj-stone-cech), but fields are not reflective in commutative rings.
- Adjoints are unique up to a unique natural isomorphism (@thm:adj-unique), and adjunctions compose (@prop:adj-compose). Right adjoints preserve limits and left adjoints preserve colimits (@thm:adj-preserves-limits). So the forgetful functor $\mathsf{Grp} \to \mathsf{Set}$ has no right adjoint, and the free group functor has no left adjoint.
- A Galois connection is an adjunction between posets (@def:adj-galois). Its closure operator $g \circ f$ has the closed elements, which correspond to the closed elements on the other side (@prop:adj-galois-closure). Between complete lattices, a monotone map has a lower adjoint exactly when it preserves all greatest lower bounds (@prop:adj-galois-meets). The floor function, images of subsets and the Kuratowski closure are examples.
- Every equivalence is part of an adjoint equivalence (@thm:adj-adjoint-equivalence), and every adjunction restricts to an equivalence between the objects where the unit and the counit are isomorphisms (@prop:adj-fixed). Extension of scalars is left adjoint to restriction of scalars.
- The package `galois` computes the lower and the upper adjoints of a monotone map between finite posets (@alg:adj-galois) and the closed elements of a Galois connection. It also checks the triangle identities of an adjunction between finite categories (@alg:adj-triangles).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $F \dashv G$ | $F$ is left adjoint to $G$ | @sec:adj-definition |
| $\eta$ | the unit of an adjunction, a natural transformation from the identity to $G F$ | @sec:adj-definition |
| $\varepsilon$ | the counit of an adjunction, a natural transformation from $F G$ to the identity | @sec:adj-definition |
| $G^{\mathrm{ab}}$ | the abelianization of a group $G$, its quotient by the commutator subgroup | @sec:adj-gallery |
| $\mathbb{Z}[G]$ | the group ring of a group $G$ | @sec:adj-gallery |
| $R^{\times}$ | the group of units of a ring $R$ | @sec:adj-gallery |
| $\Delta$ | the diagonal functor from a category to its product with itself | @sec:adj-gallery |
| $Z^Y$ | the set of maps from $Y$ to $Z$ | @sec:adj-gallery |
| $f_\ast$ | the direct image of subsets under a map $f$ | @sec:adj-gallery |
| $f^\ast$ | the inverse image of subsets under a map $f$ | @sec:adj-gallery |
| $\forall_f$ | the right adjoint of the inverse image, the set of points whose whole fibre lies in a subset | @sec:adj-gallery |
| $\beta X$ | the Stone-Čech compactification of a space $X$ | @sec:adj-reflective |
| $\lfloor r \rfloor$ | the floor of a real number $r$, the largest integer at most $r$ | @sec:adj-galois |
