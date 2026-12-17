---
title: Notes
---

## History

Newton's Arithmetica Universalis of 1707 [@newton1707] gave the rule that computes the sums of the powers of the roots of an equation from its coefficients, the identities of @prop:splf-newton-identities. He gave no proof. The rule was in use long before the fundamental theorem on symmetric polynomials (@thm:splf-symmetric-fundamental) had a proof in general. @exr:splf-newton-arithmetica gives a proof in the spirit of the rule.

In 1770 and 1771 two memoirs changed the study of equations. Lagrange's Réflexions [@lagrange1771] asked why the known formulas for the cubic and the quartic work. His answer was that each formula rests on an expression in the roots that takes few values when the roots are permuted, such as the cube $t^3$ of @exr:splf-lagrange, which takes two. Such an expression is a root of a polynomial of low degree whose coefficients are symmetric, and so known. For the quintic he found no expression of this kind, and he doubted that one exists. Vandermonde's memoir [@vandermonde1771], read to the Paris Academy in 1770, also studied the symmetric functions of the roots, and solved $x^{11} - 1 = 0$ by radicals. Both treated the roots as abstract quantities, permuted by symmetry, long before groups had a name.

The roots themselves still had to live somewhere. For Lagrange and Gauss they were complex numbers. Kronecker [@kronecker1887] wanted to compute with a root without choosing one, and he built the field $K[x]/(p)$ of @thm:splf-existence, one root at a time. His construction works over any field, and with it the splitting field became an object of algebra and not of analysis. In Steinitz's abstract theory of fields [@steinitz1910], the splitting field is an object of its own, defined up to isomorphism as in @thm:splf-uniqueness.

## Where it goes

Chapter 3 uses the degree bound and the tower law to prove that the cube cannot be doubled with ruler and compass. Chapter 4 asks when a polynomial has distinct roots, so that the count of @thm:splf-aut-bound is an equality, and when an extension is a splitting field; these are separable and normal extensions. Chapter 5 shows that the splitting field of $x^{p^n} - x$ over $\mathbb{F}_p$ is the unique field with $p^n$ elements. Chapter 6 shows that for a splitting field with distinct roots, the subgroups of $\operatorname{Aut}(L/K)$ match the intermediate fields, as the subgroups of $V_4$ match the five fields of $\mathbb{Q}(\sqrt 2, \sqrt 3)$. Chapter 10 uses the symmetric functions of this chapter to compute discriminants and resolvents, and with them Galois groups.

The package `symmetric` is used again in Chapter 10. In Mathlib [@mathlib2026], a polynomial that splits is `Polynomial.Splits`, the splitting field is `Polynomial.SplittingField`, and the property of being a splitting field is `Polynomial.IsSplittingField`. The uniqueness theorem is `Polynomial.IsSplittingField.algEquiv`. The K-automorphisms of $L$ form the group `L ≃ₐ[K] L`. Symmetric polynomials are `MvPolynomial.IsSymmetric`, the elementary symmetric polynomials are `MvPolynomial.esymm` and the power sums are `MvPolynomial.psum`. The resultant is `Polynomial.resultant`.

## Other books

[@dummitfoote2004, Section 13.4] covers splitting fields and their uniqueness, with $x^3 - 2$, $x^4 - 2$ and $x^p - 1$ as examples, and its Section 14.6 treats symmetric functions and discriminants.
