---
title: Zero products in a matrix ring
---

In the ring $M_2(\mathbb{Z})$ two nonzero matrices can have the product $0$. Two nonzero ideals cannot. The notion of a prime in this chapter starts from the second fact.

## Two matrices

Let $E_{ij}$ be the matrix with $1$ in row $i$ and column $j$ and $0$ in the other places. The matrix units multiply by the rule
$$ E_{ij} E_{kl} = E_{il} \text{ if } j = k , \qquad E_{ij} E_{kl} = 0 \text{ if } j \neq k . $$ {#eq:prsr-matrix-units}
So $E_{11} E_{22} = 0$, and neither factor is $0$. Thus $M_2(\mathbb{Z})$ is not a domain. For a commutative ring, the zero ideal is [[prime-ideal|prime]] exactly when the ring is a domain (@def:rquo-prime-ideal). By that test, the zero ideal of $M_2(\mathbb{Z})$ is not prime.

But put a matrix between the two factors: $E_{11} E_{12} E_{22} = E_{12} \neq 0$. A product $a r b$ with a free middle factor $r$ sees more than the product $a b$. This is the left half of @fig:prsr-opening.

## Two ideals

For two-sided ideals $I$ and $J$ of a ring, the product $IJ$ is the set of finite sums $\sum a_i b_i$ with $a_i \in I$ and $b_i \in J$. It is again a two-sided ideal. By A6, @prop:artw-matrix-ideals, every two-sided ideal of $M_2(\mathbb{Z})$ is $M_2(n\mathbb{Z})$ for some integer $n \geq 0$.

We claim that for all $m, n \geq 0$
$$ M_2(m\mathbb{Z}) \, M_2(n\mathbb{Z}) = M_2(mn\mathbb{Z}) . $$ {#eq:prsr-matrix-ideal-product}
Each entry of a product $AB$ with $A \in M_2(m\mathbb{Z})$ and $B \in M_2(n\mathbb{Z})$ is a sum of products of a multiple of $m$ and a multiple of $n$. So it lies in $mn\mathbb{Z}$, and so do sums of such products. For the other inclusion, let $c = mnk$ with $k \in \mathbb{Z}$. Then $c E_{ij} = (mk E_{i1})(n E_{1j})$ by @eq:prsr-matrix-units. Every matrix in $M_2(mn\mathbb{Z})$ is a sum of four such terms, so it lies in the product.

Now let $I = M_2(m\mathbb{Z})$ and $J = M_2(n\mathbb{Z})$ be nonzero, so $m \neq 0$ and $n \neq 0$. Then $mn \neq 0$ and $IJ \neq 0$. So the zero ideal of $M_2(\mathbb{Z})$ has the property
$$ IJ = 0 \implies I = 0 \text{ or } J = 0 , $$
although the same property fails for elements. The right half of @fig:prsr-opening shows the example $M_2(2\mathbb{Z}) \, M_2(3\mathbb{Z}) = M_2(6\mathbb{Z})$.

The same computation works with a prime number $p$. If $M_2(m\mathbb{Z}) M_2(n\mathbb{Z}) \subseteq M_2(p\mathbb{Z})$, then $p$ divides $mn$, so $p$ divides $m$ or $n$. So the ideal $M_2(p\mathbb{Z})$ behaves as a prime when we test it with ideals. @sec:prsr-prime-ideals makes this the definition. @sec:prsr-prime-radical then intersects the primes, and the rest of the chapter studies the intersection.

::: check chk:prsr-opening

1. Compute $E_{12} E_{21}$ and $E_{21} E_{12}$ in $M_2(\mathbb{Z})$.
2. Find a matrix $r$ with $E_{22} \, r \, E_{11} \neq 0$.
3. Which ideal of $M_2(\mathbb{Z})$ is $M_2(4\mathbb{Z}) \, M_2(6\mathbb{Z})$?
:::
