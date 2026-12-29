---
title: Notes
---

## History

The lattices of flats and the geometric lattices go back to the 1930s. This chapter did not open the papers of those years, so these notes do not say who first saw the correspondence of @thm:glt-correspondence.

R. P. Stanley's lecture notes on hyperplane arrangements prove the broken circuit theorem (@thm:glt-broken-circuits) and the purity of the NBC sets of @exr:glt-nbc-pure, and they give no name to either result [@stanley2007, Theorem 4.12 and Corollary 4.6]. The same notes call @thm:glt-modular-factor the modular element factorization theorem. They cite for it Stanley's paper "Modular elements of geometric lattices" of 1971 in Algebra Universalis, and for a lemma in its proof a paper of C. Greene of 1973 [@stanley2007, Theorem 4.13]. They prove that a graph has a supersolvable lattice of flats exactly when it has a perfect elimination order. They add that these graphs had appeared earlier under the names chordal, rigid circuit and triangulated graphs [@stanley2007, Corollary 4.10].

The solution of Exercise 3.96 in Stanley's Enumerative Combinatorics follows a survey of Greene on Möbius functions [@stanley2012, Exercise 3.96 and its solution]. It credits the permutation of @lem:glt-permutation, in the dual form with the meet, to T. A. Dowling and R. M. Wilson, Proceedings of the American Mathematical Society 47 (1975). The inequality of @thm:glt-levels is Theorem 1 of the same paper, and Greene proved its case $k = 1$ in 1970. The exercise also credits to Dowling and Wilson a stronger form of @exr:glt-greene: if equality holds in @eq:glt-levels for one $k \le r/2$, then $L$ is modular. In the edition of 2012 the inequality $W_k \le W_{r-k}$ has the rating [5], which the book uses for an unsolved problem.

The survey of T. Braden, J. P. Matherne and N. Proudfoot tells the history of @cor:glt-lines and its successors [@bradenmatherneproudfoot2024]. N. G. de Bruijn and P. Erdős proved in 1948 that $n$ points of the plane, not all on one line, give at least $n$ lines. Their proof uses no geometry: $m$ subsets of $n$ points, such that each pair of points lies in exactly one subset and no subset holds all points, satisfy $m \ge n$. For a finite set of vectors that spans a space of dimension $d$, T. Motzkin proved $W_1 \le W_{d-1}$ in 1951. J. G. Basterfield and L. M. Kelly gave a proof without projective geometry in 1968. In 1975 Dowling and Wilson proved $W_0 + \dots + W_k \le W_{d-k} + \dots + W_d$ for $k \le d/2$. In a paper of 1974 they had conjectured $W_k \le W_{d-k}$.

The conjecture of Heron, Rota and Welsh on the coefficients and the top heavy conjecture were both proved in 2015 or later. @sec:glt-coefficients gives the dates and the sources.

## Where it goes

Chapter 10 defines the dual matroid, deletion and contraction. The interval $[F, E]$ of $L(M)$ becomes the lattice of flats of the contraction by $F$, and the rule @eq:glt-deletion-contraction becomes a rule for all matroids. Chapter 11 puts $\chi(M, t)$ into the Tutte polynomial, a polynomial in two variables with the same rule of deletion and contraction. Stanley's notes use the characteristic polynomial of the lattice of intersections of a set of hyperplanes to count the regions into which the hyperplanes cut a real space [@stanley2007]. The volume Combinatorial Hodge Theory of this handbook, which is not written yet, takes up the rings and modules behind @thm:glt-log-concave and @thm:glt-top-heavy.

## Other books

- R. P. Stanley, "An introduction to hyperplane arrangements" [@stanley2007]. Lecture 3 treats matroids and geometric lattices, and Lecture 4 treats broken circuits, modular elements and supersolvable lattices, with exercises.
- R. P. Stanley, Enumerative Combinatorics, Volume 1, second edition [@stanley2012]. Chapter 3, on partially ordered sets, has the Möbius function of a lattice, and its exercises contain the results of @sec:glt-levels with solutions.
- T. Braden, J. P. Matherne and N. Proudfoot, "What is... the Dowling-Wilson conjecture?" [@bradenmatherneproudfoot2024]. A short survey with the history of the Whitney numbers and a sketch of the proof of @thm:glt-top-heavy.
