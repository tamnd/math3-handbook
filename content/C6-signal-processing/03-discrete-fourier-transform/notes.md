---
title: Notes
---

## History

Cooley and Tukey published in 1965 the transform for a length that is a product of factors [@cooley1965]. The idea was older. A note of Gauss from about 1805, not published in his life, has such a method, as Heideman, Johnson and Burrus showed [@heideman1984]. Stockham used the fast transform for long convolutions in 1966 [@stockham1966]. Rader treated prime lengths in 1968 [@rader1968], and Bluestein all lengths in 1970 [@bluestein1970]. Duhamel and Hollmann described the split radix in 1984 [@duhamelhollmann1984]. A paper of Harris of 1978 compares many windows by common measures, and it uses the test of a weak tone beside a strong one [@harris1978].

Schuster introduced the periodogram in 1898, to test a supposed period of 26 days in the weather [@schuster1898]. He already asked how large an ordinate chance can produce. Fisher found in 1929 the exact law of the largest ordinate divided by the sum of all of them [@fisher1929]. Welch averaged overlapping segments in 1967 [@welch1967].

Strang proposed circulant preconditioners in 1986 [@strang1986]. Chan and Strang proved in 1989 that the eigenvalues cluster at 1 [@chanstrang1989].

## Where it goes

Chapter 4 designs filters, and @alg:fftp-overlap-add runs them on long signals. Chapter 6 treats noise that is not white. Its Toeplitz systems for prediction have a special right side, and there a direct method with order $N^2$ operations is common. Chapter 8 measures only a few numbers of a sparse signal, some of them entries of its transform.

Uneven sample times (@sec:smpl-irregular) need another fast transform, which combines an ordinary one with a smooth window. The book of Plonka, Potts, Steidl and Tasche treats it [@plonka2023].

## Other books

[@oppenheimschafer2010, Chapters 8 to 10] treats the transform, its algorithms and the analysis of signals with windows, with many examples from engineering. [@golubvanloan2013, Chapter 4] has direct methods for Toeplitz systems and more on circulant matrices. The proof of @thm:fftp-rounding follows the plan of [@higham2002, Chapter 24], where you also find circulant systems with rounding errors.

Mathlib has the transform on $\mathbb{Z}/N\mathbb{Z}$ as `ZMod.dft`, with the sum in `ZMod.dft_apply` and the double transform in `ZMod.dft_dft` [@mathlib2026]. Circulant matrices are `Matrix.circulant`, and `Matrix.circulant_mul` says that their product is circulant. The standard normal law on a Euclidean space is `ProbabilityTheory.stdGaussian`. We found no fast transform, no statement like @thm:fftp-bluestein and no periodogram in Mathlib. A Lean module for this chapter would be `Math3/C6/Ch03DiscreteFourier.lean`.
