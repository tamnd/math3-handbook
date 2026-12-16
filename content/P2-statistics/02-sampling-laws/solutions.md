---
title: Solutions
---

## Check yourself

::: answer chk:sdist-statistics
1. $\overline{X}$, $\max_i X_i - \min_i X_i$ and $\frac{\overline{X}}{S}$ are statistics. $\overline{X} - \mu$ is not, since $\mu$ is unknown.
2. $\frac{12}{\sqrt n} \le 1.5$ needs $\sqrt n \ge 8$, so $n \ge 64$.
3. His statistic is $\frac{n-1}{n}S^2$, with the mean $\frac45 \cdot 10 = 8$.
:::

::: answer chk:sdist-mvn
1. $X_1 + X_2 + X_3 \sim \mathcal{N}(0, 3)$. The pair is $B\mathbf{X}$ with the rows $(1, 1, 0)$ and $(1, -1, 0)$ of $B$, and $BB^{\mathsf T} = 2I_2$, so the pair is $\mathcal{N}_2(\mathbf{0}, 2I_2)$. Its components are uncorrelated parts of a normal vector, so they are independent (@thm:sdist-mvn-independence).
2. No. With $\mathbf{a} = (1, -1)^{\mathsf T}$, $\mathbf{a}^{\mathsf T}\Sigma\mathbf{a} = 1 - 4 + 1 = -2 < 0$, and a variance cannot be negative.
3. $\operatorname{Cov}(X_2 - bX_1, X_1) = 3 - 4b = 0$ for $b = \frac34$. The pair $(X_1, X_2 - \frac34 X_1)$ is an affine image of $\mathbf{X}$, so it is normal, and uncorrelated means independent.
:::

::: answer chk:sdist-orthogonal
1. The matrix with the rows $(0.6, 0.8)$ and $(0.8, -0.6)$ is orthogonal, so the pair is again a standard normal vector: two independent $\mathcal{N}(0, 1)$ variables.
2. $H\mathbf{x} = (8, -\sqrt2, -\frac{2}{\sqrt6}, -\frac{8}{\sqrt{12}})^{\mathsf T}$. The squares of the last three add to $2 + \frac23 + \frac{16}{3} = 8$, and $\sum_i (x_i - 4)^2 = 4 + 0 + 0 + 4 = 8$.
3. No. $Q\mathbf{X} = (-X_2, X_1)^{\mathsf T}$ has the covariance matrix with the diagonal $(4, 1)$, not $(1, 4)$.
:::

::: answer chk:sdist-chi-squared
1. $\chi^2(3)$, with the mean 3 and the variance 6.
2. The plane is a subspace of dimension 3, so $\mathbf{Z}^{\mathsf T}P\mathbf{Z} \sim \chi^2(3)$ and $\operatorname{tr} P = 3$.
3. $\chi^2_{2,0.01} = -2\ln 0.01 = 9.210$, and $1.96^2 = 3.8416$, which rounds to $3.841$ with $z_{0.025} = 1.95996$.
:::

::: answer chk:sdist-normal-sample
1. $\overline{X} \sim \mathcal{N}(50, 4)$ and $\frac{15S^2}{64} \sim \chi^2(15)$. $\mathbb{E}[S^2] = 64$ and $\operatorname{Var}(S^2) = \frac{2 \cdot 64^2}{15} \approx 546$.
2. $I - P = I - \frac1n\mathbf{1}\mathbf{1}^{\mathsf T}$, with the trace $n - 1$.
3. The exponential law: $\operatorname{Cov}(\overline{X}, S^2) = \frac{\mu_3}{n} = \frac2n > 0$ for the mean 1.
:::

::: answer chk:sdist-t
1. $\mathbb{P}(-2.228 \le T \le 2.228) = 0.95$ and $\mathbb{P}(T < -2.228) = 0.025$, by symmetry.
2. $t = \frac{3 \cdot 2.1}{2.4} = 2.625$. It is larger than $2.306$. When $\mu = 500$, a value of $|T|$ this large has a probability below 0.05.
3. $\mathbb{E}[|T|^r]$ is finite only for $r < k = 2$. So the mean exists, with $r = 1$, and $\mathbb{E}[T^2] = \infty$.
:::

