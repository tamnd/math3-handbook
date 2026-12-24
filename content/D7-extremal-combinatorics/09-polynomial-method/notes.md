---
title: Notes
---

## History

The theorem of C. Chevalley of 1935 [@chevalley1935] and the bound of Schwartz and Zippel are early uses of the degree of a polynomial for counting. N. Alon, S. Friedland and G. Kalai used polynomials over finite fields for regular subgraphs in 1984 [@alonfriedland1984]. N. Alon and Z. Füredi covered the cube in 1993 [@alonfuredi1993]. In 1999 Alon stated the Combinatorial Nullstellensatz as a tool of its own, with many applications [@alon1999]. J. Olson's theorem on groups whose order is a power of a prime is from 1969 [@olson1969].

B. Davis and D. Maclagan tell the story of the game with 81 cards [@davismaclagan2003]. R. Meshulam brought Fourier analysis to cap sets in 1995 [@meshulam1995], and M. Bateman and N. Katz went a step further in 2012 [@batemankatz2012]. In May 2016 E. Croot, V. Lev and P. Pach made their paper on $\mathbb{Z}_4^n$ public [@crootlevpach2017]. In the same month J. Ellenberg and D. Gijswijt found, independently of each other, how to use the lemma for $\mathbb{F}_3^n$, and they published the result together [@ellenberggijswijt2017]. T. Tao gave the symmetric form in a post of May 18, 2016 [@tao2016slice]. E. Naslund and W. Sawin used it for sunflowers in the same year [@naslundsawin2017].

The lower bounds have their own history. Y. Edel built large caps as unions of products [@edel2004], and F. Tyrrell continued this work [@tyrrell2023]. The three sets of @ex:capm-dimension-150 are an example of the method in its simplest form. The later records come from computer searches [@romeraparedes2024].

## Where it goes

Chapter 12 counts sets without a given pattern with containers. D8 Additive Combinatorics uses the bound for cap sets next to Fourier analysis, and it is the home of the theorem of Cauchy and Davenport in @exr:capm-cauchy-davenport. D23 uses polynomials that are zero on a given set of points to bound incidences.

## Other books

Zhao presents the bound for cap sets with slice rank in a chapter on progressions [@zhao2023]. Jukna has chapters on the polynomial method and on linear algebra in combinatorics [@jukna2011]. The original paper of Alon is easy to read after this chapter [@alon1999].

Mathlib has the Combinatorial Nullstellensatz as `MvPolynomial.combinatorial_nullstellensatz_exists_eval_ne_zero`. It has the theorem of Chevalley and Warning as `char_dvd_card_solutions` for one polynomial, with a version for several polynomials [@mathlib2026]. As far as we could find, it does not have slice rank or the bound for cap sets. S. Dahmen, J. Hölzl and R. Lewis checked the bound of Ellenberg and Gijswijt in Lean in 2019 [@dahmen2019].
