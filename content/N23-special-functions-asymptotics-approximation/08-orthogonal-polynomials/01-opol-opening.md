---
title: Three points are enough
---

We want to find $I = \int_{-1}^1 e^x \, dx$ from three values of the function. We know the answer, $I = e - \frac1e = 2.350402387$, so we can measure the error. Simpson's rule takes the two ends and the middle:
$$ \tfrac13 \big( e^{-1} + 4 e^0 + e^1 \big) = 2.362053757 . $$
The error is $1.17 \cdot 10^{-2}$. Now we take three other points and other weights:
$$ \tfrac59 \, e^{-\sqrt{3/5}} + \tfrac89 \, e^0 + \tfrac59 \, e^{\sqrt{3/5}} = 2.350336929 . $$ {#eq:opol-three-point}
The error is $6.5 \cdot 10^{-5}$. We made the same number of function calls, and the error is 178 times smaller. Part (a) of @fig:opol-simpson shows the nodes of both rules.

::: figure fig:opol-simpson {fig=n23-opol-simpson width=1}
(a) The function $e^x$ with the nodes of Simpson's rule (squares) and the nodes $0$ and $\pm \sqrt{3/5}$ (dots). (b) The errors of the two rules for the integrals of $x^m$ over $[-1, 1]$, for even $m$. Simpson's rule is right up to the degree 3, and the other rule is right up to the degree 5.
:::

Part (b) shows the reason. Both rules are exact for low powers of $x$, but the second rule is exact for more of them. For odd $m$ both rules give the right value 0. For $m = 4$ Simpson's rule gives $\frac23$ in place of $\frac25$. The rule of @eq:opol-three-point is exact for all polynomials of degree at most 5. For $e^x$ the first powers carry most of the value.

## Why these points

Let $x_1$, $x_2$, $x_3$ be three different points and let $q(x) = (x - x_1)(x - x_2)(x - x_3)$. For any choice of the points there are weights $w_1$, $w_2$, $w_3$ such that
$$ \int_{-1}^1 f(x) \, dx = \sum_{k=1}^3 w_k f(x_k) $$ {#eq:opol-rule-three}
for all polynomials $f$ of degree at most 2: we integrate the interpolation polynomial. Now let $f$ have a degree up to 5. We divide by $q$. So $f = q g + r$, where $g$ and $r$ have degrees at most 2. The rule does not see the first part, because $q(x_k) = 0$:
$$ \sum_{k=1}^3 w_k f(x_k) = \sum_{k=1}^3 w_k r(x_k) = \int_{-1}^1 r \, dx = \int_{-1}^1 f \, dx - \int_{-1}^1 q g \, dx . $$

So @eq:opol-rule-three holds for all polynomials up to the degree 5 if and only if
$$ \int_{-1}^1 q(x) \, g(x) \, dx = 0 \qquad \text{for all polynomials } g \text{ of degree at most 2.} $$ {#eq:opol-orthogonal-three}
This is a condition on $q$ only. It says that $q$ is orthogonal to all polynomials of a lower degree. The polynomial $q(x) = x^3 - \frac35 x$ satisfies it. The integrals of $q$ and of $x^2 q$ are 0 because the functions are odd, and
$$ \int_{-1}^1 x \, q(x) \, dx = \frac25 - \frac35 \cdot \frac23 = 0 . $$
Its zeros are $0$ and $\pm\sqrt{3/5}$. The weights follow from the powers 1 and $x^2$: with equal weights $w$ at the outer nodes, $2w + w_2 = 2$ and $2w \cdot \frac35 = \frac23$. So $w = \frac59$ and $w_2 = \frac89$.

The polynomial $q$ is not new. The Legendre polynomial $P_3(x) = \frac12(5x^3 - 3x)$ of @def:frob-legendre-poly is $\frac52 q$, and @thm:frob-legendre-orthogonal says that it is orthogonal to $P_0$, $P_1$ and $P_2$. The good nodes are the zeros of $P_3$.

## The questions

The idea leaves many questions. If the integral has a weight, for example $\int e^{-x^2} f(x) \, dx$, or if it is a sum over infinitely many points, what replaces $P_3$? Are the zeros always real and different, and do they lie where the weight lives? Are the weights positive? How large is the error? How do we find 100 nodes without a loss of digits?

There is one answer to all of them. For each positive measure with finite moments there is a sequence of polynomials $p_0, p_1, p_2, \dots$ that are orthogonal to each other. They satisfy a recurrence with three terms, and the numbers of this recurrence form a matrix. The matrix knows everything: its eigenvalues are the nodes, its eigenvectors give the weights, and it determines the measure if its entries are bounded. The classical polynomials of Legendre, Hermite, Laguerre and Jacobi are the cases in which we also have formulas for all the numbers.

::: check chk:opol-opening
1. Which values do Simpson's rule and the rule of @eq:opol-three-point give for $\int_{-1}^1 x^4 \, dx$? Which value does the second rule give for $\int_{-1}^1 x^6 \, dx$?
2. What are the nodes and weights of a rule with three nodes on $[0, 2]$ that is exact up to the degree 5?
3. Why can no rule with three nodes be exact for all polynomials of degree 6 on $[-1, 1]$?
:::
