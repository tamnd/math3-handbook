---
title: Hom and the tensor-Hom adjunction
---

Chapter 5 built $M \otimes_R N$, the module in which balanced maps become linear. This chapter studies the other basic way to make a module from two modules, the group $\operatorname{Hom}_R(M, N)$ of homomorphisms. It is often easy to compute: $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/4, \mathbb{Z}/6)$ has two elements, and $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Q}, \mathbb{Z})$ has one. The two constructions are tied by one rule: a map out of $M \otimes_R N$ is the same thing as a map from $N$ into $\operatorname{Hom}(M, P)$. This rule gives Frobenius reciprocity for induced modules, a second proof that tensoring is right exact, and a formula for the dimension of the space of matrices $X$ with $XA = BX$. The Go package computes groups of homomorphisms and these dimensions, and its tests check the main numbers of the chapter. @fig:hadj-opening shows the rule, in general and for $\mathbb{Z}/4 \otimes \mathbb{Z}/6$.

::: figure fig:hadj-opening {fig=a6-hadj-opening width=0.95}
The tensor-Hom adjunction. (a) A homomorphism $f$ out of $M \otimes_R N$ and the map $\Phi(f)$ from $N$ to $\operatorname{Hom}_S(M, P)$ determine each other: $\Phi(f)(n)$ is the map $m \mapsto f(m \otimes n)$. (b) The case $M = \mathbb{Z}/4$, $N = \mathbb{Z}/6$ and $P = \mathbb{Q}/\mathbb{Z}$ over $\mathbb{Z}$. Both groups of maps are $\mathbb{Z}/2$, and the nonzero map $a \otimes b \mapsto ab/2$ goes to $b \mapsto (a \mapsto ab/2)$.
:::

## Goals

After this chapter you can:

- compute $\operatorname{Hom}_R(R/I, N)$, the groups of homomorphisms between finitely generated abelian groups, and maps out of sums and into products;
- apply $\operatorname{Hom}(M, -)$ and $\operatorname{Hom}(-, N)$ to an exact sequence, say where exactness can fail, and test projectivity with $\operatorname{Hom}$;
- compute dual modules and the map $M \to M^{**}$, and identify $M^* \otimes N$ with $\operatorname{Hom}(M, N)$ for a finitely generated projective $M$;
- state, prove and use the tensor-Hom adjunction and its case for extension of scalars;
- build an induced module and use Frobenius reciprocity;
- find the dimension of the space of matrices $X$ with $XA = BX$ from invariant factors, by hand and with the program of the chapter.

## Prerequisites

From Chapter 5 you need the [[tensor-product-modules|tensor product of modules]], its universal property and its rules (@def:tnsm-tensor-product, @thm:tnsm-universal, @prop:tnsm-bimodule, @prop:tnsm-unit, @prop:tnsm-direct-sums, @thm:tnsm-right-exact), and [[extension-of-scalars|extension of scalars]] (@def:tnsm-extension-of-scalars). From Chapter 3 you need [[projective-module|projective modules]] (@def:proj-projective, @thm:proj-equivalent), and from Chapters 1 and 2 [[bimodule|bimodules]], group algebras and exact sequences (@def:lmod-bimodule, @def:lmod-group-algebra, @ex:exsq-two). From A4 you need the module $\operatorname{Hom}_R(M, N)$ (@prop:modh-hom-module, @prop:modh-hom-from-r, @prop:modh-hom-cyclic), direct sums (@def:modh-direct-sum), and the [[module-of-operator|module of an operator]] with its invariant factors (@def:canf-module-of-operator, @thm:canf-rational). From A2 you need the [[dual-space|dual space]] and the double dual (@def:dual-space, @def:dual-basis, @thm:dual-double-dual), and @thm:tp-hom and @cor:tp-sylvester.
