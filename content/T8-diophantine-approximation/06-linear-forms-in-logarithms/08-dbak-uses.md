---
title: What the bounds give
---

What other questions become finite computations? In each example of this section a solution makes a linear form in logarithms small, and the lower bound limits its size. The large results are stated, with the linear form that each one uses.

## Prime factors of polynomial values

The numbers $n = 1, 2, 3, 8$ have the property that $n(n + 1)$ has only the prime factors $2$ and $3$. Are there others?

::: proposition prop:dbak-smooth (Neighbors with small prime factors) {lean="none: rests on the stated quantitative theorem"}
Assume @thm:dbak-quantitative. Let $p_1, \dots, p_s$ be prime numbers. There are only finitely many $n \geq 1$ for which all prime factors of $n(n + 1)$ are among them, and they are bounded by a number that can be computed.
:::

::: proof
Let $n \geq 2$. We have $\frac{n+1}n = p_1^{b_1}\cdots p_s^{b_s}$ with integers $b_i$. As $p_i^{\lvert b_i\rvert} \leq n + 1$, we get $\lvert b_i\rvert \leq B$ with $B = 2\log(n + 1)$, and $B \geq 2$. Let $\Lambda = b_1\log p_1 + \dots + b_s\log p_s = \log(1 + \frac1n)$. Then $0 < \Lambda < \frac1n$. By @eq:dbak-quantitative $\frac1n > B^{-C}$, so $\log n < C\log(2\log(n + 1))$. This is false for all $n$ above a bound that depends only on $C$.
:::

This is a case of a general fact.

::: theorem thm:dbak-largest-prime (Shorey and Tijdeman, stated) {lean="none: not in the pinned Mathlib"}
Let $f \in \mathbb{Z}[x]$ have at least two distinct complex roots. There are computable numbers $c > 0$ and $n_0$, which depend only on $f$, such that for each integer $n \geq n_0$ the largest prime factor of $f(n)$ is at least $c\log\log n$.
:::

This is from [@shoreytijdeman1976]. A polynomial such as $x^2$ must be excluded, because its value at a power of $2$ is again a power of $2$.

## An exponent below the degree

Liouville's theorem (@thm:aclo-liouville) gives $\lvert\alpha - \frac pq\rvert > cq^{-d}$ for an algebraic number $\alpha$ of degree $d \geq 2$, and $c$ can be computed. Can the exponent be smaller, with a constant that can still be computed? Linear forms in logarithms give this for $d \geq 3$: there are computable numbers $c > 0$ and $\kappa < d$, which depend on $\alpha$, with $\lvert\alpha - \frac pq\rvert > cq^{-\kappa}$ for all fractions. The way goes through the equation $F(x, y) = m$ for a form $F$ of degree $d$. Two of its linear factors are compared, and their quotient is a fixed number times a product of powers of units. The logarithm of this product is the linear form. Chapter 10 does this in Section 10.2. The theorem of Chapter 9 has the best exponent, but no constant.

## Class number one

::: remark rem:dbak-class-number-one (Nine fields)
There are exactly nine imaginary quadratic fields with class number one (@thm:qfld-class-number-one, stated). In 1948 Gelfond and Linnik saw that a computable lower bound for a form in three logarithms would leave finitely many fields, so Baker's paper of 1966 gave a solution. Stark's proof of 1967 [@stark1967] uses a different way, and the first proof is Heegner's [@heegner1952]. In 1971 Baker used only two logarithms [@masser2021]. If $\mathbb{Q}(\sqrt{-D})$ has class number one and $D$ is large, then an analytic formula gives
$$ \Bigl\lvert h_D\log\frac{5 + \sqrt{21}}2 - \frac{32}{21}\pi\sqrt D\Bigr\rvert < e^{-\pi\sqrt D/100} , $$ {#eq:dbak-class-number}
where the integer $h_D$ is the class number of $\mathbb{Q}(\sqrt{-21D})$. As $\pi = -i\log(-1)$, the left side is a linear form in the logarithms of $\frac{5+\sqrt{21}}2$ and $-1$ with algebraic coefficients. It is not $0$, by the theorem of Gelfond and Schneider. A bound of the type @eq:dbak-first-bound is much larger than the right side when $D$ is large. So $D$ is bounded.
:::

## Catalan's equation

In 1844 Catalan claimed that $8$ and $9$ are the only consecutive powers [@catalan1844].

::: theorem thm:dbak-tijdeman (Tijdeman, stated) {lean="none: not in the pinned Mathlib"}
There is a computable number $C$ such that all integers $x, y, p, q \geq 2$ with $x^p - y^q = 1$ are less than $C$.
:::

This is from [@tijdeman1976]. Which linear form is used? It is enough to treat prime numbers $p \neq q$, and the main case is that both are odd. By a theorem of Cassels, $p$ divides $y$ and $q$ divides $x$. The numbers $x - 1$ and $\frac{x^p-1}{x-1}$ have the product $y^q$ and the greatest common divisor $p$, and $p^2$ does not divide the second one. So $x - 1 = p^{q-1}r^q$ with an integer $r$, and in the same way $y + 1 = q^{p-1}s^p$. Now $x^p$ and $y^q$ are almost equal, so $(x - 1)^p$ and $(y + 1)^q$ are near each other. Hence
$$ \Lambda = p(q - 1)\log p - q(p - 1)\log q + pq\log\frac rs $$ {#eq:dbak-catalan}
is small. It has three logarithms, the coefficients are at most $pq$, and only the last height is not small. Lower bounds for forms of this type bound $p$ and $q$, and for fixed $p$ and $q$ another theorem of Baker bounds $x$ and $y$. Mihăilescu proved Catalan's claim in full in 2004 with cyclotomic fields [@mihailescu2004]. A preprint of OpenAI, dated December 14, 2026, claims the same for nonzero rational numbers: two powers with the signs plus or minus, with integer exponents at least 2 and not both 2, have the sum 1 only as $9 - 8 = 1$ [@openai2026db]. It is not refereed at the time of writing, and this chapter does not use it.

::: check chk:dbak-uses
1. Find all $n \leq 100$ for which $n(n + 1)$ has only the prime factors $2$ and $3$.
2. Why does @thm:dbak-largest-prime need two distinct roots?
3. For $3^2 - 2^3 = 1$ the primes are $p = 2$ and $q = 3$. Which of the two divisibilities of Cassels hold here?
:::
