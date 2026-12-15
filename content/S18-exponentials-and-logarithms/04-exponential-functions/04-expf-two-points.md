---
title: "A curve through two points"
---

Two points fix a line. In this section we show that two points with positive heights also fix a curve $y = a \cdot b^x$, and we use such curves to describe growth and decay in the world.

## Models of growth and decay

::: definition def:expf-model (Exponential model)
An **exponential model** of a quantity $Q$ that changes with the time $t$ is a rule
$$ Q(t) = a \cdot b^t \qquad \text{with } a > 0,\ b > 0,\ b \ne 1. $$
:::

The two numbers have a meaning. At $t = 0$ the model gives $Q(0) = a$, the [[initial-value|initial value]]. In each unit of time the quantity is multiplied by $b$, since $Q(t + 1) = b \cdot Q(t)$. For $b > 1$ the number $b$ is the [[growth-factor|growth factor]] of Chapter 1, and the model shows [[exponential-growth|exponential growth]]. For $b < 1$ it is the [[decay-factor|decay factor]], and the model shows [[exponential-decay|exponential decay]].

A growth by $p$ % in each unit of time gives the factor $b = 1 + \frac{p}{100}$, and a decrease by $p$ % gives $b = 1 - \frac{p}{100}$. A town of 20 000 people that grows by 3 % a year has the model $Q(t) = 20\,000 \cdot 1.03^t$, with $t$ in years.

## Two points fix the curve

::: theorem thm:expf-two-points (The curve through two points)
Let $(x_1, y_1)$ and $(x_2, y_2)$ be points with $x_1 \ne x_2$, $y_1 > 0$ and $y_2 > 0$. There is exactly one function $f(x) = a \cdot b^x$ with $a > 0$ and $b > 0$ whose graph passes through both points. Its base and its coefficient are
$$ b = \left(\frac{y_2}{y_1}\right)^{1/(x_2 - x_1)}, \qquad a = \frac{y_1}{b^{x_1}}. $$
:::

::: proof
Suppose that $a \cdot b^{x_1} = y_1$ and $a \cdot b^{x_2} = y_2$. Divide the second equation by the first. The factor $a$ cancels, and the law of the quotient gives $b^{x_2 - x_1} = \frac{y_2}{y_1}$. Raise both sides to the power $\frac{1}{x_2 - x_1}$. By the law of the power, $b = \left(\frac{y_2}{y_1}\right)^{1/(x_2 - x_1)}$. Then $a = \frac{y_1}{b^{x_1}}$. So there is at most one such function.

Conversely, define $b$ and $a$ by these formulas. Then $b > 0$, $a > 0$ and $a \cdot b^{x_1} = y_1$. Also $b^{x_2 - x_1} = \frac{y_2}{y_1}$ by the law of the power, so $a \cdot b^{x_2} = a \cdot b^{x_1} \cdot b^{x_2 - x_1} = y_1 \cdot \frac{y_2}{y_1} = y_2$.
:::

If $y_1 = y_2$, the formula gives $b = 1$, and the curve is the horizontal line $y = y_1$. This is not an exponential model, but the line is still the only curve of the form $a \cdot b^x$ through the two points.

::: example ex:expf-two-points
Find the curve $y = a \cdot b^x$ through $(1, 6)$ and $(3, 54)$.

Divide: $\frac{a b^3}{a b} = b^2 = \frac{54}{6} = 9$. Since $b > 0$, $b = 3$. Then $a \cdot 3 = 6$, so $a = 2$, and the curve is $y = 2 \cdot 3^x$. Check: $2 \cdot 3^3 = 54$. @fig:expf-two-points compares the curve with the line through the same points.
:::

::: figure fig:expf-two-points {fig=s18-expf-two-points width=0.7}
The curve $y = 2 \cdot 3^x$ through $(1, 6)$ and $(3, 54)$. From $x = 1$ to $x = 3$ the height is multiplied by $9 = 3^2$, so each unit step multiplies it by 3. The dashed line through the same two points is the linear model.
:::

::: example ex:expf-yeast
A biologist counts yeast cells in a drop of a culture. After 2 hours she counts 240 cells, and after 5 hours 1920 cells. Find an exponential model, the initial count, and the count after 6 hours.

Let $Q(t) = a \cdot b^t$. Then $b^3 = \frac{1920}{240} = 8$, so $b = 2$: the count doubles every hour. From $a \cdot 2^2 = 240$ we get $a = 60$. So $Q(t) = 60 \cdot 2^t$, the initial count is 60, and $Q(6) = 60 \cdot 64 = 3840$.
:::

::: example ex:expf-car
A car costs 20 000 new, and 12 800 after 2 years. Its value falls by the same percent each year. Find the model and the percent.

$b^2 = \frac{12\,800}{20\,000} = 0.64$, so $b = 0.8$, and $V(t) = 20\,000 \cdot 0.8^t$. The value falls by 20 % each year. After 5 years it is $20\,000 \cdot 0.8^5 = 6553.6$. Chapter 5 returns to this kind of loss of value.
:::

## Linear or exponential?

Data rarely tell us which model to use. The test of Chapter 1 helps: equal steps in time with equal differences call for a linear model, and with equal ratios for an exponential model (@prop:dbl-ratio-test).

::: example ex:expf-which
Two tables give a quantity at the times 0, 1, 2, 3 and 4.

| $t$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $A$ | 100 | 135 | 170 | 205 | 240 |
| $B$ | 100 | 135 | 182 | 246 | 332 |

For $A$ the differences are all 35, so $A(t) = 100 + 35t$. For $B$ the differences are 35, 47, 64 and 86, but the ratios $1.35$, $1.348$, $1.352$ and $1.350$ are all close to $1.35$. So $B(t) \approx 100 \cdot 1.35^t$. At $t = 10$ the two models give 450 and about 2011, as @fig:expf-data shows.
:::

::: figure fig:expf-data {fig=s18-expf-data width=0.92}
The tables of @ex:expf-which. (a) The data of $A$ lie on a line, and the steps up are equal. (b) The data of $B$ lie on the curve $y = 100 \cdot 1.35^t$, and each step up is 1.35 times the step before. (c) Both models up to $t = 10$: the curve leaves the line far behind.
:::

A model is a tool, not a law of nature. No colony doubles forever, because food and space run out. A model fitted to a few data points is good near those points, and it can fail far from them. The exercises ask you to test models on real data.

::: check chk:expf-two-points
1. Find the curve $y = a \cdot b^x$ through $(0, 5)$ and $(2, 45)$.
2. Find the curve $y = a \cdot b^x$ through $(2, 1)$ and $(4, \frac{1}{4})$. Is it growth or decay?
3. A town has 8000 people and grows by 2.5 % a year. Write the model, and give its population after 10 years.
4. The values 50, 60, 72, 86.4 are measured at equal steps of time. Is a linear or an exponential model better? Give the model.
:::
