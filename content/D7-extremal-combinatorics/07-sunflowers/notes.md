---
title: Notes
---

## History

P. Erdős and R. Rado proved their theorem in 1960 and used the name delta-system [@erdosrado1960]. They wanted a version for infinite cardinals too, where such systems are a standard tool of set theory. H. Abbott, D. Hanson and N. Sauer collected lower bounds by products and copies in 1972 [@abbott1972]. The value $f_3(3) = 20$ is older [@abbottgardner1969].

P. Frankl used delta-systems for families with conditions on intersections in the 1970s and 1980s, in part together with Z. Füredi [@franklfuredi1985]. The question for all subsets of $[n]$ is from the paper of Erdős and Szemerédi [@erdosszemeredi1978].

The history of the union-closed sets conjecture before the entropy method is told by H. Bruhn and O. Schaudt [@bruhnschaudt2015]. J. Gilmer's preprint is from November 16, 2022 [@gilmer2022]. The two preprints with the constant $\psi$ that we cite, by Chase and Lovett and by Alweiss, Huang and Sellke, followed within a week. The second one is now a journal article [@alweisshuang2024]. It checks the inequality in one variable in part with a computer. R. Boppana gave a proof with calculus and no computer [@boppana2023], and our proof of @lem:sunf-entropy-inequality counts zeros of derivatives in the same spirit.

## Where it goes

Chapter 9 bounds families of subsets of $[n]$ without a sunflower with three petals by the polynomial method (@thm:capm-naslund-sawin). D5 studies the function $h$ and codes, and P5 gives entropy a place in the theory of large deviations.

## Other books

Jukna treats sunflowers with applications to circuits, and he also has a chapter on entropy in combinatorics [@jukna2011]. For more on entropy see Cover and Thomas [@coverthomas2006].

Mathlib has the function `Real.binEntropy` with natural logarithms, and `Real.binEntropy_le_log_two` is the bound $h \le 1$ in this scale [@mathlib2026]. As far as we could find, it has neither the bound of Erdős and Rado nor the theorem of Gilmer.
