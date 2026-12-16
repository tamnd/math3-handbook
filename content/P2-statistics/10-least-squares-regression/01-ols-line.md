---
title: Fitting a line
---

Many questions in science ask how one quantity changes with another. How much longer is a spring under a heavier load? How much does the yield of a field change with the amount of fertilizer? The simplest answer is a straight line. This section fits the line, explains why it is flatter than the cloud of points, and writes the model that the rest of the chapter studies.

## The least squares line

We observe $n$ pairs $(x_1, y_1), \dots, (x_n, y_n)$, and we want a line $y = a + bx$ that passes near all of them. For each point, the vertical distance $y_i - a - bx_i$ is the error of the line at that point. The method of least squares chooses $a$ and $b$ that make the sum of the squared errors as small as possible:
$$ S(a, b) = \sum_{i=1}^n (y_i - a - bx_i)^2 . $$
A1 solved this problem (@def:regression-line). Write $\bar x$ and $\bar y$ for the means, and
$$ S_{xx} = \sum_{i=1}^n (x_i - \bar x)^2 , \qquad S_{xy} = \sum_{i=1}^n (x_i - \bar x)(y_i - \bar y) . $$
When the $x_i$ are not all equal, $S$ has exactly one minimum, at
$$ \hat b = \frac{S_{xy}}{S_{xx}} , \qquad \hat a = \bar y - \hat b \bar x , $$ {#eq:ols-line}
by @prop:regression-line. The line passes through the point of means $(\bar x, \bar y)$, and the errors at the minimum add up to 0.

::: example ex:ols-spring (The spring)
Lan hangs loads of 1 to 5 kg on a spring and measures how much it stretches, in centimetres:

| load $x$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| stretch $y$ | 2 | 3 | 5 | 4 | 6 |

Here $\bar x = 3$, $\bar y = 4$, $S_{xx} = 4 + 1 + 0 + 1 + 4 = 10$ and $S_{xy} = (-2)(-2) + (-1)(-1) + 0 + 0 + 2 \cdot 2 = 9$. So $\hat b = 0.9$ and $\hat a = 4 - 0.9 \cdot 3 = 1.3$. The line is $y = 1.3 + 0.9x$: each kilogram stretches the spring by about 0.9 cm. The errors of the line at the five points are $-0.2, -0.1, 1.0, -0.9, 0.2$, and the sum of their squares is $1.9$.
:::

@fig:ols-residuals draws each squared error as the area of a square. The line $y = 1 + x$ passes through three of the five points, but its squares have the total area 2, which is more than $1.9$. A line that hits many points exactly can still be worse in the sense of least squares.

::: figure fig:ols-residuals {fig=p2-ols-residuals width=1}
The five points of the spring with two lines. Each vertical segment is the error of the line at a point, and the square on it has the area of the squared error. (a) The least squares line, with the total area $1.9$. (b) The line $y = 1 + x$, with the total area 2.
:::

## Correlation and the regression effect

Let $s_x$ and $s_y$ be the standard deviations of the $x$ and $y$ values, and $r$ their correlation. Then $S_{xy} = r\sqrt{S_{xx}S_{yy}}$, so the slope of @eq:ols-line is
$$ \hat b = r \, \frac{s_y}{s_x} . $$
Write the line in standard units, $u = \frac{x - \bar x}{s_x}$ and $v = \frac{y - \bar y}{s_y}$. It becomes $v = ru$. A point that is one standard deviation above the mean in $x$ has a predicted $y$ only $r$ standard deviations above the mean in $y$. Since $|r| \le 1$, the prediction is always closer to the mean, in standard units, than the value that we start from. This is the regression effect, and it gave the method its name.

The SD line $v = u$, with the slope $\frac{s_y}{s_x}$, follows the long axis of the cloud when the two standard deviations are equal. It is the dashed line of @fig:ols-opening. For the tall fathers on the right of the figure, most sons lie below the SD line, because their mean height is lower. The least squares line goes through these means. In Galton's data, the deviation of the children from the mean was on average two thirds of the deviation of their parents [@galton1886].

::: pitfall pit:ols-regression-fallacy (The regression effect is not a cause)
Tom gives a test to 200 students and tutors the 20 with the lowest scores. On the second test their mean score rises. This does not prove that the tutoring helped. A score is partly skill and partly luck, and the lowest scores of the first test include many students with bad luck, who will do better on the second test with no help. A fair study needs a group of low scorers without tutoring, chosen at random.
:::

::: pitfall pit:ols-reverse-line (The line of x on y is a different line)
The least squares line of $y$ on $x$ minimizes vertical errors. The line of $x$ on $y$ minimizes horizontal errors, and it has the slope $r \frac{s_x}{s_y}$ when we write it as $x$ in terms of $y$. Solve it for $y$ and the slope is $\frac{1}{r} \frac{s_y}{s_x}$, steeper than the SD line. The two lines agree only when $|r| = 1$. Use the line that predicts the variable that you want to predict.
:::

## The model

So far the line is a summary of the data. To ask how far the fitted slope can be from the truth, we need a model for the data. The simple linear regression model says that
$$ Y_i = \beta_0 + \beta_1 x_i + \varepsilon_i , \qquad i = 1, \dots, n , $$
where $\beta_0$ and $\beta_1$ are unknown numbers, the $x_i$ are known numbers, and the errors $\varepsilon_i$ are random with mean 0, the same variance $\sigma^2$ and no correlation between them. The line $y = \beta_0 + \beta_1 x$ is the true line, which gives the mean of $Y$ at each $x$. The fitted line $\hat\beta_0 + \hat\beta_1 x$ of @eq:ols-line is an estimate of it.

The model treats the $x_i$ as fixed. In Lan's experiment she chose the loads, so this is natural. When the $x_i$ are random, as the heights of the fathers are, we use the model for the law of $Y$ given the observed $x_i$. All the results of this chapter then hold given $x_1, \dots, x_n$.

The three conditions on the errors carry different weights. A mean of 0 says that the true relation is a line. Equal variances and no correlation make the least squares estimator a good choice, and they give the simple formulas of @sec:ols-moments. @sec:ols-inference adds a fourth condition, normal errors, and gets exact intervals.

::: example ex:ols-spring-model (What the model says about the spring)
For the spring, the model says that the mean stretch under a load of $x$ kg is $\beta_0 + \beta_1 x$, and that the readings scatter around this mean with the same spread under each load. Hooke's law predicts $\beta_0 = 0$. The fitted $\hat\beta_0 = 1.3$ is not 0. With five readings, is that a real difference or chance? @ex:ols-spring-interval answers with an interval.
:::

::: check chk:ols-line
1. The points $(0, 1)$, $(1, 3)$ and $(2, 2)$ are given. Find the least squares line.
2. Heights of fathers and sons have $r = 0.5$ and equal standard deviations. A father is 14 cm above the mean of the fathers. What is the predicted height of his son, relative to the mean of the sons?
3. Why does the least squares line of $y$ on $x$ pass through $(\bar x, \bar y)$?
:::
