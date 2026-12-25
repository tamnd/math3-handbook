---
title: Notes
---

## History

Kummer factored the primes in $\mathbb{Q}(\zeta_p)$ before there were ideals. He found that the factors of $q \neq p$ are ruled by the order of $q$ modulo $p$, and he named his factors ideal prime numbers [@kummer1847]. Dedekind carried this to every number field. In 1878 he proved @thm:ramk-kummer-dedekind and @thm:ramk-criterion, and he gave the cubic field of @prop:ramk-no-power-basis [@dedekind1878]. In 1882 he introduced the different and proved its relation to the discriminant [@dedekind1882].

Hilbert studied the primes of a Galois extension by subgroups of its group in 1894 [@hilbert1894a]. The names decomposition group and inertia group are translations of his *Zerlegungsgruppe* and *Trägheitsgruppe*, and he used them again in his report of 1897 [@hilbert1897]. Frobenius published his theorem on the densities of the cycle types in 1896 [@frobenius1896]. Chebotarev proved the form for conjugacy classes [@chebotarev1926].

## Where it goes

Chapter 5 shows that a field other than $\mathbb{Q}$ has a ramified prime. Chapter 8 writes the rule of @prop:ramk-quadratic with one function of $p$, the character of the field. Chapter 9 uses @thm:ramk-cyclotomic for the arithmetic of the cyclotomic fields, and Chapter 10 turns the shapes of all primes into a product, the zeta function of $K$. The question which primes split completely in an abelian extension of any number field is the subject of class field theory.

In Mathlib [@mathlib2026], @thm:ramk-fundamental is `Ideal.sum_ramification_inertia_eq_finrank`. The theorem of Kummer and Dedekind is `KummerDedekind.normalizedFactorsMapEquivNormalizedFactorsMinPolyMk`, and for number fields there is `NumberField.Ideal.primesOverSpanEquivMonicFactorsMod`. @thm:ramk-discriminant is `NumberField.not_dvd_discr_iff_isUnramifiedIn`, and @thm:ramk-different-norm is `NumberField.absNorm_differentIdeal`. The equation $efg = [L : K]$ is `Ideal.ncard_primesOver_mul_ramificationIdxIn_mul_inertiaDegIn`, and the property @eq:ramk-frobenius is `IsArithFrobAt`.

## Other books

[@marcus2018, Chapters 3 and 4] treats the same subject in the same order, with the Galois theory in its own chapter and many exercises. [@neukirch1999, Chapter I] is shorter and works with extensions of Dedekind domains, and Chapter III there treats the different and the discriminant. [@cox2013] begins with the primes of the form $x^2 + ny^2$ and leads from them to class field theory.
