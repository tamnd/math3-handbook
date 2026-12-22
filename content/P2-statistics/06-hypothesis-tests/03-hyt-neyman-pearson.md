---
title: The Neyman-Pearson lemma
---

Among all tests of the level $\alpha$, which one has the largest power? This section answers the question when both hypotheses are simple: $H_0 : \theta = \theta_0$ against $H_1 : \theta = \theta_1$. Write $f_0$ and $f_1$ for the density or the mass function of the data $X$ under the two laws, and $E_0$, $E_1$ for the expectations.

For discrete data, the tests of @def:hyt-test cannot reach every size, as the binomial example of @sec:hyt-p-values showed. A coin toss fills the gap.

::: definition def:hyt-randomized (Randomized test)
A **randomized test** is a function $\phi$ from the sample space to $[0, 1]$. On the data $x$, it rejects $H_0$ with probability $\phi(x)$, by an independent draw. Its power function is $\beta(\theta) = E_\theta \phi(X)$, and its size is the supremum of $\beta$ over $\Theta_0$.
:::

::: lean def:hyt-randomized
:::

A test of @def:hyt-test is the case $\phi = \mathbf 1_R$.

## The lemma

The idea is a budget. A test spends its size $\alpha$ on points of the sample space, and each point $x$ costs $f_0(x)$ and earns $f_1(x)$. The best buy takes the points with the highest ratio $\frac{f_1(x)}{f_0(x)}$ first, until the budget runs out.

::: theorem thm:hyt-neyman-pearson (Neyman-Pearson)
Let $0 < \alpha < 1$, and let $L(x) = \frac{f_1(x)}{f_0(x)}$, with $L(x) = \infty$ where $f_0(x) = 0 < f_1(x)$.

1. There are $k \ge 0$ and $\gamma \in [0, 1]$ such that the test
$$ \phi^*(x) = \begin{cases} 1 & \text{if } L(x) > k , \\ \gamma & \text{if } L(x) = k , \\ 0 & \text{if } L(x) < k \end{cases} $$
has the size $E_0 \phi^*(X) = \alpha$.
2. Let $\phi^*$ be any test with the size $\alpha$ such that, for some $k \ge 0$, $\phi^* = 1$ where $f_1 > k f_0$ and $\phi^* = 0$ where $f_1 < k f_0$. Then $E_1 \phi^*(X) \ge E_1 \phi(X)$ for every test $\phi$ with $E_0 \phi(X) \le \alpha$.
:::

::: proof
Part 2 first. For each $x$, the product $(\phi^*(x) - \phi(x))(f_1(x) - k f_0(x))$ is at least 0. Where $f_1 > k f_0$, $\phi^* = 1 \ge \phi$, and both factors are at least 0. Where $f_1 < k f_0$, $\phi^* = 0 \le \phi$, and both factors are at most 0. Where $f_1 = k f_0$, the product is 0. Integrate (or sum) over $x$:
$$ E_1 \phi^* - E_1 \phi \ge k\,(E_0 \phi^* - E_0 \phi) = k\,(\alpha - E_0 \phi) \ge 0 . $$

Part 1. Under $f_0$, the event $\{L = \infty\}$ has probability 0, so $L(X)$ is a random variable with values in $[0, \infty)$ almost surely. Let $G(c) = P_0(L(X) > c)$. It is nonincreasing and right-continuous, with $G(c) \to 0$ as $c \to \infty$. Let $k = \inf\{c \ge 0 : G(c) \le \alpha\}$. By right continuity, $G(k) \le \alpha$. If $k > 0$, then $G(c) > \alpha$ for $c < k$, so $P_0(L(X) \ge k) = \lim_{c \uparrow k} G(c) \ge \alpha$. If $k = 0$, then $P_0(L(X) \ge 0) = 1 \ge \alpha$. In both cases $G(k) \le \alpha \le G(k) + P_0(L(X) = k)$. Put $\gamma = \frac{\alpha - G(k)}{P_0(L(X) = k)}$ if the denominator is positive, and $\gamma = 0$ otherwise. Then $E_0 \phi^* = G(k) + \gamma P_0(L(X) = k) = \alpha$.
:::

::: lean thm:hyt-neyman-pearson
:::

Neyman and Pearson proved the result in their paper of 1933, as the way to find the best region for a test of a simple hypothesis [@neyman1933]. The paper did not name it. Neyman began to call it a lemma in 1938, and the name **Neyman-Pearson lemma** was in print by 1945 [@miller2026n].

The test $\phi^*$ is a likelihood ratio test: it rejects where the alternative explains the data better than the null, by a factor above $k$. A test with the size $\alpha$ and the largest power among tests of the level $\alpha$ is called a best test of the level $\alpha$. The lemma says that the likelihood ratio test is one. The proof of @prop:hyt-no-two-sided-ump shows more: every best test agrees with $\phi^*$ outside the set $\{L = k\}$, up to a set of probability 0.

