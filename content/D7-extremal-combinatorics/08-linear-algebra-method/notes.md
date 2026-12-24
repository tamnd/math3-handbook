---
title: Notes
---

## History

Fisher proved his inequality for block designs in 1940 [@fisher1940]. K. N. Majumdar removed the condition on the sizes in 1953 [@majumdar1953]. E. R. Berlekamp studied sets with even intersections in 1969 [@berlekamp1969], and the towns with their clubs are a later form of these questions. R. L. Graham and H. O. Pollak proved their theorem in 1971, in a paper on routing in telephone networks [@grahampollak1971]. H. Tverberg gave the short proof in 1982 [@tverberg1982].

The method with polynomials for sets of points began with D. G. Larman, C. A. Rogers and J. J. Seidel in 1977 [@larman1977]. A. Blokhuis added the extra polynomials [@blokhuis1984]. D. K. Ray-Chaudhuri and R. M. Wilson used inclusion matrices in their work on designs [@raychaudhuri1975]. P. Frankl and Wilson found the form modulo a prime, and they gave the first two uses in this chapter, the Ramsey graphs and the chromatic number of space [@franklwilson1981]. Erdős had shown in 1947 that much larger Ramsey graphs exist [@erdos1947], but his proof does not name one. V. Grolmusz showed in 2000 that the bound fails modulo 6 [@grolmusz2000]. His families are the ones of @exr:ldim-mod-six.

K. Borsuk asked his question in 1933 [@borsuk1933]. The answer of J. Kahn and G. Kalai is a paper of three pages [@kahnkalai1993]. It gives the dimension 1325. For some time there was a doubt about a factor in the count for this dimension. T. Jenrich went through the count in a preprint of 2018, which is not refereed, and confirmed it [@jenrich2018]. You have the full proof in @sec:ldim-borsuk. A. Nilli made the dimension smaller, to 946, in a note of two pages [@nilli1994]. A. Hinrichs and C. Richter reached 298 [@hinrichs2003]. A. V. Bondarenko found a two-distance set of 416 points in dimension 65 that needs at least 84 parts [@bondarenko2014]. T. Jenrich and A. E. Brouwer took 352 of these points in dimension 64, and they need at least 71 parts [@jenrich2014]. This is the smallest dimension in a refereed paper that we know in December 2026.

Two texts of 2026 claim more. Neither is refereed, and nothing in this chapter depends on them. A manuscript of May 2026 by M. Grinsztajn claims a set of 321 points in dimension 63 that needs at least 65 parts [@grinsztajn2026]. A preprint of September 23, 2026 by OpenAI claims an infinite compact set in dimension 9 that is not a union of ten sets of smaller diameter [@openai2026g].

B. Bollobás proved the inequality for set pairs in 1965 [@bollobas1965], and he asked for the smallest weakly saturated graphs in 1968 [@bollobas1968]. L. Lovász brought subspaces and exterior products to this circle of questions in 1977 [@lovasz1977]. The skew form with sets is in a paper of Frankl of 1982 [@frankl1982]. G. Kalai proved the bound for weakly saturated graphs with the theory of rigid frames [@kalai1984]. N. Alon treated sets that split into parts [@alon1985a], as in @exr:ldim-parts.

## Where it goes

Chapter 9 of this volume uses polynomials again. There the zeros of a polynomial do the work, and the dimension count is only the first step. The design theory of D19 starts from the inequality of Fisher, and the inclusion matrices return there. D5 proves that inequality for designs in the theory of codes, and it treats Steiner systems. The subspaces $U \subseteq U^{\perp}$ of @thm:ldim-eventown are the self-orthogonal codes of D5. D3 studies graphs with the eigenvalues of their matrices, and the remark on negative eigenvalues in @sec:ldim-graham-pollak belongs there. The vectors of all products $x_i x_j$ are a first example of the tensor product of A2.

## Other books

J. Matoušek collected short uses of linear algebra in [@matousek2010]. The book is easy to read, and it has Oddtown, the theorem of Graham and Pollak and Borsuk's problem. S. Jukna treats the method in Chapters 13 and 14 of [@jukna2011], with uses in computer science. M. Aigner and G. M. Ziegler give the theorem of Graham and Pollak and the counterexample to Borsuk's problem in [@aigner2018]. The lecture notes of L. Babai and P. Frankl [@babai1992] are the classic source for the whole subject.

Mathlib has the linear algebra of this chapter [@mathlib2026]. The bound for independent vectors is `LinearIndependent.fintype_card_le_finrank`, and @exr:ldim-lean uses it. The determinant with powers of numbers is `Matrix.det_vandermonde`.
