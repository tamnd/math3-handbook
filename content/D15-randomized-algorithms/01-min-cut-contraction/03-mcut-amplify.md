---
title: Changing one kind into the other
---

The two kinds of Section 1.2 are close. A Las Vegas algorithm that is stopped in time becomes a Monte Carlo algorithm, and a Monte Carlo algorithm whose answers can be checked becomes a Las Vegas algorithm. Repetition makes the error of a Monte Carlo algorithm as small as we want. This section proves these three facts, and the rest of the chapter uses the third one.

## Stop early

::: proposition prop:mcut-stop-early (Stopping a Las Vegas algorithm early) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Let $A$ be a Las Vegas algorithm with $\mathbb{E}[T(x)] \le \tau(n)$ for each input $x$ of size $n$, where $\tau(n)$ can be computed in $O(\tau(n))$ steps. Let $A'$ run $A$ and count its steps, and let it stop with the answer "fail" when $A$ has made $2\tau(n)$ steps without an answer. Then $A'$ is a Monte Carlo algorithm with a time bound $O(\tau(n))$ and success probability at least $1/2$. Each answer of $A'$ other than "fail" is correct.
:::

::: proof
The counter costs $O(1)$ steps for each step of $A$, so $A'$ stops within $O(\tau(n))$ steps. If $A$ gives an answer within $2\tau(n)$ steps, then $A'$ gives the same answer, and it is correct because $A$ is a Las Vegas algorithm. So $A'$ fails only if $T(x) > 2\tau(n)$. The variable $T(x)$ is nonnegative, so Markov's inequality (@thm:markov-inequality) gives
$$ \mathbb{P}(T(x) > 2\tau(n)) \le \mathbb{P}(T(x) \ge 2\tau(n)) \le \frac{\mathbb{E}[T(x)]}{2\tau(n)} \le \frac{1}{2} . $$
:::

## Check and restart

::: proposition prop:mcut-check-restart (Checking and restarting a Monte Carlo algorithm) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Let $B$ be a Monte Carlo algorithm with time bound $t(n)$ and success probability $q(n) > 0$. Let $C$ be a deterministic algorithm that decides in at most $t'(n)$ steps whether an answer $y$ is correct for an input $x$ of size $n$. Let $B'$ repeat these two steps: run $B$ on $x$ with new random numbers, and give its answer $y$ and stop if $C$ accepts $y$. Then $B'$ is a Las Vegas algorithm, and its expected running time is at most $(t(n) + t'(n))/q(n)$.
:::

::: proof
Fix $x$, write $q = q(n)$, and let $N$ be the number of rounds that $B'$ makes, with $N = \infty$ if it never stops. Round $j$ takes place exactly when $N > j - 1$. This event depends only on the random numbers of the rounds before $j$. Whether round $j$ fails depends only on its own random numbers, and it fails with probability at most $1 - q$. These two sets of numbers are independent, so
$$ \mathbb{P}(N > j) = \mathbb{P}(N > j - 1 \text{ and round } j \text{ fails}) \le (1 - q) \, \mathbb{P}(N > j - 1) . $$
By induction $\mathbb{P}(N > j) \le (1 - q)^j$ for each $j \ge 0$. So $\mathbb{P}(N = \infty) = 0$, and $B'$ stops with probability 1. It gives an answer only when $C$ accepts it, so each answer is correct, and $B'$ is a Las Vegas algorithm.

For the mean of $N$, write $N = \sum_{j \ge 0} [N > j]$, where $[N > j]$ is 1 if $N > j$ and 0 otherwise. The expectation of a sum of nonnegative terms is the sum of their expectations, so
$$ \mathbb{E}[N] = \sum_{j \ge 0} \mathbb{P}(N > j) \le \sum_{j \ge 0} (1 - q)^j = \frac{1}{q} . $$
Each round takes at most $t(n) + t'(n)$ steps, so the time of $B'$ is at most $N (t(n) + t'(n))$, and its mean is at most $(t(n) + t'(n))/q$.
:::

The bound on the time of one round makes the proof short. Suppose instead that we know only that the mean time of a round is at most $s(n)$. The rounds run $B$ and $C$ on the same $x$ with new random numbers, so they are independent and have one law. Let $\mathcal{F}_j$ hold the random numbers of the rounds 1 to $j$. Then $N$ is a stopping time for $(\mathcal{F}_j)$, and $\mathbb{E}[N] \le 1/q(n)$ by the proof above. So the identity of Wald for a sum that is stopped at a stopping time (@thm:mart-wald) gives the bound $s(n)/q(n)$.

