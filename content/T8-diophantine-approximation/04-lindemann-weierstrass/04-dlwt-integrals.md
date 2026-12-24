---
title: The integrals
---

In Chapter 3 the exponents were $0, 1, \dots, m$. One polynomial $f$ was enough, and its zero at $0$ had a smaller order than the others. Now the exponents are algebraic numbers. If we prefer one exponent of a set of conjugates, we lose the symmetry. So we take one polynomial for each exponent, and we multiply the results.

In this section and the next one we fix the following data. Let
$$ C = \beta_1[\alpha_1] + \dots + \beta_n[\alpha_n] $$ {#eq:dlwt-complete-sum}
be a complete formal sum with $n \geq 2$ distinct exponents and nonzero integers $\beta_i$. Let $K \subset \mathbb{C}$ be a number field that is Galois over $\mathbb{Q}$ and contains the $\alpha_i$. By @prop:nfld-fractions there is an integer $l \geq 1$ such that all $l\alpha_i$ are algebraic integers. We fix one, for example the product of a denominator of each $\alpha_i$.

::: definition def:dlwt-integrals (The numbers $J_i$)
Let $p$ be a prime. For $1 \leq i \leq n$ let
$$ f_i(x) = l^{np}\,\frac{\bigl((x-\alpha_1) \cdots (x-\alpha_n)\bigr)^p}{x - \alpha_i} . $$ {#eq:dlwt-auxiliary}
Let $F_i = f_i + f_i' + f_i'' + \dots$, and let
$$ I_i(t) = \int_0^te^{t-u}f_i(u)\,du, \qquad J_i = \beta_1I_i(\alpha_1) + \dots + \beta_nI_i(\alpha_n) , $$
with the integral along the segment from $0$ to $t$.
:::

The polynomial $f_i$ has the degree $np - 1$. It has a zero of order $p - 1$ at $\alpha_i$ and zeros of order $p$ at all other $\alpha_k$, as in @fig:dlwt-polynomials. All these objects depend on $p$. At the end of the proof we choose a large $p$.

::: figure fig:dlwt-polynomials {fig=t8-dlwt-polynomials width=0.95}
The polynomials $f_1$ and $f_2$ for the exponents $\alpha_1 = 0$, $\alpha_2 = \sqrt2$, $\alpha_3 = -\sqrt2$ with $p = 3$ and $l = 1$. The numbers at the zeros are their orders. A zero of order $2$ marks the exponent that belongs to the polynomial.
:::

## A relation removes the exponentials

::: lemma lem:dlwt-values (The numbers $J_i$ as sums of values) {lean="none: Mathlib has a related statement in LindemannWeierstrass.exp_polynomial_approx"}
For each $i$ we have
$$ J_i = \operatorname{ev}(C)F_i(0) - \sum_{k=1}^n\beta_kF_i(\alpha_k) . $$ {#eq:dlwt-values}
So if $\operatorname{ev}(C) = 0$, then $J_i = -\sum_k\beta_kF_i(\alpha_k)$.
:::

::: proof
Hermite's identity (@lem:dliu-hermite-identity) is true for complex polynomials and complex $t$. It gives $I_i(\alpha_k) = e^{\alpha_k}F_i(0) - F_i(\alpha_k)$. Multiply by $\beta_k$ and add.
:::

The number $F_i(0)$ can be large, and we know nothing about it. It is multiplied by zero. What is left is an algebraic number, and it has a large common factor.

::: lemma lem:dlwt-divisible (Factorials in the values) {lean="none: a step of the proof on paper"}
Let $D_i = \prod_{k \neq i}(l\alpha_i - l\alpha_k)$. This is an algebraic integer of $K$, and it is not zero.

1. For $k \neq i$ the number $F_i(\alpha_k)$ is $p!$ times an algebraic integer of $K$.
2. $F_i(\alpha_i) = (p-1)!\,l^pD_i^p + p!\,\theta$ with an algebraic integer $\theta$ of $K$.
:::

::: proof
Expand $f_i$ at $\alpha_k$ and write $f_i(\alpha_k + y) = \sum_jc_jy^j$. By @eq:dlwt-auxiliary this polynomial in $y$ is $l$ times a product of $np - 1$ factors
$$ l(\alpha_k - \alpha_m + y) = (l\alpha_k - l\alpha_m) + ly . $$
There is one factor $l$ for each linear factor, and one is left over. The coefficients of all factors are algebraic integers, so all $c_j$ are. As in @lem:dliu-factorials, Taylor's formula gives $f_i^{(j)}(\alpha_k) = j!\,c_j$ and $F_i(\alpha_k) = \sum_jj!\,c_j$.

(1) For $k \neq i$ the zero of $f_i$ at $\alpha_k$ has order $p$. So $c_j = 0$ for $j < p$, and $p!$ divides $j!$ for $j \geq p$.

(2) At $\alpha_i$ the zero has order $p - 1$. So $c_j = 0$ for $j < p - 1$. The terms with $j \geq p$ give $p!\,\theta$. The coefficient of $y^{p-1}$ is
$$ c_{p-1} = l^{np}\prod_{k \neq i}(\alpha_i - \alpha_k)^p = l^p\prod_{k \neq i}(l\alpha_i - l\alpha_k)^p = l^pD_i^p . $$
The exponents are distinct, so $D_i \neq 0$.
:::

## The integrals are small

The paths of integration are the segments from $0$ to the exponents, as in @fig:dlwt-paths. Let $R = \max_k\lvert\alpha_k\rvert$. All segments lie in the disc $\lvert z\rvert \leq R$. We have $R > 0$, because there are at least two exponents.

::: figure fig:dlwt-paths {fig=t8-dlwt-paths width=0.6}
The paths of integration for the exponents $\pm1 \pm i$, $\sqrt[3]{2}$ and the conjugates of $\sqrt[3]{2}$. The disc of radius $R = \sqrt2$ contains all of them, and two of its points have a distance of at most $2R$.
:::

::: lemma lem:dlwt-small (The upper bound) {lean="none: an estimate on paper"}
There is a constant $c \geq 1$ that depends on $n$, $l$, the $\alpha_i$ and the $\beta_i$, but not on $p$ and $i$, such that $\lvert J_i\rvert \leq c^p$ for each $i$ and each prime $p$.
:::

::: proof
For $\lvert u\rvert \leq R$ each factor $u - \alpha_m$ is at most $2R$ in absolute value. So $\lvert f_i(u)\rvert \leq l^{np}(2R)^{np-1}$ on the segments. With $S = \sum_k\lvert\beta_k\rvert$ the bound of @lem:dliu-hermite-identity gives $\lvert J_i\rvert \leq S\,Re^R\,l^{np}(2R)^{np-1}$. Both $l$ and $1 + 2R$ are at least $1$. So the right side is at most $c^p$ for $c = (1 + S\,Re^R)\bigl(l(1 + 2R)\bigr)^n$.
:::

This bound is true for every complete sum, whether its value is zero or not. A lower bound for $J_i$ will come from algebra, and only if the value is zero.

::: example ex:dlwt-pair (The numbers for one pair)
Take $C = [\sqrt2] + [-\sqrt2]$ with $\alpha_1 = \sqrt2$, $\alpha_2 = -\sqrt2$, $l = 1$ and $p = 2$. Then $f_1(x) = (x - \sqrt2)(x + \sqrt2)^2 = x^3 + \sqrt2\,x^2 - 2x - 2\sqrt2$. At $\alpha_1$ we have $f_1 = 0$, $f_1' = 8$, $f_1'' = 8\sqrt2$, $f_1''' = 6$. At $\alpha_2$ we have $f_1 = f_1' = 0$, $f_1'' = -4\sqrt2$, $f_1''' = 6$. So $F_1(\sqrt2) = 14 + 8\sqrt2$ and $F_1(-\sqrt2) = 6 - 4\sqrt2$. Both terms of the second number are divisible by $2! = 2$. The first number is $1!\,D_1^2 + 2\theta$ with $D_1 = 2\sqrt2$, that is, $8 + 2(3 + 4\sqrt2)$. If $e^{\sqrt2} + e^{-\sqrt2}$ were $0$, then $J_1$ would be $-(20 + 4\sqrt2)$.
:::

The number $20 + 4\sqrt2$ is not rational, so "a nonzero integer is at least $1$" does not apply to it. The conjugate number belongs to $J_2$. The product of the two is $400 - 32 = 368$, an integer.

::: check chk:dlwt-integrals
1. Give the degree of $f_i$ and the order of its zeros for $n = 3$, $p = 5$.
2. Where does the proof of @lem:dlwt-divisible use the factor $l^{np}$?
3. For @ex:dlwt-pair compute the true value of $J_1$ from @eq:dlwt-values, with $F_1(0) = 4$.
:::
