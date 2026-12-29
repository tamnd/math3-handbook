---
title: Notes
---

## History

Condorcet described the circle of three pair results in his essay of 1785 on the decisions of a majority, as [@odonnell2014, Section 2.5] reports. Arrow proved his theorem in 1950 [@arrow1950], with the extra condition that each rule is increasing. By the notes to Chapter 2 of that book, his first proof had a small error, and the version without the extra condition appeared in 1963. Arrow received the Nobel Prize in economics in 1972 for this work, as these notes also say.

May characterized the majority of two candidates in 1952 by conditions of this kind [@may1952]. The rule treats all voters alike, it treats the two candidates alike, and it responds to more votes for a candidate in the right way. This volume does not prove the theorem of May. The number $0.9123$ of @cor:nstb-guilbaud goes back to Guilbaud in 1952 [@guilbaud1952]. By the notes of [@odonnell2014], he stated it in a footnote without a proof, and the first published proof appears to be by Garman and Kamien in 1968. These notes also credit them with the assumption of impartial culture.

Sheppard found the formula of @lem:nstb-sheppard in 1899 [@sheppard1899]. Kalai saw in 2002 that a noise stability gives the probability of a rational result [@kalai2002]. He also gave the proof of Arrow's theorem of @sec:nstb-arrow and the bound of @prop:nstb-robust. Benjamini, Kalai and Schramm introduced noise sensitive sequences in 1999, to study the crossings of percolation [@benjaminikalaischramm1999]. In the same paper they asked if the majority is the least stable halfspace, the question of @rem:nstb-least-stable. Peres proved @thm:nstb-peres for all halfspaces in 1999, by [@odonnell2014, Section 5.5]. His paper appeared on arXiv in 2004 and in print in 2021 [@peres2021]. The noise operator itself is older. By the notes to Chapter 2 of [@odonnell2014], Bonami introduced it in 1970, and Beckner found it again in 1975.

## Where it goes

Chapter 5 uses the election of @sec:nstb-condorcet as a test for a dictator, with three queries to $f$, and it uses @thm:nstb-kalai for the probability that the test accepts. Chapter 6 proves the hypercontractive inequality for $T_\rho$, and with it the theorem of Friedgut, Kalai and Naor. Together with @prop:nstb-robust it shows that a rule with few circles is close to a dictator or to an anti-dictator. Chapter 10 proves that the majority is the most stable rule among fair rules in which every voter has a small influence. A corollary is that, among such rules, the majority has the highest probability of a rational result in the limit, with Guilbaud's number. The noise sensitivity of the crossing events of percolation is a theme of the volume P10.

## Other books

[@odonnell2014] treats noise stability in its Sections 2.4 and 2.5 and Arrow's theorem in Section 2.5. Its Sections 5.2 to 5.5 treat the majority and Peres's theorem. There, Theorem 5.35 is a general form of Peres's theorem for classes of functions, and Remark 5.36 is on its constant. [@garbansteif2014] studies noise sensitivity and noise stability with percolation as its main example. Both books are free on arXiv.

Mathlib has the normal law on the line, `ProbabilityTheory.gaussianReal`, and the standard normal law on a space with an inner product, `ProbabilityTheory.stdGaussian`. It has the central limit theorem on the line, `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub`, and the theorem of Cramér and Wold, `tendstoInDistribution_iff_tendstoInDistribution_inner`, which leads from the line to the plane. It has the derivative of the arcsine, `Real.hasDerivAt_arcsin` [@mathlib2026]. The noise operator, the formula of Kalai, Arrow's theorem and Peres's theorem are not in Mathlib.
