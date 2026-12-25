---
title: Summary
---

- A monoidal category has a product $\otimes$, a unit $I$ and isomorphisms $\alpha$, $\lambda$ and $\rho$ with the pentagon and the triangle. Sets, spaces, bimodules, representations (@def:mnct-rep), graded spaces (@def:mnct-graded), functors, matrices and relations are examples. A linear monoidal category has a bilinear $\otimes$ on morphisms (@def:mnct-linear).
- The functors $I \otimes -$ and $- \otimes I$ are faithful (@lem:mnct-cancel). So $\lambda_{A \otimes B} \circ \alpha_{I, A, B} = \lambda_A \otimes 1_B$, its mirror image and $\lambda_I = \rho_I$ follow from the axioms (@thm:mnct-kelly). Two units are isomorphic by exactly one map that respects $\lambda$ (@prop:mnct-unit-unique).
- Two products with units that satisfy the interchange law are equal, commutative and associative (@thm:mnct-eckmann-hilton). So the scalars $\operatorname{End}(I)$ commute (@cor:mnct-scalars). They act on morphisms from both sides, and the two actions can differ (@prop:mnct-two-actions).
- Lax, oplax (@def:mnct-oplax) and strong monoidal functors keep the product by a map in one direction, in the other direction, or by an isomorphism. Composites have the same type (@prop:mnct-compose), and $\operatorname{Hom}(I, -)$ is lax (@prop:mnct-points). A monoidal natural transformation respects these maps (@def:mnct-monoidal-transformation).
- For $L \dashv R$ the oplax structures on $L$ correspond to the lax structures on $R$ (@thm:mnct-adjoint). The adjoint quasi-inverse of a monoidal equivalence has exactly one strong monoidal structure that fits (@thm:mnct-equivalence). A monoidal structure can be moved along an equivalence (@prop:mnct-transport).
- Scalars $\omega(a, b, c)$ on $G$-graded spaces give an associator exactly if $\omega$ is a 3-cocycle, and the usual unit maps fit exactly if $\omega$ is normalized (@thm:mnct-vec-omega). The product maps can remove exactly the coboundaries (@prop:mnct-coboundary).
- For $\mathbb{Z}/2$ the sign $\omega(1, 1, 1) = -1$ is a cocycle and no coboundary if $-1 \neq 1$ (@prop:mnct-z2). The carry of the addition gives a cocycle of $\mathbb{Z}/n$ for each $n$-th root of unity (@prop:mnct-cyclic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I$ | the unit object of a monoidal category | @sec:mnct-examples |
| $A \otimes B$ | the product of two objects or of two morphisms of a monoidal category | @sec:mnct-examples |
| $\alpha_{A, B, C}$ | the associator, from $(A \otimes B) \otimes C$ to $A \otimes (B \otimes C)$ | @sec:mnct-examples |
| $\lambda_A$ | the left unit map, from $I \otimes A$ to $A$ | @sec:mnct-examples |
| $\rho_A$ | the right unit map, from $A \otimes I$ to $A$ | @sec:mnct-examples |
| $\operatorname{Rep}_K(G)$ | the category of the finite-dimensional representations of $G$ over $K$ | @sec:mnct-examples |
| $\mathsf{Vect}_K(G)$ | the category of the $G$-graded vector spaces over $K$ | @sec:mnct-examples |
| $K_a$ | the field $K$ as a graded space in degree $a$ | @sec:mnct-examples |
| $\operatorname{End}(I)$ | the endomorphisms of the unit object, the scalars of a monoidal category | @sec:mnct-scalars |
| $\varphi_{A, B}$ | the map $F(A) \otimes F(B) \to F(A \otimes B)$ of a lax monoidal functor | @sec:mnct-functors |
| $\psi_{A, B}$ | the map $F(A \otimes B) \to F(A) \otimes F(B)$ of an oplax monoidal functor | @sec:mnct-functors |
| $\omega(a, b, c)$ | the value of a 3-cocycle $\omega$, a nonzero element of $K$ | @sec:mnct-cocycle |
| $\partial \beta$ | the coboundary of a map $\beta$ from $G^2$ to $K^\times$ | @sec:mnct-cocycle |
| $\mathsf{Vect}_K(G, \omega)$ | the $G$-graded spaces with the associator $\alpha^\omega$ | @sec:mnct-cocycle |
