---
title: Notes
---

## History

Liouville [@liouville1844] gave the first transcendental numbers in two notes of 1844. He proved that an algebraic number of degree $d$ is not approached closer than $c/q^d$, and built numbers like $\sum 10^{-k!}$ that violate every such bound. He gave examples both as continued fractions and as series. In 1851 he published a longer paper with the decimal series that is now called Liouville's constant.

Cantor [@cantor1874] proved in 1874 that the real algebraic numbers are countable and that the reals are not. His listing by height is @exr:aclo-cantor-1874. So transcendental numbers exist, and almost every real number is one, without naming any. The diagonal argument of @fig:aclo-diagonal came later, in 1891.

Hermite [@hermite1873] proved in 1873 that $e$ is transcendental, with rational approximations to $e^x, e^{2x}, \dots$ that share a denominator. Lindemann [@lindemann1882] extended the method in 1882 to prove that $e^\alpha$ is transcendental for every algebraic $\alpha \neq 0$. Since $e^{i\pi} = -1$, this showed that $\pi$ is transcendental, and that the circle cannot be squared with ruler and compass. Nesterenko proved in 1996 that $\pi$ and $e^\pi$ are algebraically independent. It is still open whether $e$ and $\pi$ are.

Steinitz [@steinitz1910] founded the abstract theory of fields in 1910. He proved that every field has an algebraic closure, unique up to isomorphism, and he introduced transcendence bases and degrees. He classified the algebraically closed fields by characteristic and transcendence degree (@prop:aclo-closed-isomorphic). He used the well-ordering theorem. The proof of @thm:aclo-existence with one variable for each polynomial is due to Artin, and appears in [@lang2002, Section V.2].

Lüroth [@luroth1876] proved his theorem in 1876 for subfields of $\mathbb{C}(t)$. Steinitz extended it to any field $K$. Castelnuovo proved in 1894 that a unirational surface over $\mathbb{C}$ is rational. In dimension three the analogue fails, as several authors showed in the early 1970s.

## Where it goes

Chapter 12 builds Galois theory for infinite algebraic extensions. The groups $\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_p)$ and $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$ are profinite groups with the Krull topology, and the closed subgroups match the intermediate fields. The first is generated topologically by the Frobenius map of Section 2. The second has uncountably many elements (@exr:aclo-galois-qbar) and is still not understood.

Transcendence degree is the dimension of algebraic geometry. A variety over $K$ has dimension $\operatorname{trdeg}_K K(V)$, the degree of its function field. A curve is a variety of dimension 1, and Lüroth's theorem says that a curve covered by the line is itself a line. The function field of an elliptic curve has transcendence degree 1 but is not purely transcendental. This is where T4 picks up the thread.

The algebraic numbers $\overline{\mathbb{Q}}$ and the rings of integers in their finite subfields are the subject of algebraic number theory. Diophantine approximation sharpens Liouville's bound. Roth proved in 1955 that for every algebraic irrational $\alpha$ and every $\varepsilon > 0$, the inequality $|\alpha - p/q| < 1/q^{2 + \varepsilon}$ has only finitely many solutions $p/q$.

The package `transcend` lists the real algebraic numbers by height, computes the partial sums of Liouville's number, and finds transcendence degrees by the Jacobian rank. In Mathlib [@mathlib2026], `IsAlgClosed` is @def:aclo-closed, and `AlgebraicClosure K` is the construction of @thm:aclo-existence. `IsAlgClosure.equiv` gives the uniqueness, and `IsAlgClosed.lift` the extension of embeddings in @thm:aclo-uniqueness. `Algebraic.countable` is @prop:aclo-countable. The predicate `Liouville x` is @def:aclo-liouville, and `Liouville.transcendental` is @cor:aclo-liouville-transcendental. `liouvilleNumber m` is $\sum_{i \geq 0} m^{-i!}$, and `liouville_liouvilleNumber` proves it is a Liouville number. `AlgebraicIndependent` is @def:aclo-independent, and `IsTranscendenceBasis` with `exists_isTranscendenceBasis` is @def:aclo-basis with the existence part of @thm:aclo-degree-invariant. `Algebra.trdeg` is the transcendence degree. The classification @prop:aclo-closed-isomorphic is `IsAlgClosed.equivOfTranscendenceBasis`, and `IsAlgClosed.ringEquiv_of_equiv_of_char_eq` is its corollary for uncountable fields of the same cardinality and characteristic.

## Other books

[@lang2002, Chapters V and VIII] proves the existence and uniqueness of algebraic closures with Artin's construction, then treats transcendence bases and transcendence degree. [@dummitfoote2004, Sections 13.4 and 14.9] covers the algebraic closure, transcendence bases and transcendence degree, with $\mathbb{C}$ as the main example. Neither proves Liouville's theorem. For transcendental numbers, Hardy and Wright's Introduction to the Theory of Numbers proves Liouville's theorem and that $e$ and $\pi$ are transcendental, in Chapter XI.
