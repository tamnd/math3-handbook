---
title: The sign of a product
---

Is the number $(-3) \cdot (-5) \cdot 7 \cdot (-2)$ positive or negative? We do not have to multiply to know. Three of the four factors are negative. Each pair of negative factors gives a positive product, so one negative factor is left over, and the product is negative. In this section we use this rule for expressions with $x$. A linear factor changes its sign at one point only. So a product of linear factors keeps its sign between these points, and a short table shows the sign everywhere.

## Products and quotients

Each real number is positive, negative or 0. We call this its sign. The sign of 0 is 0.

::: proposition prop:sgn-product (The sign of a product)
Let $a_1, a_2, \ldots, a_n$ be numbers that are not 0, and let $m$ be how many of them are negative. Then the product $a_1a_2\cdots a_n$ is positive if $m$ is even, and negative if $m$ is odd.
:::

::: proof
By @prop:abs-cases, $a_i = \lvert a_i \rvert$ if $a_i > 0$, and $a_i = -\lvert a_i \rvert$ if $a_i < 0$. So
$$ a_1a_2\cdots a_n = (-1)^m \, \lvert a_1 \rvert \, \lvert a_2 \rvert \cdots \lvert a_n \rvert. $$
The numbers $\lvert a_i \rvert$ are positive, so their product is positive. The number $(-1)^m$ is 1 if $m$ is even and $-1$ if $m$ is odd. So the product has the sign of $(-1)^m$.
:::

If one of the factors is 0, the product is 0. If no factor is 0, the product is not 0. This is the zero-product property of S15 (@thm:zp-zero-product). A quotient follows the same rule as a product.

::: proposition prop:sgn-quotient (The sign of a quotient)
Let $a$ and $b$ be numbers with $b \ne 0$. Then $\frac{a}{b}$ and $ab$ have the same sign. In particular, $\frac{a}{b} > 0$ exactly when $ab > 0$, and $\frac{a}{b} < 0$ exactly when $ab < 0$.
:::

::: proof
Since $b \ne 0$, the number $b^2$ is positive, and
$$ \frac{a}{b} = \frac{ab}{b^2}. $$
Division by a positive number does not change the order (@prop:ine-moves). So $ab > 0$ gives $\frac{ab}{b^2} > 0$, and $ab < 0$ gives $\frac{ab}{b^2} < 0$. If $ab = 0$, then $\frac{a}{b} = 0$.
:::

So for the sign of a quotient, we count the negative factors in the numerator and in the denominator together. For example, $\frac{(-2)(-7)}{(-3) \cdot 5}$ has three negative factors, so it is negative.

## Linear factors

::: lemma lem:sgn-linear (The sign of a linear factor)
Let $a \ne 0$ and $b$ be numbers, and let $r = -\frac{b}{a}$. Then $ax + b = a(x - r)$. For $x > r$ the number $ax + b$ has the sign of $a$. For $x < r$ it has the opposite sign, and at $x = r$ it is 0.
:::

::: proof
We have $a(x - r) = ax + a \cdot \frac{b}{a} = ax + b$. If $x > r$, then $x - r > 0$, so $a(x - r)$ has the sign of $a$ by @prop:sgn-product. If $x < r$, then $x - r < 0$, and the product has the opposite sign. If $x = r$, then $x - r = 0$.
:::

For example, $2x - 6 = 2(x - 3)$ is negative for $x < 3$ and positive for $x > 3$. But $6 - 2x = -2(x - 3)$ is positive for $x < 3$ and negative for $x > 3$, since its coefficient $-2$ is negative. @fig:sgn-factors shows the two lines.

::: figure fig:sgn-factors {fig=s17-sgn-factors width=0.8}
The lines $y = 2x - 6$ and $y = 6 - 2x$. Both cross the $x$-axis at 3. The first is below the axis to the left of 3 and above it to the right. The second does the opposite.
:::

## Constant sign between the roots

The next theorem is the base of the whole chapter. The roots in it may repeat.

::: theorem thm:sgn-constant (A product keeps its sign between roots)
Let
$$ f(x) = c(x - r_1)(x - r_2)\cdots(x - r_n), $$
where $c \ne 0$ and $r_1 \le r_2 \le \cdots \le r_n$. Put $r_0 = -\infty$ and $r_{n+1} = \infty$. Then for each $k$ from 0 to $n$, at every point of the interval $(r_k, r_{k+1})$, the number $f(x)$ has the sign of $(-1)^{n-k}c$. In particular, $f(x)$ has the sign of $c$ on $(r_n, \infty)$.
:::

::: proof
Let $x$ be a number in $(r_k, r_{k+1})$, so $r_k < x < r_{k+1}$. For $i \le k$ we have $r_i \le r_k < x$, so $x - r_i > 0$. For $i \ge k + 1$ we have $x < r_{k+1} \le r_i$, so $x - r_i < 0$. So exactly $n - k$ of the factors $x - r_1, \ldots, x - r_n$ are negative, and none is 0. By @prop:sgn-product, their product has the sign of $(-1)^{n-k}$. Then $f(x)$, which is this product times $c$, has the sign of $(-1)^{n-k}c$. For $k = n$ the exponent is 0, and the sign is the sign of $c$.
:::

