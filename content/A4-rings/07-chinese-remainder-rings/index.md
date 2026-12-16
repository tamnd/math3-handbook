---
title: The Chinese remainder theorem for rings
---

Write each of the fifteen numbers $0, 1, \dots, 14$ in the cell of a grid with three rows and five columns. The row of $k$ is its remainder modulo $3$, and the column is its remainder modulo $5$. Each cell then holds exactly one number. This is the Chinese remainder theorem of F1 (@thm:chinese-remainder): a class modulo $15$ is the same thing as a pair of classes modulo $3$ and modulo $5$. @fig:rcrt-opening shows the grid.

::: figure fig:rcrt-opening {fig=a4-rcrt-opening width=0.8}
The fifteen classes of $\mathbb{Z}/15$, each in the cell of its pair of remainders. The rows are the remainders modulo $3$, and the columns are the remainders modulo $5$. The two shaded cells hold $10$, with remainders $(1, 0)$, and $6$, with remainders $(0, 1)$.
:::

The grid also respects the products. The remainders of $k\ell$ are the products of the remainders of $k$ and of $\ell$. So $\mathbb{Z}/15$ and $\mathbb{Z}/3 \times \mathbb{Z}/5$ are the same ring, not only the same set. Two numbers in the grid carry the whole structure. The number $10$ sits at $(1, 0)$ and the number $6$ at $(0, 1)$. They satisfy
$$ 10^2 = 10, \qquad 6^2 = 6, \qquad 10 \cdot 6 = 0, \qquad 10 + 6 = 1 $$
in $\mathbb{Z}/15$. The class at $(a, b)$ is $10a + 6b$.

This chapter proves the theorem for any commutative ring. The moduli become ideals $I_1, \dots, I_k$. The condition $\gcd(m, n) = 1$ becomes $I + J = R$, and the numbers $10$ and $6$ become idempotent elements. The same theorem gives the Chinese remainder theorem of F1 for $R = \mathbb{Z}$, and Lagrange interpolation for $R = F[x]$. It lets a computer multiply large integers through their remainders modulo small primes. It also finds the units, the idempotents and the square roots of $1$ in $\mathbb{Z}/n$.

In this chapter every ring is commutative.

## Goals

After this chapter you can:

- tell when two ideals are coprime, and show that $IJ = I \cap J$ for coprime ideals;
- state and prove the Chinese remainder theorem for pairwise coprime ideals, and find the elements $e_i$ of its proof;
- solve a system of congruences with these elements, and know why the moduli must be coprime;
- compute with a product of rings, its units, its ideals and its idempotents, and split a ring with an idempotent $e \neq 0, 1$;
- read Lagrange and Hermite interpolation as the theorem in $F[x]$;
- multiply integers and polynomials through their remainders modulo several primes, and rebuild the result;
- count the units, the idempotents and the square roots of $1$ in $\mathbb{Z}/n$.

## Prerequisites

From Chapters 1 and 2 you need [[commutative-ring|commutative rings]], [[ring-unit|units]], [[idempotent-element|idempotent elements]], [[ring-homomorphism|ring homomorphisms]], [[ideal|ideals]] with their sums, intersections and products, [[quotient-ring|quotient rings]], the first isomorphism theorem and [[maximal-ideal|maximal ideals]]. From Chapters 4 and 5 you need [[principal-ideal-domain|principal ideal domains]], the [[polynomial-ring|polynomial ring]] $F[x]$ and the factor theorem. From F1 you need [[coprime|coprime integers]], [[bezout-identity|Bézout's identity]], the [[chinese-remainder-theorem|Chinese remainder theorem]] for integers and [[euler-phi|Euler's function]]. From A2, Chapter 3 you need the [[lagrange-basis|Lagrange basis]], and from A3, Chapters 7 and 8 you need [[direct-product|direct products]] and the [[group-of-units|groups of units]] modulo $n$. The school volumes give interpolation through given points (S17).
