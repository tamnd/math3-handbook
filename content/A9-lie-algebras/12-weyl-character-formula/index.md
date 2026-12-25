---
title: The Weyl character formula
---

Chapter 11 gave every irreducible module of finite dimension a name, its highest weight. It did not say how large the module is. The picture @fig:wchf-opening shows the dimensions for $\mathfrak{sl}_3$.

::: figure fig:wchf-opening {fig=a9-wchf-opening width=0.8}
The dimension of the irreducible $\mathfrak{sl}_3$-module $L(a, b)$, written at the dominant weight $a\omega_1 + b\omega_2$. The picture shows all pairs with $a + b \leq 4$, and also $(3, 3)$. The two arrows are the fundamental weights.
:::

The numbers $1, 3, 6, 8, 10, 15, 27, 64$ are values of one polynomial in $a$ and $b$. This chapter proves a formula of this kind for every semisimple Lie algebra. It comes from a stronger result. The multiplicities of all weights of $L(\lambda)$ are the coefficients of a quotient of two sums over the Weyl group. The denominator is the same for every $\lambda$, and it is also a product over the positive roots.

## Goals

After this chapter you can:

- write the character of a module as an element of a ring, and compute with sums and tensor products;
- find the Weyl vector and prove the denominator identity;
- describe how the center of the enveloping algebra acts on a highest weight module;
- compute multiplicities from the top down with Freudenthal's formula;
- prove the Weyl character formula with the Casimir element;
- compute the dimension of every irreducible module of finite dimension;
- find single multiplicities with Kostant's formula, and decompose tensor products.

## Prerequisites

From Chapter 11 you need the [[weight-lattice|weight lattice]] $\Lambda$, the [[dominant-weight|dominant weights]] $\Lambda^+$, the [[verma-module|Verma modules]] $M(\lambda)$, their quotients $L(\lambda)$ and the [[kostant-partition-function|partition function]] $p$. Chapter 5 gives the [[casimir-element|Casimir element]] and Weyl's theorem (@thm:ssla-weyl). From Chapter 6 you need the form on $H^*$, and from Chapter 8 the action of the [[weyl-group|Weyl group]] $W$ on the chambers. Chapter 10 gives the [[universal-enveloping-algebra|enveloping algebra]] $U(\mathfrak{g})$. Chapter 2 supplies the modules $V(m)$ of $\mathfrak{sl}_2$. From A4 we use polynomial rings and the fact that a product of nonzero elements in an [[integral-domain|integral domain]] is not $0$.

## Conventions

We keep the conventions of Chapter 11. All vector spaces are over $\mathbb{C}$, and $\mathfrak{g} \neq 0$ is a [[semisimple-lie-algebra|semisimple Lie algebra]] of finite dimension. We fix a Cartan subalgebra $H$, the roots $\Phi$, a base $\Delta = \{\alpha_1, \dots, \alpha_\ell\}$ and the positive roots $\Phi^+$. The real span of the roots is $E$. The simple reflections are $s_1, \dots, s_\ell$. The root lattice $Q$ is the set of the sums $\sum k_i\alpha_i$ with $k_i \in \mathbb{Z}$, and $Q^+$ is the subset with all $k_i \geq 0$. We write $\mu \leq \lambda$ if $\lambda - \mu \in Q^+$, that is, if $\lambda - \mu$ is a sum of simple roots (@eq:hwm-order).

The form $(\,\cdot\,,\,\cdot\,)$ on $H^*$ comes from the Killing form (@eq:rtsp-form-dual). It is positive definite on $E$, and $W$ preserves it. Put $\lvert v\rvert^2 = (v, v)$ for $v \in E$. For a root $\alpha$, $\langle\mu, \alpha\rangle = 2(\mu, \alpha)/(\alpha, \alpha) = \mu(h_\alpha)$.

We write $1$ for the identity of $W$. Simple roots are numbered as in Chapter 9, which follows Bourbaki. In rank two we write $(a, b)$ for $a\omega_1 + b\omega_2$. For $B_2$ the root $\alpha_1$ is long, and for $G_2$ it is short.
