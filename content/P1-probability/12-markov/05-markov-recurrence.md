---
title: Recurrence and transience
---

A chain started at $i$ may come back to $i$ for sure, or it may have a positive chance of leaving for ever. This section separates the two cases with a test on the numbers $P^n(i, i)$. It then answers a question of George Pólya: does a random walk on the lattice come back to its start?

## Returns to a state

For a state $i$, the return time is
$$ T_i = \min\{n \ge 1 : X_n = i\} , $$
with $T_i = \infty$ if the chain never comes back. Note $n \ge 1$: the time 0 does not count, unlike the hitting time of Section 4. Let $f_i = \mathbb{P}_i(T_i < \infty)$ be the return probability.

::: definition def:recurrent-state (Recurrent and transient states)
A state $i$ is **recurrent** if $f_i = 1$, so that the chain started at $i$ comes back to $i$ with probability 1. It is **transient** if $f_i < 1$.
:::

A recurrent state is visited again and again. A transient state is visited only finitely often.

::: proposition prop:markov-returns-geometric (The number of returns)
Let $R_i$ be the number of times $n \ge 1$ with $X_n = i$. Then $\mathbb{P}_i(R_i \ge k) = f_i^k$ for each $k \ge 0$. So if $i$ is recurrent, $R_i = \infty$ with probability 1. If $i$ is transient, $R_i$ is finite with probability 1, and $\mathbb{P}_i(R_i = k) = f_i^k (1 - f_i)$: the number of returns is geometric with the mean $\frac{f_i}{1 - f_i}$.
:::

::: proof
Induction on $k$; the case $k = 0$ is clear. Let $A_m$ be the event that the $k$-th return to $i$ happens at the time $m$. It depends only on $X_0, \dots, X_m$, and $A_m \subset \{X_m = i\}$. Given $A_m$ with $\mathbb{P}_i(A_m) > 0$, the chain after $m$ is the chain started at $i$, by @prop:markov-restart. So it returns once more with probability $f_i$, and
$$ \mathbb{P}_i(R_i \ge k + 1) = \sum_m \mathbb{P}_i(A_m) \, f_i = \mathbb{P}_i(R_i \ge k) \, f_i = f_i^{k+1} . $$
The event $\{R_i = \infty\}$ is the intersection of the events $\{R_i \ge k\}$, which decrease in $k$. By the continuity of probability, $\mathbb{P}_i(R_i = \infty) = \lim f_i^k$, which is 1 for $f_i = 1$ and 0 for $f_i < 1$. The law and the mean of $R_i$ for $f_i < 1$ follow from $\mathbb{P}_i(R_i = k) = f_i^k - f_i^{k+1}$ and the tail formula (@prop:tail-formula): $\mathbb{E}_i[R_i] = \sum_{k \ge 1} f_i^k = \frac{f_i}{1 - f_i}$.
:::

The return probability $f_i$ is hard to compute directly. The numbers $P^n(i, i)$ are easier, and the next theorem connects the two.

::: theorem thm:recurrence-criterion (Recurrence criterion)
A state $i$ is recurrent if and only if
$$ \sum_{n=0}^{\infty} P^n(i, i) = \infty . $$
If $i$ is transient, the sum is $\frac{1}{1 - f_i}$.
:::

