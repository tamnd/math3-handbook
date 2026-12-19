---
title: Notes
---

## History

Diophantus solved his problems with one rational answer and a method that hid the geometry. Bachet's edition of 1621 [@bachet1621] made the Arithmetica readable in Latin, and its commentary gave a rule that doubles a rational point of $y^2 = x^3 + c$. In the language of this chapter the rule is the tangent of @prop:cubc-fermat-tangent, and the formula $x' = (x^4 - 8cx)/(4y^2)$ of @exr:cubc-fermat-tangent is still called Bachet's duplication formula.

Fermat read Bachet's edition and wrote his observations in its margin. He used tangents and chords to produce new solutions from old ones, and he claimed that $25 + 2 = 27$ is the only solution of the problem in integers. His method of tangents for curves appears in the papers collected after his death [@fermat1679]. Weil follows the method through Fermat's letters and Euler's work [@weil1984, Chapter II]. Euler gave an argument for Fermat's claim about $y^2 = x^3 - 2$ that used the numbers $a + b\sqrt{-2}$, and T1 proved the claim by the same idea (@prop:dio-mordell-minus-two).

Newton's *Enumeratio linearum tertii ordinis*, printed with the Opticks in 1704 [@newton1704], sorted the real plane cubics. He showed that a change of coordinates brings each cubic to one of a few forms, one of them $y^2 = ax^3 + bx^2 + cx + d$, and he counted 72 species. Later writers found six that he missed. He also saw that every cubic is a projection of one of the five divergent parabolas, a first use of projective ideas for curves. The five shapes of @exr:cubc-newton are his.

Poincaré's long paper of 1901 on the arithmetic of algebraic curves [@poincare1901] turned the chord-and-tangent rule into a structure. He studied the rational points of a cubic as a set closed under the rule, and asked for the least number of points from which all others come. That number is the rank of Chapter 4. Mordell proved in 1922 that it is finite.

## Where it goes

Chapter 2 proves that the chord-and-tangent rule makes the points of a nonsingular Weierstrass cubic into an abelian group, with $O$ as zero. The proof of associativity uses the nine points in which two cubics meet, the case $d = e = 3$ of @rem:cubc-bezout. Chapter 2 also writes the formulas for the long Weierstrass form with $a_1, \ldots, a_6$, which the fourth running curve needs, and which work in characteristics 2 and 3. A nonsingular Weierstrass cubic, with its point $O$, is an [[elliptic-curve|elliptic curve]], and over $\mathbb{C}$ it is the complex torus of N5. Chapter 4 measures the growth of the denominators in @exr:cubc-chord-sequence by the height of a point.

The projective plane and the intersection multiplicity are the first steps of algebraic geometry. Bézout's theorem in general, the genus of a curve and the theorem that a curve of genus 0 with a rational point is rational belong there. The genus of a nonsingular plane cubic is 1, which is why @thm:cubc-not-rational holds over every field.

The package `examples/T4/cubic` lists the points of a cubic over $\mathbb{F}_p$ (@alg:cubc-proj), finds its singular points (@alg:cubc-singular), and computes the third point and the sum with exact rationals (@alg:cubc-third). In Mathlib [@mathlib2026], `WeierstrassCurve` is a Weierstrass equation over a ring, and `WeierstrassCurve.Affine.Equation` and `WeierstrassCurve.Affine.equation_iff` say that a point lies on it. `WeierstrassCurve.Affine.Nonsingular` and `WeierstrassCurve.Affine.nonsingular_iff` are the gradient test of @thm:cubc-singular-test. The formulas of @sec:cubc-chord-tangent are `WeierstrassCurve.Affine.slope`, `WeierstrassCurve.Affine.addX` and `WeierstrassCurve.Affine.negY`. The projective form is `WeierstrassCurve.Projective`.

## Other books

[@silvermantate2015, Chapter 1 and Appendix A] covers the same ground: the chord-and-tangent rule, the formulas on Weierstrass cubics, the projective plane and Bézout's theorem with a proof. The book then follows the rational points through the rest of this volume, at a gentler pace. Weil [@weil1984] tells the history from Diophantus to Euler, with the arithmetic of cubics in Fermat's letters.
