---
title: Notes
---

## History

The Greeks found that the side and the diagonal of a square have no common measure. In our words: $\sqrt2$ is not a fraction. The discovery goes back to the school of Pythagoras in the fifth century BC. Aristotle (384 to 322 BC) mentions a proof that the diagonal has no common measure with the side, "because odd numbers would be equal to even ones". This is the parity proof of @thm:no-rational-square-two. Heath tells the story and gives the sources [@heath1921v1].

The Greeks also gave the first proofs in the modern sense: chains of reasons from definitions and axioms, as in the Elements of Euclid (about 300 BC) [@heath1921v1]. The words axiom, theorem and lemma are Greek, and the shapes of proof in this chapter are all in Greek mathematics.

The polynomial $n^2 + n + 41$ is due to Leonhard Euler, in 1772 [@ribenboim1996]. Ribenboim discusses it and many other formulas that give long runs of primes. Dov Jarden published the proof of @exr:pf-irrational-power in 1953 [@jarden1953]. It is a standard example of a proof that shows that an object exists without saying which object it is.

## Where it goes

Each later chapter of this book uses the shapes of proof of this chapter. Chapter 7 adds one more shape, the proof by induction, for statements about all natural numbers. Chapter 8 proves division with remainder, which this chapter used as a fact from school. Chapter 9 proves that $\sqrt{p}$ is irrational for each prime $p$, with the method of @thm:no-rational-square-two. Chapter 12 returns to Lean and writes longer proofs with the tactics of @sec:proofs-in-lean.

## Other books

[@hammack2018] gives a chapter to each shape of proof: direct proof in Chapter 4, contrapositive in Chapter 5 and contradiction in Chapter 6, with many exercises on even and odd integers. [@velleman2019, Chapter 3] shows how the form of the statement suggests the shape of the proof. [@macbeth2023] teaches the same proofs in Lean, with tactics such as `intro` and `obtain` from its first chapters.
