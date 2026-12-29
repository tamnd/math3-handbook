---
title: Notes
---

## History

The notes to Chapters 1, 3 and 7 of [@odonnell2014] tell most of this story. Blum, Luby and Rubinfeld presented their test in 1990, and the journal version appeared in 1993 [@blumlubyrubinfeld1993]. Their aim was a program that checks its own answers and corrects them. A program for a linear map can test itself on random inputs, and the self-correction of @sec:tlrn-correction repairs its few wrong values. Their analysis of the test used counting arguments. The Fourier proof of @thm:tlrn-blr, with the exact bound $\Pr[\text{reject}] \ge \operatorname{dist}$, is due to Bellare, Coppersmith, Håstad, Kiwi and Sudan [@bellareetal1996]. O'Donnell notes that the core of this analysis is already in a paper of Roth of 1953, on a cyclic group.

The tests for a dictator grew out of the study of proofs that a verifier checks at a few random places. Håstad used tests with noise, of the kind in @prop:tlrn-noise-test, to prove that some approximation problems are hard [@hastad2001].

Goldreich and Levin worked in cryptography [@goldreichlevin1989]. They proved that each one-way function has a hard bit: from $g(x)$ and a random $r$, no fast program can guess $\sum_i x_i r_i \bmod 2$ much better than a coin. Their proof is the search of @sec:tlrn-goldreich-levin, in another language (@exr:tlrn-one-way). Kushilevitz and Mansour saw that the same search learns functions with a small Fourier 1-norm, among them decision trees [@kushilevitzmansour1993].

Linial, Mansour and Nisan introduced the Fourier approach to learning with the low-degree algorithm, and they applied it to circuits of small depth [@linialmansournisan1993]. Bshouty and Tamon proved the concentration of increasing functions [@bshoutytamon1996]. The approach through noise sensitivity is due to Klivans, O'Donnell and Servedio [@klivansodonnellservedio2004]. Friedgut and Kalai asked the entropy question of @sec:tlrn-one-norm in a paper on sharp thresholds [@friedgutkalai1996]. The bound $\mathbf{I}[f] \le w$ of @exr:tlrn-amano is due to Amano, as O'Donnell reports.

## Where it goes

Chapter 6 proves the hypercontractive inequality. One of its first uses is the bound $\mathbb{E}[f^4] \le 9^k \, \mathbb{E}[f^2]^2$ for functions of degree at most $k$. So a polynomial of low degree cannot have large values only on a few points and be close to $0$ elsewhere. Chapter 6 also proves the theorem of Friedgut, Kalai and Naor: a Boolean function whose weight is almost all on level $1$ is close to a dictator or its negation. This is a sharp form of the step from @eq:tlrn-level-one to a dictator in @sec:tlrn-dictators. Chapter 7 proves that a Boolean function with small total influence is close to a junta, the theorem of Friedgut.

The entropy question stays open. Three preprints of 2026 claim the inequality $H[f] \le C \, \mathbf{I}[f]$ for special classes, and none of them is refereed yet. The classes are halfspaces [@shmalo2026], plateaued functions with the constant $4$ [@potapov2026], and further classes, among them variants of tribes [@gonzalez2026]. We read only their abstracts.

Learning for other distributions than the uniform one, and the dimension of Vapnik and Chervonenkis, belong to learning theory in general. Volume C12 treats them.

## Other books

[@odonnell2014, Sections 1.6 and 3.1 to 3.5] covers the BLR test, the concentration, the low-degree algorithm and the search of Goldreich and Levin. Its Section 4.5 states and proves the theorem of Linial, Mansour and Nisan. Its Chapter 7 develops the tests for a dictator and their use for proofs that are checked at few places.

Mathlib has the Hamming distance `hammingDist`, the mean of a character `AddChar.expect_eq_ite`, and the inequality of Hoeffding as `ProbabilityTheory.HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun` [@mathlib2026]. The BLR test, self-correction, spectral concentration and the learning algorithms of this chapter are not in Mathlib.
