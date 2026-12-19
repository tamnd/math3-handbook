---
title: Infinite variance and stable laws
---

All the theorems so far need finite variances. This section shows what happens without them. The sums still converge in law after a change of scale, but the scale is $n^{1/\alpha}$ instead of $\sqrt{n}$, and the limits are new laws.

## Sums of Pareto variables

::: example ex:lind-symmetric-pareto (Symmetric Pareto sums)
Let $0 < \alpha < 2$, and let $X$ have the density $\alpha / (2 \lvert x \rvert^{\alpha + 1})$ for $\lvert x \rvert \ge 1$, so that $\mathbb{P}(\lvert X \rvert > x) = x^{-\alpha}$ for $x \ge 1$. Then $\mathbb{E} X^2 = \int_1^\infty \alpha x^{1 - \alpha} \, dx = \infty$. With the seeds $40$, $41$ and $42$ for the three rows of the table, the Go program forms $S_n / n^{1/\alpha}$ for $n = 1000$, $20\,000$ times, and estimates its characteristic function $\mathbb{E} \cos(t S_n / n^{1/\alpha})$. The limit column is $e^{-c_\alpha \lvert t \rvert^\alpha}$, with the constant $c_\alpha$ of @thm:lind-stable.

| $\alpha$ | $c_\alpha$ | $t = 0.5$, simulated | limit | $t = 1$, simulated | limit |
|:---|---:|---:|---:|---:|---:|
| $0.5$ | $1.25331$ | $0.4164$ | $0.4122$ | $0.2841$ | $0.2856$ |
| $1$ | $1.57080$ | $0.4500$ | $0.4559$ | $0.2058$ | $0.2079$ |
| $1.5$ | $2.50663$ | $0.4280$ | $0.4122$ | $0.0911$ | $0.0815$ |

The first two rows agree to within the error of the simulation, which is about $0.005$. For $\alpha = 1.5$ the agreement is worse, and the proof below shows why.
:::

