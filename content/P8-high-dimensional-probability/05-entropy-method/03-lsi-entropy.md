---
title: The functional Ent
---

The variance is the mean of $Y^2$ minus the square of the mean. The quantity that controls $\mathbb{E} e^{\lambda Z}$ has the same form, with the convex function $y \log y$ in place of $y^2$.

::: definition def:lsi-entropy (Entropy of a random variable)
Let $Y \ge 0$ be an integrable random variable. Its **entropy functional** is
$$ \operatorname{Ent}(Y) = \mathbb{E}[Y \log Y] - \mathbb{E}Y \, \log \mathbb{E}Y . $$ {#eq:lsi-entropy}
:::

Since $y \log y \ge -\frac1e$, the first mean exists, and it can be $+\infty$. From $\log x \le x - 1$ we get $y \log \frac ym \ge y - m$ for $y \ge 0$ and $m > 0$. For $m = \mathbb{E}Y$ the mean of this inequality is $\operatorname{Ent}(Y) \ge 0$. Equality holds only if $Y$ is constant with probability $1$. The entropy scales like the mean: $\operatorname{Ent}(cY) = c \operatorname{Ent}(Y)$ for $c \ge 0$. @fig:lsi-entropy shows it for a variable with two values.

::: figure fig:lsi-entropy {fig=p8-lsi-entropy width=0.72 panels=1}
The curve $y \log y$ and the chord between its points at $y = 0.2$ and $y = 2$. If $Y$ has these two values with probability $\frac12$ each, then $\operatorname{Ent}(Y)$ is the vertical gap at the mean $1.1$ (thick segment). It is $0.427$.
:::

The variance of $Z$ is the supremum of $2\mathbb{E}[ZT] - \mathbb{E}T^2$ over the variables $T$ with $\mathbb{E}T = 0$. The entropy has a dual formula too, and it is linear in $Y$.

::: theorem thm:lsi-entropy-dual (Dual formula for the entropy) {lean="none: not in Mathlib in this form"}
Let $Y \ge 0$ be integrable. Then
$$ \operatorname{Ent}(Y) = \sup \big\{ \mathbb{E}[YT] : T \text{ a bounded random variable with } \mathbb{E}e^T = 1 \big\} , $$ {#eq:lsi-entropy-dual}
and it is enough to take functions $T$ of $Y$.
:::

::: proof
If $\mathbb{E}Y = 0$, both sides are $0$. Let $m = \mathbb{E}Y > 0$. For $y > 0$ and $s \in \mathbb{R}$ put $x = m e^s / y$ in $\log x \le x - 1$ and multiply by $y$. This gives
$$ ys \le y \log \frac ym - y + m e^s , $$
and it holds for $y = 0$ too. Put $y = Y$, $s = T$ and take means. Then $\mathbb{E}[YT] \le \operatorname{Ent}(Y) - m + m\,\mathbb{E}e^T = \operatorname{Ent}(Y)$.

There would be equality for $T = \log \frac Ym$, but this is not bounded. So let $T_k$ be $\log \frac Ym$, replaced by $k$ where it is larger and by $-k$ where it is smaller. Then $e^{T_k} \le \frac Ym + 1$, and $\mathbb{E} e^{T_k} \to \mathbb{E} \frac Ym = 1$ by dominated convergence. The part of $Y T_k$ on $\{Y < m\}$ has values in $[-\frac me, 0]$ and converges to $Y \log \frac Ym$. The part on $\{ Y \ge m \}$ increases to $Y \log \frac Ym$. So $\mathbb{E}[YT_k] \to \operatorname{Ent}(Y)$, also if this is $\infty$. The variables $T_k - \log \mathbb{E}e^{T_k}$ are allowed in @eq:lsi-entropy-dual, and their products with $Y$ have means with the same limit.
:::

Write $\operatorname{Ent}^{(i)}(Y)$ for the entropy over $X_i$ only, with the other coordinates fixed.

::: theorem thm:lsi-tensorization (Entropy of a function of independent variables) {lean="none: not in Mathlib"}
Let $Y = f(X) \ge 0$ be integrable. Then
$$ \operatorname{Ent}(Y) \le \sum_{i=1}^n \mathbb{E} \operatorname{Ent}^{(i)}(Y) . $$ {#eq:lsi-tensorization}
:::

The proof of @thm:lsi-efron-stein split $Z - \mathbb{E}Z$ into steps. Here we split the variable $T$ of the dual formula.

::: proof
Let $T$ be a bounded function of $X$ with $\mathbb{E}e^T = 1$. With the means $\mathbb{E}_k$ over $X_{k+1}, \ldots, X_n$ put
$$ T_k = \log \frac{\mathbb{E}_k e^T}{\mathbb{E}_{k-1} e^T} \qquad (k = 1, \ldots, n) . $$
These variables are bounded, and $T_1 + \cdots + T_n = \log e^T - \log \mathbb{E}e^T = T$. By Fubini's theorem $\mathbb{E}^{(k)} \mathbb{E}_k e^T = \mathbb{E}_{k-1} e^T$. The denominator does not contain $X_k$, so $\mathbb{E}^{(k)} e^{T_k} = 1$. Now use @thm:lsi-entropy-dual for the variable $X_k$, with the other coordinates fixed. It gives $\mathbb{E}^{(k)}[Y T_k] \le \operatorname{Ent}^{(k)}(Y)$. Therefore
$$ \mathbb{E}[YT] = \sum_{k=1}^n \mathbb{E} \, \mathbb{E}^{(k)} [Y T_k] \le \sum_{k=1}^n \mathbb{E} \operatorname{Ent}^{(k)}(Y) . $$
The supremum over $T$ is $\operatorname{Ent}(Y)$.
:::

So an inequality for the entropy on each factor $S_i$ gives an inequality on the product, and the dimension enters only as the number of terms. For discrete variables @eq:lsi-tensorization contains the inequality $H(X) \le \sum H(X_i)$ of information theory (@exr:lsi-subadditivity).

::: check chk:lsi-entropy
1. Compute $\operatorname{Ent}(e^{\lambda g_1})$ for a standard normal variable $g_1$.
2. For which $T$ is the supremum in @eq:lsi-entropy-dual attained, if $a \le Y \le b$ with $0 < a \le b$?
:::
