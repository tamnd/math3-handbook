---
title: Dedekind zeta functions and the analytic class number formula
---

The sum $1 - \frac13 + \frac15 - \frac17 + \cdots$ is $\frac{\pi}{4}$. What do the odd numbers have to do with a circle? The answer is a count of the ideals of $\mathbb{Z}[i]$ (@fig:dzet-opening). The count sees the area of a disc, and it sees which primes split. Does the same idea work for every number field, and what takes the place of $\frac{\pi}{4}$?

::: figure fig:dzet-opening {fig=t2-dzet-opening width=0.95}
Left: the partial sums of the series and the value $\frac{\pi}{4}$ (dashed). Right: the $36$ Gaussian integers $\alpha \neq 0$ with $\operatorname{N}(\alpha) \leq 10$. They generate $9$ ideals, since four associates generate the same ideal.
:::

The answer is the milestone of this volume. The ideals of norm at most $X$ in $\mathcal{O}_K$ grow like a constant times $X$. The constant contains the discriminant, the regulator, the number of roots of unity and the class number. It is the residue of the zeta function of $K$, which is built from the prime ideals.

## Goals

After this chapter you can:

- find the pole of a Dirichlet series from the growth of its coefficients;
- count lattice points in a large body, and ideals of norm at most $X$, with a bound for the error;
- prove the analytic class number formula, and compute residues with it;
- write the zeta function of $\mathbb{Q}(\zeta_m)$ as a product of L-functions, and deduce Dirichlet's theorem on primes in progressions;
- compute the class number of an imaginary quadratic field from a finite sum;
- find the density of the primes that split completely in a Galois extension of $\mathbb{Q}$.

## Prerequisites

You need the [[norm-of-ideal|norm of an ideal]] (Chapter 3), the splitting of primes (Chapter 4), and the lattice of an ideal with its covolume (Chapter 5). You also need the finite [[ideal-class-group|class group]] (Chapter 6), and [[fundamental-units|fundamental units]] and the [[regulator-number-field|regulator]] (Chapter 7). Section 7 uses the character $\chi_d$ (Chapter 8), and Section 6 the splitting in $\mathbb{Q}(\zeta_m)$ (Chapter 9). From T1 you need quadratic reciprocity and the square of the Gauss sum, and from N1 Abel's theorem on power series. From N5 you need [[holomorphic-function|holomorphic functions]] and the zeta function $\zeta(s)$, from N2 the change of variables in integrals, and from A3 the structure of finite abelian groups. Section 8 quotes Chebotarev's theorem from A5.

In this chapter $s$ is a complex variable, and $\log$ is the real logarithm of a positive number. For a number field $K$ of degree $n$ and signature $(r_1, r_2)$ we write $d_K$, $h_K$, $R_K$ and $w_K$ for the discriminant, the class number, the regulator and the number of roots of unity. Sums and products over $p$ run through the prime numbers. In estimates $O(1)$ is a bounded function of $s$.
