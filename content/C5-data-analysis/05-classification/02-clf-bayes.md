---
title: The Bayes classifier
---

Suppose that we knew how the data arise. Which rule would then make the fewest errors? The answer is a target for every method of the chapter.

## The best rule

Let $(X, Y)$ be a random pair, with $X$ in $\mathbb{R}^p$ and $Y$ in $\{1, \dots, K\}$. Let $\pi_k = P(Y = k)$ be the prior probability of class $k$, and let $X$ given $Y = k$ have the density $f_k$. Then $X$ has the density $f = \sum_l \pi_l f_l$, and by Bayes's rule (@thm:bayes) the class $k$ has the probability
$$ p_k(x) = P(Y = k \mid X = x) = \frac{\pi_k f_k(x)}{\sum_{l=1}^K \pi_l f_l(x)} $$ {#eq:clf-posterior}
at a point $x$ with $f(x) > 0$. For two classes we write $p(x) = p_1(x)$.

::: definition def:clf-bayes (Bayes classifier)
The error rate of a classifier $g$ is $R(g) = P(g(X) \ne Y)$, the expected loss when a wrong class costs 1 and a right class costs 0. The **Bayes classifier** $g^*$ assigns to $x$ a class $k$ with the largest $p_k(x)$, or with the largest $\pi_k f_k(x)$, which is the same; a tie goes to the smallest such $k$. Its error rate $R^* = R(g^*)$ is the **Bayes error**.
:::

::: lean def:clf-bayes
:::

::: theorem thm:clf-bayes-optimal (The Bayes classifier is optimal)
Every classifier $g$ whose sets $\{x : g(x) = k\}$ are Borel sets has $R(g) \ge R^*$, and
$$ R^* = 1 - E\Big[ \max_k p_k(X) \Big] . $$
:::

::: proof
The probability that $g$ is right is
$$ P(g(X) = Y) = \sum_{k=1}^K \int_{\{g = k\}} \pi_k f_k(x) \, dx = \int \pi_{g(x)} f_{g(x)}(x) \, dx = E\big[ p_{g(X)}(X) \big] , $$
since $\pi_k f_k(x) = p_k(x) f(x)$. At each $x$, $p_{g(x)}(x) \le \max_k p_k(x) = p_{g^*(x)}(x)$. Taking the mean gives $1 - R(g) \le E[\max_k p_k(X)] = 1 - R^*$.
:::

::: lean thm:clf-bayes-optimal
:::

For two classes, $g^*(x) = 1$ when $p(x) > 1/2$, and $R^* = E[\min(p(X), 1 - p(X))]$. The Bayes error is the error that remains when the law is known: two tumours with the same measurements can still differ in class.

## Two Gaussian classes

Let $\pi_0 = 0.7$ and $\pi_1 = 0.3$, and let $X$ be normal with variance 1 and mean 0 in class 0 and mean 2 in class 1. Then $\pi_1 f_1(x) > \pi_0 f_0(x)$ means $\log 0.3 - (x - 2)^2 / 2 > \log 0.7 - x^2 / 2$, that is
$$ x > 1 + \tfrac12 \log \tfrac73 = 1.4236 . $$
The boundary lies to the right of the midpoint 1, because class 0 is more frequent. With the standard normal distribution function $\Phi$, the Bayes error is
$$ R^* = 0.7 \, \big( 1 - \Phi(1.4236) \big) + 0.3 \, \Phi(1.4236 - 2) = 0.0541 + 0.0847 = 0.1387 . $$

@fig:clf-bayes also shows 200 simulated pairs: for each, a uniform number below 0.3 makes the class 1, and then $X$ is drawn from its class. The Bayes classifier misplaces 22 of the 200, a rate of 0.11, close to $R^*$ for a sample of this size.

::: figure fig:clf-bayes {fig=c5-clf-bayes width=0.95}
Two Gaussian classes on the line: $0.7 f_0$ with $f_0$ the normal density of mean 0 and $0.3 f_1$ with $f_1$ the normal density of mean 2, both of variance 1. The Bayes classifier calls class 1 to the right of the dashed line $x = 1.4236$. The shaded area under the smaller curve is the Bayes error 0.1387. The ticks below are 200 simulated pairs (seed 20260501), 158 of class 0 under the axis and 42 of class 1 above it; the Bayes classifier misplaces 22 of them.
:::

We never know $\pi_k$ and $f_k$. The methods of this chapter estimate the Bayes classifier in three ways: by estimating each $f_k$ (@sec:clf-lda), by estimating $p_k(x)$ directly (@sec:clf-logistic), or by voting among nearby training points (@sec:clf-knn).

## Unequal costs

Missing a cancer costs more than a false alarm. Let a malignant tumour called benign cost $c_1 > 0$, a benign tumour called malignant cost $c_0 > 0$, and a right call cost 0.

::: proposition prop:clf-cost-threshold (The threshold for unequal costs)
The classifier with the least expected cost calls $x$ malignant when
$$ p(x) > \frac{c_0}{c_0 + c_1} . $$
:::

::: proof
As in the proof of @thm:clf-bayes-optimal, the expected cost of $g$ is
$$ \int \Big( c_1 \, p(x) \, \mathbf{1}\{g(x) = 0\} + c_0 \, (1 - p(x)) \, \mathbf{1}\{g(x) = 1\} \Big) f(x) \, dx . $$
At each $x$ the integrand is least when $g(x) = 1$ if $c_0 (1 - p(x)) < c_1 p(x)$, which is the stated condition, and $g(x) = 0$ otherwise.
:::

::: lean prop:clf-cost-threshold
:::

For $c_0 = c_1$ this is the Bayes classifier. If a missed cancer costs 10 times a false alarm, the threshold is $1/11 \approx 0.091$. In the Gaussian example the boundary moves left to $x = 1 + \frac12 \log \frac{7}{30} = 0.2724$. The probability of a missed class 1 falls from 0.0847 to 0.0126, and that of a false alarm rises from 0.0541 to 0.2749.

::: check chk:clf-bayes
1. In the Gaussian example, find $p(x)$ at $x = 1.4236$ and at $x = 0$.
2. With $K$ classes, why is $R^* \le 1 - 1/K$?
3. If a false alarm costs 3 times a missed cancer, what is the threshold on $p(x)$?
:::
