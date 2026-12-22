---
title: Notes
---

## History

Gabor asked in 1946 for a description of a sound in time and frequency together, and he expanded signals in Gaussian atoms on a lattice of cells of area $1$ [@gabor1946]. Wigner found his distribution in 1932 for the statistical mechanics of quantum systems [@wigner1932]. Ville brought it to signals in 1948, together with the analytic signal. We cite the English translation [@ville1958]. Hudson's theorem is from 1974 [@hudson1974].

Duffin and Schaeffer defined frames in 1952, in a paper on nonharmonic Fourier series [@duffinschaeffer1952]. Daubechies, Grossmann and Meyer made them a tool of signal analysis in 1986, with the windows of @thm:tfrq-painless [@daubechiesgrossmannmeyer1986]. Balian in 1981 and Low in 1985 found the obstacle at area $1$ [@balian1981; @low1985]. Battle's proof appeared in 1988 [@battle1988].

Griffin and Lim published their algorithm in 1984 [@griffinlim1984]. Princen and Bradley showed in 1986 how the mirror terms of neighboring blocks cancel [@princenbradley1986].

## Where it goes

Chapter 7 replaces the window of fixed length by one that is short for high and long for low frequencies. These are the wavelets, and they have good orthonormal bases. Chapter 9 uses systems with a surplus on purpose, to write a signal with few coefficients. Phase retrieval returns in Section 12.6 of C4.

## Other books

[@mallat2009, Chapters 4, 5 and 8] treats the plane of time and frequency, frames and local cosines. [@grochenig2001] is the standard text on the mathematics. [@daubechies1992, Chapters 2 to 4] compares frames of moved windows with frames of wavelets. [@oppenheimschafer2010, Chapter 10] treats the short-time transform of records for engineers.

Mathlib has the adjoint of a bounded operator, from which the frame operator is built, as `ContinuousLinearMap.adjoint` [@mathlib2026].
