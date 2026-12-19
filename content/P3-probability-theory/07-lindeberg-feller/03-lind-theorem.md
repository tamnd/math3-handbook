---
title: The Lindeberg-Feller theorem
---

Here is the main theorem of the chapter, the **Lindeberg-Feller theorem**. Part 1 is due to Lindeberg [@lindeberg1922], and part 2 to Feller [@feller1936]. Under Feller's condition that each variance share tends to $0$, it says that Lindeberg's condition is exactly what the central limit theorem needs.

::: theorem thm:lind-lindeberg-feller (The Lindeberg-Feller theorem)
Let $(X_{n,k})$ be a triangular array with the row sums $S_n$, and let $Z$ be standard normal.

1. If the array satisfies Lindeberg's condition, then $S_n \Rightarrow Z$.
2. If $\max_k \sigma_{n,k}^2 \to 0$ and $S_n \Rightarrow Z$, then the array satisfies Lindeberg's condition.
:::

::: proof
Let $\varphi_{n,k}$ be the characteristic function of $X_{n,k}$. By @prop:chf-sum, $S_n$ has the characteristic function $\prod_k \varphi_{n,k}$. Fix $t \in \mathbb{R}$.

Part 1. By @prop:chf-taylor-bound with $n = 2$, $\lvert e^{iy} - 1 - iy + y^2/2 \rvert \le \min(\lvert y \rvert^3/6, y^2)$. Put $y = tX_{n,k}$ and take the mean. Since $\mathbb{E} X_{n,k} = 0$,
$$ \Big\lvert \varphi_{n,k}(t) - \Big(1 - \frac{t^2 \sigma_{n,k}^2}{2}\Big) \Big\rvert \le \mathbb{E} \min\Big( \frac{\lvert t \rvert^3 \lvert X_{n,k} \rvert^3}{6}, \ t^2 X_{n,k}^2 \Big) . $$
Fix $\varepsilon > 0$. Use the first bound on the event $\lvert X_{n,k} \rvert \le \varepsilon$, where $\lvert X_{n,k} \rvert^3 \le \varepsilon X_{n,k}^2$, and the second bound on its complement. The sum over $k$ is at most
$$ \frac{\lvert t \rvert^3 \varepsilon}{6} \sum_k \sigma_{n,k}^2 + t^2 L_n(\varepsilon) = \frac{\lvert t \rvert^3 \varepsilon}{6} + t^2 L_n(\varepsilon) . $$ {#eq:lind-sum-bound}
By part 2 of @prop:lind-lyapunov-implies, $m_n = \max_k \sigma_{n,k}^2 \to 0$. Let $x_k = t^2 \sigma_{n,k}^2 / 2$. For large $n$, every $x_k$ lies in $[0, 1]$, so the numbers $1 - x_k$ and $\varphi_{n,k}(t)$ lie in the unit disc. By @lem:chf-power-gap and @eq:lind-sum-bound,
$$ \Big\lvert \prod_k \varphi_{n,k}(t) - \prod_k (1 - x_k) \Big\rvert \le \frac{\lvert t \rvert^3 \varepsilon}{6} + t^2 L_n(\varepsilon) . $$
Next compare $1 - x_k$ with $e^{-x_k}$. For $x \ge 0$, $0 \le e^{-x} - 1 + x \le x^2/2$. By @lem:chf-power-gap again,
$$ \Big\lvert \prod_k (1 - x_k) - \prod_k e^{-x_k} \Big\rvert \le \sum_k \frac{x_k^2}{2} \le \frac{\max_k x_k}{2} \sum_k x_k = \frac{t^2 m_n}{4} \cdot \frac{t^2}{2} \to 0 . $$
The last product is $e^{-\sum_k x_k} = e^{-t^2/2}$. Together, $\limsup_n \lvert \varphi_{S_n}(t) - e^{-t^2/2} \rvert \le \lvert t \rvert^3 \varepsilon / 6$ for each $\varepsilon > 0$, so $\varphi_{S_n}(t) \to e^{-t^2/2}$. By @thm:chf-levy-continuity, $S_n \Rightarrow Z$.

Part 2. Let $z_k = \varphi_{n,k}(t) - 1$. By @prop:chf-taylor-bound with $n = 1$ and $\mathbb{E} X_{n,k} = 0$, $\lvert z_k \rvert \le t^2 \sigma_{n,k}^2 / 2$. So $\max_k \lvert z_k \rvert \le t^2 m_n / 2 \to 0$, and $\sum_k \lvert z_k \rvert \le t^2/2$. The numbers $e^{z_k}$ lie in the unit disc, since $\operatorname{Re} z_k \le 0$. For $\lvert z \rvert \le 1$, $\lvert e^z - 1 - z \rvert \le \lvert z \rvert^2 \sum_{j \ge 2} 1/j! \le \lvert z \rvert^2$. By @lem:chf-power-gap, for large $n$,
$$ \Big\lvert \prod_k \varphi_{n,k}(t) - e^{\sum_k z_k} \Big\rvert \le \sum_k \lvert z_k \rvert^2 \le \max_k \lvert z_k \rvert \cdot \frac{t^2}{2} \to 0 . $$
Since $S_n \Rightarrow Z$ and $\cos$ and $\sin$ are bounded and continuous, $\prod_k \varphi_{n,k}(t) \to e^{-t^2/2}$. So $e^{\sum_k z_k} \to e^{-t^2/2}$, and the moduli give $\sum_k \operatorname{Re} z_k \to -t^2/2$, that is,
$$ \sum_k \mathbb{E}\big[ 1 - \cos(t X_{n,k}) \big] \to \frac{t^2}{2} . $$
Now fix $\varepsilon > 0$ and split each mean on the event $\lvert X_{n,k} \rvert \le \varepsilon$. On this event, $1 - \cos y \le y^2/2$ gives the bound $(t^2/2) \mathbb{E}[X_{n,k}^2 \mathbf{1}\{\lvert X_{n,k} \rvert \le \varepsilon\}]$, and the sum over $k$ of these is $(t^2/2)(1 - L_n(\varepsilon))$. On the complement, $1 - \cos y \le 2$, and by Chebyshev's inequality the sum over $k$ is at most $2 \sum_k \sigma_{n,k}^2 / \varepsilon^2 = 2/\varepsilon^2$. So
$$ \frac{t^2}{2} - o(1) \le \frac{t^2}{2} \big(1 - L_n(\varepsilon)\big) + \frac{2}{\varepsilon^2} , \qquad \text{so} \qquad \limsup_n L_n(\varepsilon) \le \frac{4}{t^2 \varepsilon^2} . $$
This holds for each $t$, so $L_n(\varepsilon) \to 0$.
:::

Part 2 needs Feller's condition. Without it, one large term can be exactly normal, and the sum is then normal for a reason that has nothing to do with Lindeberg's condition. @sec:lind-examples gives such an array. The proof of part 1 uses only the bound @eq:lind-sum-bound and the products. With Lyapunov's condition for $\delta = 1$, the same steps give the explicit bound $\lvert \varphi_{S_n}(t) - e^{-t^2/2} \rvert \le (\lvert t \rvert^3/6) \sum_k \mathbb{E} \lvert X_{n,k} \rvert^3 + t^4 m_n / 8$ when $t^2 m_n \le 4$. This condition makes each factor $1 - t^2 \sigma_{n,k}^2/2$ at most $1$ in absolute value.

## Lindeberg's replacement proof

Lindeberg did not use characteristic functions. He replaced the terms by normal variables with the same variances, one at a time, and bounded the change at each step. A worked example shows the steps.

::: example ex:lind-replacement-steps (Twenty signs, replaced one at a time)
Let $X_1, \ldots, X_{20}$ be fair signs times $1/\sqrt{20}$, and let $Z_1, \ldots, Z_{20}$ be independent $N(0, 1/20)$ variables. Let $H_j = Z_1 + \cdots + Z_j + X_{j+1} + \cdots + X_{20}$, so $H_0 = S_{20}$, and $H_{20}$ is standard normal. For $f(x) = \cos(tx)$, independence gives
$$ \mathbb{E} f(H_j) = e^{-t^2 j/40} \cos\Big(\frac{t}{\sqrt{20}}\Big)^{20 - j} . $$
For $t = 2$ this rises from $0.12613$ at $j = 0$ to $e^{-2} = 0.13534$ at $j = 20$, and each step changes it by at most $0.00048$. @fig:lind-replacement draws the steps for $t = 1, 2, 3$.
:::

::: figure fig:lind-replacement {fig=p3-lind-replacement width=1.0 panels=3}
The mean $\mathbb{E} \cos(t H_j)$ of @ex:lind-replacement-steps, against the number $j$ of terms replaced by normal ones, for (a) $t = 1$, (b) $t = 2$ and (c) $t = 3$ (dots). Each path moves in small steps from the value for the sum of signs ($j = 0$) to the normal value $e^{-t^2/2}$ ($j = 20$, dashed lines).
:::

::: theorem thm:lind-replacement (Lindeberg's replacement bound)
Let $X_1, \ldots, X_m$ be independent with the means $0$, the variances $\sigma_k^2$ and $\sum_k \sigma_k^2 = 1$, and let $S = X_1 + \cdots + X_m$. Let $f : \mathbb{R} \to \mathbb{R}$ be bounded with three bounded continuous derivatives, and let $Z$ be standard normal. For each $\varepsilon > 0$,
$$ \lvert \mathbb{E} f(S) - \mathbb{E} f(Z) \rvert \le \lVert f''' \rVert \Big( \frac{\varepsilon}{6} + 0.27 \max_k \sigma_k \Big) + \lVert f'' \rVert \sum_k \mathbb{E}\big[ X_k^2 \, \mathbf{1}\{\lvert X_k \rvert > \varepsilon\} \big] , $$
where $\lVert g \rVert = \sup_x \lvert g(x) \rvert$.
:::

::: proof
Take independent $Z_k \sim N(0, \sigma_k^2)$, independent of the $X_k$, on a product space. By @prop:chf-sum, $Z_1 + \cdots + Z_m$ has the characteristic function $\prod_k e^{-\sigma_k^2 t^2/2} = e^{-t^2/2}$, so it has the law of $Z$. Let
$$ U_j = Z_1 + \cdots + Z_{j-1} + X_{j+1} + \cdots + X_m . $$
Then $U_1 + X_1 = S$, $U_j + Z_j = U_{j+1} + X_{j+1}$, and $U_m + Z_m = Z_1 + \cdots + Z_m$. The sum telescopes:
$$ \mathbb{E} f(S) - \mathbb{E} f(Z) = \sum_{j=1}^{m} \big( \mathbb{E} f(U_j + X_j) - \mathbb{E} f(U_j + Z_j) \big) . $$
By Taylor's theorem, $f(u + x) = f(u) + f'(u) x + f''(u) x^2/2 + R(u, x)$, where
$$ \lvert R(u, x) \rvert \le \min\Big( \lVert f'' \rVert x^2, \ \frac{\lVert f''' \rVert \lvert x \rvert^3}{6} \Big) . $$
The first bound comes from the form $R = (f''(\xi) - f''(u)) x^2/2$ of the remainder, and the second from the form with $f'''$. The variable $U_j$ is independent of $X_j$ and of $Z_j$, and $X_j$ and $Z_j$ have the same mean $0$ and the same variance. By @thm:expectation-product-independent, the terms with $f'(U_j)$ and $f''(U_j)$ cancel in the difference, and
$$ \lvert \mathbb{E} f(U_j + X_j) - \mathbb{E} f(U_j + Z_j) \rvert \le \mathbb{E} \lvert R(U_j, X_j) \rvert + \mathbb{E} \lvert R(U_j, Z_j) \rvert . $$
For $X_j$, use the bound with $f'''$ on the event $\lvert X_j \rvert \le \varepsilon$, where $\lvert X_j \rvert^3 \le \varepsilon X_j^2$, and the bound with $f''$ on its complement:
$$ \mathbb{E} \lvert R(U_j, X_j) \rvert \le \frac{\lVert f''' \rVert \varepsilon \sigma_j^2}{6} + \lVert f'' \rVert \mathbb{E}\big[ X_j^2 \, \mathbf{1}\{\lvert X_j \rvert > \varepsilon\} \big] . $$
For $Z_j$, use the bound with $f'''$ and $\mathbb{E} \lvert Z_j \rvert^3 = \sigma_j^3 \cdot 4/\sqrt{2\pi}$:
$$ \mathbb{E} \lvert R(U_j, Z_j) \rvert \le \frac{\lVert f''' \rVert}{6} \cdot \frac{4}{\sqrt{2\pi}} \, \sigma_j^3 \le 0.27 \lVert f''' \rVert \sigma_j^2 \max_k \sigma_k . $$
Add over $j$ and use $\sum_j \sigma_j^2 = 1$.
:::

In @ex:lind-replacement-steps with $t = 2$, the bound for one step is $\lVert f''' \rVert (\mathbb{E} \lvert X_j \rvert^3 + \mathbb{E} \lvert Z_j \rvert^3)/6 = 8 \cdot (1 + 1.596) \cdot 20^{-3/2} / 6 = 0.0387$. The true steps are $80$ times smaller. The reason is that a fair sign and a normal variable also have the same third moment $0$, so the change at each step is of the fourth order.

::: corollary cor:lind-replacement-clt (The replacement proof of part 1)
If a triangular array satisfies Lindeberg's condition, then $\mathbb{P}(S_n \le x) \to \Phi(x)$ for each $x$, so $S_n \Rightarrow Z$.
:::

::: proof
Let $g(u) = 1$ for $u \le 0$, $g(u) = 0$ for $u \ge 1$, and $g(u) = 1 - 140 \int_0^u v^3 (1 - v)^3 \, dv$ for $0 \le u \le 1$. The constant makes $g(1) = 0$, and $g'$, $g''$ and $g'''$ vanish at $0$ and $1$, so $g$ has three bounded continuous derivatives. Fix $x$ and $\delta > 0$, and let $f(y) = g((y - x)/\delta)$. Then $\mathbf{1}\{y \le x\} \le f(y) \le \mathbf{1}\{y \le x + \delta\}$, $\lVert f'' \rVert = \lVert g'' \rVert / \delta^2$ and $\lVert f''' \rVert = \lVert g''' \rVert / \delta^3$. By @thm:lind-replacement,
$$ \mathbb{P}(S_n \le x) \le \mathbb{E} f(S_n) \le \Phi(x + \delta) + \frac{\lVert g''' \rVert}{\delta^3} \Big( \frac{\varepsilon}{6} + 0.27 \sqrt{m_n} \Big) + \frac{\lVert g'' \rVert}{\delta^2} L_n(\varepsilon) . $$
Here $m_n \to 0$ by @prop:lind-lyapunov-implies and $L_n(\varepsilon) \to 0$. Since $\varepsilon$ is arbitrary, $\limsup_n \mathbb{P}(S_n \le x) \le \Phi(x + \delta)$. The function $y \mapsto g((y - x + \delta)/\delta)$ lies between $\mathbf{1}\{y \le x - \delta\}$ and $\mathbf{1}\{y \le x\}$, and the same steps give $\liminf_n \mathbb{P}(S_n \le x) \ge \Phi(x - \delta)$. Let $\delta \to 0$, and use @prop:wconv-cdf.
:::

The replacement proof has a second use. It bounds $\mathbb{E} f(S)$ directly for each $f$ with three bounded derivatives, and with small changes it works for smooth functions of many independent variables, not only for their sum.

::: check chk:lind-theorem
1. In part 1 of the proof of @thm:lind-lindeberg-feller, where is Lindeberg's condition used, and where Feller's condition?
2. In @thm:lind-replacement, let $S = Z$ be one standard normal term. What does the bound say, and what is the true value of the left side?
3. Explain why the function $g$ of @cor:lind-replacement-clt needs the power $3$ in $v^3 (1 - v)^3$, and why the power $1$ would not do.
:::
