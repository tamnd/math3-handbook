---
title: From Liouville to Roth
---

The fractions $\frac54$, $\frac{63}{50}$ and $\frac{635}{504}$ are close to $\sqrt[3]{2} = 1.259921\ldots$ We compare the error with a power of the denominator. The *exponent* of $p/q$ is the number $\tau$ with $\lvert\sqrt[3]{2} - p/q\rvert = q^{-\tau}$.

| Fraction | Error | Exponent |
| --- | --- | --- |
| $5/4$ | $9.921 \cdot 10^{-3}$ | $3.328$ |
| $63/50$ | $7.895 \cdot 10^{-5}$ | $2.415$ |
| $635/504$ | $4.150 \cdot 10^{-7}$ | $2.362$ |

Every irrational number has infinitely many fractions with an exponent above $2$ (@prop:cfr-dirichlet). How far above $2$ can it stay?

## One question and five answers

Let $\alpha$ be a real algebraic number of degree $n$. For which $\tau$ does
$$ \left\lvert\alpha - \frac pq\right\rvert < \frac1{q^\tau} $$ {#eq:dsie-tau}
have only finitely many solutions? In this chapter a solution is a fraction $p/q$ in lowest terms with $q \geq 1$. A common factor would only make the right side smaller.

We need Liouville's constant in terms of the coefficients, so we repeat the proof of @thm:aclo-liouville. For a polynomial $P$ with integer coefficients let $H(P)$ be the largest absolute value of a coefficient. The *minimal polynomial over $\mathbb{Z}$* of $\alpha$ is the irreducible primitive $f \in \mathbb{Z}[x]$ with $f(\alpha) = 0$ and a positive leading coefficient.

::: proposition prop:dsie-liouville (Liouville's bound with its constant) {lean="none: Mathlib has Liouville.exists_pos_real_of_irrational_root, with a constant that is not explicit"}
Let $\alpha$ be a real algebraic number of degree $n \geq 2$, with the minimal polynomial $f$ over $\mathbb{Z}$. Then for all integers $p$ and $q \geq 1$
$$ \left\lvert\alpha - \frac pq\right\rvert \geq \frac{c(\alpha)}{q^n}, \qquad c(\alpha) = \frac1{n^2H(f)(1 + \lvert\alpha\rvert)^{n-1}} . $$ {#eq:dsie-liouville}
:::

::: proof
As $c(\alpha) \leq 1$, we may assume that $\lvert\alpha - p/q\rvert < 1$. The polynomial $f$ is irreducible of degree at least $2$, so $f(p/q) \neq 0$. The number $q^nf(p/q)$ is an integer, so $\lvert f(p/q)\rvert \geq q^{-n}$. By the mean value theorem $\lvert f(p/q)\rvert = \lvert\alpha - p/q\rvert\,\lvert f'(t)\rvert$ for a number $t$ between $\alpha$ and $p/q$. Here $\lvert t\rvert \leq 1 + \lvert\alpha\rvert$, and each of the $n$ terms of $f'(t)$ is at most $nH(f)(1 + \lvert\alpha\rvert)^{n-1}$.
:::

If $\tau > n$, then a solution of @eq:dsie-tau has $q^{\tau - n} < 1/c(\alpha)$. So there are finitely many solutions, and we can list them. Each later step lowered the exponent with more of the same idea. The list gives the condition on $\tau$ for finitely many solutions.

- Liouville 1844 [@liouville1844]: $\tau > n$.
- Thue 1909 [@thue1909]: $\tau > \frac n2 + 1$.
- Siegel 1921 [@siegel1921a]: $\tau > \min_s\bigl(\frac n{s+1} + s\bigr)$, where $s$ runs over the integers with $0 \leq s \leq n - 1$.
- Dyson 1947 [@dyson1947], and Gelfond [@gelfond1960]: $\tau > \sqrt{2n}$.
- Roth 1955 [@roth1955]: $\tau > 2$.

For $n \geq 2$ Roth's exponent is the best possible, by Dirichlet's theorem. This chapter proves Thue's theorem, and Chapter 8 proves Roth's. @fig:dsie-exponents shows the five exponents for each degree.

::: example ex:dsie-five-exponents (The degrees 3 and 7)
For $n = 3$ the exponents of Liouville and Thue are $3$ and $\frac52$. Siegel's minimum runs over $3$, $\frac32 + 1$ and $1 + 2$, so it is $\frac52$ too. The others are $\sqrt6 = 2.449\ldots$ and $2$.

For $n = 7$ Liouville has $7$ and Thue has $\frac92$. Siegel's minimum is $\frac73 + 2 = \frac{13}3 = 4.333\ldots$ at $s = 2$. Then follow $\sqrt{14} = 3.741\ldots$ and $2$.
:::

## An exponent below the degree solves an equation

What do we gain if $3$ goes down to $2.9$ for $\sqrt[3]{2}$? Let $m \neq 0$ be an integer and look for integers with
$$ x^3 - 2y^3 = m . $$ {#eq:dsie-cubic}
Let $\alpha = \sqrt[3]{2}$. The left side is $(x - \alpha y)(x^2 + \alpha xy + \alpha^2y^2)$, and the second factor is at least $\frac34\alpha^2y^2 > y^2$. So a solution with $y > 0$ has
$$ \left\lvert\alpha - \frac xy\right\rvert < \frac{\lvert m\rvert}{y^3} . $$ {#eq:dsie-near-asymptote}
Liouville's bound does not exclude this. But let $\tau < 3$. As soon as $y^{3 - \tau} \geq \lvert m\rvert$, the fraction $x/y$ is a solution of @eq:dsie-tau. So every exponent below the degree gives a theorem on equations (@exr:dsie-cubic). @fig:dsie-curve shows the curve near its asymptote.

::: figure fig:dsie-curve {fig=t8-dsie-curve width=0.85}
The curve $x^3 - 2y^3 = 1$ and its asymptote $x = \sqrt[3]{2}\,y$, dashed. The filled points are $(1, 0)$ and $(-1, -1)$, which are on the curve. The hollow points $(4, 3)$ and $(5, 4)$ are near it, and there $x^3 - 2y^3$ is $10$ and $-3$.
:::

## The plan of Thue

Liouville's proof takes the value of one polynomial at one fraction. A better polynomial in one variable does not help. If $P \in \mathbb{Z}[x]$ has a zero of order $m$ at $\alpha$, then $f^m$ divides $P$. So $P(p/q)$ is about $\lvert\alpha - p/q\rvert^m$, with the denominator $q^{\deg P}$ and $\deg P \geq nm$, and we are back at the exponent $n$.

Thue takes a polynomial $P(x, y)$ in two variables and two good fractions $p_1/q_1$ and $p_2/q_2$. The proof has the four steps of @sec:dliu-hermite.

1. *The auxiliary function.* A polynomial $P(x, y) = P_0(x) - yP_1(x)$ with small integer coefficients, such that $P(x, \alpha)$ has a zero of high order at $\alpha$.
2. *It is small* at the point $(p_1/q_1, p_2/q_2)$ near $(\alpha, \alpha)$.
3. *It is not zero*, or a derivative of low order in $x$ is not zero there.
4. *The lower bound.* A nonzero fraction with a known denominator is not too small.

A polynomial that is built for such a proof is called an **auxiliary polynomial**. Siegel's lemma proves that it exists and bounds its coefficients. The gain comes from the second variable: the degree in $x$ is about $\frac n2m$ and not $nm$, because $P_0$ and $P_1$ together have twice as many coefficients.

@sec:dsie-siegel looks at Siegel's lemma more closely. The proof of Thue's theorem does not need it, and @lem:dgsc-siegel is enough there.

::: check chk:dsie-opening
1. Compute the exponent of the fraction $\frac{29}{23}$ for $\sqrt[3]{2}$ to two decimals.
2. Let $n = 9$. Which $s$ gives Siegel's minimum, and what are the five exponents?
3. Liouville's theorem for $\tau > n$ gives a list of all solutions of @eq:dsie-tau. Which number do you need for this list?
:::