::: example ex:mcut-quicksort-restart (Quicksort with a stop and a restart)
Let $n = 1000$, and count comparisons in place of steps. By @thm:srt-quicksort-expected, randomized quicksort makes on average $2 \cdot 1001 \, H_{1000} - 4000 \approx 10985.9$ comparisons on each input of 1000 distinct keys. Let $A'$ stop it with the answer "fail" after $21972 = 2 \cdot 10986$ comparisons. By Markov's inequality, as in the proof of @prop:mcut-stop-early, $A'$ fails with probability at most $1/2$.

Now let $B'$ run $A'$ again with new random numbers until it does not fail. The check of @prop:mcut-check-restart only asks whether the answer is "fail". Its proof gives $\mathbb{P}(N > j) \le 2^{-j}$ for the number $N$ of rounds. Each round makes at most 21972 comparisons, so $B'$ makes more than $20 \cdot 21972 = 439440$ comparisons only if $N > 20$. Hence
$$ \mathbb{P}(B' \text{ makes more than } 439440 \text{ comparisons}) \le 2^{-20} < 10^{-6} . $$
For plain quicksort, Markov's inequality bounds the same event only by $10985.9/439440 \approx 0.025$. The mean of $B'$ is at most $2 \cdot 21972 = 43944$ comparisons, about four times the mean of quicksort. This is the price of the short tail.
:::

For the minimum cut, the only check that this chapter has is the flow method of Section 1.2. It is slower than the contraction algorithm, so the contraction algorithm stays a Monte Carlo algorithm, and we make its error small in another way.

## Repeat

To run a Monte Carlo algorithm with one-sided error $k$ times, with independent random numbers, and to combine the answers so that the result fails only when every run fails, is **amplification by repetition**. For a question with the answers yes and no, where a yes is always correct, we answer yes if some run says yes. For the minimum cut we keep the smallest of the $k$ cuts. For a two-sided error, a vote of the majority of the runs plays this role, and for a numerical estimate the median of the runs does. Chapter 2 proves this median trick, and D14 calls the method error reduction.

::: proposition prop:mcut-amplify (Amplification by repetition) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Let $A$ be a Monte Carlo algorithm with one-sided error and success probability $q = q(n)$. Then $k$ independent runs, combined by amplification by repetition, give a wrong answer with probability at most
$$ (1 - q)^k \le e^{-qk} . $$
So $k \ge \ln(1/\delta)/q$ runs give a wrong answer with probability at most $\delta$, for each $0 < \delta < 1$.
:::

::: proof
The combined answer is wrong only if each of the $k$ runs gives a wrong answer. For a yes that is always correct, a wrong final no means that the true answer is yes and that each run said no. For the minimum cut, the smallest of the $k$ cuts is a minimum cut as soon as one of them is. The runs use independent random numbers, and each run is wrong with probability at most $1 - q$. So all $k$ are wrong with probability at most $(1 - q)^k$.

For the second inequality we show $1 - y \le e^{-y}$ for each real $y$. The function $f(y) = e^{-y} - 1 + y$ has $f(0) = 0$ and $f'(y) = 1 - e^{-y}$, which is negative for $y < 0$ and positive for $y > 0$. So $f$ has its least value 0 at $y = 0$. With $y = q$ and $1 - q \ge 0$ we get $(1 - q)^k \le (e^{-q})^k = e^{-qk}$. Finally $e^{-qk} \le \delta$ holds exactly when $qk \ge \ln(1/\delta)$.
:::

A test with $q = 1/2$ needs $k \ge 2 \ln 10^6 \approx 27.6$ runs for $\delta = 10^{-6}$ by the bound $e^{-qk}$. The exact form $(1/2)^k \le 10^{-6}$ needs only $k \ge 20$, since $2^{20} > 10^6$. The bound $e^{-qk}$ loses little when $q$ is small, and that is the case of the contraction algorithm.

::: check chk:mcut-amplify

1. A Las Vegas algorithm has mean time at most 100 steps on each input. Bound the probability that it needs more than 1000 steps.
2. A Monte Carlo algorithm with one-sided error has $q = 1/3$. How many runs give an error of at most $10^{-3}$ by @prop:mcut-amplify? How many by the exact form $(2/3)^k$?
3. In @prop:mcut-check-restart let $q = 1/4$, $t = 10$ and $t' = 5$. Bound the mean time of $B'$.
:::
