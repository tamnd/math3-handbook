---
title: Pessimistic estimators
---

The method needs the conditional probability of a bad event at each step, and often it is hard to compute. Proofs seldom compute it either: they bound it, for example by the union bound and an exponential moment. P. Raghavan saw in 1988 that such a bound can replace the exact value [@raghavan1988].

## The definition

Let $a_1, \dots, a_n$ be independent random choices with finitely many values, and let $B$ be a bad event. As in @sec:drnd-conditional, $A(a_1, \dots, a_j)$ is the event that the first $j$ choices have the given values. A prefix $(a_1, \dots, a_j)$ is possible if this event has positive probability.

::: definition def:drnd-pessimistic (Pessimistic estimator) {lean="none: conditional probabilities of prefixes in the method of conditional expectations, which is not modeled"}
A **pessimistic estimator** for $B$ is a family of functions $U_j(a_1, \dots, a_j)$, for $0 \le j \le n$, defined on the possible prefixes, with two properties.

1. Upper bound: $\mathbb{P}(B \mid A(a_1, \dots, a_j)) \le U_j(a_1, \dots, a_j)$ for every possible prefix.
2. No increase: for every possible prefix with $j < n$, some value $a$ of the next choice gives a possible prefix with $U_{j+1}(a_1, \dots, a_j, a) \le U_j(a_1, \dots, a_j)$.
:::

The conditional probability $\mathbb{P}(B \mid A(a_1, \dots, a_j))$ is a pessimistic estimator, since it is a weighted average of its next values, as in @eq:drnd-average. An estimator is useful if its values are easy to compute.

::: proposition prop:drnd-estimator (Using an estimator) {lean="none: rests on def:drnd-pessimistic"}
Let $U$ be a pessimistic estimator for $B$ with $U_0 < 1$. Choose $a_1, \dots, a_n$ in turn, each time a value that gives a possible prefix and does not increase $U$. Then the outcome $(a_1, \dots, a_n)$ is not in $B$.
:::

::: proof
Property 2 gives a value at each step, so the choices go to the end. The values of $U$ do not increase, so $U_n(a_1, \dots, a_n) \le U_0 < 1$. The event $A(a_1, \dots, a_n)$ fixes all choices, so it holds exactly at the outcome. Thus $\mathbb{P}(B \mid A(a_1, \dots, a_n))$ is 1 if the outcome is in $B$ and 0 if not. By property 1 it is less than 1, so it is 0.
:::

The estimators of this chapter are conditional means $\mathbb{E}[Z \mid A(a_1, \dots, a_j)]$ of one random variable $Z \ge 0$ with $Z \ge 1$ on $B$. Such a mean bounds $\mathbb{P}(B \mid A(a_1, \dots, a_j))$ by @thm:markov-inequality in the conditional space, and it is a weighted average of its next values. The potential @eq:drnd-potential is of this kind.

## Balancing a set system

Chapter 10 colors a set system at random and gets a small discrepancy (@thm:dsc-random), by Hoeffding's inequality and the union bound. These two steps give a pessimistic estimator.

::: theorem thm:drnd-set-balancing (Deterministic set balancing) {lean="none: the statement is about an algorithm and its operation count, which are not modeled"}
Let $S_1, \dots, S_m$ be subsets of $[n]$, with $n, m \ge 1$, and let $t = \sqrt{2 n \ln(2m)}$. There is a deterministic algorithm that finds a coloring $\chi \colon [n] \to \{-1, 1\}$ with $\lvert \chi(S_i) \rvert < t$ for every $i$. It uses $O(nm)$ operations on real numbers.
:::

::: proof
Let $\chi(1), \dots, \chi(n)$ be independent uniform signs, and let $B$ be the event that $\lvert \chi(S_i) \rvert \ge t$ for some $i$. Let $\lambda = t/n > 0$ and
$$ Z = \sum_{i=1}^{m} e^{-\lambda t} \left( e^{\lambda \chi(S_i)} + e^{-\lambda \chi(S_i)} \right) . $$
The terms are positive, and the term for $i$ is at least 1 if $\lvert \chi(S_i) \rvert \ge t$. So $Z \ge 1$ on $B$, and $U_j = \mathbb{E}[Z \mid A(\chi(1), \dots, \chi(j))]$ is a pessimistic estimator for $B$.

