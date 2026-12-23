---
title: Notes
---

## History

Legendre found the conditions for $ax^2 + by^2 + cz^2 = 0$ and published them with a proof by descent [@legendre1798]. Three years later Gauss printed the reciprocity law and the theorem on three squares, with his theory of ternary forms [@gauss1801]. Meyer treated five variables in 1884 [@meyer1884]. He proved that a zero exists if the coefficients do not all have the same sign.

In 1890 Minkowski asked when two forms with rational coefficients can be transformed into each other. He gave the answer with a sign for each prime [@minkowski1890]. The $p$-adic numbers did not exist yet, so he worked with congruences modulo prime powers. Hilbert gave the product formula in his report of 1897 [@hilbert1897]. Hasse connected these ideas with the fields of his teacher Hensel. In 1923 he proved that zeros at all places give a rational zero [@hasse1923], and one year later he had the theorem for all number fields [@hasse1924].

The step from rational to whole solutions has the names of Davenport and Cassels. Weil points out that L. Aubry had used it for three squares in 1912 [@weil1984].

The first equations for which the principle fails came from two authors who did not know of each other. Lind wrote about them in his thesis in Uppsala in 1940 [@lind1940], and the paper of Reichardt appeared in 1942 [@reichardt1942]. Selmer studied the cubic equations $ax^3 + by^3 + cz^3 = 0$ in 1951 [@selmer1951]. His example has become the best known one.

The question of the number of variables is still studied for other fields. Let $F$ be the function field of a curve over $\mathbb{Q}_p$ with $p \neq 2$. Parimala and Suresh proved that each quadratic form over $F$ in at least $9$ variables has a nontrivial zero [@parimalasuresh2010].

## Where it goes

T6 proves the product formula for all number fields, and with it the theorem of Hasse in general. There the formula becomes a statement on the Brauer group: the invariants of an algebra over a number field have the sum $0$. T4 studies curves of genus $1$, for which zeros at all places are not enough. T13 looks at higher dimensions. There a product formula can show that a rational point does not exist although there are points at all places. This is the obstruction of Brauer and Manin.

Mathlib has Dirichlet's theorem (`Nat.forall_exists_prime_gt_and_eq_mod`), the reciprocity law (`legendreSym.quadratic_reciprocity`) and the theorem of Lagrange on four squares (`Nat.sum_four_squares`) [@mathlib2026]. We found no product formula for the symbol, no lemma of Davenport and Cassels and no theorem of Hasse and Minkowski in it. They are open tasks for the Lean text of this handbook.

## Other books

[@serre1973, Chapters III and IV] is the model for the part on three squares, and for the proofs of @thm:lhmk-given-symbols and @thm:lhmk-hasse-minkowski. [@cassels1978, Chapter 6] proves the theorem in a different way, and its later chapters treat forms over $\mathbb{Z}$, their genera and the number of classes. [@cassels1991] explains the principle and its failure for curves of genus $1$ in short lectures.
