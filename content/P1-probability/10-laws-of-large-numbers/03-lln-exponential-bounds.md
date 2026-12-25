---
title: Chernoff bounds and Hoeffding's inequality
---

Toss a fair coin 100 times. How probable are 60 heads or more? Chebyshev's inequality gives the bound $\frac{25}{100} = 0.25$, since $|S_{100} - 50| \ge 10$ and $\operatorname{Var}(S_{100}) = 25$. The exact value is $0.028$. For 1000 tosses and 600 heads or more, Chebyshev gives $0.025$, and the exact value is about $1.4 \cdot 10^{-10}$. The bound is weak, and it becomes worse as $n$ grows: it decreases like $\frac1n$, and the true probability decreases exponentially. This section gives bounds of the right exponential kind.

## The method of Chernoff

Markov's inequality applied to $X$ gives a weak bound, applied to $(X - \mu)^2$ it gives Chebyshev's bound, and applied to a higher power it gives a better bound for large deviations. The best choice is an exponential. For each $t > 0$ the map $x \mapsto e^{tx}$ is increasing, so $\{X \ge a\} = \{e^{tX} \ge e^{ta}\}$.

::: theorem thm:chernoff-bound (Chernoff's bound)
Let $X$ be a random variable, let $a \in \mathbb{R}$, and let $M(t) = \mathbb{E}[e^{tX}]$ be its moment generating function (@def:mgf). For each $t \ge 0$ with $M(t) < \infty$,
$$ \mathbb{P}(X \ge a) \le e^{-ta} M(t) , \qquad \text{so} \qquad \mathbb{P}(X \ge a) \le \inf_{t \ge 0} e^{-ta} M(t) . $$
Let $S_n$ be the sum of $n$ i.i.d. copies of $X$. Then
$$ \mathbb{P}(S_n \ge na) \le \Big( \inf_{t \ge 0} e^{-ta} M(t) \Big)^n . $$
:::

::: proof
For $t = 0$ the bound is $1$. For $t > 0$, apply Markov's inequality (@thm:markov-inequality) to the variable $e^{tX} > 0$ and the number $e^{ta}$:
$$ \mathbb{P}(X \ge a) = \mathbb{P}(e^{tX} \ge e^{ta}) \le \frac{\mathbb{E}[e^{tX}]}{e^{ta}} = e^{-ta} M(t) . $$
The left side does not depend on $t$, so it is at most the infimum over $t$. For the sum, the moment generating function of $S_n$ is $M(t)^n$ (@thm:mgf-sum-independent). So $\mathbb{P}(S_n \ge na) \le e^{-tna} M(t)^n = (e^{-ta} M(t))^n$ for each $t \ge 0$, and we take the infimum inside the power.
:::

::: lean thm:chernoff-bound
:::

The bound for $S_n$ has the form $e^{-n I(a)}$, where $I(a) = -\ln \inf_{t \ge 0} e^{-ta} M(t)$. When $a > \mathbb{E}[X]$ and $M$ is finite near 0, one can show that $I(a) > 0$, so the bound decreases exponentially in $n$.

::: example ex:lln-chernoff-coin (Chernoff's bound for coin tossing)
Let $X$ be a Bernoulli variable with $\mathbb{P}(X = 1) = p$, so $M(t) = 1 - p + p e^t$, and let $p < a < 1$. We minimize $g(t) = -ta + \ln(1 - p + pe^t)$. The derivative
$$ g'(t) = -a + \frac{pe^t}{1 - p + pe^t} $$
is 0 when $pe^t (1 - a) = a(1 - p)$, at $e^t = \frac{a(1-p)}{p(1-a)}$, which is larger than 1 since $a > p$. There $1 - p + pe^t = \frac{1-p}{1-a}$, and
$$ e^{-ta} M(t) = \Big(\frac{p}{a}\Big)^{a} \Big(\frac{1-p}{1-a}\Big)^{1-a} = e^{-D(a \,\|\, p)}, \qquad D(a \,\|\, p) = a \ln \frac{a}{p} + (1 - a) \ln \frac{1-a}{1-p} . $$
So the number $S_n$ of successes in $n$ trials has $\mathbb{P}(S_n \ge na) \le e^{-n D(a \,\|\, p)}$. For a fair coin and $a = 0.6$, $D(0.6 \,\|\, 0.5) = 0.6 \ln 1.2 + 0.4 \ln 0.8 \approx 0.0201$. So $\mathbb{P}(S_{100} \ge 60) \le e^{-2.01} \approx 0.13$, and $\mathbb{P}(S_{1000} \ge 600) \le e^{-20.1} \approx 1.8 \cdot 10^{-9}$.
:::

The number $D(a \,\|\, p)$ is the relative entropy of the coin with the head probability $a$ with respect to the coin with $p$. It reappears in statistics and in information theory. @fig:lln-chernoff compares the bounds with the exact tail. On a log scale the exact tail and Chernoff's bound are nearly parallel lines: they decrease at the same exponential rate, and the bound is off only by a factor that grows like $\sqrt n$.

::: figure fig:lln-chernoff {fig=p1-chebyshev-vs-chernoff width=1}
The probability $\mathbb{P}(S_n \ge 0.6\,n)$ for $n$ tosses of a fair coin, on a log scale, against $n$ from 10 to 1000. The exact value (accent dots), Chernoff's bound $e^{-n D(0.6 \| 0.5)}$ (solid), Hoeffding's bound $e^{-0.02\,n}$ (dashed) and Chebyshev's bound $\frac{25}{n}$ (grey). The first three fall at nearly the same exponential rate, and the two bounds nearly coincide. Chebyshev's bound falls like $\frac1n$.
:::

## Hoeffding's inequality

Chernoff's bound needs the moment generating function, and the infimum is often hard to compute. For bounded variables there is a simple bound that holds for all laws at once. It rests on a lemma about one bounded variable.

::: lemma lem:lln-hoeffding-lemma (Hoeffding's lemma)
Let $X$ be a random variable with $a \le X \le b$ and $\mathbb{E}[X] = 0$. Then for each $t \in \mathbb{R}$,
$$ \mathbb{E}[e^{tX}] \le e^{t^2 (b - a)^2 / 8} . $$
:::

::: proof
If $a = b$, then $X = 0$ and both sides are 1. Let $a < b$. Since $\mathbb{E}[X] = 0$, we have $a \le 0 \le b$. The function $x \mapsto e^{tx}$ is convex, so on $[a, b]$ it lies below its chord:
$$ e^{tx} \le \frac{b - x}{b - a} e^{ta} + \frac{x - a}{b - a} e^{tb} \qquad (a \le x \le b) . $$
Put $x = X$ and take expectations. With $\mathbb{E}[X] = 0$ and $p = \frac{-a}{b - a} \in [0, 1]$, this gives
$$ \mathbb{E}[e^{tX}] \le (1 - p) e^{ta} + p e^{tb} = e^{ta} (1 - p + p e^{t(b - a)}) . $$
Let $h = t(b - a)$. Then $ta = -ph$, and the right side is $e^{L(h)}$ with $L(h) = -ph + \ln(1 - p + pe^h)$. We have $L(0) = 0$ and
$$ L'(h) = -p + q(h), \qquad L''(h) = q(h)\big(1 - q(h)\big), \qquad \text{where } q(h) = \frac{pe^h}{1 - p + pe^h} \in [0, 1] . $$
So $L'(0) = 0$, and $L''(h) \le \frac14$, since $q(1 - q) \le \frac14$ for each $q \in [0, 1]$. By Taylor's theorem with the Lagrange remainder (@thm:taylor-lagrange), $L(h) = L(0) + L'(0) h + \frac12 L''(\xi) h^2 \le \frac{h^2}{8}$ for some $\xi$ between 0 and $h$. Hence $\mathbb{E}[e^{tX}] \le e^{h^2/8} = e^{t^2 (b-a)^2/8}$.
:::

::: lean lem:lln-hoeffding-lemma
:::

::: theorem thm:hoeffding (Hoeffding's inequality)
Let $X_1, \ldots, X_n$ be independent random variables with $a_i \le X_i \le b_i$, and let $S_n = X_1 + \cdots + X_n$. Then for each $s > 0$,
$$ \mathbb{P}\big(S_n - \mathbb{E}[S_n] \ge s\big) \le \exp\Big( -\frac{2 s^2}{\sum_{i=1}^n (b_i - a_i)^2} \Big) , $$
and the same bound holds for $\mathbb{P}(S_n - \mathbb{E}[S_n] \le -s)$. In particular, if the $X_i$ are i.i.d. with values in $[a, b]$ and the mean $\mu$, then for each $\varepsilon > 0$,
$$ \mathbb{P}\big(|\overline{X}_n - \mu| \ge \varepsilon\big) \le 2 \exp\Big( -\frac{2 n \varepsilon^2}{(b - a)^2} \Big) . $$
:::

::: proof
Let $Y_i = X_i - \mathbb{E}[X_i]$. Then $\mathbb{E}[Y_i] = 0$, and $Y_i$ lies in an interval of the length $b_i - a_i$. The $Y_i$ are independent, so by @thm:expectation-product-independent and @lem:lln-hoeffding-lemma, for $t > 0$,
$$ \mathbb{E}\big[e^{t(S_n - \mathbb{E}[S_n])}\big] = \prod_{i=1}^n \mathbb{E}[e^{tY_i}] \le \exp\Big( \frac{t^2}{8} \sum_{i=1}^n (b_i - a_i)^2 \Big) . $$
Write $c = \sum_i (b_i - a_i)^2$. As in the proof of @thm:chernoff-bound,
$$ \mathbb{P}\big(S_n - \mathbb{E}[S_n] \ge s\big) \le e^{-ts} \, e^{t^2 c / 8} . $$
The exponent $-ts + \frac{t^2 c}{8}$ is smallest at $t = \frac{4s}{c}$, where it equals $-\frac{2s^2}{c}$. For the lower tail, apply this to the variables $-X_i$. For the mean, take $s = n\varepsilon$ and $c = n(b-a)^2$, and add the bounds of the two tails.
:::

::: lean thm:hoeffding
:::

For a fair coin, $a = 0$, $b = 1$ and $\varepsilon = 0.1$ give $\mathbb{P}(S_n \ge 0.6\,n) \le e^{-0.02\,n}$. This is the dashed line of @fig:lln-chernoff, a little above Chernoff's bound, with the same kind of decay.

## Error bars for a mean

Hoeffding's inequality turns into an error bar. Let the $X_i$ be i.i.d. with values in $[a, b]$. Set the right side of @thm:hoeffding equal to a risk $\delta$, and solve for $\varepsilon$:
$$ \varepsilon_n = (b - a) \sqrt{\frac{\ln(2/\delta)}{2n}} . $$
Then $\mathbb{P}(|\overline{X}_n - \mu| < \varepsilon_n) \ge 1 - \delta$. The interval $(\overline{X}_n - \varepsilon_n, \overline{X}_n + \varepsilon_n)$ is computed from the data, and it contains the unknown mean $\mu$ with a probability at least $1 - \delta$. It is a confidence interval, a notion that Chapter 11 and P2 Statistics develop. @fig:lln-hoeffding-band shows such intervals along one run.

::: figure fig:lln-hoeffding-band {fig=p1-hoeffding-band width=1}
One run of $n$ trials with the success probability $0.3$, for $n$ up to 2000. The accent curve is the fraction of successes $\overline{X}_n$. The tinted band is $\overline{X}_n \pm \varepsilon_n$ from Hoeffding's inequality with $\delta = 0.05$. The dashed grey curves are the wider band from Chebyshev's inequality with the same risk. The horizontal line is the true mean $0.3$.
:::

Compare the two bounds for the same risk. Chebyshev's inequality with $\sigma^2 \le \frac{(b-a)^2}{4}$ gives the half width $\frac{b-a}{2\sqrt{n\delta}}$. For $\delta = 0.05$ the factor of $\frac{b-a}{\sqrt n}$ is $2.24$ for Chebyshev and $1.36$ for Hoeffding. For $\delta = 0.001$ it is $15.8$ for Chebyshev and $1.95$ for Hoeffding. Small risks cost little with Hoeffding, because the risk enters through $\sqrt{\ln(2/\delta)}$, not through $\frac{1}{\sqrt\delta}$.

::: example ex:lln-poll-hoeffding (The poll again)
For the poll of @ex:lln-poll, each answer lies in $[0, 1]$. Hoeffding's inequality with $\varepsilon = 0.03$ and $\delta = 0.05$ asks for
$$ 2 e^{-2n \cdot 0.03^2} \le 0.05 , \qquad n \ge \frac{\ln 40}{2 \cdot 0.0009} \approx 2049.4 , $$
so 2050 people are enough, against 5556 from Chebyshev. The central limit theorem of Chapter 11 brings this down to about 1068.
:::

::: pitfall pit:lln-fixed-n (One interval, one n)
The guarantee "the interval contains $\mu$ with a probability at least $1 - \delta$" holds for one $n$ fixed in advance. If you watch the interval at each $n$ and stop at the first $n$ where you like the result, the guarantee is lost. Over many $n$, the interval misses $\mu$ at some time with a probability much larger than $\delta$. Also check the conditions: Hoeffding's inequality needs bounded variables with known bounds, and Chernoff's bound needs a finite moment generating function.
:::

::: check chk:lln-exponential-bounds
1. Use Hoeffding's inequality to bound the probability that 1000 tosses of a fair coin give at most 450 heads.
2. Why does the proof of @thm:chernoff-bound need $t \ge 0$? What does the same argument give with $t < 0$?
3. A Monte Carlo program averages $n$ values in $[0, 1]$. How large must $n$ be for an error bar of $\pm 0.001$ with the risk $10^{-6}$, by Hoeffding's inequality?
:::