Fix the first $j$ signs. Let $a_i$ be the sum of the fixed signs in $S_i$, and $r_i$ the number of points of $S_i$ in $\{j+1, \dots, n\}$. Then $e^{\lambda \chi(S_i)}$ is $e^{\lambda a_i}$ times $r_i$ independent factors $e^{\pm \lambda}$ with mean $\cosh \lambda$. By @prop:jd-functions-independent and @thm:expectation-product-independent,
$$ U_j = \sum_{i=1}^{m} 2 e^{-\lambda t} \cosh(\lambda a_i) \, (\cosh \lambda)^{r_i} . $$ {#eq:drnd-balance-estimator}
At the start $a_i = 0$ and $r_i \le n$. The series of $\cosh x$ and $e^{x^2/2}$ have the terms $x^{2k}/(2k)!$ and $x^{2k}/(2^k k!)$, and $(2k)! > 2^k k!$ for $k \ge 2$, so $\cosh x < e^{x^2/2}$ for $x \ne 0$. Hence
$$ U_0 \le 2m \, e^{-\lambda t} (\cosh \lambda)^n < 2m \, e^{-\lambda t + \lambda^2 n/2} = 2m \, e^{-t^2/(2n)} = 1 . $$
By @prop:drnd-estimator, the coloring that never increases $U$ has $\lvert \chi(S_i) \rvert < t$ for every $i$.

For the next sign, only the sets that contain $j+1$ change: the factor $\cosh(\lambda a_i) \cosh \lambda$ becomes $\cosh(\lambda (a_i \pm 1))$. By $\cosh(u + v) - \cosh(u - v) = 2 \sinh u \sinh v$,
$$ U_{j+1}(+1) - U_{j+1}(-1) = 4 e^{-\lambda t} \sinh \lambda \sum_{i \colon j+1 \in S_i} (\cosh \lambda)^{r_i - 1} \sinh(\lambda a_i) . $$
So $\chi(j+1) = -1$ if the sum is positive, and $+1$ if not. With the powers $(\cosh \lambda)^r$ in a table, each step uses $O(m)$ operations.
:::

::: algorithm alg:drnd-balance (Set balancing)
1. set $\lambda = t/n$, and $a_i = 0$ and $r_i = \lvert S_i \rvert$ for each $i$
2. for $j = 1, \dots, n$, compute $s = \sum_{i \colon j \in S_i} (\cosh \lambda)^{r_i - 1} \sinh(\lambda a_i)$
3. set $\chi(j) = -1$ if $s > 0$, and $\chi(j) = 1$ if not
4. for each $i$ with $j \in S_i$, add $\chi(j)$ to $a_i$ and subtract 1 from $r_i$
:::

In words, point $j$ gets the sign that pushes the partial sums of its sets toward 0, and a set with a large partial sum $a_i$ counts most. The bound $t$ is that of the random coloring. Spencer's smaller bound (@thm:dsc-spencer) needs other tools (@sec:drnd-limits). @fig:drnd-pessimistic shows a run.

::: figure fig:drnd-pessimistic {fig=d4-drnd-pessimistic width=1}
@alg:drnd-balance on 8 random subsets of 16 points, each point in each set with probability 0.8 (seed 2026), so $t = \sqrt{32 \ln 16} \approx 9.42$. (a) The estimator $U_j$ after $j$ signs are fixed, from $U_0 \approx 0.53$ down to $U_{16} \approx 0.086$, and the exact probability of the bad event given the same signs, from about 0.023 down to 0 at $j = 8$. (b) The sums $\chi(S_i)$ at the end, all in $[-2, 2]$, far inside $(-t, t)$.
:::

In @fig:drnd-pessimistic the estimator stays far above the exact probability, the price of the union bound and the exponential moment. The algorithm needs only $U_0 < 1$.

## Randomized rounding

Raghavan used the same estimator for a more general problem [@raghavan1988]. Many optimization problems become linear programs if each variable $x_j \in \{0, 1\}$ may take any value in $[0, 1]$. Randomized rounding turns a fractional solution $p$ into $q \in \{0, 1\}^n$, with $q_j = 1$ with probability $p_j$, independently. Each linear constraint keeps its mean, and Hoeffding's inequality bounds its deviation. A pessimistic estimator makes the rounding deterministic (@exr:drnd-lattice); set balancing is the case $p_j = 1/2$.

::: check chk:drnd-pessimistic
1. Why is the conditional probability of $B$ itself a pessimistic estimator, and why does the chapter not use it for set balancing?
2. In @alg:drnd-balance, point $j$ lies in two sets with $a_1 = 2$, $r_1 = 3$ and $a_2 = -1$, $r_2 = 1$. Which sign does it get?
3. For $n = 16$ and $m = 8$, compute $t$ and $\lambda$.
:::
