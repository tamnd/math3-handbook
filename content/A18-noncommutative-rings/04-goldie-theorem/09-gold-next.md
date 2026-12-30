---
title: What comes next
---

This section states, without proofs, two results that go beyond semiprime rings and beyond fractions, and says where the volume uses Goldie's theorem.

## Rings that are not semiprime

A left Noetherian ring $R$ need not be semiprime. Its prime radical $N = \operatorname{Nil}_*(R)$ is nilpotent by @thm:prsr-minimal-primes, and $R/N$ is semiprime and left Noetherian, so $R/N$ has a semisimple ring of fractions. Small's theorem says when $R$ itself has an Artinian ring of fractions. Let $C$ be the set of the regular elements of $R$, and let $C(N)$ be the set of the $c \in R$ such that $c + N$ is regular in $R/N$.

::: theorem thm:gold-small (Small's theorem) {lean="none: stated only; Mathlib has no prime radical of a noncommutative ring"}
Let $R$ be a left Noetherian ring, with $N$, $C$ and $C(N)$ as above.

1. $C \subseteq C(N)$.
2. $R$ has a left Artinian ring of left fractions with respect to $C$ if and only if $C(N) \subseteq C$.
:::

We do not prove this theorem. Smith states it for right Noetherian rings and right fractions. Part 1 is his Theorem 1.3, which he credits to Goldie's lectures of 1967, and part 2 is his Theorem 1.5, from Small's paper [@smith1972; @small1966]. The left form follows by passing to $R^{\mathrm{op}}$, which has the same regular elements and the same prime radical. In @ex:gold-triangular-fractions, $N$ is the ideal of the matrices with zero diagonal, and $T/N \cong \mathbb{Z} \times \mathbb{Z}$. So $C(N)$ is the set of the matrices with $xz \neq 0$, which is $C$. Part 2 agrees with the example: $T_2(\mathbb{Q})$ has finite dimension over $\mathbb{Q}$, so it is left Artinian.

## Orders in matrix rings

If $R$ is prime and left Goldie, then $Q(R) \cong M_n(D)$. Faith and Utumi proved that $R$ also contains a ring of matrices of the same size. In words: there are matrix units of $Q(R)$ and a nonzero additive subgroup $C_0$ of $D$, closed under products, such that each element of $D$ is $s^{-1} r$ with $r, s \in C_0$ and $s \neq 0$. With these units, $R$ contains all matrices with entries in $C_0$, and $R$ lies in all matrices with entries in $D$ [@faithutumi1965]. We follow the form of the theorem used by Lawrence [@lawrence1975]. The subgroup $C_0$ cannot always be chosen to contain $1$. For example, let $R$ be the ring of the integer matrices with an even lower left entry. It contains all matrices with entries in $2\mathbb{Z}$, so we can take $C_0 = 2\mathbb{Z}$. But $R$ contains no matrix units $e_{ij}$ of $M_2(\mathbb{Q})$ with $e_{11} + e_{22} = 1$. To see this, send a matrix to its two diagonal entries mod $2$. This is a ring homomorphism from $R$ to the commutative ring $\mathbb{F}_2 \times \mathbb{F}_2$. There $e_{11} = e_{12} e_{21}$ and $e_{22} = e_{21} e_{12}$ have the same image $u$. Since $e_{11} e_{22} = 0$, we get $u = u^2 = 0$, and so $1 = u + u = 0$, a contradiction.

## Where the volume goes

Chapter 9 proves Posner's theorem. A prime ring that satisfies a polynomial identity is left and right Goldie, and there the ring of fractions is obtained by inverting only the nonzero central elements. So for these rings the denominators of Goldie's theorem can be taken central.