If two roots are equal, say $r_k = r_{k+1}$, then the interval $(r_k, r_{k+1})$ is empty, and the theorem says nothing about it. Section 2 looks at these repeated roots.

::: corollary cor:sgn-alternate (Signs alternate at simple roots)
If the roots in @thm:sgn-constant are all different, $r_1 < r_2 < \cdots < r_n$, then $f$ has the sign of $c$ on $(r_n, \infty)$, and its sign changes at each root.
:::

::: proof
From the interval $(r_k, r_{k+1})$ to the interval $(r_{k-1}, r_k)$ on its left, the exponent $n - k$ grows by 1. So the sign of $(-1)^{n-k}c$ changes.
:::

So to know the sign of a product of linear factors, we need no test points at all. The sign on each interval comes from counting factors.

## Sign charts

::: definition def:sgn-chart (Sign chart)
Let an expression be a product or a quotient of factors whose signs we know. A **sign chart** of the expression is a table. Its top row lists, in increasing order, the points where a factor is 0, and the open intervals between these points. Each further row gives the sign of one factor on each interval and at each point. The last row gives the sign of the whole expression.
:::

At a point where a factor of a denominator is 0, the last row says "undefined", since the expression has no value there. To solve an inequality, we read the chart: the solutions of $f(x) > 0$ are the intervals with $+$ in the last row, and the solutions of $f(x) \ge 0$ also include the points with 0.

::: example ex:sgn-chart-cubic (The chart of the opening)
Solve $(x + 2)(x - 1)(x - 3) > 0$ and $(x + 2)(x - 1)(x - 3) \le 0$.

The factors are 0 at $-2$, 1 and 3. By @lem:sgn-linear, each factor is negative to the left of its zero and positive to the right. @fig:sgn-chart shows the chart. The last row has the signs $-$, $+$, $-$, $+$ from left to right, as @cor:sgn-alternate says. So the solution set of the first inequality is
$$ (-2, 1) \cup (3, \infty). $$
The second inequality asks for $-$ or 0, so its solution set is $(-\infty, -2] \cup [1, 3]$. The roots belong to it, since $\le$ allows the value 0.
:::

::: figure fig:sgn-chart {fig=s17-sgn-chart width=0.85}
The sign chart of $(x + 2)(x - 1)(x - 3)$. The dashed lines are at the zeros $-2$, 1 and 3. Each row gives the sign of one factor. In the last row, each interval has $+$ or $-$, and each zero has 0.
:::

::: example ex:sgn-chart-constant (A negative constant)
Solve $-2x(x + 1)(x - 4) \ge 0$.

The zeros are $-1$, 0 and 4, and the constant is $c = -2$. Here is the chart.

| | $(-\infty, -1)$ | $-1$ | $(-1, 0)$ | $0$ | $(0, 4)$ | $4$ | $(4, \infty)$ |
|---|---|---|---|---|---|---|---|
| $-2$ | $-$ | $-$ | $-$ | $-$ | $-$ | $-$ | $-$ |
| $x$ | $-$ | $-$ | $-$ | $0$ | $+$ | $+$ | $+$ |
| $x + 1$ | $-$ | $0$ | $+$ | $+$ | $+$ | $+$ | $+$ |
| $x - 4$ | $-$ | $-$ | $-$ | $-$ | $-$ | $0$ | $+$ |
| product | $+$ | $0$ | $-$ | $0$ | $+$ | $0$ | $-$ |

On $(4, \infty)$ the sign is the sign of $c$, which is $-$, and the signs alternate to the left. The solution set is $(-\infty, -1] \cup [0, 4]$. As a test, at $x = 1$ the value is $-2 \cdot 1 \cdot 2 \cdot (-3) = 12 > 0$.
:::

::: example ex:sgn-chart-sum (Non-example: a sum is not a product)
Let $g(x) = x(x - 2) + 1$. A chart of the factors $x$ and $x - 2$ gives the sign of $x(x - 2)$: it is negative on $(0, 2)$. But it says nothing about $g$, since $g$ is a sum and not a product. In fact $g(1) = -1 + 1 = 0$, and
$$ g(x) = x^2 - 2x + 1 = (x - 1)^2 \ge 0 $$
for every $x$. Before we make a chart, we must write the whole expression as one product or one quotient.
:::

::: pitfall pit:sgn-reversed-factor (A factor of the form $r - x$)
In the chart of $(3 - x)(x + 2)$, a common error is to write $-$ to the left of 3 and $+$ to the right of 3 in the row of $3 - x$, as for $x - 3$. But $3 - x$ is positive for $x < 3$ and negative for $x > 3$, as in @fig:sgn-factors. Use @lem:sgn-linear with $a = -1$. Or write $3 - x = -(x - 3)$, and move the minus sign into the constant: $(3 - x)(x + 2) = -(x - 3)(x + 2)$. Then the sign on $(3, \infty)$ is the sign of $-1$.
:::

::: check chk:sgn-chart
1. Without a computation, find the sign of $\frac{(-2)^3 \cdot 5 \cdot (-4)}{-7}$.
2. Make a sign chart of $(x + 3)(x - 2)(x - 5)$, and solve $(x + 3)(x - 2)(x - 5) < 0$.
3. Solve $x(5 - x) \ge 0$.
:::
