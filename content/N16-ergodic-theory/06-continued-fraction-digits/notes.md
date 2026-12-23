---
title: Notes and history
---

## History

Gauss found the limit law and stated it in his letter to Laplace of 1812 [@knuth1997; @shallit1992]. Kuzmin gave the first proof in 1928 [@kuzmin1932], and Lévy another one in 1929 [@levy1929]. In 1974 Wirsing found the exact rate [@wirsing1974].

Borel treated the size of the digits in 1909 and again in 1912 [@borel1909; @borel1912]. Between the two papers, Bernstein came to the question from the orbits of planets [@bernstein1911]. Khinchin's theorem on approximation goes back to a paper of 1924 [@khinchin1924b]. In 1926 he treated several numbers at the same time [@khinchin1926]. In 1935 he studied the means of the digits [@khinchin1935], and Lévy studied the denominators in 1936 [@levy1936]. Ryll-Nardzewski derived such results from the ergodic theorem in 1951 [@ryllnardzewski1951]. Lochs compared decimals with continued fractions in 1964 [@lochs1964].

Artin used continued fractions in 1924 to find a mechanical system with dense orbits, on the modular surface [@artin1924b]. Series describes the link between this surface and continued fractions [@series1985]. Nakada gave the invariant densities of a whole family of maps, with the map of @exr:gkm-nearest [@nakada1981].

## Where it goes

Chapter 8 computes the entropy of $G$, which is $\frac{\pi^2}{6 \log 2}$. It uses @lem:gkm-distortion and explains Lochs's number as a quotient of two entropies.

## Other books

Khinchin's small book has the arithmetic and the measure theory [@khinchin1964]. Iosifescu and Kraaikamp treat the problem of Gauss in Chapter 2 and the ergodic theory in Chapter 4 [@iosifescukraaikamp2002]. Einsiedler and Ward treat continued fractions in Chapter 3 [@einsiedler2011].

Mathlib has the continued fraction of a real number as `GenContFract.of`. It has the determinant formula of @prop:gkm-convergents and the convergence of the convergents, but we found no Gauss measure there [@mathlib2026].
