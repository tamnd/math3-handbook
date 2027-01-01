---
title: Notes
---

## History

Jacobi gave the triple product in 1829, in the trigonometric form of @sec:macd-classical [@jacobi1829, §64, p. 180]. Euler's pentagonal number theorem and the theta series of Gauss are older. Here all of them, and Jacobi's formula for $\varphi^3$, come from the one identity @eq:macd-triple.

Macdonald proved the identities for all affine root systems in 1972 [@macdonald1972]. Winquist, Dyson and Atkin had found particular cases before him, as @sec:macd-next tells [@macdonald1972, pp. 94-95]. Macdonald took the strange formula from the book of Freudenthal and de Vries [@macdonald1972, p. 95]. Kac then proved the identities as the denominator identities of the affine algebras, and Demazure's report gives this proof [@demazure1977, pp. 196-197]. Kostant writes that Kac's denominator identity gave a new understanding of Macdonald's formula for the power $\dim \dot{\mathfrak{g}}$ of Euler's product [@kostant2004, Section 0.1].

## Where it goes

Chapter 9 meets the strange formula again, in the numbers $h_\Lambda - c/24$ of the Sugawara construction. Chapter 10 turns the characters into functions on the upper half plane, and there the factor $q^{1/24}$ of @sec:macd-strange becomes part of a modular transformation law. Chapter 11 builds the basic module $L(\Lambda_0)$ by vertex operators.

Kostant gives another form of @eq:macd-eta. In it the sum runs over the irreducible modules, and each coefficient is $-1$, $0$ or $1$ times the dimension of the module [@kostant2004, Theorem 0.1].

In Mathlib [@mathlib2026], the folder `Mathlib/Combinatorics/Enumerative/Pentagonal` proves Euler's pentagonal number theorem. There `PowerSeries.WithPiTopology.tprod_one_sub_X_pow` says that the infinite product of the $1 - X^{n+1}$ is `PowerSeries.pentagonalSeries`. The lemma `PowerSeries.coeff_pentagonalSeries_pentagonal` gives its coefficient $(-1)^k$ at `pentagonal k`, the number $k(3k - 1)/2$. So @cor:macd-euler is in Mathlib, and @exr:macd-lean-euler uses it. We found no triple product in Mathlib.

## Other books

Demazure's report [@demazure1977] is a short survey of the identities, of the strange formula and of the proof by the denominator identity. For the proof in Kac's book, Kostant refers to its Chapter 12 [@kostant2004, Section 0.1]. For the Weyl character formula and the denominator of $\dot{\mathfrak{g}}$, which this chapter uses, see A9 Chapter 12.

## Talk about it

1. The proof of @cor:macd-euler by the Weyl group and the proof by an involution on partitions both explain why almost all terms cancel. What does each proof say about the terms that remain?
2. The proof of @thm:macd-strange uses no affine algebra. Why does the formula still belong to this chapter?
3. In @eq:macd-phi8 the coefficient of $q^{4k+3}$ is $0$ because no term has this exponent, not because terms cancel. Explain this to a friend, and find a similar statement for $\varphi^3$.
4. @cor:macd-jacobi divides by $1 - v$ before it puts $v = 1$. Why does the other order lose all information?
5. Small project: use the program `examples/A20/macdonald` to compute $\varphi^{14}$ from @thm:macd-eta for the type $G_2$, and find the exponents up to $50$ whose coefficient is $0$. Which of them have no term at all?
