---
title: Seasons
---

Food is plentiful in summer and scarce in winter, so the carrying capacity changes with the season. Take the logistic law with a capacity that swings between 50 and 150 once a year. Does the population settle into a yearly rhythm, and is its average still near the average capacity of 100?

## The periodic solution

Let $T > 0$, and let $r(t)$ and $K(t)$ be continuous functions with period $T$. The population follows
$$ x' = r(t) \, x \Big( 1 - \frac{x}{K(t)} \Big) . $$ {#eq:popu-seasonal}
We assume $K > 0$ and $r \ge 0$, and we write $\bar r = \frac1T \int_0^T r(t) \, dt$ for the mean growth rate.

::: theorem thm:popu-periodic (A yearly rhythm attracts) {lean="none: the proof solves a linear equation by an integrating factor; Mathlib has the tools, but no statement about periodic solutions of this equation"}
Assume $K > 0$, $r \ge 0$ and $\bar r > 0$. Then @eq:popu-seasonal has exactly one positive solution $x^*$ with period $T$. Every solution with $x(0) > 0$ exists for all $t \ge 0$, and $x(t) - x^*(t) \to 0$ as $t \to \infty$.
:::

The plan of the proof has four steps.

1. The substitution $y = 1/x$ makes the equation linear.
2. The linear equation has an explicit solution, which stays positive.
3. A fixed point of the map over one period gives the periodic solution.
4. The difference of two solutions of the linear equation shrinks by the factor $e^{-\bar r T}$ over each period.

