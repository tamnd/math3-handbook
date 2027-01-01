---
title: Summary
---

- The quadric $u_1 v_1 = u_2 v_2$ in $\mathbf{P}^3(F)$ is a grid of $|F| + 1$ rows and $|F| + 1$ columns, and a point off a line is collinear with exactly one point of it (@ex:shlt-grid).
- An axiomatic polar space is a partial linear space with a line, in which each line has at least three points (@def:shlt-polar-space). A point off a line is collinear with one or with all points of it, and no point is collinear with all points. Its rank is the length of the longest chain of singular subspaces (@def:shlt-rank). In rank $2$ the case "all" never occurs (@prop:shlt-rank-two).
- The totally singular subspaces of a nondegenerate alternating or Hermitian form, or of a quadratic form as in case (c), form a polar space (@thm:shlt-forms). Its rank is the largest dimension $r$ of a totally singular subspace.
- Each singular subspace of an axiomatic polar space is a projective space (@thm:shlt-singular).
- In finite rank $n$ a point outside a maximal singular subspace $M$ sees a hyperplane of $M$ (@thm:shlt-maximal). All maximal singular subspaces have the dimension $n - 1$, and some two of them are disjoint. The residue of a point is a polar space of rank $n - 1$ (@prop:shlt-residue).
- A form over $\mathbb{F}_q$ splits into $r$ hyperbolic planes and a space without singular vectors (@lem:shlt-split). With $e = d + c$ there are $(q^n - 1)(q^{n + e - 1} + 1)/(q - 1)$ singular points and $\prod_{i = 0}^{n - 1} (q^{i + e} + 1)$ maximal totally singular subspaces (@thm:shlt-counts).
- The maximal totally singular subspaces of $x_1 y_1 + \dots + x_n y_n$ fall into two families, and each subspace of dimension $n - 1$ lies in one member of each (@thm:shlt-two-families).
- The Klein correspondence $\kappa(\langle u, v \rangle) = \langle u \wedge v \rangle$ maps the lines of $\mathbf{P}^3(F)$ onto the points of the Klein quadric. Two lines meet if and only if their images are collinear, and the two families of planes are the stars and the plane sets (@thm:shlt-klein). Over a division ring the lines of $\mathbf{P}^3(D)$ still form a polar space of rank $3$ (@prop:shlt-line-space).
- Tits proved that a polar space of rank at least $4$ comes from a form or a pseudoquadratic form (@thm:shlt-tits, stated, not proved). In rank $3$ there are two more types.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x \sim y$ | $x$ and $y$ are collinear | @sec:shlt-axioms |
| $x^\perp$, $X^\perp$ | the points collinear with $x$, with each point of $X$ | @sec:shlt-axioms |
| $\langle X \rangle$ | the smallest subspace that contains $X$ | @sec:shlt-axioms |
| $n$ | the rank of a polar space | @sec:shlt-axioms |
| $B$ | the alternating, Hermitian or bilinear form | @sec:shlt-forms |
| $Q$ | a quadratic form | @sec:shlt-forms |
| $\sigma$ | the field automorphism of a Hermitian form | @sec:shlt-forms |
| $r$ | the largest dimension of a totally singular subspace | @sec:shlt-forms |
| $p \perp L$ | $p$ is collinear with all points of $L$ | @sec:shlt-singular |
| $e$ | the number $d + c$ of a family of forms | @sec:shlt-counts |
| $P_n$, $M_n$ | the numbers of points and of maximal subspaces in rank $n$ | @sec:shlt-counts |
| $\mathcal{M}$ | the totally singular subspaces of dimension $n$ | @sec:shlt-klein |
| $c(U, U')$ | $n - \dim(U \cap U')$ | @sec:shlt-klein |
| $\kappa$ | the Klein correspondence | @sec:shlt-klein |
| $e_{ij}$, $x_{ij}$ | the basis $e_i \wedge e_j$ of $\Lambda^2 E$ and its coordinates | @sec:shlt-klein |
| $[p, W]$ | the lines through $p$ in the plane $W$ | @sec:shlt-klein |
| $\mathrm{St}(p)$, $\mathrm{Pl}(W)$ | the lines through $p$, the lines in $W$ | @sec:shlt-klein |
| $K_0$ | the set of the elements $x + \sigma(x)$ | @sec:shlt-classification |
