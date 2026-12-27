---
title: Notes
---

## History

Claude Shannon stated the theorem in 1948 for channels with noise [@shannon1948]. He takes the mean of the error over a random choice of the codewords. Then he remarks that a mean below $\varepsilon$ forces at least one number of the set below $\varepsilon$. He also says openly that his proof shows the existence of good codes and does not build them. He came back to the subject in a paper of 1957 [@shannon1957].

A. Feinstein published another proof in 1954 [@feinstein1954]. Yury Polyanskiy and Yihong Wu name him for the greedy choice of @exr:ccth-feinstein, which controls the maximal error [@polyanskiywu2025]. They name Peter Elias for the random codes $uG$. A report of Elias from 1957 is about decoders that answer with a short list [@elias1957].

Robert Gallager's short proof appeared in 1965 [@gallager1965]. Shannon, Gallager and Elwyn Berlekamp studied lower bounds for the error in two papers of 1967 [@shannongallagerberlekamp1967].

Volker Strassen found the term with $\sqrt n$, in a paper in German. Masahito Hayashi gave a simpler proof and more cases in 2009 [@hayashi2009]. In 2010 Polyanskiy, H. Vincent Poor and Sergio Verdú proved the bound of @thm:ccth-one-shot and compared it with exact computations for short words [@polyanskiy2010].

Erdal Arıkan found channel polarization [@arikan2009], and with Emre Telatar he showed how fast the error falls [@arikantelatar2009]. In 2023 Emmanuel Abbe and Colin Sandon published a proof that the Reed-Muller codes, known since 1954, reach the capacity of symmetric channels with two inputs [@abbesandon2023].

## Where it goes

Chapter 10 has channels with real inputs, a bound for the power and Gaussian noise. Its coding theorem uses @cor:ccth-real-output. Chapter 11 asks for the rate if some errors are allowed. Chapter 12 has several senders or receivers, with triples of typical words as in @rem:ccth-many. P19 (Modern Coding Theory) treats polar codes for other channels and other fast codes.

## Other books

Cover and Thomas treat the coding theorem and separation in Chapter 7 [@coverthomas2006]. Polyanskiy and Wu have the bounds for one use in Chapter 18, capacity in Chapter 19, error exponents and the dispersion in Chapter 22, and sources with a loss in Chapter 26 [@polyanskiywu2025].

## Lean

Mathlib has the tools of the short computations, such as `StrictConcaveOn` and `Real.sqrt` [@mathlib2026]. The coding theorem, the information density and polar codes were not found there. @exr:ccth-lean-step proves the inequality behind @eq:ccth-polar-mean.
