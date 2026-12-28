---
title: The theorem of Grothendieck, Riemann and Roch
---

## Two power series

Euler characteristics are additive in exact sequences, while $c$ is multiplicative. So we need other polynomials in the Chern classes. In this section Chow groups have rational coefficients.

Let $\mathcal{E}$ be a bundle of rank $e$ with the Chern roots $x_1, \dots, x_e$ and $c_i = c_i(\mathcal{E})$. The *Chern character* and the *Todd class* of $\mathcal{E}$ are
$$ \operatorname{ch}(\mathcal{E}) = \sum_je^{x_j} = e + c_1 + \tfrac{1}{2}(c_1^2 - 2c_2) + \cdots , \qquad \operatorname{td}(\mathcal{E}) = \prod_j\frac{x_j}{1 - e^{-x_j}} = 1 + \tfrac{1}{2}c_1 + \tfrac{1}{12}(c_1^2 + c_2) + \tfrac{1}{24}c_1c_2 + \cdots . $$ {#eq:chrn-todd}
Each part is a symmetric polynomial in the $x_j$, so it is a polynomial in the $c_i$. By the splitting principle $\operatorname{ch}(\mathcal{E}) = \operatorname{ch}(\mathcal{E}') + \operatorname{ch}(\mathcal{E}'')$ and $\operatorname{td}(\mathcal{E}) = \operatorname{td}(\mathcal{E}')\operatorname{td}(\mathcal{E}'')$ for an exact sequence as in @thm:chrn-whitney. Also $\operatorname{ch}(\mathcal{E} \otimes \mathcal{F}) = \operatorname{ch}(\mathcal{E})\operatorname{ch}(\mathcal{F})$. We write $\int_X\gamma$ for the degree of the part of $\gamma \cap [X]$ in $A_0(X)$.

::: theorem thm:chrn-riemann-roch (Riemann-Roch for bundles) {lean="none: stated here, not proved"}
Let $K$ be algebraically closed and $X$ a smooth projective variety over $K$. For each bundle $\mathcal{E}$ on $X$ we have
$$ \chi(X, \mathcal{E}) = \int_X\operatorname{ch}(\mathcal{E})\operatorname{td}(\mathcal{T}_X) . $$ {#eq:chrn-riemann-roch}
:::

We do not prove this theorem. It is a case of the **Grothendieck-Riemann-Roch theorem** in Section 7 of [@borelserre1958, p. 113]. That theorem treats a proper morphism $f : Y \to X$ of smooth quasi-projective varieties and a coherent sheaf $\mathcal{F}$ on $Y$. It says
$$ f_\ast\bigl(\operatorname{ch}(\mathcal{F})\operatorname{td}(\mathcal{T}_Y)\bigr) = \operatorname{ch}\Bigl(\sum_i(-1)^iR^if_\ast\mathcal{F}\Bigr)\operatorname{td}(\mathcal{T}_X) . $$ {#eq:chrn-grr}
Here $\operatorname{ch}$ of a coherent sheaf is the alternating sum of $\operatorname{ch}$ over a finite resolution by bundles. If $X$ is a point, this is @eq:chrn-riemann-roch.

## Checks

::: example ex:chrn-rr-projective (Projective space)
The Euler sequence gives $\operatorname{td}(\mathcal{T}_{\mathbb{P}^n}) = \bigl(h/(1 - e^{-h})\bigr)^{n+1}$. So the theorem says that $\chi(\mathcal{O}(d))$ is the coefficient of $h^n$ in $e^{dh}\bigl(h/(1 - e^{-h})\bigr)^{n+1}$. This is the coefficient of $h^{-1}$ in $e^{dh}(1 - e^{-h})^{-n-1}$.

Let $u = 1 - e^{-h}$, so $dh = du/(1 - u)$. A substitution $u = h + \cdots$ does not change the coefficient of the power $-1$ of a differential. For $u^mdu$ with $m \neq -1$ is the derivative of $u^{m+1}/(m + 1)$, and $du/u = dh/h + \cdots$. So we need the coefficient of $u^n$ in $(1 - u)^{-d-1}$. It is $\binom{n+d}{n}$, and this is $\chi(\mathcal{O}(d))$ for all $d \in \mathbb{Z}$ by @cor:cpsp-numbers.
:::

::: example ex:chrn-rr-curves (Curves and surfaces)
Let $X$ be a curve of genus $g$. Then $c_1(\mathcal{T}_X) \cap [X] = -[K_X]$ has the degree $2 - 2g$. So the theorem says $\chi(\mathcal{E}) = \deg\mathcal{E} + \operatorname{rk}\mathcal{E}\,(1 - g)$, as @thm:rrcv-riemann-roch does.

Let $X$ be a surface, $D$ a divisor and $K_X$ a canonical divisor. We write $c_2(X) = \int_Xc_2(\mathcal{T}_X)$. The theorem for $\mathcal{O}_X$ and for $\mathcal{O}_X(D)$ says
$$ \chi(\mathcal{O}_X) = \tfrac{1}{12}\bigl(K_X^2 + c_2(X)\bigr) , \qquad \chi(D) = \tfrac{1}{2}D \cdot (D - K_X) + \chi(\mathcal{O}_X) . $$ {#eq:chrn-noether}
The second formula is @thm:rrsf-riemann-roch, and the first is Noether's formula (@thm:rrsf-noether) if $c_2(X) = e(X)$.
:::

The equation $c_2(X) = e(X)$ follows as well. Let $n = \dim X$, and let $x_1, \dots, x_n$ be the roots of $\mathcal{T}_X$. The roots of $\Omega^p_X$ are the sums $-x_{j_1} - \dots - x_{j_p}$ with $j_1 < \dots < j_p$. So $\sum_p(-1)^p\operatorname{ch}(\Omega^p_X) = \prod_j(1 - e^{-x_j})$. The product with $\operatorname{td}(\mathcal{T}_X)$ is $\prod_jx_j$. Hence
$$ \sum_{p=0}^{n}(-1)^p\chi(X, \Omega^p_X) = \int_Xc_n(\mathcal{T}_X) . $$ {#eq:chrn-euler}
For $n = 2$ the left side is $e(X)$ by @eq:rrsf-hodge-sum.

::: example ex:chrn-hypersurfaces (Hypersurfaces)
Let $X \subset \mathbb{P}^{n+1}$ be a smooth hypersurface of degree $d$, and $h = c_1(\mathcal{O}_X(1))$. The dual of the sequence of @thm:smo-adjunction is $0 \to \mathcal{T}_X \to \mathcal{T}_{\mathbb{P}^{n+1}}|_X \to \mathcal{O}_X(d) \to 0$. So $c(\mathcal{T}_X) = (1 + h)^{n+2}/(1 + dh)$, and $\int_Xh^n = d$.

*Surfaces.* Here $c_1 = (4 - d)h$ and $c_2 = (d^2 - 4d + 6)h^2$. So $c_2(X) = d(d^2 - 4d + 6)$. This is $e(X)$ in @eq:rrsf-space-euler, which came from cohomology.

| $d$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $K_X^2 = d(d - 4)^2$ | 9 | 8 | 3 | 0 | 5 | 24 | 63 |
| $c_2(X)$ | 3 | 4 | 9 | 24 | 55 | 108 | 189 |
| $(K_X^2 + c_2(X))/12$ | 1 | 1 | 1 | 2 | 5 | 11 | 21 |

The last row is $\chi(\mathcal{O}_X) = 1 + \binom{d-1}{3}$, from the sequence $0 \to \mathcal{O}(-d) \to \mathcal{O} \to \mathcal{O}_X \to 0$.

*A quintic threefold.* For $n = 3$ and $d = 5$ we get $c_1 = 0$, $c_2 = 10h^2$ and $c_3 = -40h^3$. So $\int_Xc_3 = -200$, and $\chi(\mathcal{O}_X) = \int_X\tfrac{1}{24}c_1c_2 = 0$.
:::

## Which classes are cycles?

On a smooth projective variety over $\mathbb{C}$ each cycle has a class in singular cohomology. The Hodge conjecture says that the rational classes of type $(p, p)$ are exactly those of cycles with rational coefficients. In December 2026 it is open. A preprint of October 6, 2026 claims it for abelian varieties with complex multiplication, and it is not refereed [@openai2026hodgecm].

::: check chk:chrn-riemann-roch

1. Compute $\operatorname{ch}(\mathcal{T}_{\mathbb{P}^2})$ and $\chi(\mathcal{T}_{\mathbb{P}^2})$.
2. Compute $\int_X c_2(\mathcal{T}_X)$ for an abelian surface $X$, where $\mathcal{T}_X$ is free. What is $\chi(\mathcal{O}_X(D))$ for a divisor $D$?
3. Let $X$ be a smooth quintic threefold. Compute $\chi(\mathcal{O}_X(m))$ from the theorem.
:::
