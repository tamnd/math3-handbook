---
title: Notes
---

## History

Cayley asked in 1879 which root of a polynomial Newton's method finds from a given complex start, solved the quadratic case and found the cubic hard [@cayley1879]. Böttcher showed in 1904 that a polynomial near $\infty$ is conjugate to a power map [@bottcher1904]. The theory of iteration began with the memoirs of Julia [@julia1918] and Fatou [@fatou1919], with Montel's normal families as the tool. Julia wrote his for the Grand Prix of the Paris Academy of 1918. They proved complete invariance, the density of repelling cycles and backward orbits, that each attracting cycle attracts a critical point, and the dichotomy of @thm:jul-dichotomy. Julia's memoir won the prize. Fatou's work, in three long parts, appeared at the same time, and the two had reached many of the same results independently. Montel's theorem on omitted values gave them the tool that makes the Julia set large. The subject then slept for sixty years. Computer pictures woke it: Brooks and Matelski drew the set of parameters in 1978 [@brooks1981], and Mandelbrot drew and studied it in 1980 [@mandelbrot1980]. Douady and Hubbard proved that $M$ is connected and built its combinatorics in the Orsay notes [@douady1982; @douady1984]. Shishikura proved that $\partial M$ has dimension $2$ [@shishikura1998], and Klebanoff explained the $\pi$ in the escape counts near the cusp [@klebanoff2001].

## Where it goes

N41, Holomorphic Dynamics, takes up rational maps on the Riemann sphere with the tools of N29. There Böttcher coordinates and external rays describe $J_c$ and $M$, Sullivan's theorem says that every component of the Fatou set is eventually periodic, and the open question of the local connectivity of $M$ returns.

## Other books

[@devaney2003] treats the quadratic family in the real and the complex case at the level of this chapter. [@carleson1993] is a short graduate course, and [@milnor2006] the standard one; both prove @thm:jul-dichotomy and Montel's theorem on omitted values.

In Mathlib [@mathlib2026], `Function.IsFixedPt` is a fixed point and `Function.IsFixedPt.iterate` keeps it fixed under iterates, while `Function.iterate_add_apply` splits $f^{m+n}$ (@exr:jul-lean). `Polynomial.Chebyshev.T_two` and `Polynomial.Chebyshev.T_mul` give the Chebyshev polynomials behind @thm:jul-chebyshev, and `Polynomial.newtonMap` is the Newton map of the last section. Julia sets, the Mandelbrot set and the Fatou set are not yet in Mathlib.
