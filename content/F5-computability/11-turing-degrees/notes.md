---
title: Notes
---

## History

Post asked in his 1944 address whether there is an undecidable c.e. set below $K$, and he introduced creative, simple and hypersimple sets in the search [@post1944]. Kleene and Post defined the Turing degrees as a structure and built incomparable degrees below $\mathbf{0}'$ by finite extensions in 1954 [@kleenepost1954]. Myhill proved in 1955 that creative sets are $1$-complete and that $1$-equivalent sets are computably isomorphic [@myhill1955]. Muchnik in 1956 and Friedberg in 1957 answered Post's problem independently with the priority method [@muchnik1956; @friedberg1957]. Sacks proved the splitting theorem in 1963 and the density theorem in 1964 [@sacks1963; @sacks1964]. Lachlan and Yates found minimal pairs independently in 1966 [@lachlan1966; @yates1966].

## Where it goes

Chapter 12 meets incompressible strings, whose set is co-c.e. but not decidable. Chapter 13 shows that every c.e. set is the set of parameters $a$ for which $p(a, x_1, \dots, x_k) = 0$ has a solution in natural numbers, for some polynomial $p$. So the degrees of this chapter appear in number theory. The infinite-injury method and the structure of the c.e. degrees belong to the graduate volume on computability.

## Other books

[@rogers1967] treats m-degrees, creative sets and Myhill's theorems in detail. [@odifreddi1989] covers the reducibilities between m and $T$. [@soare1987] and [@soare2016] develop the priority method from finite injury up to the density theorem. [@mathlib2026] has `TuringDegree` with its partial order `TuringDegree.instPartialOrder`, `TuringEquivalent`, and `partrec_iff_forall_turingReducible`. It also has `ManyOneEquiv` and `ManyOneDegree`, with the join as addition and `ManyOneDegree.add_le`.
