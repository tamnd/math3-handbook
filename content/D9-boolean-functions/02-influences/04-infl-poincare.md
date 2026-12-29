---
title: The inequality of Poincaré
---

A constant function has variance $0$ and total influence $0$. A function that varies must have some coordinate that moves it. The **inequality of Poincaré** says how much: the total influence is at least the variance.

::: theorem thm:infl-poincare (Inequality of Poincaré) {lean="none: planned for Math3/D9/Ch02Influence.lean, which is not written yet"}
For each $f \colon \{-1, 1\}^n \to \mathbb{R}$,

$$ \operatorname{Var}(f) \le \mathbf{I}[f] , $$

with equality exactly when $\deg f \le 1$. If $f$ is Boolean, then some coordinate $i$ has $\operatorname{Inf}_i[f] \ge \operatorname{Var}(f) / n$.
:::

::: proof
By @prop:wcub-mean-variance and @prop:infl-fourier,

$$ \operatorname{Var}(f) = \sum_{S \ne \emptyset} \hat{f}(S)^2 \le \sum_{S \ne \emptyset} |S| \, \hat{f}(S)^2 = \mathbf{I}[f] . $$

The difference of the two sides is $\sum_{|S| \ge 2} (|S| - 1) \hat{f}(S)^2$. Each term is at least $0$, and the term of $S$ is positive when $\hat{f}(S) \ne 0$. So the difference is $0$ exactly when $\hat{f}(S) = 0$ for all $|S| \ge 2$, that is, when $\deg f \le 1$. Last, the largest of $n$ numbers is at least their mean, so $\max_i \operatorname{Inf}_i[f] \ge \mathbf{I}[f] / n \ge \operatorname{Var}(f) / n$.
:::

The last statement holds for real $f$ as well. A fair Boolean function has $\mathbb{E}[f] = 0$ and $\operatorname{Var}(f) = 1$. So every fair voting rule gives some voter an influence of at least $\frac{1}{n}$, and its total influence is at least $1$. A dictator $x_1$ has $\mathbf{I} = 1$, so the bound $\mathbf{I}[f] \ge 1$ is sharp. But the dictator has one influence $1$ and all others $0$. The bound $\operatorname{MaxInf}[f] \ge \frac{1}{n}$ is far from sharp: no fair function on $5$ bits comes below $\frac{3}{8}$ (@exr:infl-balanced-search), and Chapter 7 proves that the right order is $\ln n / n$.

For a Boolean $f$ the case of equality is narrow. A Boolean function of degree at most $1$ is a constant, a dictator $x_i$ or its negation $-x_i$ (@exr:infl-mean-zero). For real functions there are many more, for example $(x_1 + x_2) / \sqrt{2}$.

## A proof with a path

For Boolean functions a second proof uses only the edges of the cube: a change of value between two random points must happen on some edge of a path between them.

Let $x$ and $y$ be independent uniform points. For a Boolean $f$, $(f(x) - f(y))^2$ is $4$ when $f(x) \ne f(y)$ and $0$ otherwise. Its mean is $\mathbb{E}[f(x)^2] - 2 \, \mathbb{E}[f(x)] \, \mathbb{E}[f(y)] + \mathbb{E}[f(y)^2] = 2 \operatorname{Var}(f)$. So

