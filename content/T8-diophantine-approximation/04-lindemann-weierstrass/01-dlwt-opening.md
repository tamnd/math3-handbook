---
title: One relation and all its conjugates
---

Can $1 - \sqrt2\,e$ be zero? If it is, then $e = 1/\sqrt2$, so we can compute $e = 2.718\ldots$ and see that it is not. We look for an argument that does not need the size of $e$. Multiply by the number with the conjugate coefficient:
$$ (1 - \sqrt2\,e)(1 + \sqrt2\,e) = 1 - 2e^2 . $$ {#eq:dlwt-first-product}
If the first factor is zero, then $1 - 2e^2 = 0$. This is a relation for $e$ with integer coefficients, and @thm:dliu-e excludes it. The other factor need not be zero. It is there because it makes the coefficients rational.

The numbers are $1 - \sqrt2\,e = -2.8442\ldots$ and $1 - 2e^2 = -13.7781\ldots$ In the same way $\beta_0 + \beta_1e + \dots + \beta_me^m \neq 0$ for all algebraic numbers $\beta_0, \dots, \beta_m$ that are not all zero: multiply over the conjugates of the coefficients. So $e$ is transcendental over $\overline{\mathbb{Q}}$ too. Can the exponents also be algebraic numbers, as in $1 + e^{\sqrt2} - 3e^{\sqrt3}$?

## Two forms of the theorem

::: theorem thm:dlwt-linear (Lindemann-Weierstrass theorem, linear form) {lean="none: the pinned Mathlib has only LindemannWeierstrass.exp_polynomial_approx; later versions have linearIndependent_exp"}
Let $\alpha_1, \dots, \alpha_n$ be distinct algebraic numbers, and let $\beta_1, \dots, \beta_n$ be algebraic numbers that are not all zero. Then
$$ \beta_1e^{\alpha_1} + \dots + \beta_ne^{\alpha_n} \neq 0 . $$
:::

In other words, the numbers $e^\alpha$ with $\alpha \in \overline{\mathbb{Q}}$ are linearly independent over $\overline{\mathbb{Q}}$. The **Lindemann-Weierstrass theorem** is this statement, or the following one.

::: theorem thm:dlwt-independence (Lindemann-Weierstrass theorem, independent form) {lean="none: not in the pinned Mathlib; later versions have algebraicIndependent_exp"}
Let $\alpha_1, \dots, \alpha_n$ be algebraic numbers that are linearly independent over $\mathbb{Q}$. Then $e^{\alpha_1}, \dots, e^{\alpha_n}$ are algebraically independent over $\mathbb{Q}$.
:::

The second form shows best what is new. For example, $1$ and $\sqrt2$ are linearly independent over $\mathbb{Q}$, so there is no polynomial relation between $e$ and $e^{\sqrt2}$. The condition is necessary: from $\alpha_3 = 2\alpha_1 - \alpha_2$ we get $e^{\alpha_3}e^{\alpha_2} = (e^{\alpha_1})^2$.

For $\alpha_1 = 0$ and $\alpha_2 = \alpha \neq 0$ the first form says that $e^\alpha$ is transcendental. This is the statement that A5 gave without proof (@prop:aclo-hermite-lindemann). With $\alpha = i\pi$ it gives @thm:dliu-pi again.

::: proposition prop:dlwt-equivalent (The two forms are equivalent) {lean="none: a step of the proof on paper"}
Each of @thm:dlwt-linear and @thm:dlwt-independence implies the other. The linear form also implies that the numbers $e^{\alpha_i}$ of the second form are algebraically independent over $\overline{\mathbb{Q}}$.
:::

The first direction needs one observation on exponents. For the second one we write the exponents in a basis and use a common denominator.

::: proof
*From linear to independent.* Let $\alpha_1, \dots, \alpha_n$ be algebraic and linearly independent over $\mathbb{Q}$, and let $P \neq 0$ be a polynomial in $x_1, \dots, x_n$ with coefficients in $\overline{\mathbb{Q}}$. Write $P = \sum_kp_kx^k$, where $k = (k_1, \dots, k_n)$ runs over finitely many exponent vectors and $p_k \neq 0$. Then
$$ P(e^{\alpha_1}, \dots, e^{\alpha_n}) = \sum_kp_ke^{k_1\alpha_1 + \dots + k_n\alpha_n} . $$ {#eq:dlwt-monomials}
Different vectors $k$ and $k'$ give different exponents. Indeed, from $\sum_ik_i\alpha_i = \sum_ik'_i\alpha_i$ we get $\sum_i(k_i - k'_i)\alpha_i = 0$ with integer coefficients, so $k = k'$. Hence @eq:dlwt-monomials is a sum as in @thm:dlwt-linear, and it is not zero.

*From independent to linear.* Suppose that $\sum_{i=1}^n\beta_ie^{\alpha_i} = 0$ with distinct $\alpha_i$. Leave out the terms with $\beta_i = 0$. One term $\beta_1e^{\alpha_1}$ with $\beta_1 \neq 0$ is not zero, so at least two terms are left, and one exponent is not $0$. Therefore the $\mathbb{Q}$-vector space spanned by the exponents has a basis $\gamma_1, \dots, \gamma_m$ with $m \geq 1$. The coordinates of the $\alpha_i$ in this basis are rational. Let $d$ be a common denominator, and let $\delta_j = \gamma_j/d$. Then $\alpha_i = \sum_{j=1}^mk_{ij}\delta_j$ for $k_{ij} \in \mathbb{Z}$. The numbers $\delta_j$ are algebraic and linearly independent over $\mathbb{Q}$. By @thm:dlwt-independence the numbers $y_j = e^{\delta_j}$ are algebraically independent over $\mathbb{Q}$. Choose an integer $M$ such that $k_{ij} + M \geq 0$ for all $i$ and $j$. Multiply the relation by $(y_1 \cdots y_m)^M$:
$$ P(y_1, \dots, y_m) = 0 \quad\text{for}\quad P = \sum_{i=1}^n\beta_ix_1^{k_{i1}+M} \cdots x_m^{k_{im}+M} . $$
The $\alpha_i$ are distinct, so the monomials are distinct and $P \neq 0$.

The coefficients of $P$ are algebraic, not rational. Let $L$ be a number field in $\mathbb{C}$ that contains them and is Galois over $\mathbb{Q}$, with the group $G$. Let $P^\sigma$ be $P$ with $\sigma \in G$ applied to the coefficients. The product $R = \prod_{\sigma \in G}P^\sigma$ does not change if an element of $G$ is applied to its coefficients, so they are rational (@thm:ftgt-galois-equiv). It is not zero, because a polynomial ring over a field has no zero divisors. But $R(y_1, \dots, y_m) = 0$, because $P$ is one of the factors. This contradicts the independence of the $y_j$.
:::

The last paragraph is the trick of @eq:dlwt-first-product, for polynomials. We shall use it twice more. It is enough to prove the linear form, and this takes the next four sections.

## The plan of the proof

1. Replace the relation by one whose coefficients are integers and whose exponents come in full sets of conjugates, with equal coefficients on each set (@sec:dlwt-ring and @sec:dlwt-reduction).
2. For each exponent $\alpha_i$ take an auxiliary function $f_i$ and build a number $J_i$ from Hermite's integrals. The relation turns $J_i$ into a sum of values of derivatives (@sec:dlwt-integrals).
3. The product $N = J_1 \cdots J_n$ is a rational integer. It is divisible by $((p-1)!)^n$, and it is not zero (@sec:dlwt-proof).
4. The integrals give $\lvert N\rvert \leq c^p$ with a constant $c$. For a large prime $p$ this is less than $((p-1)!)^n$, a contradiction.

This proof follows Baker [@baker1975b, Chapter 1]. Lindemann stated the theorem in 1882 [@lindemann1882], and Weierstrass gave the first complete proof in 1885 [@weierstrass1885b].

::: example ex:dlwt-degree-sine (One degree and one radian)
Is $\sin 1^\circ$ transcendental? One degree is $\frac{\pi}{180}$. The number $\zeta = e^{i\pi/180}$ satisfies $\zeta^{360} = 1$, so it is algebraic, and so is $\sin1^\circ = \frac{\zeta - \zeta^{-1}}{2i} = 0.01745\ldots$ Here the exponent $i\pi/180$ is not algebraic, and the theorem says nothing. But $2i\sin1 = e^i - e^{-i}$, with the angle in radians, has algebraic exponents. If $s = \sin 1$ is algebraic, then $e^i - e^{-i} - 2is\,e^0 = 0$ is a relation with the distinct exponents $i$, $-i$, $0$. So $\sin 1 = 0.84147\ldots$ is transcendental.
:::

::: check chk:dlwt-opening
1. Multiply out the product of $1 - \zeta e$ over the three cube roots of unity $\zeta$.
2. Are $e^{\sqrt2}$ and $e^{\sqrt8}$ algebraically independent? What is wrong with the exponents?
3. In the second half of the proof, let $n = 2$, $\alpha_1 = \frac12$, $\alpha_2 = -\frac13$. Give $\delta_1$, the $k_{i1}$, and the least $M$.
:::