::: proof
Let $x$ be a solution with $x(0) = x_0 > 0$, on its largest interval of existence. Since $0$ is a solution, uniqueness gives $x > 0$ there. Put $y = 1/x$, $a(t) = r(t)/K(t)$ and $R(t) = \int_0^t r(s) \, ds$. Then
$$ y' = -\frac{x'}{x^2} = -\frac{r(t)}{x} + \frac{r(t)}{K(t)} = -r(t) \, y + a(t) . $$ {#eq:popu-seasonal-linear}

This equation is linear, and its solution with $y(0) = y_0 = 1/x_0$ is
$$ y(t) = e^{-R(t)} \Big( y_0 + \int_0^t e^{R(s)} a(s) \, ds \Big) , $$
defined for all $t \in \mathbb{R}$. Since $a \ge 0$, we get $y(t) \ge e^{-R(t)} y_0 > 0$ for $t \ge 0$. So $1/y$ is a positive solution of @eq:popu-seasonal on $[0, \infty)$, and by uniqueness it is $x$. Hence $x$ exists for all $t \ge 0$.

The map $P(y_0) = y(T)$ over one period is
$$ P(y_0) = e^{-R(T)} y_0 + c , \qquad c = e^{-R(T)} \int_0^T e^{R(s)} a(s) \, ds . $$
Here $R(T) = \bar r T > 0$, so $P$ has slope less than $1$ and exactly one fixed point
$$ y^*_0 = \frac{\int_0^T e^{R(s)} a(s) \, ds}{e^{R(T)} - 1} . $$ {#eq:popu-seasonal-fixed}
It is positive, since $a \ge 0$ and $a$ is not identically zero, because $\bar r > 0$. Let $y^*$ be the solution with $y^*(0) = y^*_0$. The function $t \mapsto y^*(t + T)$ solves @eq:popu-seasonal-linear, since $r$ and $a$ have period $T$, and it starts at $y^*(T) = y^*_0$. By uniqueness it equals $y^*$, so $y^*$ has period $T$. Then $x^* = 1/y^*$ is a positive solution with period $T$. Conversely, any positive solution with period $T$ starts at a fixed point of $P$, so it is $x^*$.

The difference $y - y^*$ solves the equation without $a$, so
$$ y(t) - y^*(t) = e^{-R(t)} (y_0 - y^*_0) . $$
Since $r \ge 0$, we have $R(t) \ge \bar r T \lfloor t/T \rfloor \to \infty$, and $y - y^* \to 0$. Let $m > 0$ be the minimum of the continuous periodic function $y^*$. For large $t$ we have $y(t) \ge m/2$, and then
$$ \lvert x(t) - x^*(t) \rvert = \frac{\lvert y^*(t) - y(t) \rvert}{y(t) \, y^*(t)} \le \frac{2}{m^2} \lvert y(t) - y^*(t) \rvert \to 0 . $$
:::

::: example ex:popu-seasons-hand (A capacity that the solution smooths)
Take $r = 1$, $T = 1$ and $1/K(t) = (1 + 0.5 \sin 2\pi t)/100$, so that $K$ swings between $66.7$ and $200$. Then @eq:popu-seasonal-linear is $y' = -y + (1 + 0.5 \sin 2\pi t)/100$. Try $y^* = A + B \sin 2\pi t + C \cos 2\pi t$, and compare the coefficients:
$$ A = 0.01 , \qquad B = \frac{0.005}{1 + 4\pi^2} , \qquad C = -2\pi B . $$
The swing of $y^*$ about $0.01$ has the amplitude $\sqrt{B^2 + C^2} = 0.005/\sqrt{1 + 4\pi^2} = 0.000786$. So $x^* = 1/y^*$ swings only between $92.71$ and $108.53$. The population cannot follow the fast changes of its capacity, and it lags behind them.
:::

::: pitfall pit:popu-zero-mean (A mean growth rate of zero)
The hypothesis $\bar r > 0$ cannot be dropped. Take $K = 1$ and $r(t) = \cos 2\pi t$, which has $\bar r = 0$ and is sometimes negative. With $s = R(t) = \sin(2\pi t)/(2\pi)$, the equation becomes $dx/ds = x(1 - x)$, so
$$ x(t) = \frac{1}{1 + (1/x_0 - 1) \, e^{-R(t)}} . $$
Every solution with $0 < x_0 \le 1$ has period $1$. So there are infinitely many periodic solutions, and none attracts the others. With $r(t) = \cos 2\pi t - 0.1$, so that $\bar r < 0$, the same formula with $R(t) = \sin(2\pi t)/(2\pi) - 0.1 t$ sends every solution with $0 < x_0 < 1$ to $0$. The hypothesis $r \ge 0$ cannot be dropped either. With $r(t) = \cos 2\pi t + 0.1$ the mean is $\bar r = 0.1 > 0$, but $R(3/4) = 0.075 - 1/(2\pi) = -0.0842$. A solution with $x_0 > 1$ blows up when the denominator reaches $0$, that is, when $e^{R(t)} = 1 - 1/x_0$. Every start $x_0 > 1/(1 - e^{-0.0842}) = 12.4$ blows up before the time $3/4$.
:::

## The mean of the rhythm

Does a varying capacity help or harm the population on average? For a constant growth rate the answer is exact.

::: proposition prop:popu-variable-capacity (A varying capacity lowers the mean) {lean="none: the proof uses the Cauchy-Schwarz inequality for integrals, which Mathlib has, but the periodic solution is not in Mathlib"}
Let $r > 0$ be constant, and let $x^*$ be the periodic solution of @thm:popu-periodic. Write $\langle f \rangle = \frac1T \int_0^T f(t) \, dt$ for the mean over one period. Then
$$ \frac{1}{\langle 1/K \rangle} \le \langle x^* \rangle \le \langle K \rangle , $$
and equality holds on either side only when $K$ is constant.
:::

::: proof
Three means come from the fact that a periodic function has derivative with mean $0$. From $y^* = 1/x^*$ and @eq:popu-seasonal-linear, $0 = \langle (y^*)' \rangle = -r \langle y^* \rangle + r \langle 1/K \rangle$, so $\langle 1/x^* \rangle = \langle 1/K \rangle$. From @eq:popu-seasonal, $0 = \langle (x^*)' \rangle = r \langle x^* \rangle - r \langle (x^*)^2/K \rangle$, so $\langle x^* \rangle = \langle (x^*)^2/K \rangle$. From $(\ln x^*)' = r(1 - x^*/K)$ we get $\langle x^*/K \rangle = 1$.

For the upper bound, the Cauchy-Schwarz inequality for integrals gives
$$ \langle x^* \rangle = \Big\langle \frac{x^*}{\sqrt K} \sqrt K \Big\rangle \le \Big\langle \frac{(x^*)^2}{K} \Big\rangle^{1/2} \langle K \rangle^{1/2} = \langle x^* \rangle^{1/2} \langle K \rangle^{1/2} , $$
so $\langle x^* \rangle \le \langle K \rangle$. Equality holds only if $x^*/\sqrt K$ is a constant multiple of $\sqrt K$, that is, $x^* = cK$. Then $\langle x^*/K \rangle = 1$ gives $c = 1$, so $x^* = K$ and $(x^*)' = r x^* (1 - 1) = 0$. So $K$ is constant.

For the lower bound, the Cauchy-Schwarz inequality for $\sqrt{x^*}$ and $1/\sqrt{x^*}$ gives $1 \le \langle x^* \rangle \langle 1/x^* \rangle = \langle x^* \rangle \langle 1/K \rangle$. Equality holds only if $x^*$ is constant. Then $0 = (x^*)' = r x^*(1 - x^*/K)$ gives $K = x^*$, so $K$ is constant.
:::

::: example ex:popu-seasons (A capacity of 100 plus or minus 50)
Take $r = 1$, $T = 1$ and $K(t) = 100(1 + 0.5 \sin 2\pi t)$. The function `Periodic` of the examples computes the map $P$ over one period by the Runge-Kutta method, and its fixed point @eq:popu-seasonal-fixed gives $x^*(0) = 80.16$. The rhythm has its maximum $94.40$ near $t = 0.518$ and its minimum $79.59$ near $t = 0.933$, while $K$ peaks at $t = 0.25$ and is lowest at $t = 0.75$. The mean is $\langle x^* \rangle = 86.92$. It lies between the harmonic mean $100\sqrt{0.75} = 86.60$ and the arithmetic mean $100$ of $K$, as @prop:popu-variable-capacity says, and close to the lower one.

The map over one period contracts the distances of $y$ by the factor $e^{-1}$. From $x(0) = 50$ the values at the ends of the first six years are $65.60$, $74.11$, $77.82$, $79.29$, $79.84$ and $80.04$, which approach $80.16$.
:::

::: check chk:popu-seasons
1. For constant $r > 0$ and constant $K$, what is the periodic solution of @thm:popu-periodic?
2. In @ex:popu-seasons-hand, find the mean of $1/x^*$ over one year without computing $x^*$.
3. A population has $r = 2$ and the capacity $K(t) = 100 + 40 \sin 2\pi t$. The mean of $1/(1 + 0.4 \sin 2\pi t)$ over one year is $1/\sqrt{0.84}$. Which bounds does @prop:popu-variable-capacity give for the mean of the rhythm?
:::
