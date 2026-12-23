---
title: Notes and history
---

## History

Shannon introduced the entropy of a source in 1948, for messages and codes [@shannon1948]. Kolmogorov brought it into ergodic theory in 1958 [@kolmogorov1958], and Sinai gave the definition for all systems in 1959 [@sinai1959]. Abramov's formula is of the same year [@abramov1959]. Rokhlin's lectures of 1967 describe the theory of those ten years [@rokhlin1967].

McMillan proved the limit theorem for the information of words in $L^1$ in 1953 [@mcmillan1953], and Breiman proved it almost everywhere in 1957, both for finite alphabets [@breiman1957]. Chung extended it to countable alphabets in 1961 [@chung1961].

Adler, Konheim and McAndrew defined the topological entropy in 1965 [@adler1965]. Goodwyn proved one half of the variational principle in 1969 [@goodwyn1969]. Dinaburg and Goodman completed it in 1970 and 1971 [@dinaburg1970; @goodman1971], and the short proof of Section 8.9 is due to Misiurewicz [@misiurewicz1976]. Parry found the measure of @def:kse-parry in 1964 [@parry1964].

## Where it goes

Chapter 9 asks when equal entropy is enough for an isomorphism. In Chapter 12 the geodesic flow of a surface has positive entropy. N27 weights the orbits with a function, and its pressure takes the place of the entropy.

## Other books

Walters treats both kinds of entropy and the variational principle [@walters1982]. Petersen gives more on generators and on the ideas behind the definition [@petersen1983]. Cornfeld, Fomin and Sinai compute many examples [@cornfeld1982]. For sources and codes read Cover and Thomas [@coverthomas2006], and Shields for the way from one sequence to the measure [@shields1996].

Mathlib has the function $\phi$ as `Real.negMulLog`, the relative entropy as `InformationTheory.klDiv` and the topological entropy as `Dynamics.coverEntropy`. We found no entropy of a measure-preserving system there [@mathlib2026].
