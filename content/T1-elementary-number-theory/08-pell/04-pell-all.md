---
title: All solutions
---

The positive solutions are ordered by size, so there is a least one.

::: definition def:pell-fundamental (Fundamental solution)
The **fundamental solution** of $x^2 - d y^2 = 1$ is its positive solution $(x_1, y_1)$ with the least $y_1$. We also call the number $\varepsilon = x_1 + y_1 \sqrt d$ the fundamental solution.
:::

::: lean def:pell-fundamental
:::

By @lem:pell-sizes, $\varepsilon$ is the least number greater than 1 in $\mathbb{Z}[\sqrt d]$ with norm 1. By @thm:pell-from-cf, $(x_1, y_1) = (p_{k-1}, q_{k-1})$ if the period length $k$ is even, and $(p_{2k-1}, q_{2k-1})$ if $k$ is odd. The table lists a few.

| $d$ | $\sqrt d$ | $k$ | $(x_1, y_1)$ |
| --- | ------ | --- | ------ |
| 2 | $[1; \overline{2}]$ | 1 | $(3, 2)$ |
| 3 | $[1; \overline{1, 2}]$ | 2 | $(2, 1)$ |
| 7 | $[2; \overline{1, 1, 1, 4}]$ | 4 | $(8, 3)$ |
| 13 | $[3; \overline{1, 1, 1, 1, 6}]$ | 5 | $(649, 180)$ |
| 29 | $[5; \overline{2, 1, 1, 2, 10}]$ | 5 | $(9801, 1820)$ |
| 61 | $[7; \overline{1, 4, 3, 1, 2, 2, 1, 3, 4, 1, 14}]$ | 11 | $(1766319049, 226153980)$ |

::: theorem thm:pell-all-solutions (All solutions are powers)
Let $\varepsilon$ be the fundamental solution. The integer solutions of $x^2 - d y^2 = 1$ are exactly the pairs $(x, y)$ with
$$
x + y\sqrt d = \pm \varepsilon^n, \qquad n \in \mathbb{Z} .
$$
Different pairs $(\pm 1, n)$ give different solutions, and the positive solutions are those with the sign $+$ and $n \geq 1$.
:::

::: proof
Each $\pm\varepsilon^n$ has norm $(\pm 1)^2 N(\varepsilon)^n = 1$ by @prop:pell-composition, and lies in $\mathbb{Z}[\sqrt d]$ since $\varepsilon^{-1} = \varepsilon'$ does. Conversely, let $\alpha = x + y\sqrt d$ have norm 1. Replacing $\alpha$ by $-\alpha$ if needed, we may take $\alpha > 0$. Since $\varepsilon > 1$, the powers $\varepsilon^n$ increase to infinity as $n \to \infty$ and decrease to 0 as $n \to -\infty$. So there is a unique $n$ with $\varepsilon^n \leq \alpha < \varepsilon^{n+1}$. Then $\beta = \alpha \varepsilon^{-n}$ has norm 1 and $1 \leq \beta < \varepsilon$. A $\beta > 1$ would be a solution smaller than $\varepsilon$, which is impossible, so $\beta = 1$ and $\alpha = \varepsilon^n$.

The numbers $\pm\varepsilon^n$ are all different, since the positive ones increase strictly with $n$. By @lem:pell-sizes the positive solutions are those greater than 1, that is $\varepsilon^n$ with $n \geq 1$.
:::

::: lean thm:pell-all-solutions
:::

So the group of solutions is $\{\pm 1\} \times \{\varepsilon^n\}$, the product of a group of order 2 and an infinite cyclic group. For $d = 2$, every solution is $\pm(3 + 2\sqrt 2)^n$, and @fig:pell-composition shows the orbit of 1.

## The recurrence

Write $\varepsilon^n = x_n + y_n \sqrt d$ for $n \geq 0$, so $(x_0, y_0) = (1, 0)$ and $(x_1, y_1)$ is the fundamental solution. Multiplying by $\varepsilon$ gives the step from $n$ to $n + 1$.

::: proposition prop:pell-recurrence (The recurrence for the solutions)
For $n \geq 1$,
$$
x_{n+1} = x_1 x_n + d y_1 y_n, \qquad y_{n+1} = y_1 x_n + x_1 y_n ,
$$
and both sequences satisfy $u_{n+1} = 2x_1 u_n - u_{n-1}$.
:::

::: proof
The first pair is $\varepsilon^{n+1} = \varepsilon \cdot \varepsilon^n$ multiplied out. For the second, $\varepsilon + \varepsilon' = 2x_1$ and $\varepsilon \varepsilon' = 1$, so $\varepsilon^2 = 2x_1 \varepsilon - 1$. Multiplying by $\varepsilon^{n-1}$ gives $\varepsilon^{n+1} = 2x_1 \varepsilon^n - \varepsilon^{n-1}$, and comparing the parts with and without $\sqrt d$ gives the recurrence for $x_n$ and for $y_n$.
:::

::: lean prop:pell-recurrence
:::

For $d = 2$ the recurrence is $u_{n+1} = 6u_n - u_{n-1}$. It gives $x_n = 1, 3, 17, 99, 577, \dots$ and $y_n = 0, 2, 12, 70, 408, \dots$. The terms grow like $\varepsilon^n$, so the solutions are sparse: there are about $\log N/\log \varepsilon$ of them below $N$.

::: example ex:pell-triangular (Square triangular numbers)
When is the triangular number $n(n+1)/2$ a square $m^2$? Multiply $n(n+1) = 2m^2$ by 4 and add 1: $(2n+1)^2 - 8m^2 = 1$. Here $\sqrt 8 = [2; \overline{1, 4}]$, so $k = 2$ and the fundamental solution is $(p_1, q_1) = (3, 1)$. The solutions $(3 + \sqrt 8)^j$ are $(3, 1)$, $(17, 6)$, $(99, 35)$, $(577, 204)$, and they give $n = 1, 8, 49, 288$ with $m = 1, 6, 35, 204$. So $1$, $36$, $1225$ and $41616$ are square and triangular.
:::

::: check chk:pell-all
1. List the first four positive solutions of $x^2 - 3y^2 = 1$ with the recurrence.
2. Is $(-3, 2)$ a solution for $d = 2$? Write it as $\pm\varepsilon^n$.
3. Prove that $y_n$ is even for all $n$ when $d = 2$.
:::