## Three examples

::: example ex:hyt-np-normal (A normal mean)
Let $X_1, \ldots, X_n$ be independent with the law $\mathcal N(\mu, 1)$, and test $\mu = 0$ against $\mu = \mu_1$, with $\mu_1 > 0$. The ratio is
$$ L(x) = \prod_{i=1}^n \frac{e^{-(x_i - \mu_1)^2/2}}{e^{-x_i^2/2}} = \exp\Bigl(n \mu_1 \bar x - \frac{n \mu_1^2}{2}\Bigr) , $$
an increasing function of $\bar x$. So $L(x) > k$ exactly when $\bar x > c$ for some $c$, and the size $\alpha$ fixes $c = \frac{z_\alpha}{\sqrt n}$. The best test is the z test of @prop:hyt-power-normal. The value of $\mu_1$ has dropped out: the same test is best against every $\mu_1 > 0$.
:::

::: example ex:hyt-np-scale (Two normal laws in the plane)
Let $X = (X_1, X_2)$ have independent $\mathcal N(0, \sigma^2)$ coordinates, and test $\sigma = 1$ against $\sigma = 2$. With $r^2 = x_1^2 + x_2^2$,
$$ L(x) = \frac{\frac{1}{8\pi} e^{-r^2/8}}{\frac{1}{2\pi} e^{-r^2/2}} = \frac14 e^{3 r^2 / 8} , $$
which increases in $r^2$. The level sets of $L$ are circles about the origin, and the best test rejects outside a disc. Under $H_0$, $r^2$ has the law $\chi^2(2)$, with $P(r^2 > c) = e^{-c/2}$. The size 0.05 gives $c = \chi^2_{2, 0.05} = 5.991$, a disc of radius 2.448. Under $H_1$, $\frac{r^2}{4}$ has the law $\chi^2(2)$, so the power is $e^{-5.991/8} = 0.473$. @fig:hyt-np-region draws the region.
:::

::: figure fig:hyt-np-region {fig=p2-hyt-np-region width=0.6}
@ex:hyt-np-scale in the plane of $(x_1, x_2)$. The dashed circles are level sets of the likelihood ratio $L$. The best test of size 0.05 accepts $\sigma = 1$ inside the shaded disc of radius 2.45 and rejects outside it.
:::

::: example ex:hyt-np-binomial (A binomial proportion)
Let $X$ be binomial with the parameters 10 and $p$, and test $p = \frac12$ against $p = 0.8$. The ratio $L(x) = \frac{0.8^x \, 0.2^{10-x}}{0.5^{10}}$ increases in $x$, so the best test rejects for large $x$. The sizes $P(X \ge c)$ are 0.0547 for $c = 8$ and 0.0107 for $c = 9$, and no $c$ gives 0.05 (@fig:hyt-randomized). Part 1 of the lemma takes $k = L(8)$, rejects for $X \ge 9$, and rejects with probability
$$ \gamma = \frac{0.05 - 0.0107}{P(X = 8)} = \frac{0.0393}{0.04395} = 0.893 $$
when $X = 8$. The power is $P_{0.8}(X \ge 9) + \gamma P_{0.8}(X = 8) = 0.3758 + 0.893 \cdot 0.3020 = 0.646$.
:::

::: figure fig:hyt-randomized {fig=p2-hyt-randomized width=1}
The sizes $P(X \ge c)$ of the tests for a binomial count with $n = 10$ and $p = \frac12$, for $c = 6, \ldots, 10$. The segments between the dots are the sizes of the randomized tests that reject for $X > c$ and with probability $\gamma$ for $X = c$. The dashed line at 0.05 meets the segment between $c = 9$ and $c = 8$ at $\gamma = 0.893$.
:::

::: pitfall pit:hyt-randomization (Randomized tests in practice)
Few people would reject a null because a die came up well, and two analysts with the same data could reach opposite verdicts. In practice, report the p-value, or use the nonrandomized test with the size 0.0107 and say so. The randomized test is a device of the theory: it makes the best test exist for every $\alpha$, and its power is an upper bound for the nonrandomized tests.
:::

::: check chk:hyt-neyman-pearson
1. Let $X$ have the density $f_\theta(x) = \theta x^{\theta - 1}$ on $(0, 1)$. Find the best test of size 0.05 of $\theta = 1$ against $\theta = 2$ from one observation, and its power.
2. In @ex:hyt-np-binomial, what are the size and the power of the nonrandomized test that rejects when $X \ge 9$?
3. Why does the proof of part 2 of the lemma need $k \ge 0$?
:::
