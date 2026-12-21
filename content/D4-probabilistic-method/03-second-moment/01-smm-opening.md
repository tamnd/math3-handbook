---
title: A large mean is not enough
---

For a random variable $X$ with values in $\{0, 1, 2, \dots\}$, the first moment method gives $\mathbb{P}(X > 0) \le \mathbb{E} X$ (@eq:fmm-first-moment). A large mean gives no bound of this kind (@sec:fmm-limits). We need a second number that tells how far $X$ is from its mean.

## The second moment bound

The [[variance|variance]] $\operatorname{Var} X = \mathbb{E}[(X - \mathbb{E} X)^2] = \mathbb{E}[X^2] - (\mathbb{E} X)^2$ measures the spread of $X$ around its mean. Chebyshev's inequality (@thm:chebyshev-inequality, and @thm:chebyshev-finite for finite spaces) says that, for each $t > 0$,
$$ \mathbb{P}\bigl(\lvert X - \mathbb{E} X \rvert \ge t\bigr) \le \frac{\operatorname{Var} X}{t^2} . $$

::: theorem thm:smm-second-moment (The second moment bound)
Let $X$ be a random variable with $\mathbb{E}[X^2] < \infty$ and $\mathbb{E} X > 0$. Then
$$ \mathbb{P}(X = 0) \le \mathbb{P}\bigl(\lvert X - \mathbb{E} X \rvert \ge \mathbb{E} X\bigr) \le \frac{\operatorname{Var} X}{(\mathbb{E} X)^2} . $$ {#eq:smm-second-moment}
More generally, for each $\varepsilon > 0$,
$$ \mathbb{P}\bigl(\lvert X - \mathbb{E} X \rvert \ge \varepsilon \, \mathbb{E} X\bigr) \le \frac{\operatorname{Var} X}{\varepsilon^2 (\mathbb{E} X)^2} . $$ {#eq:smm-concentration}
:::

::: proof
If $X = 0$, then $\lvert X - \mathbb{E} X \rvert = \mathbb{E} X$, so the event $\{X = 0\}$ is part of the event $\{\lvert X - \mathbb{E} X \rvert \ge \mathbb{E} X\}$. This gives the first inequality. Chebyshev's inequality with $t = \varepsilon \, \mathbb{E} X > 0$ gives @eq:smm-concentration, and $\varepsilon = 1$ gives the second inequality of @eq:smm-second-moment.
:::

Now let $X = X_n$ depend on a parameter $n$, as the number of copies of $K_4$ in $G(n, p)$ does. An event $E_n$ holds **with high probability**, written whp, when $\mathbb{P}(E_n) \to 1$ as $n \to \infty$. If $\operatorname{Var} X_n = o((\mathbb{E} X_n)^2)$, then @eq:smm-second-moment gives $X_n > 0$ whp. And @eq:smm-concentration gives that $X_n / \mathbb{E} X_n$ [[convergence-in-probability|converges in probability]] to 1 (@def:convergence-in-probability).

The **second moment method** proves that a count is positive whp in three steps. First, write $X$ as a sum of indicators and compute $\mathbb{E} X$. Second, bound $\operatorname{Var} X$. Third, show that $\operatorname{Var} X = o((\mathbb{E} X)^2)$ and apply @thm:smm-second-moment. With the first moment method, it often finds a threshold, where the probability of a structure jumps from 0 to 1.

## The variance of a count

The second step is the main work. Let $X = \sum_{i \in I} \mathbf{1}_{A_i}$ count the events $A_i$ that occur, for a finite set $I$ of indices. By the formula for the variance of a sum (@thm:variance-of-sum),
$$ \operatorname{Var} X = \sum_{i \in I} \operatorname{Var} \mathbf{1}_{A_i} + \sum_{i \ne j} \operatorname{Cov}(\mathbf{1}_{A_i}, \mathbf{1}_{A_j}) , $$
where the second sum is over the ordered pairs of distinct indices. Each variance is $\mathbb{P}(A_i)(1 - \mathbb{P}(A_i)) \le \mathbb{P}(A_i)$. The [[covariance|covariance]] of two indicators is $\mathbb{P}(A_i \cap A_j) - \mathbb{P}(A_i) \mathbb{P}(A_j)$. It is 0 when $A_i$ and $A_j$ are independent, so all covariances vanish for [[pairwise-independent|pairwise independent]] events (@prop:indep-variance-pairwise).

::: definition def:smm-delta (The sum over dependent pairs)
Let $(A_i)_{i \in I}$ be events, for a finite set $I$. Let $\sim$ be a symmetric relation on $I$, with $i \not\sim i$, such that $A_i$ and $A_j$ are independent whenever $i \ne j$ and $i \not\sim j$. Then
$$ \mu = \sum_{i \in I} \mathbb{P}(A_i) , \qquad \Delta = \sum_{(i, j) : \, i \sim j} \mathbb{P}(A_i \cap A_j) , $$
where $\Delta$ is a sum over the ordered pairs. Here $i \sim j$ is read "$i$ and $j$ may be dependent".
:::

A larger relation is allowed, and it gives a larger $\Delta$. In the random graph $G(n, p)$, the event $A_S$ that a set $S$ of vertices spans a copy of $K_4$ depends only on the edges inside $S$. The natural relation is $S \sim T$ when $S \ne T$ and the two sets share an edge, so when $\lvert S \cap T \rvert \ge 2$.

::: proposition prop:smm-variance-indicators (The variance of a count)
Let $X = \sum_{i \in I} \mathbf{1}_{A_i}$, with $\mu$ and $\Delta$ as in @def:smm-delta. Then $\mathbb{E} X = \mu$ and
$$ \operatorname{Var} X \le \mu + \Delta . $$ {#eq:smm-var-delta}
So, if $\mu > 0$, then $\mathbb{P}(X = 0) \le 1/\mu + \Delta / \mu^2$.
:::

::: proof
Linearity of expectation gives $\mathbb{E} X = \mu$. In the formula for $\operatorname{Var} X$ above, each variance is at most $\mathbb{P}(A_i)$, and their sum is at most $\mu$. For a pair $i \ne j$ with $i \not\sim j$, the events are independent, so the covariance is 0. For a pair with $i \sim j$, the covariance is $\mathbb{P}(A_i \cap A_j) - \mathbb{P}(A_i) \mathbb{P}(A_j) \le \mathbb{P}(A_i \cap A_j)$. The sum of these terms is at most $\Delta$. This proves @eq:smm-var-delta. The last claim is @eq:smm-second-moment with $\mathbb{E} X = \mu$.
:::

So the count is positive whp when
$$ \mu \to \infty \quad \text{and} \quad \Delta = o(\mu^2) . $$ {#eq:smm-mu-delta}
The second condition says that the dependent pairs are rare. @fig:smm-delta shows the dependent pairs for copies of $K_4$.

::: figure fig:smm-delta {fig=d4-smm-delta width=1}
Two 4-sets $S$ (solid edges) and $T$ (dashed edges) of vertices in $G(n, p)$. (a) They share a triangle, and both copies of $K_4$ are present with probability $p^9$. (b) They share an edge, with probability $p^{11}$. (c) They share one vertex and no edge, with probability $p^{12} = \mathbb{P}(A_S) \mathbb{P}(A_T)$. Only (a) and (b) enter $\Delta$.
:::

## The bounds for copies of $K_4$

For the number $X$ of copies of $K_4$ in $G(100, p)$, the mean and the second moment have exact formulas. Two 4-sets with $s$ common vertices span $12 - \binom{s}{2}$ edges, and there are $\binom{100}{4} \binom{4}{s} \binom{96}{4 - s}$ ordered pairs of them. So
$$ \mathbb{E}[X^2] = \sum_{s = 0}^{4} \binom{100}{4} \binom{4}{s} \binom{96}{4 - s} \, p^{12 - \binom{s}{2}} . $$
@fig:smm-chebyshev compares three bounds on $\mathbb{P}(X = 0)$ for $p = c \cdot 100^{-2/3}$. For $c = 2$ the mean is $2.51$ and @eq:smm-second-moment gives $\mathbb{P}(X = 0) \le 0.589$. For $c = 3$ the mean is $28.59$ and the bound is $0.114$. For $c = 4$ it is $0.052$.

::: figure fig:smm-chebyshev {fig=d4-smm-chebyshev width=1}
Bounds on the probability that $G(100, p)$ has no $K_4$, for $p = c \cdot 100^{-2/3}$. The first moment gives the lower bound $1 - \mathbb{E} X$. @thm:smm-second-moment gives the upper bound $\operatorname{Var} X / (\mathbb{E} X)^2$, which falls to $0.052$ at $c = 4$. The lower curve $\operatorname{Var} X / \mathbb{E}[X^2]$ is the bound of @sec:smm-paley. The dots are the fractions of 400 sampled graphs with no $K_4$.
:::

Near $c = 1.5$ neither moment decides. Chapter 4 finds the limit there, and Chapter 9 proves it.

::: check chk:smm-opening
1. A random variable $X \ge 0$ has $\mathbb{E} X = 10$ and $\operatorname{Var} X = 20$. What does @thm:smm-second-moment say about $\mathbb{P}(X = 0)$ and about $\mathbb{P}(5 < X < 15)$?
2. Let $A_1, \dots, A_m$ be independent events, each with probability $q$. What are $\mu$ and $\Delta$ for the empty relation, and what is the bound of @prop:smm-variance-indicators?
3. Two 4-sets of vertices share three vertices. Why are the events that they span copies of $K_4$ not independent?
:::
