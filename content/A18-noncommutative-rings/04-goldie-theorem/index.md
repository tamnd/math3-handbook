---
title: Goldie's theorem
---

Every matrix over $\mathbb{Q}$ is a matrix over $\mathbb{Z}$ divided by an integer, so $M_2(\mathbb{Z})$ sits in the simple Artinian ring $M_2(\mathbb{Q})$ as $\mathbb{Z}$ sits in $\mathbb{Q}$. Goldie's theorem says which rings sit in this way in a semisimple ring, with the regular elements as denominators. The answer is the semiprime rings with two finiteness conditions: no infinite direct sum of nonzero left ideals, and the ascending chain condition on left annihilators. Every semiprime left Noetherian ring has both. If the ring is prime, the ring of fractions is a matrix ring over a division ring. @fig:gold-opening shows the first example.

::: figure fig:gold-opening {fig=a18-gold-opening width=0.9}
Left: the inclusions $\mathbb{Z} \subseteq \mathbb{Q}$ and $M_2(\mathbb{Z}) \subseteq M_2(\mathbb{Q})$, with fractions $n^{-1} a$ and $n^{-1} A$. Right: one rational matrix written as $6^{-1}$ times a matrix over $\mathbb{Z}$.
:::

## Goals

After this chapter you can:

- test submodules for essentiality, and compute the uniform dimension of modules over $\mathbb{Z}$, over matrix rings and over triangular rings;
- decide whether a ring is left Goldie, and show that the left singular ideal of such a ring is nil;
- find a regular element in an essential left ideal of a semiprime left Goldie ring;
- prove Goldie's theorem, and compute the rings of fractions of $M_2(\mathbb{Z})$, of $\mathbb{Z}[C_2]$ and of $\mathbb{Z}[C_3]$;
- describe the ring of fractions of a prime or semiprime Noetherian ring by matrices over division rings and by its minimal primes.

## Prerequisites

From A6 you need [[submodule|submodules]], [[module-direct-sum|direct sums]] and [[semisimple-module|semisimple modules]] (@thm:ssm-equivalent, @def:ssm-semisimple-ring), the [[artin-wedderburn-theorem|theorem of Artin and Wedderburn]] (@thm:artw-wedderburn, @thm:artw-artin-wedderburn), [[module-length|length]] (@thm:flen-jordan-holder), the left chain conditions (@def:flen-left-artinian) and the [[opposite-ring|opposite ring]] (@def:lmod-opposite-ring). From A2 you need [[zorns-lemma|Zorn's lemma]] (@thm:fld-zorn). From Chapter 2 you need [[left-denominator-set|left denominator sets]] and [[ring-of-left-fractions|rings of left fractions]] (@def:oreq-denominator-set, @def:oreq-left-fractions, @thm:oreq-localization, @prop:oreq-common-denominator, @prop:oreq-ideals). From Chapter 3 you need [[prime-ring|prime]] and [[semiprime-ring|semiprime rings]] (@prop:prsr-semiprime), Utumi's lemma (@lem:prsr-utumi) and minimal primes (@thm:prsr-minimal-primes).
