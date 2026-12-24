---
title: A number that is not algebraic
---

In 1844 Liouville gave the first numbers that are proved to be roots of no polynomial with integer coefficients, except the polynomial $0$. The best known example is
$$ L = \sum_{k=1}^{\infty} 10^{-k!} = 0.110001000000000000000001000\dots $$
The proof is in A5, and it has two parts. A real algebraic number $\alpha$ of degree $d$ satisfies $\lvert\alpha - p/q\rvert \geq c/q^d$ for all fractions $p/q \neq \alpha$, with a constant $c > 0$ that depends on $\alpha$ (@thm:aclo-liouville). But if we cut the decimals of $L$ before a long run of zeros, we get a fraction with the denominator $q_n = 10^{n!}$ and an error below $2/q_n^{n+1}$ (@ex:aclo-liouville-constant). No $d$ and $c$ allow this for all $n$. So $L$ is a [[transcendental-number]].

A real number $\xi$ is a [[liouville-number]] if for each $n \geq 1$ there are integers $p$ and $q \geq 2$ with $0 < \lvert\xi - p/q\rvert < q^{-n}$ (@def:aclo-liouville). @fig:dliu-constant shows why $L$ is one. The number was built for this test.

## The test fails for $e$

Do $e$ and $\pi$ pass it too? For $e$ the answer is no. Chapter 2 found the irrationality exponent $\mu(e) = 2$ (@ex:dcfr-exponent-e). For each $\nu > 2$ only finitely many fractions satisfy $0 < \lvert e - p/q\rvert < q^{-\nu}$. The number $\sqrt2$ has the same exponent $2$. So the quality of the best fractions for one number cannot tell us that $e$ is transcendental and $\sqrt2$ is not. The new idea is to approximate several numbers at once. Let $m \geq 1$, and look at $e, e^2, \dots, e^m$ together. If they have good approximations with one common denominator, then a polynomial equation of degree $m$ for $e$ turns into an equation between integers.

::: proposition prop:dliu-criterion (One denominator for several numbers) {lean="none: an elementary step, used in the proofs of this chapter"}
Let $\xi_1, \dots, \xi_m$ be real numbers, and let $a_0, a_1, \dots, a_m$ be integers. Suppose that for each $\varepsilon > 0$ there are integers $q, p_1, \dots, p_m$ with
$$ \lvert q\xi_k - p_k\rvert < \varepsilon \quad (1 \leq k \leq m) \qquad\text{and}\qquad a_0q + a_1p_1 + \dots + a_mp_m \neq 0 . $$
Then $a_0 + a_1\xi_1 + \dots + a_m\xi_m \neq 0$.
:::

::: proof
Suppose that the sum is $0$. Multiply it by $q$ and subtract it from the integer $N = a_0q + a_1p_1 + \dots + a_mp_m$. This gives
$$ N = \sum_{k=1}^{m}a_k(p_k - q\xi_k), \qquad\text{so}\qquad \lvert N\rvert \leq \varepsilon\sum_{k=1}^{m}\lvert a_k\rvert . $$
Choose $\varepsilon > 0$ with $\varepsilon\sum\lvert a_k\rvert < 1$. Then $\lvert N\rvert < 1$. But $N$ is an integer other than $0$, a contradiction.
:::

The proof uses one fact about the integers: there is no integer strictly between $0$ and $1$. All the proofs of transcendence in this volume rest on it, or on its form for algebraic numbers.

The condition $N \neq 0$ is not a formality. Let $\xi_1 = \sqrt2$ and $\xi_2 = 1 + \sqrt2$, so that $1 + \xi_1 - \xi_2 = 0$. If both errors are below $\frac12$, then $q + p_1 - p_2 = 0$. For a true relation the condition must fail as soon as the errors are small. So a proof must show $N \neq 0$ from the way in which the integers are built. This is the hard part for $e$, and a prime number will do it.

::: example ex:dliu-two-powers (Two powers of $e$)
Take $q = 6272$, $p_1 = 17049$ and $p_2 = 46344$. Then
$$ 6272e - 17049 = 0.0636\ldots, \qquad 6272e^2 - 46344 = 0.1598\ldots $$
Suppose that $a_0 + a_1e + a_2e^2 = 0$ with $\lvert a_1\rvert, \lvert a_2\rvert \leq 4$. Then $N = 6272a_0 + 17049a_1 + 46344a_2$ satisfies $\lvert N\rvert \leq 4(0.0637 + 0.1599) < 1$, so $N = 0$. Modulo $3$ we have $6272 \equiv 2$, and the other two numbers are divisible by $3$. So $3 \mid a_0$. Thus one line of arithmetic excludes all relations of this size with $3 \nmid a_0$.
:::

The three integers come from an integral that Hermite used in 1873. @sec:dliu-hermite builds them, @sec:dliu-e proves that $e$ is transcendental, and @sec:dliu-pi changes the construction for $\pi$. Before that we ask how special Liouville's numbers are, and we define lower bounds. At the end @sec:dliu-zeta-two proves that $\pi$ is not a Liouville number either.

::: check chk:dliu-opening
1. Which fraction with the denominator $10^6$ is close to $L$, and how large is the error?
2. A real number $\xi$ has $\mu(\xi) = 3$. Which degrees does @thm:aclo-liouville exclude for $\xi$?
3. In @prop:dliu-criterion let $m = 1$, and let $\xi_1$ be irrational. For which $(a_0, a_1)$ is the conclusion false?
:::
