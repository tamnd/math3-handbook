---
title: Summary
---

- A monoidal category has a product $A \otimes B$ of objects and morphisms, a unit object $I$, and natural isomorphisms $\alpha$, $\lambda$ and $\rho$ that satisfy the pentagon and the triangle (@def:mcc-monoidal). Sets, vector spaces, endofunctors and matrices give instances.
- By the coherence theorem, all diagrams built from $\alpha$, $\lambda$ and $\rho$ commute (@thm:mcc-coherence). A lax monoidal functor has a natural $\varphi \colon F(A) \otimes F(B) \to F(A \otimes B)$, and the free vector space functor is strong (@prop:mcc-free-strong).
- A braiding is a natural isomorphism $\sigma_{A, B} \colon A \otimes B \to B \otimes A$ that satisfies two hexagons, and it is a symmetry when $\sigma_{B, A} \sigma_{A, B} = 1$ (@def:mcc-braided). On graded vector spaces the sign rule is a symmetry that is not the swap (@prop:mcc-graded-symmetric).
- A monoid object has $\mu \colon M \otimes M \to M$ and $\eta \colon I \to M$ with the monoid laws as equations of morphisms (@def:mcc-monoid-object). The monoid objects are the monoids, rings, algebras and topological monoids in four categories (@thm:mcc-monoid-objects), and the monads in the endofunctors (@thm:mcc-endofunctor-monads).
- A monoidal category is closed when each $- \otimes A$ has a right adjoint $[A, -]$ (@def:mcc-closed). Vector spaces are closed with $[V, W] = \operatorname{Hom}(V, W)$ (@thm:mcc-vect-closed).
- A cartesian closed category has exponentials $B^A$ with $\operatorname{ev} \colon B^A \times A \to B$ (@def:mcc-cartesian-closed). Sets, small categories and presheaves are cartesian closed (@thm:mcc-set-ccc, @thm:mcc-presheaf-ccc). Spaces are not (@prop:mcc-top-not-ccc), but a locally compact Hausdorff space is exponentiable (@prop:mcc-exponential-law).
- In a cartesian closed category, products distribute over coproducts (@prop:mcc-distributive). So a category with a zero object and a nonzero object is not cartesian closed.
- The terms of the simply typed $\lambda$-calculus are morphisms of each cartesian closed category, with abstraction as the transpose (@eq:mcc-interpretation), and the $\beta$ and $\eta$ rules hold (@prop:mcc-beta-eta). The terms form the free cartesian closed category.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A \otimes B$ | the monoidal product of two objects or of two morphisms of a monoidal category | @sec:mcc-monoidal |
| $I$ | the unit object of a monoidal category | @sec:mcc-monoidal |
| $\alpha_{A, B, C}$ | the associator of a monoidal category, as \alpha_{A, B, C} from (A \otimes B) \otimes C to A \otimes (B \otimes C) | @sec:mcc-monoidal |
| $\lambda_{A}$ | the left unitor of a monoidal category, as \lambda_A from I \otimes A to A | @sec:mcc-monoidal |
| $\rho_{A}$ | the right unitor of a monoidal category, as \rho_A from A \otimes I to A | @sec:mcc-monoidal |
| $\sigma_{A, B}$ | the braiding of a braided monoidal category, as \sigma_{A, B} from A \otimes B to B \otimes A | @sec:mcc-braided |
| $[A, B]$ | the internal hom of two objects A and B of a closed monoidal category | @sec:mcc-closed |
| $B^{A}$ | the exponential object of A and B in a cartesian closed category | @sec:mcc-closed |
| $\operatorname{ev}$ | the evaluation morphism of an internal hom or of an exponential object | @sec:mcc-closed |
