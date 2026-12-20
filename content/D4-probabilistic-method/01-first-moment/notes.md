---
title: Notes
---

## History

T. Szele used a random tournament in 1943 to show that some tournament has at least $n!/2^{n-1}$ Hamiltonian paths [@szele1943]. It is often named as the first proof of the probabilistic method, although Szele phrased it as a count. P. Erdős made the method famous with his lower bound for the Ramsey numbers in 1947 [@erdos1947]. That paper counts colorings and never says "probability", and Erdős gave the probabilistic form later.

The problem on tournaments came from K. Schütte, who asked Erdős whether a tournament with property $S_k$ exists for every $k$. Erdős answered with @thm:fmm-erdos-tournament in 1963 [@erdos1963]. R. L. Graham and J. H. Spencer showed in 1971 that the quadratic residue tournaments are explicit examples [@grahamspencer1971]. E. Szekeres and G. Szekeres proved that $S_k$ needs at least $c k 2^k$ players, so the exponent $2^k$ is right.

E. W. Miller named property B in 1937 after F. Bernstein. Erdős proved $m(k) \ge 2^{k-1}$ in 1963 [@erdos1963b] and $m(k) = O(k^2 2^k)$ in 1964 [@erdos1964]. Erdős and L. Lovász studied 3-chromatic hypergraphs in 1975 [@erdoslovasz1975]. The same paper introduced the local lemma of Chapter 5. B. Bollobás proved his theorem on pairs of sets in 1965 [@bollobas1965], and L. Lovász and P. Frankl later found proofs by linear algebra that allow the skew condition $A_i \cap B_j \ne \emptyset$ for $i < j$ only. Erdős, A. L. Rubin and H. Taylor proved @thm:fmm-list-knn in their paper on choosability [@erdos1979]. Erdős proved @thm:fmm-sum-free in 1965 [@erdos1965], and the question whether $1/3$ can be raised stayed open until the work of S. Eberhard, B. Green and F. Manners [@eberhard2014].

## Where it goes

Chapter 2 deletes bad features and improves @prop:fmm-ramsey-sharper by a factor $\sqrt 2$. Chapter 3 adds the variance. Chapter 5 gives property B to hypergraphs whose edges meet few others. Chapter 11 removes the randomness by conditional expectations.

## Other books

[@alon2016, Chapter 1] is the standard source for this chapter, with the tournaments, property B, the sum-free sets and the theorem of Bollobás. [@aigner2018] has a chapter on probability in counting with the lower bound for Ramsey numbers and property B. Mathlib has the union bound and Markov's inequality but no tournaments [@mathlib2026].
