---
title: Notes
---

## History

The idea of a class is older than the ideal. Gauss sorted the binary quadratic forms of a discriminant into finitely many classes, as Chapter 8 tells. Kummer introduced ideal prime factors for the integers built from a root of unity of prime order in 1847 [@kummer1847]. He called two ideal numbers equivalent when they become true numbers after a multiplication by the same ideal number [@kummer1847, page 353], and the number of the classes entered his work on Fermat's last theorem. Dedekind replaced the ideal numbers by ideals in 1871, and so the classes were defined for every number field [@dedekind1871].

The bound with the factor $\frac{n!}{n^n}(\frac4\pi)^{r_2}$ comes from the geometry of numbers. In 1891 Minkowski applied his bound for the minimum of a quadratic form to ideals [@minkowski1891]. Hurwitz deduced the finiteness from a lemma like @lem:fcls-hurwitz in 1895, as the first step of a new foundation of the theory of ideals [@hurwitz1895a]. He returned to the lemma in 1919 [@hurwitz1919]. With Minkowski's theorem on linear forms he showed that for $n > 1$ multiples $t < \sqrt{\lvert d_K\rvert}$ are enough.

Hilbert studied the unramified extensions of a number field with an abelian Galois group. Around 1900 he stated the theorems that he expected for them in general. They stand in the last section of the version of 1902 of his paper on relatively Abelian fields [@hilbert1898]. They were proved later by others, and the field of @sec:fcls-s-integers carries his name.

The equation $x^2 + d = y^3$ is often called Mordell's equation, because he studied it in a long paper of 1914 [@mordell1914]. The method of @thm:fcls-cubes is a variant of what Euler did for $d = 2$. Mordell showed later that for every integer $d \neq 0$ the equation has only finitely many integer solutions [@mordell1923], and T4 looks at such equations as elliptic curves.

@exr:fcls-nagell is close to a theorem of Nagell. For every positive integer $n$ there are infinitely many imaginary quadratic fields whose class number is divisible by $n$ [@nagell1922]. The conjecture of @exr:fcls-cohen-lenstra is from 1984 [@cohenlenstra1984]. Cohen and Lenstra start from a simple rule: a finite abelian group $G$ of odd order should occur as the odd part of the class group with a frequency proportional to $1/\lvert\operatorname{Aut}(G)\rvert$. From this rule they derive the share $c_p$ and many other numbers.

## Where it goes

Chapter 7 proves the second finiteness theorem, on the units. With it @lem:fcls-real-generator extends to all number fields, so a program can decide whether an ideal is principal. Chapter 8 counts the classes of quadratic fields again with reduced forms, and its class number algorithm is much faster than ours. Chapter 9 needs only the question whether the prime $p$ divides the class number of $\mathbb{Q}(\zeta_p)$. The argument with a cube root in @thm:fcls-cubes returns there with a $p$-th root. Chapter 10 proves a formula for $h_K$ with the residue of the zeta function of $K$. It explains why $h_K$ for imaginary quadratic fields grows roughly like $\sqrt{\lvert d_K\rvert}$ in @fig:fcls-growth. The Hilbert class field is a subject of T6.

In Mathlib [@mathlib2026] the class number is `NumberField.classNumber`, and `NumberField.classNumber_eq_one_iff` says that it is $1$ exactly when the ring of integers is a principal ideal ring. The first claim of @thm:fcls-finite is `NumberField.exists_ideal_in_class_of_norm_le`. The finiteness itself is proved there in the second way, with `ClassGroup.fintypeOfAdmissibleOfFinite`. The word *admissible* stands for the pigeonhole step of @lem:fcls-hurwitz, stated in a form that covers number fields and function fields together. The ring $\mathcal{O}_{K,S}$ is `Set.integer`, and the library also shows that it is a localization and a Dedekind domain. We found no version of @thm:fcls-cubes there.

## Other books

[@marcus2018, Chapter 5] proves the finiteness first with a rough constant and then with the Minkowski bound, and it has many class groups as exercises. [@stewarttall2015] computes class groups of quadratic and cyclotomic fields by hand. [@irelandrosen1990, Chapter 12] uses the proof with Hurwitz's lemma, so it needs no geometry of numbers. [@cohen1993, Chapter 5 and Section 6.5] gives the algorithms for large discriminants.