::: answer chk:sdist-f
1. $F_{1,20,0.05} = 2.086^2 = 4.351$.
2. $c = \frac{1}{F_{10,5,0.05}} = \frac{1}{4.735} = 0.211$.
3. $Y = \frac{U}{U + V}$ with $\frac m2 = 2$ and $\frac n2 = 3$, so $m = 4$, $n = 6$, and $\frac{3Y}{2(1 - Y)} = \frac{U/4}{V/6} \sim F(4, 6)$.
:::

::: answer chk:sdist-large-samples
1. $X_n + Y_n \xrightarrow{d} \mathcal{N}(3, 1)$ and $Y_nX_n \xrightarrow{d} \mathcal{N}(0, 9)$.
2. With $g(y) = \sqrt y$, $g'(\mu) = \frac{1}{2\sqrt\mu}$ and $\sigma^2 = \mu$, the limit is $\mathcal{N}(0, \frac14)$. The variance does not depend on $\mu$: the root stabilizes the variance.
3. $f = 1$ at the median $\frac12$, so the asymptotic variance is $\frac14$, three times the $\frac{1}{12}$ of the mean.
:::

## Exercises

::: solution exr:sdist-die-sample
1. One die has $\mu = 3.5$ and $\sigma^2 = \frac{35}{12}$. So $\mathbb{E}[\overline{X}] = 3.5$, $\operatorname{Var}(\overline{X}) = \frac{35}{48} \approx 0.729$ and $\mathbb{E}[S^2] = \frac{35}{12} \approx 2.917$.
2. The sum of squared deviations of four numbers in $[1, 6]$ is largest with two at each end: $(1, 1, 6, 6)$ in any order, with $\overline{x} = 3.5$ and $S^2 = \frac{4 \cdot 2.5^2}{3} = \frac{25}{3}$.
3. No to both. $\overline{X}$ takes finitely many values, so it has no density. $\frac{3S^2}{\sigma^2}$ also takes finitely many values. @thm:sdist-normal-sample needs a normal sample.
:::

::: solution exr:sdist-t-table
1. $\mathbb{P}(T > 2.228) = 0.025$ and $\mathbb{P}(|T| \le 1.812) = 1 - 2 \cdot 0.05 = 0.90$.
2. $\mathbb{P}(T < -2.764) = 0.01$ and $\mathbb{P}(-1.812 < T < 2.764) = 1 - 0.05 - 0.01 = 0.94$.
3. $c = t_{10,0.025} = 2.228$.
:::

::: solution exr:sdist-f-from-t
By @prop:sdist-t-squared-f, $F_{1,15,0.05} = 2.131^2 \approx 4.54$ and $F_{1,15,0.01} = 2.947^2 \approx 8.68$. For $F \sim F(15, 1)$, $\frac1F \sim F(1, 15)$, so $c = \frac{1}{4.54} \approx 0.220$.
:::

