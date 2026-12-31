---
title: Notes
---

## History

This note follows the notes to Chapters 9 and 11 of [@odonnell2014] and the introduction of [@mosselodonnelloleszkiewicz2010]. By these notes, the link between the noise operator and the Hermite expansion goes back to Mehler [@mehler1866]. Nelson proved the full hypercontractive inequality in Gaussian space in 1973 [@nelson1973], and Gross gave a new proof [@gross1975]. He carried the logarithmic Sobolev inequality from the cube to Gaussian space by the central limit theorem, and derived hypercontractivity from it.

The replacement method goes back to Lindeberg [@lindeberg1922]. The notes of O'Donnell say that Rotar′ proved an invariance principle for quadratic polynomials with small influences in the 1970s. He then treated any fixed degree, with refinements in 1979 [@rotar1979]. The same notes say that his error terms are hard to make explicit. Mossel, O'Donnell and Oleszkiewicz combined the replacement method with hypercontractivity and obtained explicit errors [@mosselodonnelloleszkiewicz2010]. Their introduction mentions a manuscript of Chatterjee on a related invariance principle. Chatterjee published a general form of the method of Lindeberg [@chatterjee2006].

## Links

Chapter 10 uses @prop:gsip-bounded, with Borell's theorem, to prove that majority is stablest. P3 proves the theorem of Lindeberg and the central limit theorem in $\mathbb{R}^n$ that @sec:gsip-hypercontractive uses. N6 gives the spaces $L^p$ and the limit theorems for integrals.

## Other books

The book of O'Donnell treats Gaussian space, the Hermite polynomials and the invariance principle in Chapter 11 [@odonnell2014].

Mathlib has the Gaussian law `ProbabilityTheory.gaussianReal`, the probabilists' Hermite polynomials `Polynomial.hermite` and their formula of Rodrigues `Polynomial.hermite_eq_deriv_gaussian` [@mathlib2026]. We found no Hermite basis of $L^2$, no Gaussian noise operator and no invariance principle in it.