$$ \operatorname{Var}(f) = 2 \Pr[f(x) \ne f(y)] . $$ {#eq:infl-two-points}

Now walk from $x$ to $y$ one coordinate at a time. For $0 \le i \le n$ let $z^{(i)}$ be the point with the first $i$ coordinates of $y$ and the other coordinates of $x$:

$$ z^{(i)} = (y_1, \dots, y_i, x_{i+1}, \dots, x_n) . $$

So $z^{(0)} = x$ and $z^{(n)} = y$. The points $z^{(i-1)}$ and $z^{(i)}$ differ at most in the coordinate $i$.

::: example ex:infl-path-square (The path on a square)
Take $f = \mathrm{AND}_2$, with the value $-1$ only at $(-1, -1)$. The points $x$ and $y$ have different values when one of them is $(-1, -1)$ and the other is not: $\Pr[f(x) \ne f(y)] = 2 \cdot \frac{1}{4} \cdot \frac{3}{4} = \frac{3}{8}$. And $\operatorname{Var}(f) = 4 \cdot \frac{1}{4} \cdot \frac{3}{4} = \frac{3}{4}$, which is $2 \cdot \frac{3}{8}$, as @eq:infl-two-points says. For $x = (1, 1)$ and $y = (-1, -1)$ the path of @fig:infl-path is $(1, 1)$, $(-1, 1)$, $(-1, -1)$. The value changes on the second step only. Each step changes the value with probability $\frac{1}{2} \operatorname{Inf}_i[f] = \frac{1}{4}$. The sum of the two steps is $\frac{1}{2}$, more than $\frac{3}{8}$, since some pairs change the value twice.
:::

::: figure fig:infl-path {fig=d9-infl-path width=0.5}
The square $\{-1, 1\}^2$ with $\mathrm{AND}_2$: the corner $(-1, -1)$ is filled. The arrows are the path $x = z^{(0)}$, $z^{(1)}$, $z^{(2)} = y$ from $x = (1, 1)$ to $y = (-1, -1)$. The value changes on the second step, which is one of the two thick edges with two values.
:::

::: proof (Second proof of @thm:infl-poincare, for Boolean $f$)
If $f(x) \ne f(y)$, then $f(z^{(i-1)}) \ne f(z^{(i)})$ for some $i$, since the values cannot stay equal along the path and change between its ends. By the union bound,

$$ \Pr[f(x) \ne f(y)] \le \sum_{i=1}^n \Pr\big[ f(z^{(i-1)}) \ne f(z^{(i)}) \big] . $$

Fix $i$ and put $z = z^{(i-1)}$. Its coordinates are $y_1, \dots, y_{i-1}, x_i, \dots, x_n$, so $z$ is a uniform point, and $y_i$ is independent of $z$. If $y_i = x_i$, then $z^{(i)} = z$. If $y_i \ne x_i$, then $z^{(i)} = z^{\oplus i}$. Given $z$, the second case has probability $\frac{1}{2}$. So

$$ \Pr\big[ f(z^{(i-1)}) \ne f(z^{(i)}) \big] = \frac{1}{2} \Pr_z\big[ f(z) \ne f(z^{\oplus i}) \big] = \frac{1}{2} \operatorname{Inf}_i[f] . $$

With @eq:infl-two-points, $\operatorname{Var}(f) = 2 \Pr[f(x) \ne f(y)] \le \sum_i \operatorname{Inf}_i[f] = \mathbf{I}[f]$.
:::

Why does this proof need a Boolean $f$? For real $f$ the same path gives $f(x) - f(y) = \sum_i \big( f(z^{(i-1)}) - f(z^{(i)}) \big)$. The union bound has no analogue for the square of a sum. The inequality of Cauchy and Schwarz gives $(f(x) - f(y))^2 \le n \sum_i \big( f(z^{(i-1)}) - f(z^{(i)}) \big)^2$. The mean of the term $i$ is $\frac{1}{2} \mathbb{E}[(2 D_i f)^2] = 2 \operatorname{Inf}_i[f]$, by the same argument as in the proof. So the path gives only $\operatorname{Var}(f) \le n \, \mathbf{I}[f]$, a loss of a factor $n$. The Boolean proof avoids it, because the event "the value changes somewhere" counts each pair $(x, y)$ once, however many steps change the value. The proof with coefficients has no such loss for any $f$.

::: check chk:infl-poincare

1. Find $\operatorname{Var}(f)$ and $\mathbf{I}[f]$ for $f = \mathrm{AND}_3$. How far apart are the two sides?
2. For which $c$ is $\operatorname{Var}(f) = \mathbf{I}[f]$ for $f = x_1 + c \, x_1 x_2$?
3. A Boolean $f$ on $10$ bits has $\Pr[f = -1] = \frac{1}{10}$. What does @thm:infl-poincare say about its largest influence?
:::
