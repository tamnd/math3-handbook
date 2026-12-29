---
title: Notes
---

## History

Serre showed in 1966 that a complex semisimple Lie algebra is given by generators $e_i, f_i, h_i$ and the relations of its Cartan matrix [@serre1966]. In 1968 Kac defined a Lie algebra by generators and relations for each indecomposable generalized Cartan matrix, in a study of graded algebras of finite growth [@kac1968]. In the same year Moody built such algebras from the matrix, independently [@moody1968]. The definition by the largest ideal that misses $\mathfrak{h}$, used in this chapter, is the one of [@kac1990, Chapter 1]. In 1983 Peterson and Kac proved conjugacy theorems for Cartan and Borel subalgebras, from which $A$ is an invariant of $\mathfrak{g}(A)$ [@petersonkac1983]. We could open only the abstract of that paper.

## Where it goes

Chapter 3 builds an invariant form for symmetrizable $A$. Chapter 4 uses local nilpotence to show that the Weyl group permutes the roots, splits the roots into real and imaginary ones, and proves that the finite type gives finite dimension. Chapter 5 identifies the affine algebras with loop algebras. Chapter 7 proves that Serre's relations generate $\mathfrak{r}$ for symmetrizable $A$, and computes multiplicities.

In Mathlib [@mathlib2026], `Matrix.ToLieAlgebra` is the quotient of a `FreeLieAlgebra` on generators `E i`, `F i`, `H i` by the relations $[H_i, E_j] = a_{ij} E_j$, $[H_i, F_j] = -a_{ij}F_j$, $[E_i, F_j] = \delta_{ij} H_i$, $[H_i, H_j] = 0$ and Serre's relations. So its convention agrees with @eq:gcmx-entry. It has only $n$ elements $H_i$ and no $d$, and it divides by Serre's relations, not by $\mathfrak{r}$. For symmetrizable $A$ it is $\mathfrak{g}'(A)$ only by the theorem of Chapter 7. `CartanMatrix.Realisation` is for the finite type only.

## Other books

[@kac1990, Chapter 1] has the realization, the big algebra and the ideal $\mathfrak{r}$, in the same order as here, and [@kac1990, Chapter 3] proves local nilpotence. [@carter2005] treats the algebras of finite type and the affine Kac-Moody algebras, as its title says.

## Talk about it

1. Why does the definition divide by the largest ideal that misses $\mathfrak{h}$, and not by the ideal of Serre's relations? What would each choice cost?
2. The space $\mathfrak{h}$ is larger than the span of the coroots when $\det A = 0$. Which proofs of this chapter break if you drop the extra elements?
3. The program decides each degree by a finite computation. In what sense is its table a proof, and in what sense is it not?
4. Explain to a friend, in your own words, why an element of $\mathfrak{n}_+$ that commutes with all $f_i$ must be zero, and how this turns the definition into a computation.
5. Small project: run the program of @sec:kmal-examples for the matrices $\begin{pmatrix} 2 & -a \\ -a & 2 \end{pmatrix}$ with $a = 2, 3, 4$, draw the degrees with their multiplicities as in @fig:kmal-grid-hyperbolic, and show the three pictures side by side.
