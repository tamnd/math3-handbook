---
title: Solutions
---

## Check yourself

::: answer chk:desc-samples
1. Only roughly. The pupils were not drawn at random: they have the same age and go to the same school. If we take $F$ as the law of the heights of pupils of that age in the region, the model is a fair first guess. Its error bars will be too short if the class differs from the region.
2. No. Without replacement the same card cannot come twice, so the draws are dependent. Each single draw still has the same law, uniform on the 52 cards. With replacement the 5 values are an i.i.d. sample from this law.
3. It is the mean of the indicators $\mathbf{1}\{X_i = 0\}$, which is $F_{200}(0)$. Its value is $\frac{109}{200} = 0.545$.
:::

::: answer chk:desc-summaries
1. The sum is 53, so the mean is $\frac{53}{7} \approx 7.571$. The median is the fourth value, 4. For $\alpha = 0.2$, $g = \lfloor 1.4 \rfloor = 1$, so we remove 2 and 30 and get $\frac{3 + 3 + 4 + 5 + 6}{5} = 4.2$.
2. The squared deviations from 7.571 add up to 597.71, so $s^2 = \frac{597.71}{6} \approx 99.62$. The distances from the median 4 are 2, 1, 1, 0, 1, 2, 26, with the median 1. So the MAD is 1.
3. Every value $x_i + b$ moves by $b$, and the order does not change. So the sorted values, the median and every trimmed part move by $b$, and so do their means. The deviations $x_i - \bar{x}$ and $x_i - m$ do not change, so $s^2$ and the MAD do not change.
:::

::: answer chk:desc-order
1. $\mathbb{P}(X_{(3)} \le \frac12) = (\frac12)^3 = \frac18$. The event $X_{(2)} \le \frac12$ means that at least two of the three values are at most $\frac12$, so its probability is $\frac38 + \frac18 = \frac12$.
2. The sorted data are 1, 2, 3, 4, 5. By the definition, $\lceil 5 \cdot 0.2 \rceil = 1$ gives 1, and $\lceil 4.5 \rceil = 5$ gives 5. By the linear rule, $h = 4 \cdot 0.2 = 0.8$ gives 1.8, and $h = 3.6$ gives 4.6.
3. The five numbers are 2, 3, 4, 6, 30. The interquartile range is 3, so the fences are $3 - 4.5 = -1.5$ and $6 + 4.5 = 10.5$. Only 30 lies outside.
:::

::: answer chk:desc-ecdf
1. $F_5(0) = 0$, $F_5(1) = \frac25$, $F_5(3.5) = \frac35$ and $F_5(5) = 1$.
2. $400 F_{400}(2)$ is binomial with the parameters 400 and 0.3. So $F_{400}(2)$ has the mean 0.3 and the standard deviation $\sqrt{0.3 \cdot 0.7 / 400} \approx 0.0229$.
3. The indicators $\mathbf{1}\{X_i > x\}$ are i.i.d. with the mean $1 - F(x)$, so the strong law applies to them. Or: $1 - F_n(x) \to 1 - F(x)$ follows from @thm:desc-ecdf-pointwise.
:::

::: answer chk:desc-glivenko
1. $\ln \frac{2}{0.1} = \ln 20 \approx 2.996$. For $n = 50$ the half width is $\sqrt{2.996 / 100} \approx 0.173$, and for $n = 5000$ it is $0.0173$.
2. We need $\frac{\ln 200}{2n} \le 0.0025$, that is, $n \ge 1060$.
3. $F$ may jump at $t_j$. For $x$ between $t_{j-1}$ and $t_j$ the proof bounds $F_n(x)$ by $F_n(t_j^-)$, and $F_n(t_j)$ can be larger by a whole jump. The values at the grid points cannot see this.
:::

::: answer chk:desc-density
1. The height is $\frac{40}{500 \cdot 0.2} = 0.4$.
2. $\min(2, \frac{2.7}{1.34}) = 2$, so $h = 0.9 \cdot 2 \cdot 1000^{-1/5} \approx 0.452$.
3. Each bump is a normal density with the area 1, multiplied by $\frac{1}{10}$. Ten bumps of the area $\frac{1}{10}$ add up to the area 1.
:::

