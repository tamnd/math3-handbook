---
title: A coin that is nearly fair
---

Toss a coin $n = 100$ times. The hypothesis is that heads has the chance $p = \frac12$, against $p > \frac12$. We reject the hypothesis for $59$ or more heads. The size of this test is $0.0443$. If the coin has $p = 0.6$, the test finds it with the chance $0.6225$. A randomized test that also rejects for $58$ heads with the chance $0.2551$ has the size $0.05$ and the power $0.6415$.

Now take more tosses, always with the best test of the size $0.05$ (@thm:hyt-neyman-pearson).

| $n$ | rejects from | power at $p = 0.6$ | power at $p = \frac12 + \frac{1}{\sqrt n}$ |
| --- | --- | --- | --- |
| $25$ | $18$ | $0.2591$ | $0.6571$ |
| $100$ | $59$ | $0.6415$ | $0.6415$ |
| $400$ | $217$ | $0.9916$ | $0.6400$ |
| $10\,000$ | $5083$ | $1.0000$ | $0.6388$ |

The third column goes to $1$. The same happens for good and for poor tests, so this limit does not compare them. In the last column the alternative moves towards the hypothesis, and the power hardly changes. Let $S$ be the number of heads. For $p = \frac12 + \frac{h}{\sqrt n}$ the number $(S - \frac n2)/(\frac12 \sqrt n)$ has the mean $2h$ and a variance near $1$. So for large $n$ its law is nearly $N(2h, 1)$. The test rejects if it is larger than about $z_{0.05} = 1.6449$. We write $z_\alpha$ for the number with $\Phi(-z_\alpha) = \alpha$. This gives the limit
$$ \Phi(2h - z_\alpha) , \qquad \Phi(2 - 1.6449) = 0.6388 \ \text{ for } h = 1 . $$
All curves of @fig:cgla-coin come together if we draw them against $h$ and not against $p$.

For the coin we used a central limit theorem for a chance $p$ that changes with $n$. For a rank statistic or a maximum likelihood estimator we know the limit law under the hypothesis. Must we prove every limit theorem a second time, under a moving parameter? No. If the likelihood ratio and the statistic have a joint limit law under the hypothesis, this law also gives the limit under the moving alternative. For this we need three things:

1. a condition under which small chances stay small when we pass from one sequence of laws to another (Sections 10.2 and 10.3);
2. a formula for the new limit law (Section 10.4);
3. a normal limit for the logarithm of the likelihood ratio, in every smooth model (Sections 10.5 and 10.6).

Then we compare tests (Section 10.7). A smooth model with a large sample looks like one normal observation with an unknown mean (Section 10.8), and this gives bounds for the power of all tests (Section 10.9).

::: check chk:cgla-opening
1. Find the limit of the power at $p = \frac12 + \frac{h}{\sqrt n}$ for $h = 0.5$ and $\alpha = 0.05$.
2. For which $h$ is the limit of the power $\frac12$?
3. What is the limit of the power at $p = \frac12 + n^{-1/4}$, and at $p = \frac12 + \frac1n$?
:::