::: solution exr:sdist-chi-squared-mgf
1. $\mathbb{E}[e^{tZ^2}] = \int \frac{1}{\sqrt{2\pi}} e^{-(1 - 2t)z^2/2} \, dz = (1 - 2t)^{-1/2}$, by the substitution $u = \sqrt{1 - 2t}\,z$.
2. The squares are independent, so the mgf of the sum is $(1 - 2t)^{-k/2}$, as in @prop:sdist-chi-squared-mgf.
3. $M'''(t) = k(k + 2)(k + 4)(1 - 2t)^{-k/2 - 3}$, so $\mathbb{E}[V^3] = k(k + 2)(k + 4)$.
:::

::: solution exr:sdist-pairs-variance
1. $\sum_{i<j} (X_i - X_j)^2 = \frac12 \sum_{i,j} (X_i - X_j)^2 = n\sum_i X_i^2 - (\sum_i X_i)^2 = n\big(\sum_i X_i^2 - n\overline{X}^2\big) = n\sum_i (X_i - \overline{X})^2$.
2. For $i \ne j$, $X_i - X_j$ has the mean 0 and the variance $2\sigma^2$, so $\mathbb{E}[(X_i - X_j)^2] = 2\sigma^2$. There are $\frac{n(n - 1)}{2}$ pairs, so $\mathbb{E}[S^2] = \frac{1}{n(n - 1)} \cdot \frac{n(n - 1)}{2} \cdot 2\sigma^2 = \sigma^2$.
:::

::: solution exr:sdist-t1-cauchy
1. $V = Z'^2 \sim \chi^2(1)$ is independent of $Z$, and $\sqrt{V/1} = |Z'|$. So $T$ is $t(1)$ by @def:sdist-t.
2. The angle $\Theta$ of the point $(Z', Z)$ is uniform on $(-\pi, \pi]$. Since $\tan$ has the period $\pi$, $\tan\Theta$ has the law of $\tan\Theta'$ with $\Theta'$ uniform on $(-\frac\pi2, \frac\pi2)$, which is the Cauchy law.
3. $\frac{Z}{Z'} = \frac{\varepsilon Z}{|Z'|}$ with $\varepsilon$ the sign of $Z'$. The sign $\varepsilon$ is independent of $|Z'|$ and of $Z$, so $\varepsilon Z$ is standard normal and independent of $|Z'|$. So $\frac{Z}{Z'}$ has the law of $\frac{Z}{|Z'|}$.
:::

::: solution exr:sdist-t-squared-density
For $y > 0$, $\mathbb{P}(T^2 \le y) = 2\int_0^{\sqrt y} f_k$, by symmetry. Its derivative is $2f_k(\sqrt y)\frac{1}{2\sqrt y}$. With $\mathrm{B}(\frac12, \frac k2) = \frac{\sqrt\pi \, \Gamma(k/2)}{\Gamma((k+1)/2)}$, @eq:sdist-f-density for $m = 1$, $n = k$ is
$$ f_{1,k}(y) = \frac{\Gamma(\frac{k+1}{2})}{\sqrt{k\pi}\,\Gamma(\frac k2)} y^{-1/2}\Big(1 + \frac yk\Big)^{-(k+1)/2} = \frac{f_k(\sqrt y)}{\sqrt y} . $$
:::

::: solution exr:sdist-helmert-three
1. The rows are $\frac{1}{\sqrt3}(1, 1, 1)$, $\frac{1}{\sqrt2}(1, -1, 0)$ and $\frac{1}{\sqrt6}(1, 1, -2)$. Each has the length 1, and the products of different rows are $0$.
2. $\mathbf{y} = (7\sqrt3, -\frac{3}{\sqrt2}, -\frac{9}{\sqrt6})^{\mathsf T}$. Then $y_2^2 + y_3^2 = 4.5 + 13.5 = 18$, and $\sum_i (x_i - 7)^2 = 9 + 0 + 9 = 18$.
3. $Y_1, Y_2, Y_3$ are independent, $Y_1 \sim \mathcal{N}(\sqrt3\,\mu, \sigma^2)$ and $Y_2, Y_3 \sim \mathcal{N}(0, \sigma^2)$.
:::

::: solution exr:sdist-delta-log
1. Here $\sigma = \mu$, $g = \ln$ and $g'(\mu) = \frac1\mu$, so the limit variance is $\frac{\mu^2}{\mu^2} = 1$.
2. For the Poisson law, $\sigma^2 = \mu$, and $\ln$ gives the variance $\frac{\mu}{\mu^2} = \frac1\mu$. The root $g(y) = \sqrt y$ gives $\frac{\mu}{4\mu} = \frac14$, which does not depend on $\mu$.
:::

::: hint exr:sdist-normal-sample-helmert
By @prop:sdist-orthogonal-invariance, $Y_1, \ldots, Y_n$ are independent with the variance $\sigma^2$, and $Y_2, \ldots, Y_n$ have the mean 0. Then $\overline{X} = \frac{Y_1}{\sqrt n}$, and by @eq:sdist-helmert-split $(n - 1)S^2 = Y_2^2 + \cdots + Y_n^2$.
:::

::: hint exr:sdist-slutsky-quotient
1. For $\varepsilon > 0$ choose $\delta$ with $|h(y) - h(c)| < \varepsilon$ when $|y - c| < \delta$.
2. Use $h(y) = \frac1y$, continuous at $c \ne 0$.
3. $\mathbb{P}(|Y_n - c| > \varepsilon) \le \mathbb{P}(Y_n \le c - \varepsilon) + 1 - \mathbb{P}(Y_n \le c + \frac\varepsilon2)$, and $c \pm \varepsilon$, $c + \frac\varepsilon2$ are points of continuity of the distribution function of the constant $c$.
:::

::: hint exr:sdist-t-density-conditional
The integrand is $\frac{1}{\sqrt{2\pi k}} \frac{1}{2^{k/2}\Gamma(k/2)} v^{(k+1)/2 - 1} e^{-v(1 + t^2/k)/2}$. It is the joint density of $(T, W)$ from the proof of @prop:sdist-t-density, written as the conditional density of $T$ times the density of $V$.
:::

::: hint exr:sdist-var-s2
1. $\operatorname{Var}(\chi^2(n - 1)) = 2(n - 1)$.
2. Take $\mu = 0$ and use $(n - 1)S^2 = \sum_j X_j^2 - n\overline{X}^2$. Then $\mathbb{E}[\overline{X}\sum_j X_j^2] = \mu_3$ and $\mathbb{E}[\overline{X}^3] = \frac{\mu_3}{n^2}$.
3. With $\mu = 0$, expand $\mathbb{E}[(\sum_j X_j^2 - n\overline{X}^2)^2]$; only the products in which each index appears at least twice have a nonzero mean.
:::

::: hint exr:sdist-median
The median of a symmetric law is $m$, and the variance of the limit is $\frac{1}{4f(m)^2}$.

1. Mean $\sigma^2$, median $\frac\pi2\sigma^2$.
2. Mean 2, median 1: the median is better.
3. The mean has no limit law of this form, since $\overline{X}$ is again Cauchy. The median has $\frac{\pi^2}{4} \approx 2.47$.
4. Mean $3$, median $\frac{3\pi^2}{16} \approx 1.85$, from $f_3(0) = \frac{2}{\pi\sqrt3}$.
:::

::: hint exr:sdist-student-z
1. $s^2 = \frac{n-1}{n}S^2$. Change the variable in @eq:sdist-t-density with $k = n - 1$ and $t = \sqrt{n - 1}\,z$.
2. With $V = \frac{ns^2}{\sigma^2} \sim \chi^2(n - 1)$, $\mathbb{E}[V^j] = k(k + 2)\cdots(k + 2j - 2)$ with $k = n - 1$, the moments of $\operatorname{Gamma}(\frac k2, \frac12)$.
3. For $n = 4$, $|z| > 1$ means $|t| > \sqrt3$ for $t(3)$, with the probability $2\,\mathrm{TSF}(\sqrt3, 3) \approx 0.182$. Among 750 samples, expect about 136, with a standard deviation near 11.
:::

::: hint exr:sdist-fisher-geometry
1. $\overline{X} - \mu = \frac{\lVert \mathbf{D} \rVert\cos\theta}{\sqrt n}$, and the vector of deviations has the length $\lVert \mathbf{D} \rVert\sin\theta = \sqrt{n - 1}\,S$.
2. The density of $\theta$ is $c_n\sin^{n-2}\theta$ on $(0, \pi)$.
3. $\frac{dt}{d\theta} = -\frac{\sqrt{n - 1}}{\sin^2\theta}$ and $\sin^2\theta = \frac{1}{1 + t^2/(n - 1)}$, so the density of $t$ is proportional to $\sin^n\theta = (1 + \frac{t^2}{n - 1})^{-n/2}$.
:::

::: solution exr:sdist-tables-compute
The package gives, among others, $t_{10,0.025} = 2.228$, $t_{60,0.025} = 2.000$, $t_{120,0.025} = 1.980$; $\chi^2_{1,0.05} = 3.841$, $\chi^2_{2,0.05} = 5.991 = -2\ln 0.05$, $\chi^2_{4,0.95} = 0.711$; $F_{3,20,0.05} = 3.098$, $F_{m,10,0.05} = 4.965, 4.103, 3.708, 3.326, 2.978$ for $m = 1, 2, 3, 5, 10$, and $F_{1,10,0.05} = 4.965 = 2.2281^2$. For part 4, $t_{k,0.025} < 1.965$ first for $k = 473$, where it is $1.96499$. The difference $t_{k,0.025} - z_{0.025}$ is close to $\frac{2.37}{k}$, so a rule that stops the table at 30 is accurate to about $0.08$ there.
:::