::: answer chk:desc-qq
1. The intercept estimates the mean, and the slope estimates the standard deviation. So the mean is about 3 and the standard deviation is about 2.
2. The squares are at least 0 and have a long right tail. The points start flat on the left and bend up on the right, a convex curve.
3. The positions are 0.125, 0.375, 0.625, 0.875. The normal quantiles are $-1.150$, $-0.319$, $0.319$, $1.150$.
:::

::: answer chk:desc-bivariate
1. $\bar{x} = \bar{y} = 2.5$. The products of the deviations are $0.75$ each, so $s_{xy} = \frac{3}{3} = 1$. Both variances are $\frac53$, so $r = \frac{1}{5/3} = 0.6$.
2. $s_{xy}$ is multiplied by $b$, and $s_y$ by $\lvert b \rvert$. So $r$ changes sign and keeps its size.
3. Expand the square: $\bigl( (x_i - \bar{x}) - (y_i - \bar{y}) \bigr)^2 = (x_i - \bar{x})^2 + (y_i - \bar{y})^2 - 2 (x_i - \bar{x})(y_i - \bar{y})$. Add over $i$ and divide by $n - 1$.
:::

## Exercises

::: solution exr:desc-apples
The sorted weights are 148, 149, 152, 155, 158, 160, 163, 171. The sum is 1256, so the mean is 157 g. The median is $\frac{155 + 158}{2} = 156.5$ g.

The deviations from 157 are $-9, -8, -5, -2, 1, 3, 6, 14$, and their squares add up to 416. So $s^2 = \frac{416}{7} \approx 59.43$ g² and $s \approx 7.71$ g.

The lower half 148, 149, 152, 155 has the median $Q_1 = 150.5$ g. The upper half 158, 160, 163, 171 has the median $Q_3 = 161.5$ g. The interquartile range is 11 g.
:::

::: solution exr:desc-sleep-box
The sleep differences have the five numbers 0.0, 1.0, 1.3, 1.8, 4.6. The interquartile range is 0.8, so the fences are $1.0 - 1.2 = -0.2$ and $1.8 + 1.2 = 3.0$. The lower whisker ends at 0.0 and the upper one at 2.4. The value 4.6 is drawn as a single point.

The first column, sorted, is $-1.6, -1.2, -0.2, -0.1, 0.0, 0.7, 0.8, 2.0, 3.4, 3.7$. Its five numbers are $-1.6$, $-0.2$, 0.35, 2.0, 3.7. The interquartile range is 2.2, so the fences are $-3.5$ and 5.3, and no value lies outside. The whiskers end at $-1.6$ and 3.7.

The box of the column is almost three times as wide as the box of the differences. The patients differ much from each other, and the difference removes this part of the spread.
:::

::: solution exr:desc-horse-ecdf
There are 109 zeros, 174 values at most 1, 196 at most 2 and 199 at most 3. So $F_{200}(0) = 0.545$, $F_{200}(1.5) = 0.87$ and $F_{200}(3) = 0.995$.

The quantile of order $p$ is $x_{(\lceil 200p \rceil)}$. For $p = 0.5$ it is $x_{(100)} = 0$, since there are 109 zeros. For $p = 0.9$ it is $x_{(180)} = 2$, since $174 < 180 \le 196$. For $p = 0.99$ it is $x_{(198)} = 3$, since $196 < 198 \le 199$.
:::

