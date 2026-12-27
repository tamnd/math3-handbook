---
title: Few and weak effects
---

Before we ask *which* hypotheses are false, we may ask whether any of them is. For one effect we find the size from which this question has an answer.

## One effect at an unknown place

Let $X_1, \ldots, X_m$ be independent and normal with the variance $1$. Under $H_0$ all means are $0$. Under $H_j$ the mean of $X_j$ is
$$ a = \sqrt{2 r \ln m} , \qquad r > 0 , $$ {#eq:mltp-signal}
and all others are $0$. The place $j$ is unknown. The largest of $m$ standard normal variables is near $\sqrt{2 \ln m}$. The *test on the maximum* rejects $H_0$ if $\max_i X_i \ge c_m$, where $c_m$ gives it the level $\alpha$ exactly.

::: proposition prop:mltp-max-test (One effect: the maximum is enough) {lean="none: not in Mathlib"}
Let $0 < \alpha < 1$ and $m \to \infty$.

1. If $r > 1$, the power of the test on the maximum goes to $1$ for every place $j$.
2. If $r < 1$, there are numbers $\varepsilon_m \to 0$ such that each test of the level $\alpha$ has a mean power over the $m$ places of at most $\alpha + \varepsilon_m$.
:::

::: proof
Let $x = \sqrt{2 \ln m}$, so $a = \sqrt{r} \, x$ and $m = e^{x^2 / 2}$. Let $\varphi_0$ be the density of $N(0, 1)$, and suppose $m \ge 2$.

*Part 1.* By the union bound $\alpha \le m \, (1 - \Phi(c_m))$. By @prop:brown-gaussian-tail
$$ 1 - \Phi(x) \le \frac{\varphi_0(x)}{x} = \frac{1}{m \sqrt{2 \pi} \, x} , $$
and for large $m$ this is less than $\frac{\alpha}{m}$. So $c_m \le x$ for large $m$. The power under $H_j$ is at least $P(X_j \ge x) = \Phi(a - x) = \Phi((\sqrt r - 1) \, x) \to 1$.

*Part 2.* Under $H_0$ the likelihood ratio of $H_j$ is $L_j = \exp(a X_j - \frac{a^2}{2})$. Let $L = \frac1m \sum_j L_j$, and let $\phi$ be a test with $E_0 \phi \le \alpha$. Its mean power is
$$ \frac1m \sum_j E_j \phi = E_0 [\phi L] \le \alpha + E_0 \lvert L - 1 \rvert . $$
We show $E_0 \lvert L - 1 \rvert \to 0$. The variance of $L$ can be large because of a rare event, and we cut this event off. Let $\tilde L = \frac1m \sum_j L_j \, \mathbf{1}\{X_j \le x\}$. A variable with the density $L_j \varphi_0$ is $N(a, 1)$. So
$$ b_m = E_0 \tilde L = \Phi(x - a) = \Phi((1 - \sqrt r) \, x) \to 1 . $$
Since $0 \le \tilde L \le L$ and $E_0 L = 1$, we get
$$ E_0 \lvert L - 1 \rvert \le E_0 (L - \tilde L) + E_0 \lvert \tilde L - b_m \rvert + (1 - b_m) \le 2 (1 - b_m) + \sqrt{\operatorname{Var}_0 \tilde L} . $$
The terms of $\tilde L$ are independent, and $L_j^2 = e^{a^2} \exp(2 a X_j - 2 a^2)$. Therefore
$$ \operatorname{Var}_0 \tilde L \le \frac1m \, E_0 \big[ L_1^2 \, \mathbf{1}\{X_1 \le x\} \big] = \frac{e^{a^2}}{m} \, \Phi(x - 2a) . $$
Here $\frac{e^{a^2}}{m} = m^{2 r - 1}$. For $r \le \frac14$ the bound is at most $m^{-1/2}$. For $\frac14 < r < 1$ let $y = 2a - x = (2 \sqrt r - 1) \, x > 0$. By @prop:brown-gaussian-tail
$$ m^{2r - 1} \, \Phi(-y) \le \frac{m^{2r - 1} \, m^{-(2 \sqrt r - 1)^2}}{\sqrt{2 \pi} \, y} = \frac{m^{-2 (1 - \sqrt r)^2}}{\sqrt{2 \pi} \, y} \to 0 . $$
:::

Without the cut the variance of $L$ is near $m^{2r - 1}$, and the argument stops at $r = \frac12$. The least power over the places is at most the mean power, so for $r < 1$ no test has a power above $\alpha + \varepsilon_m$ at every place.

The limit is slow. For $\alpha = 0.05$ and $m = 10^6$ the power of the test on the maximum is $0.102$ for $r = 0.5$ and $0.874$ for $r = 1.5$.

## Many weak effects

Let now about $m^{1 - \beta}$ effects be present, with an exponent $\frac12 < \beta < 1$. Under $H_0$ all $X_i$ are independent and $N(0, 1)$. Under $H_1$ they are independent, and each has the law $(1 - m^{-\beta}) \, N(0, 1) + m^{-\beta} N(a, 1)$ with $a$ from @eq:mltp-signal.

::: theorem thm:mltp-boundary (Detection boundary, stated from [@donohojin2004]) {lean="none: stated here without a proof"}
Let
$$ \rho(\beta) = \begin{cases} \beta - \frac12 & \text{for } \frac12 < \beta \le \frac34 , \\ (1 - \sqrt{1 - \beta})^2 & \text{for } \frac34 < \beta < 1 . \end{cases} $$ {#eq:mltp-boundary}
If $r > \rho(\beta)$, there are tests for which the sum of the two chances of an error goes to $0$. If $r < \rho(\beta)$, this sum goes to $1$ for every sequence of tests.
:::

David Donoho and Jiashun Jin credit this boundary to Yuri Ingster [@donohojin2004]. By their paper the test on the maximum works only for $r > (1 - \sqrt{1 - \beta})^2$. So for $\beta < \frac34$ it misses a region where other tests succeed (@fig:mltp-boundary).

::: figure fig:mltp-boundary {fig=p7-mltp-boundary width=0.75}
The detection boundary @eq:mltp-boundary (solid line). In the tinted region below it no test finds the effects. Between it and the dashed line $(1 - \sqrt{1 - \beta})^2$ the test on the maximum fails, but higher criticism succeeds.
:::

**Higher criticism** succeeds in the whole region above the boundary and does not need $r$ or $\beta$ [@donohojin2004]. It compares the number of small p-values with its mean, at all cuts together:
$$ \mathrm{HC}^* = \max_{i \, : \, 0 < p_{(i)} \le 1/2} \ \frac{\sqrt m \, \big( \frac{i}{m} - p_{(i)} \big)}{\sqrt{p_{(i)} (1 - p_{(i)})}} . $$ {#eq:mltp-criticism}
Large values speak against $H_0$. For the fifteen p-values $\mathrm{HC}^* = 25.8$. In @exr:mltp-criticism a test with this statistic reaches the boundary. But to know that there are effects is less than to name them.

::: check chk:mltp-sparse
1. Compute $a$ for $m = 10^6$ and $r = 1$. How many of $10^6$ standard normal variables exceed it on average?
2. For $\beta = 0.6$ find the values of $r$ for which higher criticism works and the test on the maximum does not.
3. Of $250$ independent tests with the level $0.05$, $11$ reject. Compute the term of @eq:mltp-criticism with $p_{(11)} = 0.05$. What does it say?
:::
