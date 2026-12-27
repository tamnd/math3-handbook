---
title: Growth from poles
---

## A table that asks for a reason

We write $D(x) = \sum_{n \ge 1} d(n) e^{-nx}$ for $x > 0$. The series converges, because $d(n) \le n$. The table compares $D(x)$ with the approximations
$$ A_1(x) = \frac{\gamma - \ln x}{x} , \qquad A_2(x) = A_1(x) + \frac14 , \qquad A_3(x) = A_2(x) - \frac{x}{144} . $$ {#eq:melh-three-terms}

| $x$ | $D(x)$ | $A_1(x)$ | $A_2(x)$ | $A_3(x)$ |
| --- | --- | --- | --- | --- |
| $1$ | $0.8202595$ | $0.5772157$ | $0.8272157$ | $0.8202712$ |
| $0.1$ | $29.0473131229$ | $28.7980075790$ | $29.0480075790$ | $29.0473131345$ |
| $0.01$ | $518.488515645$ | $518.238585089$ | $518.488585089$ | $518.488515645$ |

For $x = 0.1$ the first nine digits of $D$ and $A_3$ agree. For $x = 0.01$ the difference $D - A_3$ is $-1.2 \cdot 10^{-11}$.

The first term can be guessed. By symmetry $D(x)$ counts lattice points $(k, m)$ with the weight $e^{-kmx}$, and a sum over $k$ gives $D(x) = \sum_{m \ge 1} \frac{1}{e^{mx} - 1}$. For small $mx$ a term is about $\frac{1}{mx}$, and the terms with $mx > 1$ are small. So $D(x)$ is about $\frac1x \sum_{m \le 1/x} \frac1m$, which is about $\frac1x \ln \frac1x$. But the numbers $\gamma$, $\frac14$ and $-\frac{1}{144}$ do not come from such a guess.

## From the sum to a product

We use Euler's integral in the form $\int_0^\infty e^{-nx} x^{s-1} \, dx = n^{-s} \Gamma(s)$ for $\operatorname{Re} s > 0$. We multiply it by $d(n)$ and add over $n$. For $\operatorname{Re} s > 1$ the sum of the integrals of the moduli is $\sum d(n) n^{-\operatorname{Re} s} \Gamma(\operatorname{Re} s) < \infty$, so we may exchange the sum and the integral (@thm:fub-tonelli, @thm:fub-fubini). Since $\sum d(n) n^{-s} = \zeta(s)^2$,
$$ \int_0^\infty D(x) \, x^{s-1} \, dx = \Gamma(s) \, \zeta(s)^2 \qquad (\operatorname{Re} s > 1) . $$ {#eq:melh-divisor-transform}
The left side has a meaning only for $\operatorname{Re} s > 1$, but the right side is meromorphic in the plane. Its first poles from the right are at $1$, $0$ and $-1$. We compute the residues of $\Gamma(s) \zeta(s)^2 x^{-s}$ there.

*At* $s = 1$. Let $w = s - 1$. We have $\Gamma(1 + w) = 1 - \gamma w + O(w^2)$ and $x^{-s} = \frac1x (1 - w \ln x + O(w^2))$. In @eq:gz-zeta-minus-pole the value at $s = 1$ is $\sum_n \big( \frac1n - \ln \frac{n+1}{n} \big) = \gamma$, so $\zeta(1 + w) = \frac1w + \gamma + O(w)$. Therefore
$$ \Gamma(s) \zeta(s)^2 x^{-s} = \frac1x \Big( \frac{1}{w^2} + \frac{2\gamma}{w} + O(1) \Big) \big( 1 - (\gamma + \ln x) w + O(w^2) \big) , $$
and the residue is $\frac1x (2\gamma - \gamma - \ln x) = \frac{\gamma - \ln x}{x}$.

*At* $s = 0$ and $s = -1$. Here $\Gamma$ has the residues $1$ and $-1$ (@prop:gz-gamma-residues), and $\zeta(0) = -\frac12$, $\zeta(-1) = -\frac{1}{12}$ (@prop:gz-zeta-bernoulli). The residues are $\frac14$ and $-\frac{x}{144}$.

These are the three terms of @eq:melh-three-terms. At $s = -2$ the function has no pole, because $\zeta(-2) = 0$. At $s = -3$ the residue is $-\frac16 \cdot \frac{1}{120^2} \, x^3 = -\frac{x^3}{86400}$. For $x = 0.1$ this is $-1.1574 \cdot 10^{-8}$, and with more digits than in the table $D - A_3 = -1.1575 \cdot 10^{-8}$. So the residue explains the error too.

Why does the sum of residues give $D(x)$? We need a formula that goes back from the right side of @eq:melh-divisor-transform to $D$, as the Bromwich integral does for the Laplace transform. Then we can move the line of integration over the poles. And we want to know in advance that a term $\frac{\ln x}{x}$ belongs to a double pole at $1$. The next three sections do this for a general function.

::: check chk:melh-opening
1. Which term does the pole of $\Gamma(s) \zeta(s)^2$ at $s = -5$ give? Use $\zeta(-5) = -\frac{1}{252}$.
2. Replace $d(n)$ by $1$. Which function $D$ do you get, and what are the first three terms of its expansion at 0? Compare with the residues of $\Gamma(s) \zeta(s) x^{-s}$.
:::
