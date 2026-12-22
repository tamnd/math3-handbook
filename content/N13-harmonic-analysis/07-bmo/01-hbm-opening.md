---
title: The logarithm
---

Let $f = \log x$ on $(0, 1)$. As $\int_0^1 \log x \, dx = -1$, the mean is $-1$, and $\log x > -1$ exactly for $x > \frac1e$. The parts of $\log x + 1$ above and below $0$ have the same integral, so
$$ \int_0^1 |\log x + 1| \, dx = 2 \int_0^{1/e} (-1 - \log x) \, dx = -2 \big[ x \log x \big]_0^{1/e} = \frac2e . $$ {#eq:hbm-log-oscillation}

Now take $(0, r)$ and put $x = ry$. As $\log(ry) = \log r + \log y$, the function on $(0, r)$ is the old function plus a constant. The constant moves the mean and does not change the distance from it. So for all $r > 0$
$$ \frac1r \int_0^r \Big| \log x - (\log r - 1) \Big| \, dx = \frac2e . $$ {#eq:hbm-log-scaling}
A bounded function cannot have large values at all. The logarithm has large values, but at each scale they are rare, when we measure from the mean at that scale.

::: example ex:hbm-log-levels (The level sets)
On $(0, 1)$ we ask how often $\log x$ is far from its mean. For $t \ge 1$ the inequality $\log x + 1 > t$ has no solution $x < 1$. So $|\log x + 1| > t$ means $\log x < -1 - t$, and
$$ |\{ x \in (0, 1) : |\log x + 1| > t \}| = e^{-1-t} \qquad (t \ge 1) . $$ {#eq:hbm-log-levels}
Each step of the length $1$ in $t$ divides the measure by $e$. By @eq:hbm-log-scaling the same share of $(0, r)$ is far from the mean over $(0, r)$, for each $r$.
:::

Where does the logarithm come from? Let $f = \operatorname{sgn}$, which is bounded by $1$. The integral $\frac1\pi \int \frac{\operatorname{sgn} y}{x - y} \, dy$ diverges at infinity. We cut $f$ at $|y| = R$. The transform of $1_{[a, b]}$ is $\frac1\pi \log \big| \frac{x - a}{x - b} \big|$, so
$$ H(\operatorname{sgn} \cdot 1_{[-R, R]})(x) = \frac1\pi \log \frac{x^2}{|x^2 - R^2|} = \frac2\pi \log |x| - \frac2\pi \log R - \frac1\pi \log \Big| 1 - \frac{x^2}{R^2} \Big| . $$ {#eq:hbm-sgn}
For $R \to \infty$ the last term tends to $0$, uniformly for bounded $x$. The constant $\frac2\pi \log R$ tends to $\infty$. So the limit exists only if we ignore constants, and then it is $\frac2\pi \log |x|$. This is a second reason to measure a function by its distance from a mean: the operator itself loses the constant. Section 7.4 makes this precise for all bounded functions.

::: check chk:hbm-opening
1. Find the mean distance of $f(x) = x$ from its mean over $(0, r)$. Is it bounded in $r$?
2. How large is the set of @eq:hbm-log-levels for $0 < t < 1$?
3. What is the mean distance of $3 \log x + 5$ from its mean over $(0, r)$?
:::
