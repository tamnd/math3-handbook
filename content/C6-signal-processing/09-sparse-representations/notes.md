---
title: Notes
---

## History

Haar published his system of functions in 1910 [@haar1910]. Welch proved his bound in 1974, for signals of a radio system that should disturb each other as little as possible [@welch1974].

Mallat and Zhang introduced matching pursuit for signals in 1993, with a dictionary of modulated windows [@mallatzhang1993]. In the same year Pati, Rezaiifar and Krishnaprasad added the projection on all chosen columns, and gave the method its name [@pati1993]. Donoho and Johnstone proved the oracle inequality for thresholding in 1994 [@donohojohnstone1994]. Natarajan showed in 1995 that the search for the sparsest solution is NP-hard [@natarajan1995]. Chen, Donoho and Saunders proposed basis pursuit in 1998 and solved it as a linear program [@chendonohosaunders1998]. The related lasso of Tibshirani is from 1996 [@tibshirani1996].

The first proofs that the 1-norm finds the sparsest representation are for spikes and sinusoids, by Donoho and Huo in 2001 [@donohohuo2001]. They start from the uncertainty principle of Donoho and Stark [@donohostark1989]. Elad and Bruckstein proved the bound $p + q \ge \frac2\mu$ for two bases [@eladbruckstein2002]. In 2003 Donoho and Elad [@donohoelad2003] and Gribonval and Nielsen [@gribonvalnielsen2003] treated general dictionaries. The word *spark* is from the paper of Donoho and Elad. Tropp gave the condition for the greedy method in 2004 [@tropp2004].

The method of optimal directions is from 1999 [@engan1999], and K-SVD from 2006 [@aharonelad2006].

## Where it goes

The bounds of this chapter hold for all sparse vectors, and they allow at most about $\frac{1}{2\mu}$ nonzero entries. By the Welch bound this is at most of the order $\sqrt m$. Chapter 10 takes random matrices and replaces the coherence by a condition on all sets of $k$ columns. Then $k$ can grow almost like $m$.

## Other books

[@mallat2009, Chapters 9, 11 and 12] treats approximation, noise and dictionaries for wavelets, with rates for many classes of functions. [@foucartrauhut2013, Chapters 2 to 5] gives the theory of sparse solutions, the greedy methods, basis pursuit and coherence. [@elad2010] is a book on the subject of this chapter, with applications to pictures.

Mathlib has many of the tools [@mathlib2026]. The last step of @thm:sprs-stechkin is `four_mul_le_sq_add`, and @exr:sprs-lean is `sq_sum_le_card_mul_sum_sq`. The matrix of all products of a family is `Matrix.gram`, and `norm_inner_le_norm` gives $\mu \le 1$. The determinant in @exr:sprs-vandermonde is `Matrix.det_vandermonde`, with `Matrix.det_vandermonde_ne_zero_iff` for distinct numbers. We found no spark, no mutual coherence and no basis pursuit in Mathlib. A Lean module for this chapter would be `Math3/C6/Ch09Sparse.lean`.
