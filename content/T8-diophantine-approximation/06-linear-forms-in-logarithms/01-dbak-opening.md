---
title: Powers of 2 near powers of 3
---

The power $2^{19} = 524288$ is near $3^{12} = 531441$. The quotient is $0.98654\ldots$ The quotient $2^{84}/3^{53} = 0.99791\ldots$ is nearer to $1$, and $2^{1054}/3^{665} = 0.999956\ldots$ is nearer again. A quotient of this type is never $1$, because no power of $2$ with a positive exponent is a power of $3$. How near to $1$ can it come?

Take logarithms. How small can $\Lambda = a\log2 - b\log3$ be for positive integers $a$ and $b$? Near $0$ the numbers $2^a/3^b - 1 = e^\Lambda - 1$ and $\Lambda$ are almost equal.

::: example ex:dbak-five-pairs (Five pairs)
For these pairs $\Lambda$ is small.

| $(a, b)$ | $\Lambda = a\log2 - b\log3$ | $b\,\lvert\Lambda\rvert$ |
| --- | --- | --- |
| $(8, 5)$ | $0.05211\ldots$ | $0.26$ |
| $(19, 12)$ | $-0.01355\ldots$ | $0.16$ |
| $(84, 53)$ | $-0.002088\ldots$ | $0.11$ |
| $(485, 306)$ | $0.001022\ldots$ | $0.31$ |
| $(1054, 665)$ | $-0.00004365\ldots$ | $0.029$ |

The fractions $a/b$ are convergents of $\log3/\log2 = 1.58496\ldots$ For each convergent we have $\lvert b\frac{\log3}{\log2} - a\rvert < \frac1b$ (@thm:cfr-error), so $\lvert\Lambda\rvert < \frac{\log2}{b}$. There are infinitely many convergents, because $\log3/\log2$ is irrational.
:::

## Two lower bounds

A first lower bound uses only that $2^a - 3^b$ is an integer that is not $0$. From $\lvert2^a - 3^b\rvert \geq 1$ we get $\lvert e^\Lambda - 1\rvert \geq 3^{-b}$, and then $\lvert\Lambda\rvert > \frac12 3^{-b}$ (@exr:dbak-trivial). This is weak: in @fig:dbak-small-values the bound falls away from the points at once. A bound of the form $b^{-C}$ is a straight line there, and it follows the points.

::: figure fig:dbak-small-values {fig=t8-dbak-small-values width=0.9}
The values $\lvert a\log2 - b\log3\rvert$ for $1 \leq b \leq 1000$, with the best $a$ for each $b$, on logarithmic axes. The curve is $\frac12 3^{-b}$, and the line is $b^{-2}$. The larger points are the best pairs, such as $(1054, 665)$. In this range all points with $b \geq 3$ are above the line. The theorem of this chapter says that some line $b^{-C}$ does this for all $b \geq 2$.
:::

