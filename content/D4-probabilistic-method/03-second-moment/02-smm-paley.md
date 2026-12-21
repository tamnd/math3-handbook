---
title: The Paley-Zygmund inequality
---

The bound of @thm:smm-second-moment says nothing when $\operatorname{Var} X \ge (\mathbb{E} X)^2$, as for many counts with a mean of order 1. A sharper bound has $\mathbb{E}[X^2]$ in the denominator.

## The inequality

::: theorem thm:smm-paley-zygmund (Paley and Zygmund)
Let $X \ge 0$ be a random variable with $0 < \mathbb{E}[X^2] < \infty$, and let $0 \le \theta < 1$. Then
$$ \mathbb{P}(X > \theta \, \mathbb{E} X) \ge (1 - \theta)^2 \, \frac{(\mathbb{E} X)^2}{\mathbb{E}[X^2]} . $$ {#eq:smm-paley-zygmund}
:::

::: proof
The mean $\mathbb{E} X$ is finite, since $X \le 1 + X^2$. Let $B$ be the event $\{X > \theta \, \mathbb{E} X\}$. Split $X = X \mathbf{1}_{B^c} + X \mathbf{1}_B$. On the complement $B^c$ we have $X \le \theta \, \mathbb{E} X$, so $\mathbb{E}[X \mathbf{1}_{B^c}] \le \theta \, \mathbb{E} X$. The inequality of Cauchy and Schwarz (@thm:cauchy-schwarz-expectation) for $X$ and $\mathbf{1}_B$ gives
$$ \mathbb{E}[X \mathbf{1}_B] \le \sqrt{\mathbb{E}[X^2] \, \mathbb{E}[\mathbf{1}_B^2]} = \sqrt{\mathbb{E}[X^2] \, \mathbb{P}(B)} . $$
We add the two bounds and get $\mathbb{E} X \le \theta \, \mathbb{E} X + \sqrt{\mathbb{E}[X^2] \, \mathbb{P}(B)}$, so
$$ (1 - \theta) \, \mathbb{E} X \le \sqrt{\mathbb{E}[X^2] \, \mathbb{P}(B)} . $$
Both sides are at least 0. We square them and divide by $\mathbb{E}[X^2] > 0$, which gives @eq:smm-paley-zygmund.
:::

The result is the **Paley-Zygmund inequality** [@paleyzygmund1932]. With $\theta = 0$ it says
$$ \mathbb{P}(X > 0) \ge \frac{(\mathbb{E} X)^2}{\mathbb{E}[X^2]} , \qquad \text{so} \qquad \mathbb{P}(X = 0) \le \frac{\operatorname{Var} X}{\mathbb{E}[X^2]} . $$ {#eq:smm-pz-zero}
Since $\mathbb{E}[X^2] \ge (\mathbb{E} X)^2$, this is never worse than @eq:smm-second-moment, and it is less than 1. For the copies of $K_4$ in $G(100, p)$, it is the lower curve of @fig:smm-chebyshev, and at $c = 2$ it gives $0.371$ in place of $0.589$. The new bound matters when the variance and the square of the mean are of the same order.

## Fixed points of a permutation

A [[permutation|permutation]] $\sigma$ of $[n]$ has a fixed point $i$ when $\sigma(i) = i$. A permutation with no fixed point is a [[derangement|derangement]] (@def:derangement). Let $\sigma$ be uniform among the $n!$ permutations, and let $F$ be the number of its fixed points.

::: proposition prop:smm-fixed-points (Fixed points)
Let $n \ge 2$. Then $\mathbb{E} F = 1$, $\mathbb{E}[F^2] = 2$ and $\operatorname{Var} F = 1$. The bound of @thm:smm-second-moment on $\mathbb{P}(F = 0)$ is 1, while @thm:smm-paley-zygmund gives
$$ \mathbb{P}(F > \theta) \ge \frac{(1 - \theta)^2}{2} \quad \text{for } 0 \le \theta < 1 , \qquad \text{so} \quad \mathbb{P}(F \ge 1) \ge \frac{1}{2} . $$
:::

::: proof
Let $A_i$ be the event $\sigma(i) = i$. A permutation that fixes $i$ is a permutation of the other $n - 1$ points, so $\mathbb{P}(A_i) = (n - 1)!/n! = 1/n$. In the same way $\mathbb{P}(A_i \cap A_j) = (n - 2)!/n! = 1/(n(n - 1))$ for $i \ne j$. So $\mathbb{E} F = n \cdot (1/n) = 1$. Expand $F^2 = \sum_i \sum_j \mathbf{1}_{A_i} \mathbf{1}_{A_j}$. The $n$ terms with $i = j$ have the mean $1/n$ each, and the $n(n - 1)$ terms with $i \ne j$ have the mean $1/(n(n - 1))$ each. So
$$ \mathbb{E}[F^2] = n \cdot \frac{1}{n} + n (n - 1) \cdot \frac{1}{n (n - 1)} = 2 , $$
and $\operatorname{Var} F = 2 - 1 = 1 = (\mathbb{E} F)^2$. So @eq:smm-second-moment gives $\mathbb{P}(F = 0) \le 1$. With $\mathbb{E} F = 1$ and $\mathbb{E}[F^2] = 2$, @eq:smm-paley-zygmund is the claimed bound. For $\theta = 0$, the event $F > 0$ is the event $F \ge 1$.
:::

The true value is $\mathbb{P}(F \ge 1) = 1 - D_n / n!$, where $D_n$ is the number of derangements (@thm:derangement-count). It tends to $1 - 1/e \approx 0.632$ (@prop:ie-derangement-limit). So the bound $1/2$ is off by a small factor, and it needs only two moments.

@fig:smm-paley draws the bound against $\theta$ for $F$ with $n = 10$, and for a binomial variable. For the binomial law $B(20, 1/2)$ we have $\mathbb{E} X = 10$ and $\mathbb{E}[X^2] = \operatorname{Var} X + 100 = 105$. The bound $(1 - \theta)^2 \cdot 100/105$ is close to the truth near $\theta = 0$, and it falls to 0 as $\theta \to 1$. The truth falls only to $\mathbb{P}(X > 10) \approx 0.588$.

::: figure fig:smm-paley {fig=d4-smm-paley width=1}
The Paley-Zygmund bound (dashed) against the true probability $\mathbb{P}(X > \theta \, \mathbb{E} X)$ (solid), for $0 \le \theta < 1$. (a) The number $F$ of fixed points of a random permutation of 10 points: the truth is $\mathbb{P}(F \ge 1) = 0.632$ for each $\theta$, and the bound is $(1 - \theta)^2/2$. (b) A variable $X$ with the binomial law $B(20, 1/2)$: the truth falls in steps from 1 to $0.588$, and the bound is $(1 - \theta)^2 \cdot 100/105$.
:::

::: check chk:smm-paley
1. A variable $X \ge 0$ has $\mathbb{E} X = 3$ and $\mathbb{E}[X^2] = 18$. Compare the bounds of @eq:smm-second-moment and @eq:smm-pz-zero on $\mathbb{P}(X = 0)$.
2. Which step of the proof of @thm:smm-paley-zygmund uses $X \ge 0$?
3. In @prop:smm-fixed-points, why are $A_1$ and $A_2$ not independent?
:::
