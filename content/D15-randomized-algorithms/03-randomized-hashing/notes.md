---
title: Notes
---

## History

Carter and Wegman defined universal classes of hash functions in 1979 [@carter1979]. Their aim was a bound on the expected cost that holds for every input. Their classes include functions $((ax + b) \bmod p) \bmod m$ and linear maps over the field with two elements. In 1981 the same authors defined strongly universal classes and used them for authentication [@wegman1981].

Fredman, Komlós and Szemerédi answered a question of Yao in 1984 [@fredmankomlosszemeredi1984]. They stored $n$ keys in $O(n)$ cells with a lookup of constant time in the worst case. Their functions are $(kx \bmod p) \bmod s$, and their Corollaries 3 and 4 say that at least half of the values of $k$ work at each level. @sec:hash-fks uses the affine family of @sec:hash-families instead, so that its proofs follow from @thm:dst-universal.

Pagh and Rodler presented cuckoo hashing at ESA in 2001, and the journal version appeared in 2004 [@paghrodler2004]. They bound the probability that an insertion runs long or enters a closed loop by a count of sequences of keys, for a family of Siegel.

Bloom proposed his filter in 1970 [@bloom1970]. By the survey of Broder and Mitzenmacher [@brodermitzenmacher2004, Section 3], his example was a program for hyphenation. The filter held the words that the simple rules do not cover, and a false positive only cost a needless lookup. Bose and others showed in 2008 that the classical formula for the rate is not exact [@boseetal2008].

## The versions we read

- For [@fredmankomlosszemeredi1984] we read the journal paper.
- For [@paghrodler2004] we read the journal version.
- For [@brodermitzenmacher2004] we read the version on the web page of Mitzenmacher.
- For [@boseetal2008] we read the preprint of the authors dated May 30, 2004, and not the version printed in 2008. We checked @eq:hash-bloom-exact by our own count and by the Go tests.
- For [@farachcoltonkrapivinkuszmaul2024] we read the arXiv version 2501.02305v2, whose Theorem 2 is the bound for funnel hashing.
- For [@paghpaghruzic2009] we read the arXiv version cs/0612055v1. Its Theorems 1 and 2 are the two facts of @sec:hash-known.
- For [@kirschmitzenmacherwieder2010] we read the full version from the authors, whose Theorem 2.1 is the bound on the stash.
- For [@aumullerdietzfelbingerwoelfel2012] we read the arXiv version 1204.4431v1. Its Lemma 1 is the criterion that @exr:hash-stash proves.
- For [@fotakisetal2005] we read the technical report ALCOMFT-TR-03-26.

## Where it goes

Chapter 4 maps a whole object to a short number. Chapter 6 takes random signs from a 4-wise independent family, as @prop:hash-polynomial gives, and it builds the Count-Min sketch with pairwise independent functions. Chapter 7 uses locality-sensitive hashing, where near points must collide often. C9 has the hash functions of cryptography, which must be hard to invert.

## Other books

[@knuth1998] treats hashing in Section 6.4, and it analyses linear probing exactly for fully random functions. [@paghrodler2004] and [@brodermitzenmacher2004] are good next readings for cuckoo hashing and for Bloom filters. Section 2.2 of the survey also compares the Bloom filter with the lower bound on space.

Mathlib has the integers modulo $n$ as `ZMod n`, and `ZMod p` is a field when $p$ is a prime (the instance in `Mathlib/Algebra/Field/ZMod.lean`). A function is bijective exactly when it has a two-sided inverse, `Function.bijective_iff_has_inverse`, and $a - b \ne 0$ exactly when $a \ne b$, `sub_ne_zero` [@mathlib2026]. @exr:hash-lean uses these three facts to prove the main step of @prop:hash-affine.
