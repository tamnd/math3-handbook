---
title: Lower bounds in statistics
---

A laboratory has 100 machines. Each machine fails in a trial with its own unknown chance, and each is tested 1000 times. How well can we know the 100 chances? The natural estimate takes the frequency of failures for each machine. Could a clever method that looks at all the data together be much better?

Fano's inequality answers with a trick. Choose some possible vectors of chances that are far apart. If an estimator were always close to the truth, it would tell us which of these vectors is the true one. But the data may not carry enough bits for that.

Recall that a metric space is a set $\Theta$ with a distance $\rho$ that is symmetric, satisfies the triangle inequality, and is 0 exactly for equal points. An *estimator* is a function $T$ from the set of all data to $\Theta$.

::: theorem thm:cnvs-minimax (Fano's method) {lean="none: not in Mathlib"}
Let $\theta_1, \ldots, \theta_M$ with $M \ge 2$ be points of a metric space $(\Theta, \rho)$ with $\rho(\theta_i, \theta_j) \ge 2s$ for all $i \ne j$, where $s > 0$. Let $P_1, \ldots, P_M$ be laws on a finite set, where $P_j$ is the law of the data $Z$ if $\theta_j$ is the truth. Then each estimator $T$ satisfies
$$ \max_{1 \le j \le M} \mathbb{E}_j \big[ \rho(T(Z), \theta_j) \big] \ge s \, \Big( 1 - \frac{I + 1}{\log M} \Big) , $$ {#eq:cnvs-minimax}
where $\mathbb{E}_j$ is the mean if $Z$ has the law $P_j$, and $I$ is the information between $Z$ and a uniform index. Moreover,
$$ I \le \frac1{M^2} \sum_{i=1}^M \sum_{j=1}^M D(P_i \,\Vert\, P_j) . $$ {#eq:cnvs-pairs}
:::

::: proof
Let the index $J$ be uniform on $\{1, \ldots, M\}$, and let $Z$ have the law $P_j$ given $J = j$. We turn the estimator into a guess of $J$. Let $\hat J$ be the index of the point $\theta_i$ that is nearest to $T(Z)$, and the smallest such index if there are several.

*A wrong guess is expensive.* Suppose $\rho(T(Z), \theta_j) < s$. For $i \ne j$ the triangle inequality gives $\rho(T(Z), \theta_i) \ge 2s - \rho(T(Z), \theta_j) > s$. So $\theta_j$ is the only nearest point, and $\hat J = j$. In other words, $\hat J \ne j$ implies $\rho(T(Z), \theta_j) \ge s$. By @thm:markov-inequality,
$$ \mathbb{E}_j \big[ \rho(T(Z), \theta_j) \big] \ge s \, P_j(\hat J \ne j) . $$

*Many guesses are wrong.* The largest of the $M$ means is at least their average. This is at least $s \cdot \mathbb{P}(\hat J \ne J)$, and @cor:cnvs-uniform-guess for $J \to Z \to \hat J$ gives @eq:cnvs-minimax.

*The bound for $I$.* Let $\bar P = \frac1M \sum_i P_i$ be the law of $Z$. By @eq:mutu-mean-divergence, $I = \frac1M \sum_j D(P_j \,\Vert\, \bar P)$. The divergence is convex in the second law (@thm:mutu-jointly-convex with $p_1 = p_2$, used $M - 1$ times), so $D(P_j \,\Vert\, \bar P) \le \frac1M \sum_i D(P_j \,\Vert\, P_i)$.
:::

This use of Fano's inequality is known as **Fano's method**. The left side of @eq:cnvs-minimax is about the worst case. It has to be, because the constant estimator $T = \theta_1$ is perfect if $\theta_1$ happens to be true.

@fig:cnvs-packing shows the conflict. The points must be far apart, so that a wrong guess costs a large distance $s$. They must be many, so that $\log M$ is large. But their laws must be close to each other, so that the data tell little.

::: figure fig:cnvs-packing {fig=p5-cnvs-packing width=1.0}
Separated points with their disks of radius $s$. The distance of two points is at least $2s$. If the estimate $T$ lies inside the disk of one point, then this point is the only nearest one. An estimate outside of all disks is at least $s$ away from the truth.
:::

## Many coins

We use the method for $d$ coins with unknown chances $\theta = (\theta_1, \ldots, \theta_d)$. Each coin is tossed $n$ times, and all tosses are independent. The error of an estimate is the sum over the coins, $\rho(T, \theta) = \sum_i |T_i - \theta_i|$.

First we need many points. Call two vectors with entries $1$ and $-1$ *far apart* if they differ in more than $\frac d4$ places.

::: lemma lem:cnvs-sign-vectors (Many vectors far apart) {lean="none: not in Mathlib"}
For each $d \ge 1$ there are at least $e^{d/8}$ vectors in $\{-1, 1\}^d$ that are pairwise far apart.
:::

::: proof
Fix a vector $v$ and choose $u$ uniformly from the $2^d$ vectors. The number $S$ of places where $u$ and $v$ differ is a sum of $d$ independent fair bits with the mean $\frac d2$. By @thm:hoeffding, $\mathbb{P}(S \le \frac d4) \le e^{-2 (d/4)^2 / d} = e^{-d/8}$. So at most $2^d e^{-d/8}$ vectors are not far apart from $v$, and $v$ itself is one of them.

Now choose greedily. Take any vector, remove all vectors that are not far apart from it, and repeat with the rest. Each step removes at most $2^d e^{-d/8}$ vectors, so there are at least $e^{d/8}$ steps.
:::

::: example ex:cnvs-coins (The price of $d$ unknown chances)
*The laws.* Take $M \ge e^{d/8}$ vectors $v$ from the lemma and a number $0 < \eta < \frac12$. The coins with the index $v$ have the chances $\frac12 + \eta v_i$. Two such points differ by $2\eta$ in more than $\frac d4$ places, so their distance is more than $\frac{\eta d}2$, and we can take $s = \frac{\eta d}4$.

*The information.* The data $Z$ are $nd$ bits, so $H(Z) \le nd$. Given $v$, they are $nd$ independent bits with the entropy $h(\frac12 + \eta)$ each. So
$$ I \le nd \, \big( 1 - h(\tfrac12 + \eta) \big) \le 4 \eta^2 nd \log e . $$ {#eq:cnvs-coins-information}
For the last step note that $1 - h(\frac12 + \eta)$ is the mean of $\log (2 p(z))$ under the law $p = (\frac12 + \eta, \frac12 - \eta)$. By @thm:jensen it is at most $\log \sum_z 2 p(z)^2 = \log (1 + 4 \eta^2)$, and $\ln (1 + u) \le u$.

*The choice of $\eta$.* Let $\eta = \frac1{8 \sqrt n}$. Then $I \le \frac d{16} \log e$, and $\log M \ge \frac d8 \log e$. So
$$ \frac{I + 1}{\log M} \le \frac12 + \frac8{d \log e} \le \frac34 \qquad \text{for } d \ge 23 . $$
By @thm:cnvs-minimax, for each estimator there are chances $\theta$ with
$$ \mathbb{E}_\theta \Big[ \sum_{i=1}^d |T_i - \theta_i| \Big] \ge \frac{\eta d}4 \cdot \frac14 = \frac1{128} \cdot \frac d{\sqrt n} \qquad (d \ge 23, \ n \ge 1) . $$ {#eq:cnvs-coins}
:::

The frequencies are an estimator with an error of at most $\frac d{2 \sqrt n}$. Indeed one frequency has the variance $\frac{\theta_i (1 - \theta_i)}n \le \frac1{4n}$, and by @thm:jensen its mean distance from $\theta_i$ is at most the square root of this. So no method beats the frequencies by more than a factor of 64 in the worst case, for all $d \ge 23$ and all $n$. The error is of the order $\frac d{\sqrt n}$, and no idea can change the order.

For $d = 100$ and $n = 1000$ the frequencies have an error of at most 1.58, and @eq:cnvs-coins gives at least 0.0247. We lost a part in the last steps. The theorem itself with $M \ge 268338$ vectors, the first bound of @eq:cnvs-coins-information and $\eta = 0.0044$ gives 0.0698. The constant of this method is weak, but the rate in $d$ and $n$ is right.

For few coins the method says nothing. The number of vectors that the lemma promises has $\log M = \frac d8 \log e$, and this is below 1 for $d \le 5$. Then the right side of @eq:cnvs-minimax is negative. For one coin it is better to compare two laws.

::: check chk:cnvs-minimax
1. Let $M = 1024$ points have pairwise distances of at least 0.2, and let $I = 4$ bits. Which lower bound do you get?
2. What does @thm:cnvs-minimax say if all laws $P_j$ are equal? Explain without the theorem why no estimator can do better.
3. In @ex:cnvs-coins each coin is tossed 4 times as often. How does the lower bound change?
:::
