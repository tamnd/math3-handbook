---
title: Notes
---

## History

Claude Shannon stated the equipartition property in 1948 for independent letters and for Markov sources, and he used it to count the words that a source produces [@shannon1948]. Brockway McMillan proved convergence in the mean for all ergodic sources in 1953 [@mcmillan1953]. Leo Breiman proved convergence with probability one in 1957 [@breiman1957]. John Birch studied approximations of the entropy of a function of a Markov chain in 1962 [@birch1962].

Volker Strassen gave the correction of the order $\sqrt n$ at a conference in 1962. Ioannis Kontoyiannis and Sergio Verdú proved it again in 2014, with some steps of the proof done in another way [@kontoyiannisverdu2014]. For channels, Yury Polyanskiy, Vincent Poor and Verdú found a correction of the same form in 2010, with bounds for short blocks [@polyanskiy2010]. The numbers for English in @sec:aepr-ergodic are from Shannon's paper of 1951 [@shannon1951].

## Where it goes

Chapter 5 turns the typical words into codes whose mean length is close to the entropy. Chapter 6 finds codes that need no guess about the source. Chapters 7 and 9 use typical pairs of words to send messages through a noisy channel, and a correction of the order $\sqrt n$ appears there again. Chapter 11 needs the size of a ball. P3 uses types for the theorem of Sanov, in its Chapter 8. N16 proves the theorem of Shannon, McMillan and Breiman and treats the entropy of transformations.

## Other books

Thomas Cover and Joy Thomas treat the equipartition property, entropy rates and types [@coverthomas2006, Chapters 3, 4 and 11]. Imre Csiszár and János Körner build their whole book on types [@csiszarkorner2011, Chapters 1 and 2]. Paul Shields studies ergodic sources with counts of blocks, close to @def:aepr-ergodic [@shields1996].

## Lean

Mathlib has `Nat.choose`, `Nat.multinomial` and the binary entropy `Real.binEntropy` in nats [@mathlib2026]. It also has a strong law of large numbers. The equipartition property, types and entropy rates were not found there.