::: solution exr:desc-median-pairs
1. By the triangle inequality, $\lvert a - c \rvert + \lvert c - b \rvert \ge \lvert a - b \rvert = b - a$. If $a \le c \le b$, the left side is $(c - a) + (b - c) = b - a$. If $c < a$, it is $(a - c) + (b - c) = b - a + 2(a - c) > b - a$, and the case $c > b$ is the same.
2. Let $m = \lfloor \frac{n}{2} \rfloor$. For each $k \le m$, part 1 gives $\lvert x_{(k)} - c \rvert + \lvert x_{(n+1-k)} - c \rvert \ge x_{(n+1-k)} - x_{(k)}$. If $n$ is odd, the middle term $\lvert x_{(m+1)} - c \rvert$ is at least 0. Add these:
$$ \sum_i \lvert x_i - c \rvert \ge \sum_{k=1}^{m} \bigl( x_{(n+1-k)} - x_{(k)} \bigr) . $$
The right side does not depend on $c$. Equality holds if and only if $c$ lies in every interval $[x_{(k)}, x_{(n+1-k)}]$ and, for $n$ odd, $c = x_{(m+1)}$. These intervals are nested, so equality needs $c$ in the smallest one. For $n$ odd the least value is reached only at the median $x_{(m+1)}$. For $n$ even it is reached at every point of $[x_{(m)}, x_{(m+1)}]$.
:::

::: solution exr:desc-maximum
1. By @prop:desc-order-statistic-cdf with $k = n$, $\mathbb{P}(X_{(n)} \le x) = F(x)^n = (1 - e^{-x})^n$ for $x \ge 0$. For $n = 5$ the median solves $(1 - e^{-x})^5 = \frac12$, so $x = -\ln(1 - 2^{-1/5}) \approx 2.04$.
2. $\mathbb{P}(X_{(1)} > x) = \mathbb{P}(\text{all } X_i > x) = (e^{-x})^n = e^{-nx}$ for $x \ge 0$. This is the tail of a waiting time with the rate $n$.
3. Fix $x$. For $n > e^{-x}$ the point $x + \ln n$ is positive, and
$$ \mathbb{P}(X_{(n)} - \ln n \le x) = \bigl( 1 - e^{-x - \ln n} \bigr)^n = \Bigl( 1 - \frac{e^{-x}}{n} \Bigr)^n \to \exp(-e^{-x}) . $$
The maximum grows like $\ln n$, and its spread around $\ln n$ does not shrink.
:::

::: solution exr:desc-ecdf-covariance
1. Write $A_i = \mathbf{1}\{X_i \le x\}$ and $B_i = \mathbf{1}\{X_i \le y\}$. For $i \ne j$ the pairs are independent, so $\operatorname{Cov}(A_i, B_j) = 0$. Since $x \le y$, $A_i B_i = A_i$, so $\operatorname{Cov}(A_i, B_i) = F(x) - F(x) F(y)$. Then
$$ \operatorname{Cov}(F_n(x), F_n(y)) = \frac{1}{n^2} \sum_{i, j} \operatorname{Cov}(A_i, B_j) = \frac{F(x) (1 - F(y))}{n} . $$
2. The variances are $\frac{F(x)(1 - F(x))}{n}$ and $\frac{F(y)(1 - F(y))}{n}$, both $\frac{0.16}{n}$. The covariance is $\frac{0.04}{n}$, so the correlation is $\frac{0.04}{0.16} = 0.25$.
3. When $y$ is close to $x$, $F_n(x)$ and $F_n(y)$ count almost the same values. If the sample has too many values below $x$, it also has too many below $y$. The errors of $F_n$ come in long waves, and not as independent noise at each point.
:::

