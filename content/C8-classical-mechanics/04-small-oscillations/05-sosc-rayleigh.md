---
title: Rayleigh's principle
---

How do the frequencies of a bridge change when a beam is made stiffer, or when one point is fixed? The frequencies are extreme values of one function, and this gives the answer.

## The frequencies as extreme values

For a column $x \ne 0$ let
$$ R(x) = \frac{U_2(x)}{T_2(x)} = \frac{x \cdot U_0x}{x \cdot T_0x} . $$ {#eq:sosc-quotient}
For $T_0 = I$ this is the [[rayleigh-quotient|Rayleigh quotient]] of A1. If $s$ is the shape of a mode, then $R(s) = \lambda = \nu^2$. The gradient is
$$ \nabla R(x) = \frac{2}{x \cdot T_0x}\bigl( U_0x - R(x)\,T_0x \bigr) . $$ {#eq:sosc-stationary}
So $R$ is stationary at $x$ exactly when $x$ solves $U_0x = \lambda T_0x$ with $\lambda = R(x)$. This is Rayleigh's principle: the shapes of the modes are the stationary points of $R$.

::: proposition prop:sosc-minmax (The squared frequencies as min-max values)
Let $\lambda_1 \le \dots \le \lambda_n$ and $s_1, \dots, s_n$ be as in @thm:sosc-normal-modes. For $k = 1, \dots, n$,
$$ \lambda_k = \min_{\dim S = k}\ \max_{x \in S, \, x \ne 0} R(x) = \max_{\dim S = n - k + 1}\ \min_{x \in S, \, x \ne 0} R(x) , $$ {#eq:sosc-minmax}
where $S$ runs over the subspaces of $\mathbb{R}^n$ of the given dimension. In particular $\lambda_1 = \min R$ and $\lambda_n = \max R$.
:::

::: proof
For $x = \sum_i y_is_i$ we have $R(x) = \sum_i\lambda_iy_i^2 \big/ \sum_iy_i^2$ by @eq:sosc-diagonal, a mean of the $\lambda_i$ with weights $y_i^2$. Let $S_k$ be the span of $s_1, \dots, s_k$, and let $S_k'$ be the span of $s_k, \dots, s_n$. On $S_k$ the largest value of $R$ is $\lambda_k$, and on $S_k'$ the smallest value is $\lambda_k$.

Let $\dim S = k$. Then $\dim S + \dim S_k' = n + 1$, so $S$ and $S_k'$ have a common vector $x \ne 0$. For it $R(x) \ge \lambda_k$. So the maximum of $R$ on $S$ is at least $\lambda_k$, with equality for $S = S_k$. For the second formula, let $\dim S = n - k + 1$. Then $S$ and $S_k$ have a common vector $x \ne 0$, and $R(x) \le \lambda_k$. So the minimum on $S$ is at most $\lambda_k$, with equality for $S = S_k'$.
:::

::: lean prop:sosc-minmax
:::

For $T_0 = I$ the last sentence is @thm:rayleigh, and @eq:sosc-minmax is the real form of the theorem of Courant and Fischer (@thm:man-courant-fischer).

One trial shape $x$ gives a bound: $\lambda_1 \le R(x)$. The bound is good even for a rough guess: at $x = s_1$ the gradient is $0$, so an error of size $\varepsilon$ in the shape changes $R$ only by a multiple of $\varepsilon^2$.

::: example ex:sosc-trial (The lowest frequency of the chain from one guess)
For the chain of five masses with $k = m = 1$ take the parabola $x_i = i(6 - i)$, that is $x = (5, 8, 9, 8, 5)$. The differences of neighbors, with the walls at $0$, are $5, 3, 1, -1, -3, -5$. So $R(x) = \frac{70}{259}$, the sum of the squares of the differences over the sum of the squares of the entries, and $\sqrt{R(x)} = 0.519875$. The true value is $\nu_1 = 0.517638$, less than half a percent below.
:::

## Stiffer and heavier systems

::: proposition prop:sosc-stiffer (Stiffer and heavier systems)
Let $\lambda_k$ be the roots for $(T_0, U_0)$.

1. If $U_0' - U_0$ is positive semidefinite, then the roots $\lambda_k'$ for $(T_0, U_0')$ satisfy $\lambda_k' \ge \lambda_k$ for all $k$.
2. If $T_0' - T_0$ and $U_0$ are positive semidefinite, then the roots $\lambda_k'$ for $(T_0', U_0)$ satisfy $\lambda_k' \le \lambda_k$ for all $k$.
:::

::: lean prop:sosc-stiffer
:::

So more stiffness never lowers a frequency, and more mass never raises one. The proof is @exr:sosc-stiffer. In part 2 the condition on $U_0$ is needed: if $U_0$ is negative definite, the $\lambda_k$ are negative, and more mass can bring them closer to $0$, that is up.

## One constraint

Now hold one point of the system, or join two points by a rod. A holonomic constraint through $p$ has the first-order part $c \cdot q = 0$ with a column $c \ne 0$. The constrained system is again a natural system, on a manifold with one dimension less. Its quadratic parts at $p$ are the forms $T_2$ and $U_2$, restricted to the hyperplane $H = \{ q : c \cdot q = 0 \}$. For $U$ this uses that $p$ is a critical point: then the second-order terms of the constraint do not matter.

::: proposition prop:sosc-interlace (One constraint)
Let $n \ge 2$, and let $\lambda_1' \le \dots \le \lambda_{n-1}'$ be the roots for the restrictions of $T_2$ and $U_2$ to a hyperplane $H$. Then
$$ \lambda_1 \le \lambda_1' \le \lambda_2 \le \lambda_2' \le \dots \le \lambda_{n-1}' \le \lambda_n . $$ {#eq:sosc-interlace}
Each shape $s_k$ that lies in $H$ is also the shape of a mode of the constrained system, with the same $\lambda_k$.
:::

::: lean prop:sosc-interlace
:::

You prove this in @exr:sosc-interlace with @prop:sosc-minmax. The new frequencies lie between the old ones, but not always strictly. If $\lambda_k = \lambda_{k+1}$ is a repeated root, then $\lambda_k' = \lambda_k$ for every constraint. And if a mode satisfies the constraint already, then the constraint does nothing to it.

::: example ex:sosc-interlace (Holding one mass of a chain)
Take the chain of five masses with $k/m = 1$ and hold the first mass. A chain of four masses with fixed ends remains, with the frequencies $0.618034$, $1.175571$, $1.618034$ and $1.902113$. They separate the five numbers of @ex:sosc-chain-five.

Now hold the middle mass instead. Two chains of two masses remain, each with the frequencies $1$ and $\sqrt3$. So the four frequencies are $1, 1, \sqrt3, \sqrt3$. The modes $2$ and $4$ of the full chain have the middle mass at rest, so they satisfy the constraint and stay. @fig:sosc-interlace shows both cases.
:::

::: figure fig:sosc-interlace {fig=c8-sosc-interlace width=0.95}
The frequencies of the chain of five masses (middle row), with the first mass held (upper row) and with the middle mass held (lower row). A dot with a ring stands for two equal frequencies. Dashed lines mark the frequencies of the full chain.
:::

::: check chk:sosc-rayleigh
1. Use the trial shape $(1, 1)$ for the double pendulum. Which bound for $\nu_1$ do you get?
2. A chain with fixed ends gets one more spring between two of its masses. What happens to its frequencies?
3. Hold the first mass of the molecule in @ex:sosc-co2. Which of the numbers $0, 1, \frac{11}{3}$ can remain?
:::
