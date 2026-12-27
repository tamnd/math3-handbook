---
title: Notes
---

## History

In the eighteenth century Leonhard Euler used divergent series freely. He gave $1 - 1 + 1 - \cdots$ the value $\frac12$, he found the values of $1 - 2^m + 3^m - \cdots$ and saw from them the functional equation of the zeta function, and he attached a number to $1 - 1! + 2! - 3! + \cdots$ in several ways. His idea was that a series comes from an expression, and that the value of the expression is the sum. Hardy tells this story and explains which of the calculations a modern definition covers [@hardy1949].

In the nineteenth century, after the work of Abel and Cauchy, divergent series were mostly avoided. Definitions brought them back. In 1882 Otto Hölder repeated the means of the partial sums and compared their limit with Abel's limit [@holder1882a]. In 1890 Ernesto Cesàro introduced means of higher orders for the product of two series [@cesaro1890]. @exr:smby-cauchy-product is the first case of his theorem. Émile Borel published a long memoir on his methods in 1899 [@borel1899].

The general theory with matrices began with Otto Toeplitz, who characterized the regular triangular matrices in 1911 [@toeplitz1911]. Louis Silverman wrote a book on such definitions in 1913 [@silverman1913], and the theorem now has both names. Hugo Steinhaus showed in 1911 that no regular matrix sums all sequences of zeros and ones [@steinhaus1911]. The means of @sec:smby-norlund have the name of Niels Erik Nörlund, but Georgy Voronoi had defined them before him [@woronoi1932]. Stanisław Mazur and Władysław Orlicz studied which sequences a matrix can sum. They gave their main results without proofs in 1933, and the proofs in 1954 [@mazurorlicz1954].

## Where it goes

Chapter 4 goes the opposite way: it finds conditions under which a summable series converges, and it proves the prime number theorem with such a theorem. Chapter 5 returns to $\sum (-1)^n n! \, x^n$ and to the wider method of Borel, where the series is the asymptotic expansion of a function. The smooth cutoffs of @sec:smby-cutoff come back in Chapter 11 with Mellin transforms, and there each term of the expansion belongs to a pole.

In physics, a sum such as $1 + 2 + 3 + \cdots$ is given a finite part by a cutoff or by the zeta function. @thm:smby-smooth-cutoff shows why the two finite parts agree, and also that a term with $N^2$ was left out.

## Other books

[@hardy1949] is the classical book on the subject, and it treats all methods of this chapter and many more. [@knopp1990, Chapters 8 and 13] is an easier introduction, with many examples of the Euler transform. [@korevaar2004, Chapter 1] introduces the methods of Cesàro, Abel and Lambert together with the first Tauberian theorems.

Mathlib [@mathlib2026] has Abel's limit theorem, as `Real.tendsto_tsum_powerSeries_nhdsWithin_lt` for real series and as `Complex.tendsto_tsum_powerSeries_nhdsWithin_stolzSet` for complex series in a sector at 1. The theorem `Filter.Tendsto.cesaro` says that the means of a convergent sequence keep its limit. The Banach-Steinhaus theorem is `banach_steinhaus`. Mathlib has no summability methods for divergent series, so the theorem of Silverman and Toeplitz, the orders of Cesàro and the methods of Borel, Euler and Nörlund are not there.
