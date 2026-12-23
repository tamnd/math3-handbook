---
title: Notes and history
---

## History

In 1931 Koopman turned a flow into a group of unitary operators [@koopman1931]. A year later he and von Neumann described weak mixing by the absence of eigenvalues [@koopmanvonneumann1932]. Halmos and von Neumann proved @thm:kpm-halmos-von-neumann in 1942 [@halmosvonneumann1942]. Herglotz found @thm:kpm-herglotz in 1911, for power series with a positive real part [@herglotz1911]. For @thm:kpm-wiener see Wiener's book [@wiener1933].

In 1927 Wiener studied the spectrum of a sequence through its correlations [@wiener1927]. In the second part of the same paper Mahler treated the sequence of the parity of the number of ones in base $2$, and he found the rules @eq:kpm-morse-rules [@mahler1927]. In 1938 Wiener and Wintner built singular measures whose coefficients tend to $0$ [@wienerwintner1938]. Kakutani studied the shifts of sequences of the Thue-Morse kind in 1967 [@kakutani1967].

## Where it goes

Chapter 8 defines entropy, which separates systems with the same operator. Chapter 9 studies isomorphisms, and Chapter 10 factors of a more general kind. Herglotz's theorem is treated again in N8. The spectral theorem for all bounded normal operators is in N12, and the characters of compact groups are in N13. For random processes with a spectral measure see P4.

There are also mixing systems with a function $f$ whose measure $\sigma_f$ has no density, for example some Gaussian systems. A Gaussian system is made from a symmetric measure on the circle. See Chapter 14 of the book of Cornfeld, Fomin and Sinai [@cornfeld1982].

## Other books

The lectures of Halmos are a short early book on the subject [@halmos1956]. Walters treats spectral isomorphism in Chapter 2 and discrete spectrum in Chapter 3 [@walters1982], and Cornfeld, Fomin and Sinai have a whole part on spectra [@cornfeld1982]. Queffélec's book is about substitutions [@queffelec2010]. See also Einsiedler and Ward [@einsiedler2011] and Petersen [@petersen1983].

Mathlib has the operator $U_T$ as the isometry `MeasureTheory.Lp.compMeasurePreservingₗᵢ` [@mathlib2026].
