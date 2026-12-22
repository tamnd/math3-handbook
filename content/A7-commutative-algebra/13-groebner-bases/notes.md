---
title: Notes
---

## History

In the spring of 1964 Wolfgang Gröbner gave a procedure for zero-dimensional ideals in a class at Innsbruck. It looks for a basis of $k[x_1, \dots, x_n]/I$ by comparing products of monomials in turn. It was open when one may stop. The thesis of his student Bruno Buchberger studies this question [@buchberger1965]. It shows that the pairs of generators suffice, and it gives rules for skipping pairs. His paper of 1970 treats every ideal and names the S-polynomial. It proves that the algorithm stops, and it uses the result to decide whether equations have a solution [@buchberger1970]. The bases carry the name of Gröbner.

Two ideas are older or independent. Macaulay is credited with comparing the Hilbert functions of an ideal and of its leading monomials, in his work on modular systems [@macaulay1927]. Hironaka is credited with the term standard basis [@hironaka1964]. He meant elements whose initial forms generate the ideal of all initial forms, as in Chapter 8. There one compares lowest degrees, not highest. The lower bound for the cost is credited to Mayr and Meyer [@mayrmeyer1982], and Hermann had the upper bound in 1926 [@hermann1926].

## Where it goes

This chapter keeps three promises. The proof of @prop:noeth-leading-terms in A4 is now an algorithm. The certificates and the radicals of Chapter 6 need no bound for a search. The intersections and quotients of Chapter 4 can be computed for ideals that are not monomial. Faster forms of the algorithm are in [@coxlittleoshea2015, Chapter 10]. G7 studies the images of maps between varieties, and elimination computes their closures, as at the end of @sec:grob-elimination.

In Mathlib [@mathlib2026] a monomial order is a term of `MonomialOrder`. It is given by a linear order on exponents, with least element $0$. `MonomialOrder.lex` and `MonomialOrder.degLex` are lex and grlex. The structure has the well-order of @prop:grob-well-ordered as a part of its data, in the field `MonomialOrder.wellFoundedLT_syn`. The exponent of $\mathrm{LM}(f)$ is `MonomialOrder.degree`, and `MonomialOrder.leadingCoeff` and `MonomialOrder.leadingTerm` give $\mathrm{LC}(f)$ and $\mathrm{LT}(f)$. The exponents of a product of two nonzero polynomials add by `MonomialOrder.degree_mul`. One step of the division is `MonomialOrder.reduce`, and the leading monomial drops by `MonomialOrder.degree_reduce_lt`. The file `Mathlib/RingTheory/MvPolynomial/Groebner.lean` has the division algorithm, in spite of its name. There @thm:grob-division is `MonomialOrder.div`, and `MonomialOrder.div_set` divides by a set. The polynomial `MonomialOrder.sPolynomial` is $\mathrm{LC}(f)\,\mathrm{LC}(g)\,S(f, g)$ in our notation. Part 1 of @lem:grob-cancellation has the form `MonomialOrder.sPolynomial_decomposition`. In the version that we searched we found no grevlex, no Gröbner bases and no form of @thm:grob-criterion.

## Other books

[@coxlittleoshea2015] is the standard introduction, with Chapter 2 on Gröbner bases, Chapter 3 on elimination and Chapter 10 on faster algorithms. [@eisenbud1995, Chapter 15] is a chapter on Gröbner bases in a textbook written with a view toward geometry. [@dummitfoote2004, Section 9.6] covers Gröbner bases in one section.
