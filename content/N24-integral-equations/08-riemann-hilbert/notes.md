---
title: Notes
---

## History

Bernhard Riemann asked for functions that change by given linear substitutions when one goes around given points. In 1900 David Hilbert put a form of this question on his list of problems, as the 21st [@hilbert1902b]. The problem of this chapter comes from this question. According to [@eomriemannhilbert2026], Hilbert himself first considered it in the form with a coefficient on a curve in 1905. He reduced it to an integral equation. In 1908 Josip Plemelj was the first to use Cauchy integrals for the problem, and he too came to an integral equation. In one volume of a journal he published the formulas for the limits [@plemelj1908] and, a few pages later, his solution of Riemann's problem [@plemelj1908a; @oconnor2003pl]. George Birkhoff treated differential equations and difference equations together in 1913 [@birkhoff1913b].

These authors had systems of functions in mind. The complete answer for one function, with the number $\kappa$, belongs to the theory of singular integral equations. Fritz Noether introduced the index of such an equation in 1920 [@noether1920f; @eomsingular2026]. The books of Muskhelishvili [@muskhelishvili1977] and Gakhov [@gakhov1966] made the theory well known. The names are not uniform. The problem @eq:rhpr-problem is called the problem of linear conjugation, Riemann's problem, Hilbert's problem and the Riemann-Hilbert problem [@eomriemannhilbert2026]. Some authors use the last name for the problem of @sec:rhpr-hilbert.

Athanassios Fokas, Alexander Its and Alexander Kitaev found the problem for orthogonal polynomials in 1992, in a study of two-dimensional quantum gravity [@fokas1992]. In 1993 Percy Deift and Xin Zhou published their method for problems with a large parameter [@deiftzhou1993]. In 1999 it gave the distribution of the longest increasing subsequence [@baikdeiftjohansson1999].

## Where it goes

Chapter 9 factors a function on the real line in the same way, one factor for each half-plane. There the index decides if an equation on the half-line has solutions.

Chapter 11 finds $\kappa$ once more as the index of a Toeplitz operator, with the minus sign that @sec:rhpr-dominant explains. The proof there uses operators and no Cauchy integrals. So it works for a coefficient that is only continuous. It also uses matrices, and the example of @sec:rhpr-matrix shows what can happen: the index is 0, but the operator is not invertible.

The planned volume Differential and Difference Equations in the Complex Domain takes up Riemann's question. The planned volume Painlevé Equations and Riemann-Hilbert Problems uses matrices on systems of curves, and its main tool is the method that ends with @thm:rhpr-small-norm.

## Other books

[@muskhelishvili1977] is the standard work for Hölder continuous data. It also treats several curves, arcs with many ends, and systems. [@gakhov1966] has the problem of Riemann and the problem of Hilbert as its main subjects. [@kress2014] gives a short account of closed curves, with the link to equations of the form $a\varphi + bS\varphi = f$ and their numerical solution.

In Mathlib [@mathlib2026], `Differentiable.apply_eq_apply_of_bounded` is Liouville's theorem, which gives the uniqueness in this chapter. `Complex.differentiableOn_update_limUnder_of_bddAbove` is the theorem on removable singularities, and `isUnit_one_sub_of_norm_lt_one` is the Neumann series. Mathlib has no index of a coefficient on a closed curve, no canonical solution and no factorization of matrix functions.
