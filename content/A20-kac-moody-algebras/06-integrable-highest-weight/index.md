---
title: Integrable highest weight modules
---

A simple Lie algebra of finite dimension has one irreducible module of finite dimension for each dominant integral weight. For a Kac-Moody algebra of infinite dimension the useful modules are infinite. This chapter studies the modules $L(\Lambda)$ on which each $e_i$ and each $f_i$ acts locally nilpotently, so that each copy of $\mathfrak{sl}_2$ sees a sum of modules of finite dimension. For symmetrizable $A$ we prove complete reducibility and find a positive definite hermitian form on each of these $L(\Lambda)$ whose highest weight is real.

::: figure fig:ihwm-opening {fig=a20-ihwm-opening width=0.85}
The weights $\Lambda_0 + m\alpha_1 - n\delta$ of the module $L(\Lambda_0)$ of $\widehat{\mathfrak{sl}}_2$ for $n \le 4$, at the points $(m, -n)$, with their multiplicities. The weights fill the region under the parabola $n = m^2$.
:::

## Goals

After this chapter you can:

- build the Verma module $M(\Lambda)$ and its irreducible quotient $L(\Lambda)$, and prove that the $L(\Lambda)$ are the irreducible modules of the category $\mathcal{O}$;
- prove that $L(\Lambda)$ is integrable exactly when $\Lambda$ is dominant integral, and that its weights are then invariant under $W$;
- describe the weights of $L(\Lambda)$ for an affine algebra by the dominant weights below $\Lambda$, the strings $\lambda - n\delta$ and the paraboloid $|\lambda|^2 \le |\Lambda|^2$;
- prove that an integrable module in $\mathcal{O}$ over a symmetrizable algebra is a direct sum of modules $L(\Lambda)$;
- prove that for symmetrizable $A$ the contravariant hermitian form on $L(\Lambda)$ is positive definite exactly when $\Lambda$ is dominant integral and real, and compute its Gram matrices;
- compute the first weight multiplicities of $L(\Lambda_0)$, $L(2\Lambda_0)$ and $L(\Lambda_0 + \Lambda_1)$ of $\widehat{\mathfrak{sl}}_2$.

## Prerequisites

From Chapter 1 you need the types of matrices (@def:gcmx-types) and the finite submatrices of an affine matrix (@prop:gcmx-affine-submatrix). From Chapter 2 you need $\mathfrak{g}(A)$ (@def:kmal-kac-moody), the weight parts (@lem:kmal-weight-parts), @lem:kmal-vacuum and @prop:kmal-locally-nilpotent. From Chapter 3 you need the standard form (@thm:ivbf-form) and the Casimir operator with its value (@thm:ivbf-casimir, @cor:ivbf-value, @prop:ivbf-singular). From Chapter 4 you need the Weyl group (@def:rirt-weyl-group), @lem:rirt-integrable-invariant and the real roots (@prop:rirt-real). From Chapter 5 you need the fundamental weights and the level (@prop:afla-weights). From A9 you need the modules of $\mathfrak{sl}_2$ (@thm:sltw-classification), the theorem of Poincaré, Birkhoff and Witt (@thm:pbw-theorem), [[verma-module|Verma modules]] (@def:hwm-verma) and [[formal-character|formal characters]] (@def:wchf-formal-character). From A2 you need [[hermitian-form|hermitian forms]].
