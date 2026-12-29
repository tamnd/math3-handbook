---
title: "Möbius functions of lattices: the theorems of Weisner and Crapo"
---

D2 Chapter 9 computes the Möbius function of a poset by a recursion over all elements of an interval. In a lattice there are better ways. Each element $a \ne \hat{0}$ cuts the recursion down to the elements whose join with $a$ is $\hat{1}$. The sets of atoms with join $\hat{1}$ determine $\mu(\hat{0}, \hat{1})$, and so do the complements of any one element. This chapter proves these rules and draws consequences. They are the signs of $\mu$ in a semimodular lattice, the value $0$ in many lattices, the reciprocity of the order polynomial and a determinant of H. J. S. Smith. @fig:mfl-partitions shows the first rule at work in the partition lattice $\Pi_4$.

::: figure fig:mfl-partitions {fig=d13-mfl-partitions width=0.9}
The partition lattice $\Pi_4$ by rank. A partition is named by its blocks with more than one element. The pair $a = 12$ is the hollow dot at rank $1$. The five large dots are the partitions $x$ with $x \vee a = \hat{1}$: the top and the four partitions with two blocks that separate $1$ from $2$.
:::

## Goals

After this chapter you can:

- compute in the Möbius algebra of a finite lattice with its basis of orthogonal idempotents;
- use Weisner's theorem to compute $\mu(\hat{0}, \hat{1})$ from the values on smaller intervals;
- prove that the sign of $\mu(x, y)$ in a finite semimodular lattice is $(-1)^{\rho(y) - \rho(x)}$, and say exactly when $\mu(\hat{0}, x)$ is not $0$;
- compute $\mu(\hat{0}, \hat{1})$ from the sets of atoms with join $\hat{1}$, and from the complements of one element;
- move the Möbius function through a closure operator, and prove $\Omega(P, -m) = (-1)^n \, \Omega^{\circ}(P, m)$ for a poset $P$ with $n$ elements.

## Prerequisites

You need the incidence algebra, the zeta function and the Möbius function of D2 Chapter 9 (@def:mob-incidence-algebra, @def:mob-mobius) and its recursion (@prop:mob-recursion). You also need its values on the Boolean lattice and the partition lattice (@thm:mob-boolean, @thm:mob-partition-lattice). From Chapter 4 you need complements and atoms (@def:dml-complement), closure operators (@sec:dml-closure) and semimodular lattices with their rank function (@def:dml-semimodular, @thm:dml-semimodular). @sec:mfl-closures uses the order polynomial of Chapter 2 (@def:lnx-order-polynomial), and the lattice of down-sets and the zeta polynomial of Chapter 5. @sec:mfl-determinant uses determinants from A1.
