---
title: Notes
---

## History

Freivalds described algorithms with coins that beat the known algorithms without them, and one of them checks a product of matrices [@freivalds1979]. Karp and Rabin used fingerprints chosen at random to match a pattern in a text [@karp1987]; D12 Chapter 10 treats their algorithm. The idea that a polynomial is tested by its value at a random point appears in the papers of DeMillo and Lipton [@demillolipton1978], Zippel [@zippel1979] and Schwartz [@schwartz1980]. D3 Chapter 10 proves the lemma that carries their names.

For matchings we follow the history in the paper of Mulmuley, Vazirani and Vazirani [@mulmuley1987]. The paper appeared first, with the same title, in the proceedings of STOC 1987. That history credits Edmonds with an elimination that computes the determinant of an integer matrix with a polynomial number of bit operations. Edmonds also asked how to decide fast whether a matrix of variables is nonsingular, and the matrix of @def:fing-edmonds-matrix carries his name. Lovász proposed to put random numbers into the Tutte matrix, and he proved that its rank is twice the size of a largest matching [@lovasz1979]. We did not have the paper of Lovász, and we state its content as the history of [@mulmuley1987] and our list of sources state it. Rabin and Vazirani found a perfect matching by inverting about $n/2$ matrices one after the other [@rabinvazirani1989].

Finding a matching in parallel is harder than deciding whether one exists. By the same history, Karp, Upfal and Wigderson gave the first RNC algorithm for this search [@karpupfalwigderson1986]. Mulmuley, Vazirani and Vazirani then gave the isolation lemma and the simpler algorithm of @sec:fing-mvv, with Pan's algorithm for the determinant and the adjoint. They also note that the lemma gives a short proof of the theorem of Valiant and Vazirani [@valiantvazirani1986]: satisfiability reduces, by a randomized reduction, to formulas with at most one satisfying assignment. By the same history, the test of Lovász already runs in parallel, since Csanky had put the determinant in NC [@csanky1976].

Kabanets and Impagliazzo linked the removal of the random bits from identity testing to lower bounds for circuits [@kabanetsimpagliazzo2004]. The prime test of Agrawal, Kayal and Saxena [@agrawal2004] lets the test of @sec:fing-pit check its prime without coins. The bound of @lem:fing-many-primes is a weak form of the bounds of Chebyshev, which T1 Elementary Number Theory proves in its Chapter 10.

## Where it goes

Chapter 3 maps long keys to short values with a random function, so that two different keys rarely collide. This is the idea of a fingerprint again. Chapter 11 samples matchings with a Markov chain, and Chapter 12 approximates the permanent. The permanent of the $0$-$1$ matrix of a bipartite graph is @eq:det-formula without the signs, so it counts the perfect matchings, and no terms cancel as in @pit:fing-all-ones. D14 Computational Complexity places the tests of this chapter in its classes RP and coRP in Chapter 5, and its Chapter 6 treats circuits and the class NC.

## Other books

Motwani and Raghavan [@motwaniraghavan1995] treat fingerprints, the test of Freivalds, the test of polynomial identities and perfect matchings in Chapter 7, and find perfect matchings in parallel with the isolation lemma in Chapter 12. Mitzenmacher and Upfal [@mitzenmacherupfal2017] open their Chapter 1 with the test of polynomial identities and the test of Freivalds. The text of Roughgarden [@roughgarden2016] is on deterministic and randomized protocols and their lower bounds, written for readers who design algorithms.

Mathlib has the determinant, `Matrix.det`, and the determinant of the Vandermonde matrix, `Matrix.det_vandermonde`. It has the lemma of Schwartz and Zippel in two forms, `MvPolynomial.schwartz_zippel_totalDegree` with the total degree and `MvPolynomial.schwartz_zippel_sum_degreeOf` with the degrees in each variable [@mathlib2026]. The dot product of vectors is `dotProduct`, written `⬝ᵥ`. At the commit that this book uses, Mathlib has no arithmetic circuits, no Edmonds matrix and no isolation lemma. @exr:fing-lean proves the count behind @thm:fing-freivalds.
