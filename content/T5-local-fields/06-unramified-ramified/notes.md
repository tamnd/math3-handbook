---
title: Notes
---

## History

Schönemann proved in 1846 that a polynomial of the form $(x - a)^n + pF(x)$ with $\deg F < n$ is irreducible if $p$ does not divide $F(a)$ [@schonemann1846]. Eisenstein published the criterion with the coefficients four years later, in a paper on the division of the lemniscate [@eisenstein1850]. In both papers it is a test. Hensel's book of 1908 has the $p$-adic fields themselves, with uniformizers and their equations [@hensel1908].

Krasner counted the extensions of a given degree in 1966, with the lemma of @sec:lext-krasner and the measure of sets of Eisenstein polynomials [@krasner1966]. Serre found in 1978 that the weighted sum is always $n$. He gave two proofs, one with volumes of sets of polynomials and one with division algebras [@serre1978].

Jones and Roberts published a database of the extensions of $\mathbb{Q}_p$ of small degree in 2006, with $e$, $f$, the discriminant and the Galois group of each field [@jonesroberts2006]. The list of @ex:lunr-cubic-three is a small part of such a table.

## Where it goes

Chapter 7 studies the Galois group of a totally ramified extension, when $p$ divides the degree. There the relation $\varphi\tau\varphi^{-1} = \tau^q$ is only the first layer. Chapter 8 shows that $d(L)$ is the exponent of the discriminant of $L/K$, and that $\mathcal{O}_L = \mathcal{O}_K[a]$ for some $a$ in general. Chapter 9 constructs the ring $\mathcal{O}_{K_n}$ from its residue field for $K = \mathbb{Q}_p$.

In T6 the norm group of $K_n$ is the first case of the local reciprocity law. @prop:lunr-norm-units is the step that starts the proof.

## Other books

[@serre1979, Chapters III and IV] treats unramified and tame extensions with the different and the ramification groups. [@neukirch1999, Chapter II, Section 7] has unramified and tame extensions of henselian fields, without the hypothesis that the valuation is discrete. [@cassels1986, Chapters 7 and 8] treats the extensions of complete fields and of $\mathbb{Q}_p$, with many exercises.

Mathlib has the Eisenstein criterion for a prime ideal, and the theorem that $\Phi_{p^n}(x + 1)$ is an Eisenstein polynomial [@mathlib2026]. The classification of the unramified extensions is an open task for the Lean text of this handbook.
