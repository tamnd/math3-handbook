---
title: Total progeny
---

A line that dies out has a finite number of members in all. This number has a formula, for each offspring distribution.

::: definition def:brp-progeny (Total progeny)
The **total progeny** of a branching process is
$$ N = Z_0 + Z_1 + Z_2 + \cdots \in \{1, 2, \ldots\} \cup \{\infty\} . $$
:::

::: lean def:brp-progeny
:::

Since the $Z_n$ are integers, $N < \infty$ holds exactly when the line dies out, so $\mathbb{P}(N < \infty) = q$. For $m < 1$ the mean is $\mathbb{E}[N] = \sum_n m^n = \frac{1}{1 - m}$.

## A walk that counts the open cases

We do not have to look at the line generation by generation. Put the founder on a list. In each step take one individual from the list, count its children, and add them to the list. Let $\xi_j$ be the number of children in step $j$. The $\xi_j$ are i.i.d. with the offspring distribution, because each individual is taken once and its children were not looked at before. After $j$ steps the list has the length
$$ L_j = 1 + \sum_{i=1}^{j} (\xi_i - 1) = 1 + S_j - j , \qquad S_j = \xi_1 + \cdots + \xi_j . $$
The line ends when the list is empty. By then each member was taken once, so
$$ N = \min \{ j \ge 1 : S_j - j = -1 \} , $$ {#eq:brp-hitting}
with $N = \infty$ if there is no such $j$. The walk $S_j - j$ goes down by at most 1 in each step, so it cannot jump over $-1$ (@fig:brp-progeny).

::: figure fig:brp-progeny {fig=p4-brp-progeny width=1.0 panels=2}
(a) A family tree with 9 members, numbered in the order in which the list takes them. (b) The walk $S_j - j$ of the same family. Each step adds the number of children minus 1. The walk hits $-1$ for the first time at $j = 9$, the total progeny.
:::

::: lemma lem:brp-cycle (Cycle lemma)
Let $x_1, \ldots, x_n$ be integers with $x_i \ge -1$ and $x_1 + \cdots + x_n = -1$. Exactly one of the $n$ cyclic shifts $(x_{r+1}, \ldots, x_n, x_1, \ldots, x_r)$, $0 \le r < n$, has the property that its partial sums reach $-1$ for the first time at $n$.
:::

::: proof
Let $h_i = x_1 + \cdots + x_i$ for $0 \le i \le n$, and $h_{n + i} = h_i - 1$, so that the $h_i$ continue the walk by a second round. The shift by $r$ has the partial sums $h_{r + i} - h_r$ for $1 \le i \le n$. It has the property exactly when $h_{r+i} \ge h_r$ for $1 \le i < n$. For $r < r + i < n$ this says that $h_r$ is at most each later value of the first round. For $r + i = n + l$ with $0 \le l < r$ it says $h_l - 1 \ge h_r$, so $h_r$ is less than each earlier value. Both hold together exactly when $r$ is the first place where $h_0, \ldots, h_{n-1}$ has its minimum.
:::

::: lean lem:brp-cycle
:::

::: pitfall pit:brp-cycle-steps (Steps down of more than one)
The condition $x_i \ge -1$ is necessary. The numbers $(-2, 1)$ have the sum $-1$. Both shifts, $(-2, 1)$ and $(1, -2)$, reach $-1$ for the first time at $n = 2$. In the proof, a step of $-2$ can jump over $-1$, so "never at $-1$ before $n$" is not the same as "never below $0$ before $n$".
:::

::: proposition prop:brp-dwass (Dwass's formula) {lean="none: the proof needs the coding of the tree by a walk, which is not in Lean yet"}
For each offspring distribution and each $n \ge 1$,
$$ \mathbb{P}(N = n) = \frac1n \, \mathbb{P}(S_n = n - 1) . $$
:::

::: proof
Let $x_i = \xi_i - 1$. By @eq:brp-hitting the event $N = n$ says that the partial sums of $(x_1, \ldots, x_n)$ reach $-1$ for the first time at $n$. Let $E_r$ be the same event for the shift by $r$. The $\xi_i$ are i.i.d., so all $E_r$ have the probability $\mathbb{P}(E_0) = \mathbb{P}(N = n)$. Each $E_r$ is contained in the event $S_n - n = -1$. By @lem:brp-cycle, on this event exactly one of $E_0, \ldots, E_{n-1}$ happens. So $\mathbb{P}(S_n = n - 1) = n \, \mathbb{P}(N = n)$.
:::

The formula turns a question about a random time into one about a sum of $n$ independent variables. For Lotka's law it gives $\mathbb{P}(N = 1) = 0.498$, $\mathbb{P}(N = 2) = 0.105$ and $\mathbb{P}(N = 3) = 0.054$. The probability that a name has at most 100 bearers in all is $0.868$, and $q = 0.880$.

::: example ex:brp-binary-progeny (No child or two)
Let $p_2 = p$ and $p_0 = 1 - p$ with $0 < p < 1$. If $k$ members have two children, the line has $1 + 2k$ members in all, so $N$ is odd. For $n = 2k + 1$ the sum $S_n$ is $2k$ exactly when $k$ of the $n$ individuals have two children. So
$$ \mathbb{P}(N = 2k + 1) = \frac{1}{2k + 1} \binom{2k + 1}{k} p^k (1 - p)^{k + 1} , \qquad k = 0, 1, 2, \ldots $$
The factor $\frac{1}{2k + 1} \binom{2k + 1}{k} = 1, 1, 2, 5, 14, \ldots$ counts the family trees with $k$ pairs of children, where the older and the younger child are told apart: each such tree has the probability $p^k (1 - p)^{k+1}$. For $p = \frac34$ the first four probabilities are $0.2500$, $0.0469$, $0.0176$ and $0.0082$. Their sum $0.3227$ is already close to $q = \frac13$: a line that dies out does so early.
:::

::: corollary cor:brp-borel (The Borel law) {lean="none: the proof rests on the Dwass formula, which is not in Lean yet"}
For Poisson offspring with the mean $m > 0$,
$$ \mathbb{P}(N = n) = e^{-mn} \, \frac{(mn)^{n-1}}{n!} , \qquad n = 1, 2, \ldots $$
The sum of these numbers is $q$, which is 1 for $m \le 1$. For $m < 1$ the mean of $N$ is $\frac{1}{1 - m}$.
:::

::: proof
$S_n$ has the Poisson law with the mean $mn$ (@thm:jd-poisson-sum), so $\frac1n \mathbb{P}(S_n = n - 1) = \frac1n e^{-mn} \frac{(mn)^{n-1}}{(n-1)!}$. The other claims hold for the total progeny in general.
:::

@fig:brp-borel compares the law with simulated families. At $m = 1$ the tail is heavy. Stirling's formula (@thm:stirling) gives $\mathbb{P}(N = n) \approx \frac{1}{\sqrt{2\pi}} n^{-3/2}$ for large $n$. So $N$ is finite almost surely, but its mean is infinite, and $\mathbb{P}(N > 1000) = 0.0252$.

::: figure fig:brp-borel {fig=p4-brp-borel width=1.0 panels=2}
The Borel law. (a) For $m = 0.5$: the probabilities of $N = 1, \ldots, 8$ (bars) and the fractions in 10 000 simulated families (dots). (b) The tails $\mathbb{P}(N > n)$ on logarithmic scales. For $m = 0.5$ and $0.9$ the curves bend down. For $m = 1$ the curve is nearly a line of slope $-\frac12$. For $m = 1.2$ it flattens at $1 - q = 0.314$.
:::

::: check chk:brp-progeny
1. Compute $\mathbb{P}(N = 3)$ for $p_0 = p_1 = p_2 = \frac13$, by the formula and by a list of the trees with three members.
2. Which shift of $(-1, 2, -1, -1, 0)$ has the property of the cycle lemma?
3. Why does the formula hold for $m > 1$ too, where $N$ can be infinite?
:::
