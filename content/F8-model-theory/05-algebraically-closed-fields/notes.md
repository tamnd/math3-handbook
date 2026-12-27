---
title: Notes
---

## History

Hilbert proved the theorem of zeros for homogeneous polynomials in 1893, by elimination with resultants, as a tool to find generators of rings of invariants [@hilbert1893]. Rabinowitsch derived the strong form from the weak form with one extra variable, in a paper of one page [@rabinowitsch1930]. Stevens compares these and other early proofs [@stevens2023]. Tarski's book of 1951 gives a procedure that decides each statement of elementary algebra and geometry over the real numbers [@tarski1951]. Chapter 6 returns to it.

Ax observed in 1968 that an injective polynomial map of an algebraic variety into itself is surjective [@ax1968]. His paper of 1969 gives a short proof with a transfer from finite fields, and extends the result to schemes of finite type [@ax1969]. Serre writes that Ax and Grothendieck found the theorem independently, and names Section 10.4.11 of [@grothendieck1966] [@serre2009, Section 3]. The fixed points of @exr:acfm-fixed-point are Theorem 1.2 of the same paper of Serre.

Marker says of the basic material in his survey that most of it is due to Tarski or to Abraham Robinson [@marker2000]. He calls the completeness of $\operatorname{ACF}_p$ a version of the Lefschetz principle. Kollár's paper "Sharp effective Nullstellensatz" of 1988 [@kollar1988] treats the bounds of @cor:acfm-degree-bound.

Poizat's paper of 1983 credits Shelah with the structure $\mathfrak{M}^{\mathrm{eq}}$ [@poizat1983]. It compares the least set of definition of a formula with the field of definition of an ideal. It then makes precise what it means that algebraically closed fields "eliminate imaginaries".

## Where it goes

Chapter 6 does the same work for real closed fields. Chapter 10 uses the finite or cofinite subsets of the line of @cor:acfm-line, and Chapter 12 uses the codes of Section 5.7. A7 proves the theorem of zeros by algebra, and G7 proves @thm:acfm-projection by dimension.

## Other books

- [@marker2002, Chapter 3]: algebraically closed fields among the algebraic examples of a graduate text.
- [@tentziegler2012, Section 8.4]: elimination of imaginaries and $T^{\mathrm{eq}}$.
- [@marker2000]: a survey of 22 pages that uses algebraically closed fields as its main example.
- [@poizat2000]: a graduate text on model theory.
- [@mathlib2026]: the theory `FirstOrder.Language.Theory.ACF`, its completeness `FirstOrder.Field.ACF_isComplete`, the principle `FirstOrder.Field.ACF_zero_realize_iff_infinite_ACF_prime_realize`, the theorem `ax_grothendieck_zeroLocus` and the theorem of zeros `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical`.
