---
title: Prime and semiprime rings
---

In a commutative ring a prime ideal is tested with elements: $ab \in P$ forces $a \in P$ or $b \in P$. In a matrix ring this test fails for the zero ideal, although a product of two nonzero ideals is never $0$. So a prime of a noncommutative ring is tested with ideals, or with products $arb$ that have a free middle factor. The intersection of all primes is the prime radical. It is nil, and in a left Noetherian ring it is nilpotent and holds every nil one-sided ideal, by the theorem of Levitzki. For left Artinian rings it is the Jacobson radical of A6. @fig:prsr-opening shows the first two facts in $M_2(\mathbb{Z})$.

::: figure fig:prsr-opening {fig=a18-prsr-opening width=0.9}
Left: the matrix units $E_{11}$ and $E_{22}$ have the product $0$, but $E_{11} E_{12} E_{22} = E_{12}$. Right: the ideals of $M_2(\mathbb{Z})$ multiply as the ideals of $\mathbb{Z}$, as in $M_2(2\mathbb{Z}) \, M_2(3\mathbb{Z}) = M_2(6\mathbb{Z})$. A product of nonzero ideals is never $0$.
:::

## Goals

After this chapter you can:

- test an ideal for primeness with ideals or with the element form $aRb \subseteq P$, and find the primes of matrix rings and of triangular rings;
- use m-systems to describe the prime radical, and decide whether a ring is semiprime;
- prove that a left Noetherian ring has finitely many minimal primes and a nilpotent prime radical;
- prove Levitzki's theorem with Utumi's lemma;
- compare the prime radical, the upper nilradical and the Jacobson radical, and give rings in which they differ;
- compute the prime radical of $M_n(R)$ and of $R[t]$ from that of $R$.

## Prerequisites

You need [[ideal|ideals]], [[quotient-ring|quotient rings]] and [[prime-ideal|prime ideals]] of commutative rings from A4 (@def:rquo-prime-ideal, @thm:rquo-correspondence), and the chain conditions (@thm:noeth-equivalent, @prop:noeth-fg-module). From A2 you need [[zorns-lemma|Zorn's lemma]] (@thm:fld-zorn). From A6 you need the ideals of matrix rings (@prop:artw-matrix-ideals), together with [[nil-ideal|nil ideals]] and [[nilpotent-ideal|nilpotent ideals]] (@def:jrad-nil-ideal). You also need the [[jacobson-radical|Jacobson radical]] (@prop:jrad-nil-in-radical, @thm:jrad-artinian-nilpotent, @thm:jrad-semisimple-quotient) and the [[opposite-ring|opposite ring]] (@def:lmod-opposite-ring). From Chapter 1 you need the convention on left and right chain conditions (@sec:weya-noetherian).
