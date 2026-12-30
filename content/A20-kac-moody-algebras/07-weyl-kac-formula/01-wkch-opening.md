---
title: One product, one sum
---

The trivial module of $\widehat{\mathfrak{sl}}_2$ has the character $1$. If Weyl's formula holds for it, then an infinite product of factors $1 - e^{-\alpha}$ is a sum with very few terms.

Take $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ with the indices $0, 1$, as in @sec:ihwm-opening. We write $(a, b)$ for $a\alpha_0 + b\alpha_1$, and
$$ u = e^{-\alpha_0}, \qquad v = e^{-\alpha_1}, \qquad \text{so that } e^{-(a, b)} = u^a v^b . $$
By @ex:ihwm-kostant-affine the positive roots are $(n, n - 1)$, $(n - 1, n)$ and $(n, n)$ for $n \ge 1$, each of multiplicity $1$.

## Weyl's claim

For a simple Lie algebra of finite dimension, @thm:wchf-character-formula with $\lambda = 0$ says nothing new: the module is $\mathbb{C}$, and the quotient is $1$. The content is in the denominator. Multiply @eq:wchf-identity by $e^{-\rho}$. Each factor $e^{\alpha/2} - e^{-\alpha/2}$ becomes $1 - e^{-\alpha}$, and we get
$$ \prod_{\alpha > 0} (1 - e^{-\alpha}) = \sum_{w \in W} \varepsilon(w)\, e^{w\rho - \rho} . $$
Now copy this for $\widehat{\mathfrak{sl}}_2$. Its Weyl group is the infinite dihedral group of @ex:rirt-dihedral, $\rho$ is a Weyl vector (@def:ivbf-weyl-vector), and $\varepsilon(w) = (-1)^{\ell(w)}$. The claim is
$$ \prod_{n \ge 1} (1 - u^n v^{n-1})(1 - u^{n-1} v^n)(1 - u^n v^n) = \sum_{w \in W} (-1)^{\ell(w)} e^{-(\rho - w\rho)} . $$ {#eq:wkch-opening}
The left side is an infinite product, but only finitely many factors have a degree of height at most $k$, so each coefficient is a finite computation.

## The sum side

Since $\langle \rho, \alpha_i^\vee \rangle = 1$, we have $r_i\rho = \rho - \alpha_i$. Also $r_0\alpha_1 = \alpha_1 + 2\alpha_0$ and $r_1\alpha_0 = \alpha_0 + 2\alpha_1$. So
$$ \rho - r_1 r_0 \rho = \alpha_1 + r_1\alpha_0 = (1, 3), \qquad \rho - r_0 r_1 r_0 \rho = \alpha_0 + r_0(1, 3) = (6, 3) . $$
The table lists the elements of length at most $3$. Each has a sign $(-1)^{\ell(w)}$ and a degree $\rho - w\rho$.

| $w$ | $1$ | $r_0$ | $r_1$ | $r_0 r_1$ | $r_1 r_0$ | $r_0 r_1 r_0$ | $r_1 r_0 r_1$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sign | $+$ | $-$ | $-$ | $+$ | $+$ | $-$ | $-$ |
| $\rho - w\rho$ | $(0, 0)$ | $(1, 0)$ | $(0, 1)$ | $(3, 1)$ | $(1, 3)$ | $(6, 3)$ | $(3, 6)$ |

So up to height $4$ the sum side is $1 - u - v + u^3 v + u v^3$. The next terms have the heights $9$ and $16$.

## The product side

Up to height $4$ there are six factors, for the roots $(1, 0)$, $(0, 1)$, $(1, 1)$, $(2, 1)$, $(1, 2)$ and $(2, 2)$. We drop each term of height $5$ or more. First
$$ (1 - u)(1 - v)(1 - uv) = 1 - u - v + u^2 v + u v^2 - u^2 v^2 . $$
Multiply by $1 - u^2 v - u v^2$; the product $u^3 v^3$ of the two terms has height $6$. The terms $\pm u^2 v$ and $\pm u v^2$ cancel, and
$$ 1 - u - v + u^3 v + u v^3 + u^2 v^2 $$
remains. The last factor $1 - u^2 v^2$ removes $u^2 v^2$. So both sides agree up to height $4$: of the $15$ degrees, only $5$ survive.

Our program multiplies the $18$ factors of height at most $12$. In all $91$ degrees $(a, b)$ with $a + b \le 12$, the two sides of @eq:wkch-opening agree. Only $7$ coefficients are not $0$, the ones of the table. @fig:wkch-opening shows them.

::: figure fig:wkch-opening {fig=a20-wkch-opening width=0.8}
The degrees $(a, b)$ with $a + b \le 12$. The small grey dots are the positive roots, one for each factor of the product. The black dots are the terms of the sum, with their signs. They lie on the parabola $(a - b)^2 = a + b$.
:::

## What the chapter proves

The identity @eq:wkch-opening holds to all heights. It is the case $\Lambda = 0$ of a formula for the character of every integrable $L(\Lambda)$, for every symmetrizable $A$ (@thm:wkch-character-formula). Chapter 8 reads @eq:wkch-opening as Jacobi's triple product.

::: check chk:wkch-opening

1. Compute $\rho - r_1 r_0 r_1 \rho$, and check that it lies on the parabola of @fig:wkch-opening.
2. Show that only finitely many positive roots of $\widehat{\mathfrak{sl}}_2$ have height at most $k$. Why does this make the left side of @eq:wkch-opening meaningful?
:::
