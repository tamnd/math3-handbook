---
title: Continuity from below and from above
---

Toss a fair coin again and again. Let $A_n$ be the event "a head comes in the first $n$ tosses". Its complement "the first $n$ tosses are tails" has probability $2^{-n}$, so $\mathbb{P}(A_n) = 1 - 2^{-n}$. The events grow: $A_1 \subseteq A_2 \subseteq A_3 \subseteq \cdots$, and their union is the event $A$ "a head comes at some toss". Is $\mathbb{P}(A)$ the limit $\lim_{n \to \infty} (1 - 2^{-n}) = 1$? The answer is yes, and the reason is countable additivity.

## The theorem

We say that events $A_1, A_2, \ldots$ increase if $A_1 \subseteq A_2 \subseteq A_3 \subseteq \cdots$, and that they decrease if $A_1 \supseteq A_2 \supseteq A_3 \supseteq \cdots$. @fig:ps-cont-below and @fig:ps-cont-above show the two cases for a point uniform in $[0, 1]$, where the probability of an interval is its length. @sec:ps-uniform-interval builds this probability.

::: figure fig:ps-cont-below {fig=p1-continuity-below width=0.9}
Continuity from below. The increasing intervals $A_n = [0, \frac{n}{n+1}]$ have the probabilities $\frac12, \frac23, \frac34, \ldots$. Their union is $A = [0, 1)$, and $\mathbb{P}(A_n)$ increases to $\mathbb{P}(A) = 1$. The hollow end shows that $1$ is not in $A$.
:::

::: theorem thm:continuity-of-probability (Continuity of probability)
Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a probability space.

1. (From below) If $A_1 \subseteq A_2 \subseteq \cdots$ are events and $A = \bigcup_{n=1}^{\infty} A_n$, then $\mathbb{P}(A_n) \to \mathbb{P}(A)$ as $n \to \infty$.
2. (From above) If $A_1 \supseteq A_2 \supseteq \cdots$ are events and $A = \bigcap_{n=1}^{\infty} A_n$, then $\mathbb{P}(A_n) \to \mathbb{P}(A)$ as $n \to \infty$.
:::

::: proof
1. We cut the union into rings, as in the proof of @thm:union-bound. Put $B_1 = A_1$ and $B_k = A_k \setminus A_{k-1}$ for $k \ge 2$. Since the events increase, $B_k$ is the set of the outcomes that enter at step $k$. The rings are pairwise disjoint: if $j < k$, then $B_j \subseteq A_j \subseteq A_{k-1}$, and $B_k$ has no point of $A_{k-1}$. The first $n$ rings make up $A_n$, that is, $A_n = B_1 \cup \cdots \cup B_n$, by induction on $n$. So the union of all rings is $A$. Countable additivity and finite additivity give
$$ \mathbb{P}(A) = \sum_{k=1}^{\infty} \mathbb{P}(B_k) = \lim_{n \to \infty} \sum_{k=1}^{n} \mathbb{P}(B_k) = \lim_{n \to \infty} \mathbb{P}(A_n) . $$
The middle step is the definition of the sum of a series as the limit of its partial sums.
2. Pass to complements. The events $A_n^c$ increase, and by De Morgan's laws (@prop:sets-de-morgan-families) their union is $\left(\bigcap_n A_n\right)^c = A^c$. By part 1, $\mathbb{P}(A_n^c) \to \mathbb{P}(A^c)$. By the complement rule (@thm:probability-properties) this says $1 - \mathbb{P}(A_n) \to 1 - \mathbb{P}(A)$, so $\mathbb{P}(A_n) \to \mathbb{P}(A)$.
:::

::: lean thm:continuity-of-probability
:::

The name says what the theorem means. If the events approach $A$ from inside or from outside, then their probabilities approach $\mathbb{P}(A)$. The probability is a continuous function along monotone families of events. By monotonicity, the numbers $\mathbb{P}(A_n)$ increase in part 1 and decrease in part 2, so the limits are a [[supremum]] and an infimum.

::: figure fig:ps-cont-above {fig=p1-continuity-above width=0.9}
Continuity from above. The intervals $A_n$ have the centre $\frac12$ and the length $\frac1n$, so they shrink. Their intersection is the single point $\frac12$, and $\mathbb{P}(A_n) = \frac1n$ decreases to $\mathbb{P}(\{\frac12\}) = 0$.
:::

## Examples

::: example ex:ps-head-eventually (A head comes, almost surely)
For the coin of the opening, $A_n$ increases to $A$ "a head comes at some toss". By continuity from below, $\mathbb{P}(A) = \lim (1 - 2^{-n}) = 1$. So the event $N = A^c$ "no head ever" has probability 0, as @ex:ps-never-head found with a bound. The same proof works for a coin with $\mathbb{P}(\text{head}) = p > 0$ at each toss: then $\mathbb{P}(A_n) = 1 - (1 - p)^n \to 1$.
:::

::: example ex:ps-point-zero (A point has probability 0)
In @fig:ps-cont-above, $A_n = [\frac12 - \frac{1}{2n}, \frac12 + \frac{1}{2n}]$. These intervals decrease, and their intersection is $\{\frac12\}$: the point $\frac12$ lies in each $A_n$, and a point $x \ne \frac12$ lies outside $A_n$ as soon as $\frac{1}{2n} < |x - \frac12|$. By continuity from above, $\mathbb{P}(\{\frac12\}) = \lim \frac1n = 0$.
:::

::: example ex:ps-worked-limit (A limit of probabilities)
A worked example of the method. A fair die is rolled again and again. Find the probability that a six never comes.

Step 1: name monotone events. Let $C_n$ be "no six in the first $n$ rolls". Then $C_1 \supseteq C_2 \supseteq \cdots$, since no six in $n + 1$ rolls implies no six in $n$ rolls.

Step 2: identify the limit event. The intersection $\bigcap_n C_n$ is "no six in any roll", the event that we want.

Step 3: compute and pass to the limit. $\mathbb{P}(C_n) = (5/6)^n$, so the probability is $\lim (5/6)^n = 0$.
:::

::: pitfall pit:ps-continuity-needs-finite (Continuity from above needs finite total mass)
The proof of part 2 uses $\mathbb{P}(\Omega) = 1$ through the complement rule. For a countably additive set function with the value $\infty$ on $\Omega$, it fails. Let $\mu(A)$ be the number of elements of $A \subseteq \mathbb{N}$. This function is countably additive, but $\mu(\mathbb{N}) = \infty$. The sets $A_n = \{n, n + 1, n + 2, \ldots\}$ decrease to $\varnothing$, but $\mu(A_n) = \infty$ for all $n$, and $\mu(\varnothing) = 0$. Also, the theorem needs monotone events: for events that go up and down, $\mathbb{P}(A_n)$ need not converge.
:::

Continuity is in fact equivalent to countable additivity, once finite additivity holds. @exr:ps-continuity-full asks you to prove this. So the axiom of countable additivity is the same as the statement "probability is continuous", which is often the easier form to believe.

::: check chk:ps-continuity
1. For a point uniform in $[0, 1]$, the intervals $[\frac1n, 1]$ increase. What is their union, and what does continuity from below give?
2. In infinitely many tosses of a fair coin, let $D_n$ be "the first $n$ tosses alternate $H, T, H, T, \ldots$". Find $\mathbb{P}(D_n)$ and the probability that all tosses alternate, starting with $H$.
3. Why can we not apply continuity to $A_n = [0, \frac12]$ for odd $n$ and $A_n = [\frac12, 1]$ for even $n$?
:::
