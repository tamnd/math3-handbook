---
title: Notes
---

## History

R. Courant added the square of a constraint to a variational problem in 1943, to solve it by the methods for problems without constraints [@courant1943]. R. Frisch proposed the logarithmic potential for linear programs in a memorandum of 1955 [@frisch1955]. A. Fiacco and G. McCormick built the theory of sequences of problems without constraints, with penalties and barriers, in their book of 1968 [@fiacco1968]. The ill-conditioning of the subproblems led M. Hestenes and M. Powell to the method of multipliers in 1969, each on their own [@hestenes1969; @powell1969]. I. Dikin proposed the affine scaling method for linear programs in 1967 [@dikin1967], and it stayed unknown in the West for twenty years.

L. Khachiyan proved in 1979 that the ellipsoid method solves linear programs in polynomial time [@khachiyan1979], but the method is slow in practice. N. Karmarkar gave a projective method with a polynomial bound in 1984 [@karmarkar1984], and his claims of speed started a large body of work. It was soon seen that his method is close to the barrier method of Frisch, Fiacco and McCormick. J. Renegar gave the first path-following method with $O(\sqrt n \log(1/\varepsilon))$ steps in 1988 [@renegar1988]. S. Mehrotra's predictor-corrector method of 1992 [@mehrotra1992] is the base of most codes for linear programs. Y. Nesterov and A. Nemirovski defined self-concordant functions and extended the theory to cone programs [@nesterov1994]. L. Vandenberghe and S. Boyd surveyed semidefinite programming and its uses in 1996 [@vandenberghe1996].

## Where it goes

Chapter 10 splits the augmented Lagrangian of @sec:ipm-augmented into blocks of variables, which gives the alternating direction method of multipliers (@def:prox-admm). Codes for nonlinear programs with constraints combine the barrier of @sec:ipm-barrier with the line searches and trust regions of Chapter 8, and Chapter 12 meets the problems that are not convex. Semidefinite programs give bounds and approximations for hard combinatorial problems, such as the partition problem of Chapter 4.

## Other books

S. Wright [@wright1997] treats the primal-dual methods for linear programs, with full proofs of the bounds and the practical details. S. Boyd and L. Vandenberghe [@boyd2004, Chapter 11] treat the barrier method, self-concordance and cone programs at the level of this chapter. J. Nocedal and S. Wright [@nocedal2006] give penalties and augmented Lagrangians in Chapter 17, interior point methods for linear programs in Chapter 14 and for nonlinear programs in Chapter 19. Y. Nesterov [@nesterov2018, Chapter 5] gives the theory of self-concordant barriers.
