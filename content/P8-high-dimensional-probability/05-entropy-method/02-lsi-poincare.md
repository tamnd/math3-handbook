---
title: Poincaré's inequality in Gauss space
---

For a random sign, a function has two values, and its variance is a quarter of the square of their difference. In this section and in @sec:lsi-gross let $\varepsilon^{(i)}$ be the vector $\varepsilon$ with the sign $\varepsilon_i$ *flipped*. Then @thm:lsi-efron-stein says that for each $f : \{-1, 1\}^n \to \mathbb{R}$
$$ \operatorname{Var} f(\varepsilon) \le \frac14 \sum_{i=1}^n \mathbb{E} \big( f(\varepsilon) - f(\varepsilon^{(i)}) \big)^2 . $$ {#eq:lsi-cube-poincare}
The constant is $\frac14$, and not $\frac12$, because an independent copy of $\varepsilon_i$ is equal to $\varepsilon_i$ with probability $\frac12$.

A normalized sum of many signs is nearly a Gaussian variable. A flip of one of the signs moves it by a small step, so the differences in @eq:lsi-cube-poincare become derivatives.

::: theorem thm:lsi-poincare (Gaussian Poincaré inequality) {lean="none: not in Mathlib"}
1. Let $f : \mathbb{R}^n \to \mathbb{R}$ be continuously differentiable, and let $f(g)$ and $\lvert \nabla f(g) \rvert$ be square integrable. Then
$$ \operatorname{Var} f(g) \le \mathbb{E} \lvert \nabla f(g) \rvert^2 . $$ {#eq:lsi-poincare}
2. If $f$ is $L$-Lipschitz, then $\operatorname{Var} f(g) \le L^2$.
:::

This is the **Gaussian Poincaré inequality**. The central limit theorem gives limits of the means of bounded continuous functions only. So we begin with functions that are $0$ outside a ball, and remove this condition at the end.

::: proof
*Step 1: $f$ has continuous derivatives of all orders and is $0$ outside a ball.* Let $\varepsilon_{kj}$ with $k \le n$ and $j \le m$ be independent random signs. The vector $S_m$ with the coordinates $m^{-1/2} \sum_j \varepsilon_{kj}$ converges in law to $g$ (@thm:lind-multivariate). Then $f(S_m)$ is a function of $nm$ signs. A flip of $\varepsilon_{kj}$ moves $S_m$ by $2/\sqrt m$ along the axis $k$. By Taylor's formula it changes $f(S_m)$ by $\pm \frac{2}{\sqrt m} \partial_k f(S_m) + r$ with $\lvert r \rvert \le C/m$, where $C$ depends only on $f$. The square of this change differs from $\frac4m \partial_k f(S_m)^2$ by at most $C' m^{-3/2}$. There are $m$ signs for each $k$, so @eq:lsi-cube-poincare gives
$$ \operatorname{Var} f(S_m) \le \mathbb{E} \lvert \nabla f(S_m) \rvert^2 + \frac{n C'}{4 \sqrt m} . $$ {#eq:lsi-clt-step}
The functions $f$, $f^2$ and $\lvert \nabla f \rvert^2$ are bounded and continuous. Let $m \to \infty$ to get @eq:lsi-poincare.

*Step 2: $f$ is as in part 1.* Let $\chi : \mathbb{R}^n \to [0, 1]$ have derivatives of all orders, with $\chi = 1$ for $\lvert x \rvert \le 1$ and $\chi = 0$ for $\lvert x \rvert \ge 2$. For $R \ge 1$ put $f_R(x) = \chi(x/R) f(x)$. Then $\lvert f_R \rvert \le \lvert f \rvert$ and $\lvert \nabla f_R \rvert \le \lvert \nabla f \rvert + C \lvert f \rvert$ for a number $C$ that depends only on $\chi$. For $R \to \infty$ both $f_R$ and $\nabla f_R$ converge at each point to $f$ and $\nabla f$. By dominated convergence it is enough to prove @eq:lsi-poincare for $f_R$. This function is continuously differentiable and $0$ outside a ball. Its means over small balls with a smooth weight, $\int f_R(x - \delta y) \rho(y) \, dy$, are allowed in Step 1. For $\delta \to 0$ they and their gradients converge uniformly to $f_R$ and $\nabla f_R$.

*Step 3: $f$ is $L$-Lipschitz.* The functions $f_\delta$ of @lem:cms-smoothing have $\lvert \nabla f_\delta \rvert \le L$ and $\lvert f_\delta - f \rvert \le \delta L \sqrt n$. By Step 2, $\operatorname{Var} f_\delta(g) \le L^2$. Let $\delta \to 0$.
:::

For a linear function $f(x) = \langle a, x \rangle$ both sides of @eq:lsi-poincare are $\lvert a \rvert^2$, so no smaller constant is possible. The dimension does not enter.

::: example ex:lsi-maximum (The largest of n Gaussian variables)
The function $\max_i x_i$ is $1$-Lipschitz (@ex:cms-maximum), so $\operatorname{Var} \max_i g_i \le 1$ for every $n$. For $n = 1$ this is an equality. For $n = 2$ the variance is $1 - \frac1\pi = 0.68$. For $n = 10$, $10^3$ and $10^6$ it is $0.344$, $0.123$ and $0.062$ (@fig:lsi-maximum). The products of these three numbers with $\log n$ are $0.79$, $0.85$ and $0.85$.

Why does the inequality not see this decrease? If only one coordinate has the largest value, the gradient of the maximum is the unit vector of this coordinate. It has the length $1$, and @eq:lsi-poincare sees only the length. But its direction changes with $g$, and each coordinate is the largest one only with probability $\frac1n$. @exr:lsi-superconcentration uses this and proves a bound $C / \log n$.
:::

::: check chk:lsi-poincare
1. Find $\operatorname{Var} f(g)$ and $\mathbb{E} f'(g)^2$ for $f(x) = x^2$ on the line.
2. What does part 2 of @thm:lsi-poincare say about $\operatorname{Var} \lvert g \rvert$ for a standard Gaussian vector in $\mathbb{R}^n$?
:::
