---
title: Notes
---

## History

Gauss announced in 1831 his second memoir on biquadratic residues, which works with the numbers $a + bi$ in place of the rational integers, and he drew them as points of the plane [@gauss1831]. Kummer studied the integers built from a root of unity of prime order. Where prime factors were missing, he added ideal ones, and he proved that the factorization into them is unique [@kummer1847].

Dedekind gave the definition that this chapter uses. In 1871 he defined the integers of a field of algebraic numbers as the roots of monic polynomials with integer coefficients, in a supplement to Dirichlet's lectures [@dedekind1871]. His memoir of 1877 explains the theory at length [@dedekind1877], and Stillwell translated it into English [@dedekind1996]. It shows with the numbers $a + b\sqrt{-5}$ why unique factorization fails. Hilbert's report of 1897 organized the theory of Kummer, Dedekind and Kronecker [@hilbert1897].

Kronecker's paper of 1857 has two theorems on monic equations with integer coefficients [@kronecker1857]. By the first, the roots are roots of unity if they all have absolute value $1$, and @thm:nfld-kronecker goes back to it. The second is close to @exr:nfld-two-cos. Schinzel and Zassenhaus refined both theorems in 1965 [@schinzelzassenhaus1965]. They conjectured that a nonzero integer of degree $n$ that is not a root of unity has a house of at least $1 + c/n$, with a constant $c > 0$. Dimitrov proved this in 2019 [@dimitrov2019].

## Where it goes

T1 worked in $\mathbb{Z}[i]$ and $\mathbb{Z}[\sqrt{-2}]$, and met two factorizations of $6$ in $\mathbb{Z}[\sqrt{-5}]$ (T1, @exr:sqs-sqrt-minus-5). By @ex:nfld-quadratic all three are rings of integers, so the failure in the last one is not repaired by more numbers. Chapter 2 computes $\mathcal{O}_K$ with the discriminant. Chapter 3 restores unique factorization with ideals. Chapter 5 turns the picture of @fig:nfld-real-dense into the geometry of numbers, and Chapter 7 finds all units of $\mathcal{O}_K$, with $\mu_K$ as the finite part.

In Mathlib [@mathlib2026] a number field is the class `NumberField`, and $\mathcal{O}_K$ is `NumberField.RingOfIntegers`. @prop:nfld-minimal-polynomial follows from `minpoly.isIntegrallyClosed_eq_field_fractions'`. The number of embeddings is `NumberField.Embeddings.card`. The library counts real embeddings and complex pairs as infinite places, by `NumberField.InfinitePlace.nrRealPlaces` and `NumberField.InfinitePlace.nrComplexPlaces`. @thm:nfld-integral-basis is `NumberField.RingOfIntegers.basis`, with the rank in `NumberField.RingOfIntegers.rank`, and `NumberField.integralBasis` is the same basis over $\mathbb{Q}$. @thm:nfld-bounded is `NumberField.Embeddings.finite_of_norm_le`, stated for the integers of one field. @thm:nfld-kronecker is `NumberField.Embeddings.pow_eq_one_of_norm_le_one`. The house is `NumberField.house`, and $\mu_K$ and $w_K$ are `NumberField.Units.torsion` and `NumberField.Units.torsionOrder`.

## Other books

[@marcus2018, Chapter 2] covers number fields and number rings, with many exercises. [@stewarttall2015] starts from algebraic numbers and treats quadratic and cyclotomic fields early. [@neukirch1999, Chapter I] is shorter and more general, and it reaches ideals in a few pages.
