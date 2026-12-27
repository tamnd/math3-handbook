---
title: Notes
---

## History

Rademacher introduced his functions in a paper on orthogonal series [@rademacher1922]. Khinchin proved the inequality with his name in 1923, when he studied the binary digits of numbers [@khinchin1923]. Szarek found the best constant for $p = 1$ [@szarek1976], and Haagerup found the best constants for all exponents [@haagerup1981]. The proof for $p = 1$ in the solution of @exr:hlp-best-constant is from Latała and Oleszkiewicz [@latalaoleszkiewicz1994].

Littlewood and Paley announced the theorem on dyadic blocks of Fourier series in 1931 [@littlewoodpaley1931]. The proofs came in two more papers, in 1937 and 1938 [@littlewoodpaley1937; @littlewoodpaley1938]. In 1932 Paley proved the theorem on dyadic blocks for series of products of Rademacher functions [@paley1932]. Marcinkiewicz and Zygmund extended bounds of a linear operator to lists of functions [@marcinkiewiczzygmund1939]. The first proofs used analytic functions, so they stayed in one variable. Stein carried the theory to $\mathbb{R}^n$ in 1958 [@stein1958; @stein1961]. The bounds for lists of maximal functions are from Fefferman and Stein [@feffermanstein1971]. Rubio de Francia proved in 1985 that the square function of arbitrary disjoint intervals is bounded for $p \ge 2$ [@rubiodefrancia1985].

## Where it goes

Chapter 6 uses the pieces to prove that a function $m$ is a multiplier on $L^p$ when it is smooth on each octave, uniformly in the octaves. In Chapter 7 the square of $t \, \partial_t u$ gives a measure on the half-space, which describes the functions of bounded mean oscillation. In Chapter 8 the area integral describes the Hardy space, which takes the place of $L^1$ in @thm:hlp-g-function. The Haar functions (@prop:hilb-haar-complete) divide a function by scales too, but they have jumps. C6 builds other wavelets with compact support, those of Daubechies. N22 uses such bounds for equations that change in time.

## Other books

[@stein1970, Chapter IV] begins with the functions $g(f)$ and $Af$, and [@duoandikoetxea2001, Chapter 8] and [@grafakos2014, Chapter 6] begin with the pieces.

Mathlib has the Fourier transform of Schwartz functions and Plancherel's theorem [@mathlib2026], but no Littlewood-Paley decomposition.