::: definition def:dbak-linear-form (Linear form in logarithms)
Let $\alpha_1, \dots, \alpha_n$ be nonzero algebraic numbers. For each $i$ choose one complex number $\log\alpha_i$ with $e^{\log\alpha_i} = \alpha_i$, and keep it fixed. A **linear form in logarithms** is a number
$$ \Lambda = \beta_0 + \beta_1\log\alpha_1 + \dots + \beta_n\log\alpha_n $$ {#eq:dbak-linear-form}
with algebraic numbers $\beta_0, \dots, \beta_n$.
:::

In this chapter the letter $\Lambda$ always means such a number. In other chapters it is a lattice. The values $\log\alpha_i$ are part of the data, since $\log1$ can also be $2\pi i$. For $\beta_0 = 0$ and integers $\beta_i = b_i$ we have $e^\Lambda = \alpha_1^{b_1}\cdots\alpha_n^{b_n}$.

## The two theorems

When is $\Lambda$ equal to zero? Relations with rational coefficients exist, such as $\log4 - 2\log2 = 0$. Algebraic coefficients give nothing new.

::: theorem thm:dbak-homogeneous (Baker) {lean="none: not in the pinned Mathlib"}
Let $\alpha_1, \dots, \alpha_n$ be nonzero algebraic numbers with fixed logarithms. Suppose that $\log\alpha_1, \dots, \log\alpha_n$ are linearly independent over $\mathbb{Q}$. Then the $n + 1$ numbers $1, \log\alpha_1, \dots, \log\alpha_n$ are linearly independent over the field $\overline{\mathbb{Q}}$ of the algebraic numbers.
:::

This is **Baker's theorem**. Baker proved it in a series of papers from 1966 and 1967 [@baker1966; @baker1967; @baker1967b]. In particular $\beta_1\log\alpha_1 + \dots + \beta_n\log\alpha_n \neq 0$ for algebraic $\beta_i$ that are not all zero. For $n = 2$ this is the theorem of Gelfond and Schneider in the form of @cor:dgsc-quotient. For $n = 1$ the theorem says that $\log\alpha$ is transcendental if it is not $0$, and this is Lindemann's result (@cor:dlwt-functions). The proof takes Sections 6.3 to 6.5.

::: example ex:dbak-three-logs (Three logarithms and the number 1)
The numbers $\log2$, $\log3$ and $\log5$ are linearly independent over $\mathbb{Q}$. A relation with rational coefficients becomes $2^a3^b5^c = 1$ with integers after multiplication by a denominator, and unique factorization gives $a = b = c = 0$. By @thm:dbak-homogeneous the number
$$ \sqrt2\log2 + \sqrt3\log3 + \sqrt[3]{5}\log5 = 5.63521\ldots $$
is not algebraic. The method of Chapter 5 cannot treat this number, because it has three logarithms.
:::

The second theorem says how far a nonzero form with integer coefficients is from $0$. It is stated here, and Section 6.6 gives its constant.

::: theorem thm:dbak-quantitative (The quantitative form, stated) {lean="none: not in the pinned Mathlib"}
Let $\alpha_1, \dots, \alpha_n$ be nonzero algebraic numbers with fixed logarithms. There is a computable number $C > 0$, which depends only on the $\alpha_i$ and on these logarithms, with the following property. Let $b_1, \dots, b_n$ be integers with $\lvert b_i\rvert \leq B$, where $B \geq 2$, and let $\Lambda = b_1\log\alpha_1 + \dots + b_n\log\alpha_n$. If $\Lambda \neq 0$, then
$$ \lvert\Lambda\rvert > B^{-C} . $$ {#eq:dbak-quantitative}
:::

The bound is a power of $B$, and the first bound above was exponential in $B$. This is the best possible form, apart from the value of $C$, as the convergents in @ex:dbak-five-pairs show. For the proof see [@bakerwustholz1993]. @Rem:dbak-first-bound has a weaker bound.

::: pitfall pit:dbak-branch (Independent numbers, dependent logarithms)
The condition is on the logarithms, not on the numbers $\alpha_i$. Let $\alpha_1 = 2$ and $\alpha_2 = -2$, with $\log\alpha_1 = \log2$ and $\log\alpha_2 = \log2 + i\pi$. Here $\alpha_1^2 = \alpha_2^2$, but the two logarithms are linearly independent over $\mathbb{Q}$: the imaginary part of a relation gives the coefficient $0$ for $\log\alpha_2$.
:::

::: check chk:dbak-opening
1. Compute $\Lambda$ for $(a, b) = (3, 2)$. Is $2^3/3^2$ on the left or on the right of $1$?
2. Is $\log2 + \sqrt2\log3$ algebraic? Which $\beta_i$ do you use?
3. Give a nonzero algebraic number $\alpha$ and two values of $\log\alpha$ that are linearly independent over $\mathbb{Q}$.
:::
