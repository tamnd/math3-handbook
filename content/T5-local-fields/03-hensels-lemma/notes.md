---
title: Notes
---

## History

Hensel introduced the $p$-adic numbers in 1897 [@hensel1897] and worked out their algebra in his book of 1908 [@hensel1908]. The lemma that carries his name appears there for factorizations: a polynomial that splits modulo a power of $p$, high enough compared with a resultant, splits over $\mathbb{Q}_p$. The idea is older. Gauss lifted factorizations modulo $p$ to powers of $p$ in a part of the *Disquisitiones* that he did not print [@frei2007].

Rychlík worked with complete valued fields in general and not only with the fields $\mathbb{Q}_p$ [@rychlik1924]. Krull studied general valuations in 1932 [@krull1932]. In this setting completeness is not the right condition, and the lemma itself became a property of a ring. Azumaya named the rings with this property after Hensel [@azumaya1951]. Nagata built the smallest henselian ring over a given local ring and made it a tool of algebra [@nagata1962]. Schmidt had already shown in 1933 that a field that is complete for two nontrivial absolute values that are not equivalent is separably closed [@schmidt1933].

Zassenhaus proposed in 1969 to factor polynomials over $\mathbb{Z}$ with lifts of doubled precision [@zassenhaus1969]. The time for the search through the products grows exponentially in bad cases. The lattice method of Lenstra, Lenstra and Lovász removed this obstacle in 1982 [@lenstralenstralovasz1982]. The same algorithm for short vectors is now used in many other parts of number theory.

## Where it goes

Chapter 4 uses the roots of unity as digits and describes the group of units. In Chapter 5, @cor:lhen-ends gives the extension of an absolute value to a finite extension, and the Newton polygon refines it. Chapter 6 classifies the unramified extensions with @prop:lhen-roots-of-unity and the lifting of simple roots. Chapter 12 decides with finitely many congruences whether a quadratic form has a zero in $\mathbb{Q}_p$. The equation of @exr:lhen-selmer-small shows that zeros in all $\mathbb{Q}_p$ and in $\mathbb{R}$ do not always give a rational zero.

Henselian rings are the local rings of geometry in the étale topology. Commutative algebra has approximation theorems for them: under good hypotheses a system of equations with a solution in the completion has one in the henselian ring.

## Other books

[@neukirch1999, Chapter II, Sections 4 and 6] proves the lemma for complete and for henselian fields. Our use of the coefficients at the two ends follows it. [@cassels1986, Chapters 4 and 6] has many applications to equations. [@serre1973, Chapter II] treats several unknowns over $\mathbb{Z}_p$ with a view to quadratic forms.

Mathlib has Newton's form for $\mathbb{Z}_p$ as `hensels_lemma`, and the class `HenselianLocalRing`. The class `HenselianRing`, for a ring with an ideal, has the instance for complete rings [@mathlib2026]. The theorem `HenselianLocalRing.TFAE` compares definitions by roots. The form with factors is not in the version that we use, so @thm:lhen-factorization and part 2 of @thm:lhen-henselian are open tasks for the Lean text of this handbook.