::: solution exr:desc-variance-of-s2
1. Let $A = \sum_i X_i^2$. Then $A^2 = \sum_i X_i^4 + \sum_{i \ne j} X_i^2 X_j^2$. The first sum has the mean $n \mu_4$. The second has $n(n-1)$ terms with the mean $\sigma^4$ each, by independence.
2. Expand $(\sum_i X_i)^4$. A term with an index that appears once has the mean 0. What remains is $n$ terms $X_i^4$ and $3n(n-1)$ terms $X_i^2 X_j^2$ with $i \ne j$. So
$$ \mathbb{E}[\overline{X}_n^4] = \frac{n \mu_4 + 3n(n-1)\sigma^4}{n^4} . $$
In the same way, $\mathbb{E}[(\sum_i X_i)^2 \sum_j X_j^2] = n \mu_4 + n(n-1) \sigma^4$, so $\mathbb{E}[\overline{X}_n^2 A] = \frac{\mu_4 + (n-1) \sigma^4}{n}$.
3. Let $Q = (n-1) S_n^2 = A - n \overline{X}_n^2$. Then
$$ \mathbb{E}[Q^2] = \mathbb{E}[A^2] - 2n \, \mathbb{E}[\overline{X}_n^2 A] + n^2 \, \mathbb{E}[\overline{X}_n^4] = \frac{(n-1)^2}{n} \mu_4 + \frac{(n-1)(n^2 - 2n + 3)}{n} \sigma^4 . $$
Subtract $(\mathbb{E}Q)^2 = (n-1)^2 \sigma^4$ and divide by $(n-1)^2$:
$$ \operatorname{Var}(S_n^2) = \frac{\mu_4}{n} + \frac{(n^2 - 2n + 3) - n(n-1)}{n(n-1)} \sigma^4 = \frac1n \Bigl( \mu_4 - \frac{n-3}{n-1} \sigma^4 \Bigr) . $$
For a normal sample $\mu_4 = 3\sigma^4$, and the bracket is $\frac{3(n-1) - (n-3)}{n-1} \sigma^4 = \frac{2n}{n-1} \sigma^4$. So $\operatorname{Var}(S_n^2) = \frac{2\sigma^4}{n-1}$.
:::

::: solution exr:desc-reaction-times
1. The sum is 3960, so the mean is 396 ms. The sorted values are 198, 205, 208, 212, 219, 222, 225, 231, 240, 2000, so the median is 220.5 ms. For $\alpha = 0.1$ we remove 198 and 2000 and get 220.25 ms. For $\alpha = 0.2$ we also remove 205 and 240 and get 219.5 ms.
2. $s \approx 563.7$ ms. The distances from 220.5 have the median 11.5, so $1.4826 \cdot \operatorname{MAD} \approx 17.0$ ms.
3. Without 2000, the mean is 217.8 ms, the median 219 ms, the trimmed mean at $\alpha = 0.1$ is 217.8 ms ($g = 0$), and at $\alpha = 0.2$ it is 217.4 ms. Also $s \approx 13.3$ ms and $1.4826 \cdot \operatorname{MAD} \approx 16.3$ ms, since the MAD is 11. The median, the trimmed means and the MAD moved by at most 3 ms. The mean moved by 178 ms, and $s$ fell to about a fortieth.
:::

::: solution exr:desc-kde-moments
1. Given $X^* = x_i$, the variable $x_i + hZ$ has the density $\frac1h K(\frac{x - x_i}{h})$. Each $i$ has the probability $\frac1n$, so the density of $X^* + hZ$ is the average of these, which is $\hat{f}_h$.
2. $\mathbb{E}[X^* + hZ] = \bar{x} + 0$. By independence, $\operatorname{Var}(X^* + hZ) = \operatorname{Var}(X^*) + h^2$. The variance of a value picked at random from the data is $\frac1n \sum_i (x_i - \bar{x})^2 = \hat{\sigma}_n^2$.
:::

::: solution exr:desc-welford-run
1. With the seed of `TestLargeMeanRandom`, `TwoPass` and `Welford` agree with the reference to about eight digits, near 0.996. `OnePass` gives a value in the tens of thousands, with no correct digit.
2. The sum of squares is about $10^5 \cdot 10^{18} = 10^{23}$. Each addition rounds to a multiple of $2^{24} \approx 1.7 \cdot 10^7$, so it can make an error of about $8 \cdot 10^6$. After $10^5$ additions the errors add up to about $10^9$ or more. The true value of the difference $\sum_i x_i^2 - n \bar{x}^2$ is only about $10^5$, so the result is noise of the size $\frac{10^9}{10^5} = 10^4$.
3. The variance depends only on the deviations $x_i - \bar{x}$, and these do not change when every value moves by $-x_1$. The shifted values are of the size of a few units, so their squares and their sums are exact to about 15 digits. The error disappears.
:::

