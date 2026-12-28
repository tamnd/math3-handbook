---
title: "A portfolio with a fixed fraction"
---

An investor has the wealth $x > 0$. A bond pays the interest rate $r = 0.02$. A stock has the price $S$ with $dS = S (\mu \, dt + \sigma \, dB)$, a geometric Brownian motion with $\mu = 0.08$ and $\sigma = 0.2$ (@prop:ssde-gbm). The investor keeps the fraction $\pi$ of her wealth in the stock and the rest in the bond, and she trades all the time to keep the fraction fixed. Her wealth then satisfies
$$ dX_t = X_t \big( r + \pi (\mu - r) \big) \, dt + X_t \pi \sigma \, dB_t , $$ {#eq:hjb-wealth}
again a geometric Brownian motion. By @prop:ssde-gbm, $X_T = x \exp\big( (r + \pi(\mu - r) - \pi^2 \sigma^2/2) T + \pi \sigma B_T \big)$.

She judges a final wealth $y$ by the utility $\Psi(y) = y^{1 - \gamma}/(1 - \gamma)$ with the risk aversion $\gamma = 2$, so $\Psi(y) = -1/y$. A larger $\gamma$ punishes a small wealth more. The variable $B_T$ is normal with the mean $0$ and the variance $T$, so completing the square in the exponent of its density, $c y - y^2/(2T) = c^2 T/2 - (y - cT)^2/(2T)$, gives $\mathbb{E} e^{c B_T} = e^{c^2 T/2}$ for every real $c$. With $c = (1 - \gamma) \pi \sigma$
$$ \mathbb{E} \, \Psi(X_T) = \Psi(x) \exp\Big( (1 - \gamma) T \Big( r + \pi (\mu - r) - \frac{\gamma}{2} \pi^2 \sigma^2 \Big) \Big) . $$ {#eq:hjb-fixed-utility}
For $\gamma \ne 1$ the factor $(1 - \gamma) \Psi(x) = x^{1 - \gamma}$ is positive, so the mean is largest when the bracket is largest.

::: example ex:hjb-fraction (The fraction 0.75)
The bracket $r + \pi(\mu - r) - \gamma \pi^2 \sigma^2/2 = 0.02 + 0.06 \pi - 0.04 \pi^2$ is a concave parabola in $\pi$. Its maximum is at
$$ \pi^* = \frac{\mu - r}{\gamma \sigma^2} = \frac{0.06}{2 \cdot 0.04} = 0.75 , $$
with the value $0.0425$. So the best fixed fraction is $0.75$, for every horizon $T$ and every start $x$ (@fig:hjb-fraction). With $\pi = 0$ the bracket is $0.02$, and with $\pi = 1.5$ it is again $0.02$: twice the best fraction is as bad as no stock at all. The function `MertonFraction` of `examples/P6/control` returns $0.75$.
:::

The investor can do more than fix a fraction. She can change $\pi$ with the time and with her wealth, by any rule that uses only the past. Can such a rule beat $0.75$? There are infinitely many rules, and a direct comparison is hopeless. Section 10.6 answers the question with the tools of this chapter: no rule does better, and the value is $e^{\lambda (T - t)} \Psi(x)$ with an explicit $\lambda$.

::: check chk:hjb-opening
1. Find the best fixed fraction for $\gamma = 4$, with the other numbers as above.
2. For $\gamma = 2$, why does a fraction $\pi > 1$ make sense, and what does it mean in terms of the bond?
:::
