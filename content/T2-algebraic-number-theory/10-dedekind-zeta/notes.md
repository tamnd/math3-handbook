---
title: Notes
---

## History

Dirichlet proved his theorem on primes in progressions in 1837 with L-functions [@dirichlet1837]. In the next two years he found the class number formula for binary quadratic forms [@dirichlet1839]. In our language these are the formulas of @sec:dzet-quadratic. Dedekind edited Dirichlet's lectures [@dedekind1871]. In 1871, in Supplement X of the second edition (Section 167), he introduced the zeta function of a number field and its limit at $1$. He explained his ideals to a wider public in [@dedekind1877].

Landau proved in 1903 that the number of prime ideals of norm at most $x$ grows like $x/\log x$ in every number field [@landau1903]. Hecke continued $\zeta_K$ to the whole plane in 1917 [@hecke1917]. A year earlier Bauer had compared two fields by the primes that split in them [@bauer1916]. Perlis studied fields with the same zeta function in 1977 [@perlis1977].

## Where it goes

Kummer's criterion in Chapter 9 rests on the class number formula of $\mathbb{Q}(\zeta_p)$ and @thm:dzet-factorization. T3 studies $\zeta(s)$ and $L(s, \chi)$ in the whole plane, and T4 the L-functions of elliptic curves.

In Mathlib [@mathlib2026] the zeta function of @def:dzet-zeta is `NumberField.dedekindZeta`. The residue is `NumberField.dedekindZeta_residue`, and @thm:dzet-class-number-formula is `NumberField.tendsto_sub_one_mul_dedekindZeta_nhdsGT`, for real $s > 1$. The limit of $I_K(X)/X$ is `NumberField.Ideal.tendsto_norm_le_div_atTop`, without our bound for the error. @thm:dzet-dirichlet is in `Mathlib.NumberTheory.LSeries.PrimesInAP`. We found no finite formula for class numbers there.

## Other books

[@marcus2018] proves the count of ideals and the class number formula on the level of this volume, with many exercises. [@neukirch1999] proves the functional equation, and Chebotarev's theorem, in its Chapter VII. [@washington1997] uses the class number formula for cyclotomic fields.
