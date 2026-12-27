---
title: Notes
---

## History

Hilbert proved the theorem of zeros for homogeneous polynomials in 1893, by elimination with resultants, as a tool to find generators of rings of invariants [@hilbert1893]. Rabinowitsch derived the strong form from the weak form with one extra variable, in a paper of one page [@rabinowitsch1930]. Tarski's book of 1951 gives a procedure that decides each statement of elementary algebra and geometry over the real numbers [@tarski1951]. Chapter 6 returns to it.

Ax proved in 1969 that an injective polynomial map of an algebraic variety into itself is surjective, with a reduction to finite fields [@ax1969]. The theorem also carries the name of Grothendieck. Kollár's paper "Sharp effective Nullstellensatz" of 1988 [@kollar1988] treats the bounds of @cor:acfm-degree-bound.

Poizat's paper of 1983 credits Shelah with the structure $\mathfrak{M}^{\mathrm{eq}}$ [@poizat1983]. It compares the least set of definition of a formula with the field of definition of an ideal. It then makes precise what it means that algebraically closed fields "eliminate imaginaries".

## Where it goes

Chapter 6 does the same work for real closed fields. Chapter 10 uses the finite or cofinite subsets of the line of @cor:acfm-line, and Chapter 12 uses the codes of Section 5.7. A7 proves the theorem of zeros by algebra, and G7 proves @thm:acfm-projection by dimension.

## Other books

- [@marker2002, Chapter 3]: algebraically closed fields among the algebraic examples of a graduate text.
- [@tentziegler2012, Section 8.4]: elimination of imaginaries in a short form.
- [@poizat2000]: a graduate text on model theory.
- [@mathlib2026]: the theory `FirstOrder.Language.Theory.ACF`, its completeness `FirstOrder.Field.ACF_isComplete`, the principle `FirstOrder.Field.ACF_zero_realize_iff_infinite_ACF_prime_realize`, the theorem `ax_grothendieck_zeroLocus` and the theorem of zeros `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`.