::: theorem thm:lind-stable (Pareto sums and stable limits)
Let $X_1, X_2, \ldots$ be independent with the law of @ex:lind-symmetric-pareto, with $0 < \alpha < 2$, and let $S_n = X_1 + \cdots + X_n$. Then $S_n / n^{1/\alpha}$ converges in law to a law with the characteristic function $e^{-c_\alpha \lvert t \rvert^\alpha}$, where
$$ c_\alpha = \alpha \int_0^\infty \frac{1 - \cos u}{u^{\alpha + 1}} \, du . $$ {#eq:lind-stable-constant}
In particular, $e^{-c \lvert t \rvert^\alpha}$ is a characteristic function for each $c > 0$ and $0 < \alpha < 2$.
:::

::: proof
The integral in @eq:lind-stable-constant is finite: near $0$, $1 - \cos u \le u^2/2$ and $u^{1 - \alpha}$ is integrable since $\alpha < 2$, and near $\infty$, $1 - \cos u \le 2$ and $u^{-\alpha - 1}$ is integrable since $\alpha > 0$. The law of $X$ is symmetric, so its characteristic function is real. For $s \ne 0$, the substitution $u = \lvert s \rvert x$ gives
$$ 1 - \varphi(s) = \int_1^\infty (1 - \cos sx) \frac{\alpha}{x^{\alpha + 1}} \, dx = \alpha \lvert s \rvert^\alpha \int_{\lvert s \rvert}^\infty \frac{1 - \cos u}{u^{\alpha + 1}} \, du . $$ {#eq:lind-pareto-chf}
Fix $t \ne 0$ and put $s = t/n^{1/\alpha}$. Then $n \lvert s \rvert^\alpha = \lvert t \rvert^\alpha$, and
$$ n (1 - \varphi(t / n^{1/\alpha})) = c_\alpha \lvert t \rvert^\alpha - \alpha \lvert t \rvert^\alpha \int_0^{\lvert s \rvert} \frac{1 - \cos u}{u^{\alpha + 1}} \, du \to c_\alpha \lvert t \rvert^\alpha , $$
since the integral over $[0, \lvert s \rvert]$ tends to $0$. By @prop:chf-sum and part 4 of @prop:chf-basic, $S_n / n^{1/\alpha}$ has the characteristic function $\varphi(t/n^{1/\alpha})^n = (1 - c_n/n)^n$ with $c_n \to c_\alpha \lvert t \rvert^\alpha$. By @lem:clt-exp-limit, this tends to $e^{-c_\alpha \lvert t \rvert^\alpha}$. The limit is continuous at $0$, so @thm:chf-levy-continuity gives the convergence in law. For the last claim, $e^{-c \lvert t \rvert^\alpha}$ is the characteristic function of $(c/c_\alpha)^{1/\alpha} W$ if $W$ is the limit.
:::

The constant has the closed form $c_\alpha = \Gamma(1 - \alpha) \cos(\pi \alpha / 2)$ for $\alpha \ne 1$, and $c_1 = \pi/2$ [@feller1971]. So $c_{1/2} = \sqrt{\pi/2}$ and $c_{3/2} = \sqrt{2\pi}$. The Go program computes @eq:lind-stable-constant with a series and Simpson's rule and checks these values.

The proof also explains the slow convergence for $\alpha = 1.5$. On $[0, \lvert s \rvert]$, $1 - \cos u \approx u^2/2$, so the integral there is about $\lvert s \rvert^{2 - \alpha}/(2(2 - \alpha))$, and
$$ n (1 - \varphi(t / n^{1/\alpha})) \approx c_\alpha \lvert t \rvert^\alpha - \frac{\alpha t^2}{2(2 - \alpha)} \, n^{1 - 2/\alpha} . $$
The correction falls like $n^{1 - 2/\alpha}$, which is $n^{-1/3}$ for $\alpha = 1.5$ and $n^{-3}$ for $\alpha = 0.5$. For $\alpha = 1.5$, $n = 1000$ and $t = 0.5$, it predicts $e^{-0.8862 + 0.0375} = 0.428$, in agreement with the simulated $0.4280$.

## Stable laws

::: definition def:lind-stable (Stable law)
Let $\mu$ be a law on $\mathbb{R}$ that is not a point mass. Then $\mu$ is a **stable law** if, for independent $X, X_1, X_2, \ldots$ with the law $\mu$ and for each $n \ge 1$, there are $a_n > 0$ and $b_n \in \mathbb{R}$ such that $X_1 + \cdots + X_n$ has the law of $a_n X + b_n$.
:::

The normal laws are stable, with $a_n = \sqrt{n}$. The law with the characteristic function $e^{-c \lvert t \rvert^\alpha}$, $0 < \alpha \le 2$, is stable with $a_n = n^{1/\alpha}$ and $b_n = 0$, since $(e^{-c \lvert t \rvert^\alpha})^n = e^{-c \lvert n^{1/\alpha} t \rvert^\alpha}$. It is called the symmetric stable law with the index $\alpha$. For $\alpha = 2$ it is a normal law, and for $\alpha = 1$ it is a Cauchy law (@prop:chf-table). One can show that $a_n = n^{1/\alpha}$ for some $\alpha \in (0, 2]$ for every stable law [@feller1971]. @fig:lind-stable shows the densities, which we compute from @prop:chf-density. Among all stable laws, only three have a density in closed form with elementary functions: the normal law, the Cauchy law, and the one-sided Lévy law with $\alpha = 1/2$.

::: figure fig:lind-stable {fig=p3-lind-stable width=1.0 panels=2}
The symmetric stable laws with the characteristic function $e^{-\lvert t \rvert^\alpha}$. (a) The densities for $\alpha = 0.5$, $1$, $1.5$ and $2$, computed with the inversion formula of @prop:chf-density. A smaller $\alpha$ gives a higher peak and heavier tails. (b) The tail $\log_{10} \mathbb{P}(X > x)$ against $\log_{10} x$ for $\alpha = 1$ and $1.5$, with the lines of the slope $-\alpha$ (dashed). The normal tail falls off the panel.
:::

::: proposition prop:lind-stable-moments (Stable laws have no variance)
Let $X$ have the characteristic function $e^{-c \lvert t \rvert^\alpha}$ with $c > 0$ and $0 < \alpha < 2$. Then $\mathbb{E} X^2 = \infty$. If $\alpha < 1$, then also $\mathbb{E} \lvert X \rvert = \infty$.
:::

::: proof
If $\mathbb{E} X^2 < \infty$, then $\mathbb{E} X = 0$ by symmetry, and @cor:chf-second-order gives $(1 - \varphi(t))/t^2 \to \mathbb{E} X^2 / 2 < \infty$ as $t \to 0$. But $1 - e^{-c \lvert t \rvert^\alpha} \ge c \lvert t \rvert^\alpha / 2$ for small $t$, and $\lvert t \rvert^{\alpha - 2} \to \infty$. If $\mathbb{E} \lvert X \rvert < \infty$, then $\lvert 1 - \varphi(t) \rvert \le \lvert t \rvert \, \mathbb{E} \lvert X \rvert$, since $\lvert e^{iu} - 1 \rvert \le \lvert u \rvert$. For $\alpha < 1$ this contradicts the same lower bound, since $\lvert t \rvert^{\alpha - 1} \to \infty$.
:::

More precisely, $\mathbb{P}(X > x)$ falls like $x^{-\alpha}$, as in panel (b), and so $\mathbb{E} \lvert X \rvert^p < \infty$ exactly when $p < \alpha$. The Cauchy law, with $\alpha = 1$, has $\mathbb{E} \lvert X \rvert = \infty$ too. So a stable law with $\alpha < 2$ is never the limit in the central limit theorem.

## A one-sided Pareto law

::: example ex:lind-one-sided-pareto (Centered Pareto sums)
Let $X \ge 1$ with $\mathbb{P}(X > x) = x^{-3/2}$ for $x \ge 1$. Then $\mathbb{E} X = 3$ and $\mathbb{E} X^2 = \infty$. The strong law gives $S_n / n \to 3$, but the sample variance does not settle. With seed $30$, the Go program finds the sample means $2.5544$, $2.9850$ and $2.9903$ for $10^3$, $10^5$ and $10^7$ values, and the sample variances $14.23$, $477.32$ and $811.45$. The right scale for $S_n - 3n$ is $n^{2/3}$. With seeds $20$, $21$ and $22$, the program forms $(S_n - 3n)/n^{2/3}$ $20\,000$ times for each $n$. The quantiles of the results are as follows.

| | $1\%$ | $25\%$ | $50\%$ | $75\%$ | $99\%$ |
|:---|---:|---:|---:|---:|---:|
| $n = 10$ | $-3.5358$ | $-2.4264$ | $-1.4990$ | $0.0658$ | $22.0582$ |
| $n = 100$ | $-4.7912$ | $-2.7366$ | $-1.4438$ | $0.4360$ | $19.9822$ |
| $n = 1000$ | $-5.4414$ | $-2.9184$ | $-1.4082$ | $0.6672$ | $19.7718$ |
| limit | $-6.2206$ | $-3.0130$ | $-1.3225$ | $0.8885$ | $21.5053$ |

The law is far from symmetric: the median is negative, and the right tail is long. The last row comes from the limit law of @exr:lind-one-sided-pareto, by numerical inversion. The quartiles move slowly toward it, at the rate $n^{-1/3}$ of the correction above. @fig:lind-pareto draws the law for $n = 1000$ and the growth of the sample variance.
:::

::: figure fig:lind-pareto {fig=p3-lind-pareto width=1.0 panels=2}
The Pareto law with $\mathbb{P}(X > x) = x^{-3/2}$. (a) A histogram of $(S_n - 3n)/n^{2/3}$ for $n = 1000$ and $20\,000$ samples, against the density of the stable limit (line). (b) The sample mean (dots) and $\log_{10}$ of the sample variance (circles) of the first $m$ values, against $\log_{10} m$. The mean settles at $3$, and the variance keeps growing.
:::

## Domains of attraction and infinitely divisible laws

A law $\mu$ is in the **domain of attraction** of a law $G$ if, for independent $X_1, X_2, \ldots$ with the law $\mu$, there are $a_n > 0$ and $b_n$ with $(X_1 + \cdots + X_n - b_n)/a_n \Rightarrow G$. By @thm:chf-clt, each law with a finite positive variance is in the domain of attraction of $N(0, 1)$. By @thm:lind-stable, the symmetric Pareto law with the index $\alpha$ is in the domain of attraction of the symmetric stable law with the index $\alpha$. Only stable laws and point masses have domains of attraction, since the limit of $(S_{kn} - b_{kn})/a_{kn}$ is also a limit of the sum of $k$ independent blocks. A law is in the domain of attraction of a stable law with the index $\alpha < 2$ when its tails are of the order $x^{-\alpha}$, in a precise sense that allows a slowly varying factor [@feller1971].

A law $\mu$ is an **infinitely divisible law** if, for each $n$, it is the law of the sum of $n$ independent variables with the same law. The normal laws, the Poisson laws and the stable laws are infinitely divisible: $e^{\lambda(e^{it} - 1)} = (e^{(\lambda/n)(e^{it} - 1)})^n$, for example. The uniform law on $[-1, 1]$ is not, since its characteristic function $\sin t / t$ has zeros, while the characteristic function of an infinitely divisible law has none. Infinitely divisible laws are exactly the limits of the row sums $X_{n,1} + \cdots + X_{n,k_n} - b_n$, where the terms of each row are independent and uniformly small in probability and $b_n$ are constants. Here the terms need not be centered, and their variances need not add up to $1$. The Poisson limit of P1, for the sum of $n$ Bernoulli variables with the parameter $\lambda/n$, is an example. Lévy and Khinchin described all of them [@gnedenkokolmogorov1954]: the characteristic function is $e^{\psi(t)}$ with
$$ \psi(t) = i b t - \frac{\sigma^2 t^2}{2} + \int_{\mathbb{R} \setminus \{0\}} \big( e^{itx} - 1 - itx \mathbf{1}\{\lvert x \rvert \le 1\} \big) \, \nu(dx) , $$ {#eq:lind-levy-khinchin}
where $b \in \mathbb{R}$, $\sigma^2 \ge 0$, and $\nu$ is a measure with $\int \min(1, x^2) \, \nu(dx) < \infty$. The normal part is $\sigma^2$, and $\nu$ describes the jumps. For the symmetric stable law with the index $\alpha < 2$, $\sigma^2 = 0$ and $\nu(dx) = c \lvert x \rvert^{-\alpha - 1} dx$, as @eq:lind-pareto-chf suggests. Chapter 12 meets the Poisson process, whose increments have Poisson laws, and Volume P4 treats the processes with infinitely divisible increments.

::: check chk:lind-stable
1. In @ex:lind-symmetric-pareto with $\alpha = 1$, what is the limit law of $S_n / n$? Does $S_n / n$ converge almost surely?
2. Show that the sum of two independent symmetric stable variables with the same index $\alpha$ and the constants $c_1$ and $c_2$ is symmetric stable with the constant $c_1 + c_2$.
3. Is the exponential law infinitely divisible? Use its characteristic function $1/(1 - it)$.
:::

## Pearson's test and Gaussian models in P2 {#sec:lind-link-p2 link=P2}

In P2, the vector $N(\mu, \Sigma)$ of @def:lind-gaussian-vector is the [[multivariate-normal-distribution|multivariate normal distribution]], and $\Sigma$ is its [[covariance-matrix|covariance matrix]]. @prop:lind-pearson is the basis of the chi-squared [[goodness-of-fit-test|goodness-of-fit test]]: one rejects the model $p$ at the level $0.05$ when $X^2$ exceeds the $95\%$ point of $\chi^2(k - 1)$, which is $11.07$ for the die. The [[delta-method|delta method]] in $\mathbb{R}^d$ combines @thm:lind-multivariate with a Taylor expansion, and the [[linear-regression-model|linear regression model]] uses Gaussian vectors and the projections of @prop:lind-pearson.
