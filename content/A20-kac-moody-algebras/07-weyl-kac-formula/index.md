---
title: The Weyl-Kac character formula
---

Weyl's character formula writes the character of an irreducible module of a simple Lie algebra as a quotient of two sums over the Weyl group. In 1974 Kac stated that the same formula holds for the modules $L(\Lambda)$ with $\Lambda \in P_+$ over a symmetrizable Kac-Moody algebra, although the Weyl group is now infinite. For the trivial module the formula becomes an identity between an infinite product over the positive roots and a sum over $W$ with few terms. This chapter proves the formula with the Casimir operator, draws from it the root multiplicities, the Gabber-Kac theorem on the Serre relations, and the principal specialization.

::: figure fig:wkch-opening {fig=a20-wkch-opening width=0.8}
The degrees $(a, b)$ with $a + b \le 12$. The small grey dots are the positive roots, one for each factor of the product. The black dots are the terms of the sum, with their signs. They lie on the parabola $(a - b)^2 = a + b$.
:::

## Goals

After this chapter you can:

- use the algebra $\mathcal{E}$ of formal sums, the action of $W$ on products, and the antisymmetry of $e^\rho R$;
- prove that the factors $L(\mu)$ of a highest weight module lie on one sphere around $-\rho$;
- prove the Weyl-Kac character formula for symmetrizable $A$ and $\Lambda \in P_+$, and deduce that every integrable quotient of $M(\Lambda)$ is $L(\Lambda)$;
- prove the denominator identity, and compute root multiplicities and weight multiplicities from it;
- prove that the Serre relations define $\mathfrak{g}(A)$ for symmetrizable $A$, and that the relations $f_i^{m_i + 1} v = 0$ define $L(\Lambda)$;
- compute the principal specialization of a character as a product over the roots of the transpose matrix;
- say what is known for matrices that are not symmetrizable, and which questions are open.

## Prerequisites

From Chapter 1 you need symmetrizable matrices (@def:gcmx-symmetrizable). From Chapter 2 you need the big algebra and its ideal $\mathfrak{r}$ (@thm:kmal-big-algebra), the Serre relations (@thm:kmal-serre) and @prop:kmal-locally-nilpotent. From Chapter 3 you need the standard form, the Weyl vector (@def:ivbf-weyl-vector) and the value of the Casimir operator (@cor:ivbf-value). From Chapter 4 you need the Weyl group, its length (@prop:rirt-length), the chamber (@lem:rirt-chamber) and @lem:rirt-integrable-invariant. From Chapter 6 you need Verma modules (@def:ihwm-verma, @prop:ihwm-verma), characters and the multiplicities $[V : L(\mu)]$ (@prop:ihwm-verma-character, @lem:ihwm-local-series) and @thm:ihwm-integrable. From A9 you need the [[weyl-character-formula|Weyl character formula]] (@thm:wchf-character-formula) and the [[weyl-denominator|Weyl denominator]].