::: proof
Write $u_n = P^n(i, i)$ and $g_m = \mathbb{P}_i(T_i = m)$ for $m \ge 1$, so $u_0 = 1$ and $\sum_m g_m = f_i$. For $n \ge 1$, split the event $\{X_n = i\}$ by the time $m \le n$ of the first return. Given $T_i = m$, the chain starts again at $i$ at the time $m$, by @prop:markov-restart, so it is at $i$ at the time $n$ with probability $u_{n-m}$. Thus
$$ u_n = \sum_{m=1}^{n} g_m \, u_{n-m} \qquad (n \ge 1) . $$ {#eq:markov-renewal}
Let $U_N = \sum_{n=0}^{N} u_n$. Add @eq:markov-renewal over $n = 1, \dots, N$ and collect the terms with the same $m$:
$$ U_N - 1 = \sum_{m=1}^{N} g_m \, U_{N-m} . $$ {#eq:markov-renewal-sum}
Each $U_{N-m}$ is at most $U_N$, so $U_N - 1 \le f_i U_N$.

If $f_i < 1$, this gives $U_N \le \frac{1}{1 - f_i}$ for each $N$. So the series converges, and $i$ is transient with a finite sum.

If $f_i = 1$, suppose that the series converges, with the sum $U$. Fix $M$, and keep only the terms $m \le M$ of @eq:markov-renewal-sum, for $N \ge M$: $U_N - 1 \ge \sum_{m=1}^{M} g_m U_{N-M}$. Let $N \to \infty$: $U - 1 \ge \left(\sum_{m=1}^{M} g_m\right) U$. Let $M \to \infty$: $U - 1 \ge f_i U = U$. This is false, so the series diverges.

For the exact sum in the transient case, let $N \to \infty$ in @eq:markov-renewal-sum. The right side tends to $f_i U$: it is at most $f_i U$, and at least $\sum_{m \le M} g_m U_{N - M}$ for each fixed $M$. So $U - 1 = f_i U$.
:::

By linearity of expectation (@thm:linearity-expectation), $U_N$ is the mean number of visits to $i$ at the times $0, 1, \dots, N$. So the criterion says: $i$ is recurrent when the mean number of visits is infinite.

Recurrence is shared inside a class, like the period.

::: proposition prop:markov-recurrence-class (Recurrence is a class property)
If $i \leftrightarrow j$ and $i$ is recurrent, then $j$ is recurrent. A class that is not closed is transient. A finite closed class is recurrent. In particular, each state of a finite irreducible chain is recurrent.
:::

::: proof
Take $a, b$ with $P^a(j, i) > 0$ and $P^b(i, j) > 0$. By @eq:markov-ck-lower, $P^{a+n+b}(j, j) \ge P^a(j, i) \, P^n(i, i) \, P^b(i, j)$. Add over $n$: the sum of $P^m(j, j)$ is at least the positive constant $P^a(j, i) P^b(i, j)$ times $\sum_n P^n(i, i) = \infty$.

Let $C$ be a class that is not closed: there are $i \in C$ and $j \notin C$ with $P(i, j) > 0$. Then $j$ does not reach $i$, since else $i \leftrightarrow j$. The chain from $i$ goes to $j$ at the first step with probability $P(i, j)$, and from then on it never visits $i$. So $1 - f_i \ge P(i, j) > 0$.

Let $C$ be a finite closed class and $i \in C$. The chain from $i$ stays in $C$, so $\sum_{j \in C} P^n(i, j) = 1$ for each $n$, and $\sum_{j \in C} \sum_n P^n(i, j) = \infty$. A finite sum of series is infinite only if one series is infinite, so $\sum_n P^n(i, j) = \infty$ for some $j \in C$. Take $a$ with $P^a(j, i) > 0$, which exists because $C$ is a class. By @eq:markov-ck-lower, $P^{a+n}(j, j) \ge P^a(j, i) P^n(i, j)$, and adding over $n$ shows $\sum_m P^m(j, j) = \infty$. So $j$ is recurrent, and $i$ is recurrent by the first part.
:::

In the chain of @ex:markov-classes, the states 1 and 2 are transient, and the states 3, 4 and 5 are recurrent. In the gambler's ruin, the states $1, \dots, N - 1$ are transient. A transient state of a finite chain is left for good: the chain spends only finitely many steps in the transient states, and then it is in a closed class.

## Pólya's theorem

In 1921 Pólya asked whether the simple random walk on the lattice $\mathbb{Z}^d$ comes back to its start [@polya1921]. On $\mathbb{Z}^d$ the walk moves to one of the $2d$ neighbours, each with probability $\frac{1}{2d}$. The answer depends on $d$.

::: theorem thm:polya-recurrence (Pólya's theorem)
The simple random walk on $\mathbb{Z}^d$ is recurrent for $d = 1$ and $d = 2$, and transient for $d = 3$.
:::

The walk is irreducible, so by @prop:markov-recurrence-class it is enough to study the state 0. The walk has period 2, so $P^n(0, 0) = 0$ for odd $n$. We need the sizes of $P^{2n}(0, 0)$.

::: lemma lem:markov-central-binomial (The central binomial term)
For $n \ge 1$, let $a_n = \binom{2n}{n} 4^{-n}$. Then
$$ \frac{1}{2 \sqrt n} \le a_n \le \frac{1}{\sqrt{2n + 1}} . $$
:::

::: proof
From $\binom{2n}{n} = \binom{2n-2}{n-1} \frac{(2n)(2n-1)}{n^2}$ we get $a_n = a_{n-1} \frac{2n - 1}{2n}$, and $a_1 = \frac12$. So $a_n = \prod_{k=1}^{n} \frac{2k - 1}{2k}$. For the upper bound, $(2k - 1)^2 \le (2k - 1)(2k + 1)$ gives $\left(\frac{2k - 1}{2k}\right)^2 \le \frac{2k - 1}{2k + 1}$, and the product of these fractions over $k = 1, \dots, n$ telescopes to $\frac{1}{2n + 1}$. For the lower bound, $(2k - 1)^2 \ge (2k - 2) \cdot 2k$ gives $\left(\frac{2k - 1}{2k}\right)^2 \ge \frac{k - 1}{k}$ for $k \ge 2$, and
$$ a_n^2 = \frac14 \prod_{k=2}^{n} \left(\frac{2k - 1}{2k}\right)^2 \ge \frac14 \prod_{k=2}^{n} \frac{k - 1}{k} = \frac{1}{4n} . $$
:::

Stirling's formula (@thm:stirling) gives the exact size: $a_n \sim \frac{1}{\sqrt{\pi n}}$. The bounds of the lemma are enough for the proof.

::: proof
Dimension 1. A walk of $2n$ steps returns to 0 when it has $n$ steps up and $n$ steps down. So $P^{2n}(0, 0) = \binom{2n}{n} 2^{-2n} = a_n \ge \frac{1}{2 \sqrt n}$. The series $\sum \frac{1}{\sqrt n}$ diverges (@prop:p-series), so $\sum_n P^{2n}(0, 0) = \infty$ by comparison (@thm:comparison-test), and 0 is recurrent by @thm:recurrence-criterion.

Dimension 2. Turn the plane by $45°$: for the position $(x, y)$ let $u = x + y$ and $v = x - y$. The four steps $(1, 0)$, $(-1, 0)$, $(0, 1)$, $(0, -1)$ change $(u, v)$ by $(1, 1)$, $(-1, -1)$, $(1, -1)$, $(-1, 1)$, each with probability $\frac14$. So the steps of $u$ and of $v$ are $\pm 1$ with probability $\frac12$ each, and they are independent: each of the four pairs of signs has probability $\frac14 = \frac12 \cdot \frac12$. Thus $u_n$ and $v_n$ are two independent simple random walks on $\mathbb{Z}$. The walk is at $(0, 0)$ exactly when $u = v = 0$, so
$$ P^{2n}(0, 0) = a_n^2 \ge \frac{1}{4n} . $$
The harmonic series diverges, so 0 is recurrent.

Dimension 3, a sketch. A walk of $2n$ steps returns to 0 when it has $i$ steps in each direction of the first axis, $j$ in each direction of the second and $k$ in each direction of the third, with $i + j + k = n$. Count these walks with multinomial coefficients:
$$ P^{2n}(0, 0) = \sum_{i + j + k = n} \frac{(2n)!}{(i! \, j! \, k!)^2} \, 6^{-2n} = a_n \sum_{i + j + k = n} \left( \frac{n!}{i! \, j! \, k!} 3^{-n} \right)^2 . $$
The numbers $q_{ijk} = \frac{n!}{i! j! k!} 3^{-n}$ are the probabilities of a law, the counts of $n$ balls thrown into 3 boxes, so they add up to 1. Hence the sum of their squares is at most their largest value $Q_n$. With Stirling's formula, the largest value is near $i = j = k = \frac{n}{3}$, and $Q_n \le \frac{c}{n}$ for a constant $c$. So $P^{2n}(0, 0) \le a_n \frac{c}{n} \le \frac{c}{n^{3/2}}$, and the series converges by @prop:p-series. So 0 is transient.
:::

The sketch for $d = 3$ leaves out one estimate, the bound on $Q_n$; @exr:markov-polya-three completes it. Dimensions $d \ge 4$ are transient too. In those dimensions the first three coordinates of the walk, watched only at the steps that move them, form the walk on $\mathbb{Z}^3$. The full walk is at the origin only when those coordinates are 0, and they are 0 during only finitely many steps.

Shizuo Kakutani put the result in one sentence: a drunk man finds his way home, but a drunk bird may be lost for ever. @fig:random-walk-1d shows five walks on the line. A path of 1000 steps comes back to 0 about 24 times on average, but the number of returns varies widely from path to path, and one of the five paths never comes back at all.

::: figure fig:random-walk-1d {fig=p1-random-walk-1d width=1}
Five paths of the simple random walk on $\mathbb{Z}$, 1000 steps each, with the dashed curves $\pm 2 \sqrt n$. The paths return to 0 44, 0, 40, 28 and 4 times. The mean number of returns in 1000 steps is $\sum_{m=1}^{500} a_m \approx 24.3$. A path with no return has the probability $\binom{1000}{500} 2^{-1000} \approx 0.0252$, and the second path is such a path.
:::

::: figure fig:random-walk-2d-3d {fig=p1-random-walk-2d-3d width=1}
The simple random walk with 5000 steps (a) in the plane and (b) in space, from the dot. The walk in the plane comes back to its start 5 times. The walk in space never comes back. In the plane the mean number of returns grows like $\frac{1}{\pi} \ln n$, without bound. In space it tends to $\frac{f}{1 - f} \approx 0.516$, with the return probability $f \approx 0.3405$.
:::

The return probability in space is $f \approx 0.3405$. George Watson computed it in 1939 as an integral, in his work on lattice sums [@watson1939]. By @prop:markov-returns-geometric, the mean number of returns is $\frac{f}{1 - f} \approx 0.516$. The function `ReturnFraction` of the Go package runs $10^4$ walks of $10^4$ steps each in dimension $d$, and counts the walks that come back. It finds $0.9919$ for $d = 1$, $0.7351$ for $d = 2$ and $0.3388$ for $d = 3$. In dimensions 1 and 2 the fraction tends to 1 as the number of steps grows, but slowly: in the plane the chance of no return by the time $n$ falls only like $\frac{\pi}{\ln n}$.

## Positive and null recurrence

A recurrent state comes back, but the mean time of the return can be infinite.

::: definition def:positive-recurrent (Positive and null recurrence)
A recurrent state $i$ is **positive recurrent** if $\mathbb{E}_i[T_i] < \infty$, and [null recurrent]{.idx} if $\mathbb{E}_i[T_i] = \infty$.
:::

::: example ex:markov-walk-null (The walk on the line is null recurrent)
Let $(X_n)$ be the simple random walk on $\mathbb{Z}$. From 0 the first step goes to $\pm 1$, and by symmetry $\mathbb{E}_0[T_0] = 1 + \mathbb{E}_1[H_{\{0\}}]$. Fix $N \ge 2$. Before the walk from 1 hits 0, it must hit the set $\{0, N\}$, so $H_{\{0\}} \ge H_{\{0, N\}}$. The hitting time of $\{0, N\}$ is the length of the fair gambler's ruin, with the mean $1 \cdot (N - 1)$ by @prop:gamblers-ruin. So $\mathbb{E}_1[H_{\{0\}}] \ge N - 1$ for each $N$, and $\mathbb{E}_0[T_0] = \infty$. The walk comes back for sure, but the mean wait is infinite.
:::

Section 6 shows that in a finite irreducible chain each state is positive recurrent, with $\mathbb{E}_i[T_i] = \frac{1}{\pi(i)}$ for the stationary law $\pi$.

::: pitfall pit:markov-recurrent-mean
"Recurrent" means that the chain comes back with probability 1. It does not mean that the chain comes back soon, or even after a finite mean time. The walk on $\mathbb{Z}$ returns to 0 for sure, but $\mathbb{E}_0[T_0] = \infty$, and in 1000 steps a path fails to return with probability $0.0252$. A simulation of finite length can never prove recurrence: it can only show returns up to the time it stops.
:::

::: check chk:markov-recurrence
1. Use @lem:markov-central-binomial to show that $P^{2n}(0, 0) \le \frac{1}{\sqrt{2n + 1}}$ for the walk on $\mathbb{Z}$, and compute $P^{4}(0, 0)$.
2. Which states of the gambler's ruin with $N = 3$ are recurrent?
3. A state $i$ has $f_i = \frac34$. What is the mean number of returns to $i$? What is $\sum_n P^n(i, i)$?
:::
