---
title: Notes
---

## History

The order $6$ was the first order that is not a prime power. Tarry showed in 1900 that there is no pair of orthogonal Latin squares of order $6$. By a result of Bose from 1938, it follows that there is no plane of order $6$. Lam, Thiel and Swiercz tell this in the first paragraph of their paper [@lam1989]. Bruck and Ryser name the same result of Tarry at the start of their paper of 1949 [@bruck1949].

The Theorem 1 of Bruck and Ryser has the condition in another form [@bruck1949]. It asks that $n \equiv 1$ or $2 \pmod 4$, and that the square-free part of $n$ has a prime factor of the form $4k + 3$. The two forms agree by @lem:fnpl-two-squares. The proof in their paper uses the theory of Minkowski and Hasse on the rational equivalence of quadratic forms. They also note that for the same orders there is no complete set of orthogonal Latin squares. Moorhouse writes that for the orders $14, 21, 22, 30, 33$ the result was new in 1949 [@moorhouse2007].

Segre wrote in his paper of 1955 that Järnefelt and Kustaanheimo had guessed the theorem on ovals, and that a review had called their guess "implausible" [@segre1955]. He also wrote that the theorem fills a gap in the axioms for congruence in a finite plane that Kustaanheimo had set up. We did not open the papers of Järnefelt and Kustaanheimo.

Singer made the cyclic collineations of $\mathbf{P}^2(\mathbb{F}_q)$, and Hall proved the theorem on multipliers. Moorhouse gives the two results as Theorems 15.5 and 15.7 of his notes [@moorhouse2007]. We did not open the papers of Singer and of Hall. Alexeev and Mixon tell a story about the paper of Hall of 1947 [@alexeevmixon2025]. A Sidon set is a set of integers in which the differences of two different elements are all different. Erdős asked many times whether each finite Sidon set is part of a finite planar difference set. Hall had already given a set that is not, three decades before Erdős asked. Alexeev and Mixon found this only by accident, and they checked both Hall's set and their own set in Lean.

The work on the code of a plane of order $10$ began in 1970, and the search ended in 1989 [@lam1989]. @sec:fnpl-ten gives its steps with the sources, and @fig:fnpl-timeline puts them on a time axis. The hard cases of 1989 ran on a CRAY-1A supercomputer [@lam1989]. The certificates of 2020 and 2021 let another program check each case again [@bright2020; @bright2020b; @bright2020c; @bright2021].

## Where it goes

Chapter 6 builds planes of order $9$ that are not Desarguesian, from quasifields and spreads. There the order is a prime power, but the plane is not $\mathbf{P}^2(\mathbb{F}_9)$. The rank of the incidence matrix over $\mathbb{F}_3$ is one way to tell such planes apart, and Moorhouse uses it for the Hall plane of order $9$ [@moorhouse2007]. Chapter 8 makes a generalized quadrangle from a hyperoval of $\mathbf{P}^2(\mathbb{F}_q)$ for even $q$. Chapter 9 counts with the eigenvalues of a matrix, as @prop:fnpl-matrix does here.

Difference sets in all groups, block designs and the theorem of Bruck, Ryser and Chowla belong to the planned volume D19. Codes in general belong to D5. This chapter has only the case of planes.

Mathlib [@mathlib2026] has the theorem of Lagrange as `Nat.sum_four_squares`, and the theorem of Wilson as `ZMod.wilsons_lemma`. It has the theorem that a prime $p$ with $p \not\equiv 3 \pmod 4$ is a sum of two squares as `Nat.Prime.sq_add_sq`. It has the order of a plane as `Configuration.ProjectivePlane.order`, and the count of points as `Configuration.ProjectivePlane.card_points`. It has no theorem of Bruck and Ryser, no ovals, no difference sets of planes and no codes of planes.

## Other books

The notes of Moorhouse [@moorhouse2007] are free to read and cover most of this chapter. They prove the theorem of Bruck and Ryser in the spirit of the paper of 1949, with the theory of rational quadratic forms, and they say that this proof is not self-contained. They also prove Segre's theorem, the theorems of Singer and of Hall, and the results on codes. A table in the notes lists the known planes of small order. Moorhouse notes that not each plane has ovals: four of the twenty-two known planes of order $16$ have no hyperovals and so no ovals [@moorhouse2007]. The paper of Lam, Thiel and Swiercz [@lam1989] is short and easy to read, and it tells how a large search can be trusted. The papers of Bright and his coauthors [@bright2020; @bright2021] show how the same search is done today with certificates that another program checks.
