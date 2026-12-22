---
title: Notes
---

## History

Euler sent his remark on $41 - x + xx$ to Bernoulli in a letter that was printed in the volume for 1772 [@euler1772]. The question behind this chapter, which numbers a form takes, was taken up by Lagrange in a memoir in two parts. He reduced the forms of a given discriminant to the least possible number of forms and printed tables of them [@lagrange1775]. Legendre's book of 1798 states the law of reciprocity with the symbol that carries his name [@legendre1798]. Weil tells the history of the subject up to this point [@weil1984].

The composition of classes and the theory of genera are due to Gauss, in the *Disquisitiones Arithmeticae* of 1801 [@gauss1801]. His forms have an even middle coefficient, so his count of classes differs from ours for odd discriminants. The forms are older than the ideals. Dedekind's ideals came seventy years later, and @thm:qfld-forms joins the two languages.

Rabinowitsch connected unique factorization with the prime values of a polynomial [@rabinowitsch1913]. Heegner proved in 1952 that there is no tenth imaginary field with class number $1$ [@heegner1952]. His proof was thought to have a gap. Baker [@baker1966] and Stark [@stark1967] gave proofs that were accepted, and after that Heegner's proof was accepted too. That $\mathbb{Z}[\sqrt{14}]$ has a Euclidean function was proved by Harper [@harper2004].

## Where it goes

Chapter 6 proves for every number field that the class group is finite, by another method, and computes class groups with it. Chapter 7 describes the units of every number field. The fundamental unit of @prop:qfld-units is the first case. In Chapter 10 the character $\chi_d$ returns in a formula for $h(d)$. Chapter 11 uses @thm:qfld-legendre when it compares solutions in $\mathbb{Q}$ with solutions modulo all prime powers.

In Mathlib [@mathlib2026] fundamental discriminants are `Int.IsFundamentalDiscr`, and `Int.isFundamentalDiscr_iff_squarefree` is the description of @def:qfld-fundamental. The Jacobi symbol is `jacobiSym`, and the character of a finite field that tells the squares is `quadraticChar`. The ring $\mathbb{Z}[\sqrt m]$ is `Zsqrtd`, and `QuadraticAlgebra` is the general ring with a basis $1, \omega$. The theorems of this chapter on classes of forms and on genera are not in Mathlib yet.

## Other books

[@cox2013, Chapter 1] treats forms and genera in the order of history, and its later chapters answer the question of $x^2 + ny^2$ for all $n$. [@marcus2018] has many exercises on quadratic fields. [@stewarttall2015] proves which imaginary quadratic fields are Euclidean for the norm and applies class groups to equations. [@cohen1993, Chapter 5] gives the algorithms with forms, for much larger discriminants than ours.
