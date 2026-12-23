---
title: Milk in coffee
---

Let $A$ be the set where the milk is at the start, and let $B$ be a spoonful at a fixed place. The points of $A$ that are in $B$ at time $n$ form the set $A \cap T^{-n}B$. The milk is well stirred if this set has the share $\mu(A)$ of the spoonful: $\mu(A \cap T^{-n}B) \approx \mu(A)\mu(B)$. We compute the left side for two maps of the torus, for $A = B = [0, \frac12) \times [0, 1)$, so the target is $\frac14$.

::: example ex:wmx-translation (A translation carries a set around)
Let $R(x, y) = (x + \alpha, y + \beta)$ be a translation of $\mathbb{T}^2$. The set $R^{-n}A$ is $A$, moved by $-n\alpha$ in the first coordinate. Let $\lVert t \rVert_{\mathbb{Z}}$ be the distance from $t$ to the nearest integer. Two half circles that are turned by $t$ against each other overlap in the length $\frac12 - \lVert t \rVert_{\mathbb{Z}}$, so
$$ m(A \cap R^{-n}A) = \tfrac12 - \lVert n\alpha \rVert_{\mathbb{Z}} . $$ {#eq:wmx-translation}
For irrational $\alpha$ the numbers $n\alpha \bmod 1$ are dense in $[0, 1)$ (@thm:orb-irrational-rotation). So the overlap comes close to $\frac12$ and to $0$ again and again, and it has no limit.
:::

::: example ex:wmx-cat (The cat map spreads a set)
Let $T$ be the cat map, with the matrix $M$ that has the rows $(2, 1)$ and $(1, 1)$. We claim that
$$ m(A \cap T^{-n}A) = \tfrac14 \qquad \text{for each } n \ge 1 . $$ {#eq:wmx-cat}
The function $1_A$ does not depend on $y$. So its Fourier series has only the waves $e_{(l, 0)}$ with $l \in \mathbb{Z}$, and the coefficient of $e_{(0, 0)}$ is $\frac12$. By @eq:mps-wave-toral the function $1_A \circ T^n$ has only the waves $e_k$ with $k = M^n (l, 0)$, since $M$ is symmetric. Let $F_0 = 0, F_1 = 1, F_2 = 1, \dots$ be the Fibonacci numbers. Induction gives that $M^n$ has the rows $(F_{2n+1}, F_{2n})$ and $(F_{2n}, F_{2n-1})$, so $M^n (l, 0) = (l F_{2n+1}, l F_{2n})$. For $n \ge 1$ and $l \ne 0$ the second coordinate is not $0$. So $1_A$ and $1_A \circ T^n$ have only the constant wave in common, and by @thm:hilb-parseval the integral of their product is $\frac12 \cdot \frac12$.
:::

For other sets, such as a disc, the overlap is not exact, but it tends to the product of the measures (@sec:wmx-mixing).

Suppose that $1, \alpha, \beta$ are linearly independent over $\mathbb{Q}$. Then the translation $R$ is ergodic, by the argument for the circle: $e_k \circ R = e^{2 \pi i (k_1 \alpha + k_2 \beta)} e_k$, and the factor is $1$ only for $k = 0$. The cat map is ergodic too, as we prove in @sec:wmx-averages. So ergodicity does not see the difference between stirring the cup and turning it.

@fig:wmx-correlations shows the overlap for three systems. The first never settles, and the second converges fast. The third, from @sec:wmx-chacon, is close to the product most of the time and far away at rare times for ever.

::: figure fig:wmx-correlations {fig=n16-wmx-correlations width=0.95}
The measure of $A \cap T^{-n}A$ against $n$. Left: a rotation of the circle and $A = [0, \frac12)$. Middle: the Markov shift of @ex:mps-markov and $A = [0]$. Right: Chacon's map and a set $A$ of measure $\frac23$. The dashed line is $\mu(A)^2$.
:::

::: check chk:wmx-opening
1. Compute $m(A \cap R_\alpha^{-n}A)$ for $A = [0, \frac12)$, $\alpha = \frac13$ and $n = 1, 2, 3$.
2. Let $T$ be the cat map and $B = [0, 1) \times [0, \frac12)$. Find $m(A \cap T^{-n}B)$ for each $n \ge 0$, with $A$ as above.
:::
