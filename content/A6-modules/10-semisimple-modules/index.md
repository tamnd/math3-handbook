---
title: Simple and semisimple modules
---

The group algebra $\mathbb{Q}[C_6]$ of the cyclic group of order $6$ is a ring of dimension $6$ over $\mathbb{Q}$. It splits as a product of four fields, $\mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}(\omega) \times \mathbb{Q}(\omega)$, of dimensions $1$, $1$, $2$ and $2$ (@fig:ssm-opening). Each factor is a module with no submodules except $0$ and itself, and the ring is their direct sum. This chapter studies such modules, the simple ones, and the modules that are direct sums of them, the semisimple ones. Schur's lemma controls the maps between them, and the result describes every module over rings like $\mathbb{Q}[C_6]$. The same ideas decide when a matrix has an invariant complement for each invariant subspace.

::: figure fig:ssm-opening {fig=a6-ssm-opening width=0.9}
The ring $\mathbb{Q}[C_6] \cong \mathbb{Q}[x]/(x^6 - 1)$ as a bar of $6$ dimensions, split by the factors of $x^6 - 1 = \Phi_1 \Phi_2 \Phi_3 \Phi_6$ into four simple summands of dimensions $1$, $1$, $2$ and $2$.
:::

## Goals

After this chapter you can:

- find the simple modules over $\mathbb{Z}$, $k[x]$ and $M_n(D)$, and use Schur's lemma on the maps between them;
- decide whether a module is semisimple, in each of its three equivalent forms;
- decide whether a matrix gives a semisimple module from its minimal polynomial;
- split the group algebra of a cyclic group into simple summands, and see why it fails in characteristic dividing the order;
- find the isotypic components, the endomorphism ring and the socle of a module;
- recognize semisimple rings, and use that all their modules are semisimple and projective.

## Prerequisites

You need [[zorns-lemma|Zorn's lemma]] (@thm:fld-zorn) and the isomorphism theorems for modules (@thm:modh-isomorphism-theorems). You also need the [[module-of-operator|module of an operator]] with its elementary divisors (@def:canf-module-of-operator, @thm:snf-elementary), [[group-algebra|group algebras]] (@def:lmod-group-algebra), [[endomorphism-ring|endomorphism rings]] (@thm:lmod-end-of-r) and [[projective-module|projective modules]] (@thm:proj-equivalent). Chapter 9 gives [[composition-series|composition series]] (@thm:flen-jordan-holder), and A4 gives the Chinese remainder theorem (@thm:rcrt-crt). The [[semisimple-operator|semisimple operators]] of A2 (@def:minp-semisimple) motivate @sec:ssm-operators.
