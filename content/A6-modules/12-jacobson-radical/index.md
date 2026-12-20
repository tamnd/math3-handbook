---
title: The Jacobson radical and Nakayama's lemma
---

The ring $T_3(k)$ of upper triangular $3 \times 3$ matrices over a field $k$ is Artinian, and it is not semisimple. Its strictly upper triangular matrices form a two-sided ideal $J$ with $J^3 = 0$. Remove $J$, and what is left is the diagonal: $T_3(k)/J \cong k \times k \times k$, a semisimple ring (@fig:jrad-opening). So $T_3(k)$ is a semisimple ring with a nilpotent layer on top. This chapter shows that each ring $R$ has such an ideal, the Jacobson radical $J(R)$. It is the part of $R$ that every simple module ignores. For a left Artinian ring, $J(R)$ is nilpotent and $R/J(R)$ is semisimple, so Chapter 11 describes the quotient.

::: figure fig:jrad-opening {fig=a6-jrad-opening width=0.85}
Left: a matrix of $T_3(k)$. The three entries above the diagonal, in the accent colour, form the radical $J$. Right: the quotient $T_3(k)/J$ keeps the three diagonal entries, and it is the product $k \times k \times k$.
:::

The radical also gives Nakayama's lemma: a finitely generated module $M$ with $J(R) M = M$ is $0$. It is a short statement with many uses. Generators of $M/J(R)M$ lift to generators of $M$, and over a local ring all minimal sets of generators have the same size.

## Goals

After this chapter you can:

- compute the Jacobson radical of $\mathbb{Z}/n$, of local rings, of $T_n(k)$ and of the group algebras $\mathbb{F}_p[C_n]$;
- decide whether an element lies in $J(R)$ with the test that $1 - rx$ is a unit;
- prove and use Nakayama's lemma, and find minimal generating sets over a local ring;
- show that the radical of a left Artinian ring is nilpotent with a semisimple quotient, and that a left Artinian ring is left Noetherian;
- lift idempotents modulo a nilpotent ideal with the step $a \mapsto 3a^2 - 2a^3$, and find the principal indecomposable modules of a small algebra.

## Prerequisites

You need [[simple-module|simple modules]] (@def:ssm-simple-module, @prop:ssm-simple-cyclic, @cor:ssm-simple-quotient) and [[semisimple-ring|semisimple rings]] (@def:ssm-semisimple-ring, @thm:ssm-ring-modules) from Chapter 10, and the criterion @thm:artw-no-nilpotent from Chapter 11. From Chapter 9 you need [[artinian-module|Artinian modules]] and rings (@def:flen-artinian-module, @def:flen-left-artinian), length (@def:flen-length, @thm:flen-finite-length) and [[local-ring|local rings]] (@def:flen-local-ring, @prop:flen-local-ideal). Section 12.3 uses [[projective-module|projective modules]] (@def:proj-projective, @thm:proj-equivalent). From A4 you need [[maximal-ideal|maximal ideals]] (@def:rquo-maximal-ideal), [[nilpotent-element|nilpotent elements]] and [[idempotent-element|idempotents]] (@def:rng-nilpotent, @def:rng-idempotent) and the Chinese remainder theorem (@thm:rcrt-crt).
