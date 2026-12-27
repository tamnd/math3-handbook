---
title: Notes
---

## History

Rudolf Ahlswede and Edward van der Meulen spoke about channels with several senders at a symposium in Tsahkadsor in 1971 [@elgamalkim2010]. The region for two senders goes back to Ahlswede's talk and to Henry Liao's thesis at the University of Hawaii of 1972 [@liao1973; @elgamalkim2010]. Ahlswede's paper of 1974 is about two senders and two receivers [@ahlswede1974].

Thomas Cover's paper of 1972 has the clouds [@cover1972]. Patrick Bergmans proved in 1973 that they work for each degraded channel [@bergmans1973], and in 1974 he proved the converse for normal noise [@bergmans1974]. For the region of a degraded channel El Gamal and Kim name Cover, Bergmans and a paper of Robert Gallager from 1974. From this paper they take the bound on the number of values of $U$ [@elgamalkim2010]. Mrs. Gerber's lemma comes from a paper of Aaron Wyner and Jacob Ziv of 1973 [@wynerziv1973]. The theorem of @exr:mbch-slepian-wolf is by David Slepian and Jack Wolf, from the same year [@slepianwolf1973].

## Where it goes

Chapter 11 also has the shape "a rate for a price", with distortion in place of a second user. The random bins of @exr:mbch-slepian-wolf act like the hash functions of C9 (Cryptography): two different words fall into the same bin only by chance. The convex functions and hulls of this chapter belong to C4 (Optimization).

## Other books

Cover and Thomas treat these channels in Chapter 15 [@coverthomas2006]. Polyanskiy and Wu have the theorem of Slepian and Wolf in Chapter 11 and Mrs. Gerber's lemma as an exercise [@polyanskiywu2025]. The book of Abbas El Gamal and Young-Han Kim is about nothing else [@elgamalkim2011], and their free lecture notes of 2010 cover much of the same ground [@elgamalkim2010].

## Lean

Mathlib has the binary entropy as `Real.binEntropy` and its strict concavity as `Real.strictConcave_binEntropy` [@mathlib2026]. Channels with two senders or two receivers and capacity regions were not found there. @exr:mbch-lean-star proves two facts on $a * b$.