::: hint exr:desc-gc-continuous
1. $F(F^{-1}(u)) = u$ when $F$ is continuous. So $F(t_j^-) = F(t_j)$, and the bound on $F_n(t_j^-) - F(t_j^-)$ follows from the bound at $t_j$, since $F_n(t_j^-) \le F_n(t_j)$ and $F_n(t_j^-) \ge F_n(t_{j-1})$.
2. Fix $\delta > 0$ and let $\eta$ be the smaller of $p - F(q - \delta)$ and $F(q + \delta) - p$. Once $D_n < \eta$, $F_n(q - \delta) < p$ and $F_n(q + \delta) > p$. Then the sample quantile lies in $(q - \delta, q + \delta]$.
:::

::: hint exr:desc-kde-consistent
1. Write $\mathbb{E}[\hat{f}_h(x)] = \int K(u) f(x - hu) \, du$. The integrand is at most $K(u) \sup f$ and tends to $K(u) f(x)$.
2. $\hat{f}_h(x)$ is the mean of $n$ i.i.d. terms $\frac1h K(\frac{x - X_i}{h})$. The variance of one term is at most its second moment, $\frac{1}{h} \int K(u)^2 f(x - hu) \, du$.
3. Use Chebyshev's inequality for $\hat{f}_{h_n}(x) - \mathbb{E}[\hat{f}_{h_n}(x)]$ and part 1 for the rest.
:::

::: hint exr:desc-breakdown
For the measures of the place: the mean $\frac1n$, the median $\frac{\lceil n/2 \rceil}{n}$, the trimmed mean $\frac{g + 1}{n}$. For the spread, count how many values must move to make $s$, $Q_3$ or the median of the distances as large as we like. The standard deviation breaks with one value. The interquartile range breaks at about $\frac14$, and the MAD at about $\frac12$. To make a spread 0, set more than half of the values equal to one number.
:::

::: hint exr:desc-dkw-hundred
1. $\sqrt{\ln 40 / 200} \approx 0.136$.
2. $\operatorname{Var}(F_n(x)) \le \frac{1}{4n}$, and Chebyshev's bound $\frac{1}{4n\varepsilon^2} = 0.05$ gives $\varepsilon \approx 0.224$. The DKW band is narrower and covers every $x$ at once.
3. $\sqrt{\ln 40 / 20} \approx 0.43$. A band of the total width 0.86 says little about $F$.
:::

::: hint exr:desc-glivenko-free
1. For $u$ in $[u_{j-1}, u_j]$, $G_n(u_{j-1}) - u_j \le G_n(u) - u \le G_n(u_j) - u_{j-1}$.
2. Use @thm:desc-ecdf-pointwise at the $k + 1$ grid points, then let $k \to \infty$ along the integers.
3. $F(X_i)$ is uniform by the second part of @thm:inverse-transform. $X_i \le x$ implies $F(X_i) \le F(x)$. The converse can fail only when $X_i$ lies in an interval where $F$ is flat, and such an interval has the probability 0.
:::

::: hint exr:desc-cantelli-any
1. This is @thm:inverse-transform: $F^{-1}(u) \le x$ if and only if $u \le F(x)$.
2. Count the indices with $U_i \le F(x)$. The values $F(x)$ lie in $[0, 1]$, so the supremum over $x$ is at most the supremum over all $u$.
3. The law of the sequence $(F_n)$ is the same for every i.i.d. sequence from $F$. The event $D_n \to 0$ depends only on the sequence $(X_i)$, so its probability depends only on the joint law of the sequence.
:::

::: hint exr:desc-dkw-consequences
1. $\sum_n 2 e^{-2n\varepsilon^2}$ is a geometric series. The first lemma gives that $D_n > \varepsilon$ happens only finitely often, almost surely. Take $\varepsilon = \frac1m$ for $m = 1, 2, \ldots$.
2. $\mathbb{E}[D_n] = \int_0^\infty \mathbb{P}(D_n > t) \, dt \le \int_0^\infty 2 e^{-2nt^2} \, dt$, and $\int_0^\infty e^{-at^2} \, dt = \frac12 \sqrt{\frac{\pi}{a}}$.
3. Put $\varepsilon = \frac{t}{\sqrt n}$ in the bound.
:::
