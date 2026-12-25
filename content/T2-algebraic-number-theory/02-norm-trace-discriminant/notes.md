---
title: Notes
---

## History

Dedekind attached the discriminant to a field and not only to an equation. In 1878 he studied the index of an integer $\theta$, and he showed how a polynomial decides whether a prime divides this index [@dedekind1878]. The cubic $x^3 - x^2 - 2x - 8$ of @ex:nrmd-dedekind is his example. He computed the discriminant $-2012$ of the powers of a root and the discriminant $-503$ of the field, which he called its *Grundzahl* (fundamental number), and he showed that every index is even. Hensel later studied the primes that divide all indexes of a field [@hensel1894].

The sign of the discriminant goes back to Brill, in a paper of 1877 on the discriminant of an equation [@brill1877]. Stickelberger's paper with the residue modulo $4$ is in the proceedings of the first International Congress of Mathematicians, held in Zürich in 1897 [@stickelberger1897]. The lecture was announced, but there was no time for it.

For a random polynomial the condition of @cor:nrmd-squarefree is often true, but it is difficult to prove that it holds infinitely often in a given degree. Kedlaya gave a construction for every degree, and also for every number of real roots that the degree permits [@kedlaya2012].

## Where it goes

Chapter 4 explains which primes divide $d_K$. They are the primes whose ideal in $\mathcal{O}_K$ has a repeated factor. The same chapter uses the index for the factorization of primes, and it shows that Dedekind's cubic field has no power integral basis. In Chapter 5 the number $\sqrt{\lvert d_K\rvert}$ is the volume of a cell of a lattice, up to a power of $2$, as in @fig:nrmd-area. Chapter 9 finds the discriminant of every cyclotomic field.

In Mathlib [@mathlib2026] the discriminant of a family of elements is `Algebra.discr`, and $d_K$ is `NumberField.discr`. The theorem `NumberField.discr_eq_discr` says that every integral basis gives the same number. @prop:nrmd-square is `Algebra.discr_eq_det_embeddingsMatrixReindex_pow_two`, and the norm form of @prop:nrmd-power-basis is `Algebra.discr_powerBasis_eq_norm`. The test for units in @prop:nrmd-units is `NumberField.isUnit_iff_norm`, and @prop:nrmd-sign is `NumberField.sign_discr`.

## Other books

[@marcus2018, Chapter 2] treats the discriminant, the integral bases and the composite fields in one chapter, with many exercises. [@stewarttall2015] computes integral bases by the same test at a prime and has more small examples. [@neukirch1999, Chapter I] is shorter, and it puts the discriminant in the general setting of integral ring extensions.
