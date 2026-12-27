---
title: Notes
---

## History

Milne's equation is older than the general theory. In 1921 Edward Milne studied the temperature in the outer layers of a star [@milne1921]. Ten years later Norbert Wiener and Eberhard Hopf published a paper of eleven pages on a class of singular integral equations [@wienerhopf1931]. Wiener worked on stochastic processes, and Hopf on the equilibrium of radiation in stars [@kisil2021]. The first studies of the equation on the half-line, with the idea of the factorization, are theirs [@eomwienerhopfequation2026]. Hopf's book of 1934 is about radiation [@hopf1934]. This Hopf is not Heinz Hopf of the Hopf fibration.

Vladimir Fock studied even kernels that decrease exponentially, in a paper of 1944 [@eomwienerhopfequation2026]. The theorem of @sec:whop-krein is from the long paper of Mark Krein, which appeared in Russian in 1958 and in English in 1962 [@krein1962]. It treats the equation in many function spaces at the same time [@eomwienerhopfequation2026]. The winding number is easy to forget. The article of the Encyclopedia of Mathematics on the method first states the factorization without it, and a comment below corrects this [@eomwienerhopf2026].

The technique also moved to boundary value problems. Ben Noble's book on this subject is from 1958 [@noble1958]. A problem of this kind, the diffraction by a half-plane, was solved much earlier by another method: by Arnold Sommerfeld, in 1896 [@sommerfeld1896; @merzon2021]. Frank Spitzer found his identity for random walks in 1956 [@spitzer1956]. One year later he published a paper on the Wiener-Hopf equation whose kernel is a probability density [@spitzer1957]. The cut equations of @sec:whop-finite-section are a main subject of the book of Israel Gohberg and Israel Feldman [@gohbergfeldman1974].

## Where it goes

Chapter 10 has the discrete form. The function $k(x - y)$ becomes a matrix $(a_{j-k})$ with infinitely many rows, the half-line becomes the numbers 0, 1, 2, ..., and the factors become power series in $z$ and in $\frac1z$. @sec:tplz-strong-szego studies the determinants of the cut matrices.

Chapter 11 finds the index $-\kappa$ again, for symbols that are only continuous. There the approximation of @lem:whop-approximation is not necessary, because on $L^2$ the norm of an operator with a small symbol is small. In the last sections of that chapter the index takes its place among the index theorems.

If the symbol is a matrix, the factorization has partial indices as in @sec:rhpr-matrix, and in general no formula with a logarithm is known to give the factors. The survey [@kisil2021] describes approximate methods for this case and many applications.

## Other books

[@gohbergfeldman1974] is a monograph on this chapter and its discrete form. [@bottchersilbermann2006] has a chapter on Wiener-Hopf integral operators, and its Chapter 7 is on finite sections. [@noble1958] is a book on the technique for partial differential equations. [@paleywiener1934] and [@muskhelishvili1977] are the classical sources for the two tools of this chapter, the Fourier transform in a half-plane and the jump problem. For Milne's equation and its physics see [@hopf1934] and the lecture notes [@rutten2003]. For random walks see [@feller1971].

In Mathlib [@mathlib2026], `MeasureTheory.convolution` is the convolution, and `Real.fourier_mul_convolution_eq` says that the Fourier transform turns it into a product. The step from characters to inverse elements in @thm:whop-wiener is `WeakDual.CharacterSpace.exists_apply_eq_zero`. Liouville's theorem is `Differentiable.apply_eq_apply_of_bounded`, and `ContinuousLinearMap.IsFredholm` defines Fredholm operators. Mathlib has no Wiener-Hopf factorization and no theorem of Krein on the half-line.
