---
title: Notes
---

## History

Grassmann built in 1844 a calculus of quantities of many dimensions, with products that are additive in each factor [@grassmann1844]. His outer product is the exterior product of A2, and his products are an early form of multilinear algebra. The tensor product of modules came much later. Whitney defined the tensor product of two abelian groups in 1938, as a quotient of the free abelian group on the pairs by the relations of additivity [@whitney1938]. This is the construction of @def:tnsm-tensor-product over $\mathbb{Z}$, and he studied these products in the setting of @sec:tnsm-over-z. Later authors made the construction for modules over any ring, with the universal property as its main tool, and this is the form in which textbooks such as [@lang2002] and [@dummitfoote2004] give it.

## Where it goes

Chapter 6 proves that tensoring is the left adjoint of Hom, which gives a second proof of @thm:tnsm-right-exact and of @prop:tnsm-direct-sums. Chapter 7 studies the flat modules, the modules $N$ for which $- \otimes_R N$ keeps one to one maps one to one. It also studies the injective modules, which over $\mathbb{Z}$ are the divisible groups of @sec:tnsm-over-z. The last section of this chapter links the algebra $K \otimes_k K$ to the separable and Galois extensions of A5. A7 uses base change along $R \to S^{-1}R$ for localization, and along $R \to R/\mathfrak{m}$ to reduce questions about a module to linear algebra.

In Mathlib [@mathlib2026], `TensorProduct R M N`, written `M ⊗[R] N`, is the tensor product of @def:tnsm-tensor-product, with pure tensors `m ⊗ₜ n`. It needs a commutative ring $R$, so the balanced maps of a ring that is not commutative have no counterpart there. `TensorProduct.lift` is the map of @thm:tnsm-universal, `TensorProduct.lid` is @prop:tnsm-unit, `TensorProduct.quotTensorEquivQuotSMul` is @thm:tnsm-quotient, `rTensor_exact` and `lTensor_exact` are @thm:tnsm-right-exact, and `TensorProduct.directSum` is @prop:tnsm-direct-sums. `LinearMap.baseChange` is the base change of a map in @def:tnsm-extension-of-scalars, and `Algebra.TensorProduct` holds the product of @thm:tnsm-algebra, with `Algebra.TensorProduct.includeLeft` for the map $a \mapsto a \otimes 1$. @thm:tnsm-fields is not in Mathlib in this form.

## Other books

[@dummitfoote2004, Section 10.4] constructs the tensor product of modules over any ring, with balanced maps, bimodules and many examples over $\mathbb{Z}$, and [@dummitfoote2004, Section 11.5] treats tensor algebras. [@lang2002, Chapter XVI] treats tensor products over a commutative ring, flat modules and the tensor product of algebras. [@lam1999, Section 4] studies flat modules, the subject of @exr:tnsm-lam1999, with many examples.
