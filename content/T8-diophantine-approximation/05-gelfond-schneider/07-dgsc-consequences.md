---
title: Consequences
---

Is $\log2/\log3$ a transcendental number? It looks like a question about two unknown numbers. But the quotient is an exponent: $3^{\log2/\log3} = 2$. If the exponent were algebraic and irrational, then the value $2$ would be transcendental.

::: corollary cor:dgsc-quotient (Quotients of logarithms) {lean="none: it rests on the theorem of this chapter"}
Let $\lambda_1$ and $\lambda_2$ be complex numbers for which $e^{\lambda_1}$ and $e^{\lambda_2}$ are algebraic, and let $\lambda_2 \neq 0$. Then $\lambda_1/\lambda_2$ is rational or transcendental.
:::

::: proof
Let $\beta = \lambda_1/\lambda_2$, and suppose that it is algebraic and irrational. By @prop:dgsc-logarithms the number $e^{\beta\lambda_2} = e^{\lambda_1}$ is transcendental. This contradicts the hypothesis.
:::

::: example ex:dgsc-log-quotients (Logarithms of integers)
The number $\log2/\log3 = 0.63092\ldots$ is irrational. If it were $p/q$ with positive integers, then $2^q = 3^p$, against unique factorization. This argument is elementary, but it says nothing about algebraic numbers of higher degree. By @cor:dgsc-quotient the number is transcendental. In the same way $\log_{10}2 = 0.30102\ldots$ is transcendental. The quotient $\log8/\log4 = \frac32$ is rational.

Now take $\lambda_1 = \log2$ and $\lambda_2 = i\pi$. The quotient is not real, so it is not rational, and it is transcendental. So $\log2/\pi$ is transcendental too.
:::

::: example ex:dgsc-x-to-x (An equation with a transcendental solution)
The function $x^x$ increases for $x \geq 1$, and $x^x = 2$ has one solution there, $x = 1.55961\ldots$ Suppose that it is a fraction $p/q$ in lowest terms. Then $p^p = 2^qq^p$, so each prime factor of $q$ divides $p$. Hence $q = 1$ and $p^p = 2$, which is impossible. If $x$ were algebraic and irrational, then $x^x$ would be transcendental. So $x$ is transcendental.
:::

## Angles

::: corollary cor:dgsc-triangle (Angles of a triangle) {lean="none: it rests on the theorem of this chapter"}
Let the three sides of a triangle have algebraic lengths. For each angle $\theta$ of the triangle, in radians, $\theta/\pi$ is rational or transcendental.
:::

::: proof
Let $u$ and $v$ be the sides at the angle, and let $w$ be the opposite side. By the law of cosines $\cos\theta = (u^2 + v^2 - w^2)/(2uv)$. This is algebraic. So $\sin\theta$ is algebraic, because $\sin^2\theta = 1 - \cos^2\theta$. Hence $e^{i\theta} = \cos\theta + i\sin\theta$ is algebraic. Now apply @cor:dgsc-quotient to $\lambda_1 = i\theta$ and $\lambda_2 = i\pi$.
:::

In the triangle with the sides $3$, $4$, $5$ the smallest angle has $\theta/\pi = 0.20483\ldots$ In triangles with integer sides, only the angles of $60$, $90$ and $120$ degrees are rational multiples of $\pi$ (@exr:dgsc-integer-triangle). So $\theta/\pi$ is transcendental here. In other words, this angle in degrees is a transcendental number.

::: pitfall pit:dgsc-products (Only quotients)
The theorem says nothing about $\log2 \cdot \log3$ or about $2^{\log3}$. In the first number the two logarithms are not a quotient. In the second one the exponent $\log3$ is transcendental. It also says nothing about sums such as $2^{\sqrt2} + 2^{\sqrt3}$, because a sum of two transcendental numbers can be algebraic.
:::

What about three logarithms? Suppose that $\log2$, $\log3$ and $\log5$ satisfy $\beta_1\log2 + \beta_2\log3 + \beta_3\log5 = 0$ with algebraic $\beta_i$ that are not all zero. For two logarithms @cor:dgsc-quotient answers the question. For more logarithms the method of this chapter is not enough, and Chapter 6 has the theorem of Baker.

::: check chk:dgsc-consequences
1. Is $\log_49$ transcendental? Is $\log_927$?
2. Show that $e^{\pi\sqrt3}$ is transcendental.
3. A triangle has the sides $1$, $1$, $\sqrt2$. Which case of @cor:dgsc-triangle occurs?
:::
