---
title: Branching processes
---

Return to the family names of the opening. A man has $\xi$ sons, where $\mathbb{P}(\xi = 0) = \frac14$, $\mathbb{P}(\xi = 1) = \frac14$ and $\mathbb{P}(\xi = 2) = \frac12$. Each son has sons with the same law, independently of everybody else. On average a man has $\frac14 + 2 \cdot \frac12 = 1.25$ sons, so the mean size of a generation grows like $1.25^n$. Yet the family of @fig:gf-branching-tree could also have stopped at once: with the probability $\frac14$ the first man has no son. What is the chance that the name dies out at some time? The same model describes cells that divide or die, neutrons in a chain reaction and a message that each reader forwards to a random number of friends.

## The model

::: definition def:branching-process (Branching process)
Let $(p_k)_{k \ge 0}$ be a probability mass function on $\{0, 1, 2, \ldots\}$, the offspring law, with the pgf $G$. Let $\xi_{n,i}$ for $n \ge 0$ and $i \ge 1$ be independent random variables with this law. Put $Z_0 = 1$ and
$$ Z_{n+1} = \xi_{n,1} + \xi_{n,2} + \cdots + \xi_{n, Z_n} , \qquad n \ge 0 , $$
with $Z_{n+1} = 0$ when $Z_n = 0$. The sequence $Z_0, Z_1, Z_2, \ldots$ is a **branching process**, also called a Galton-Watson process. The **extinction probability** is
$$ q = \mathbb{P}(Z_n = 0 \text{ for some } n) . $$
:::

::: lean def:branching-process
:::

Here $Z_n$ is the size of generation $n$, and $\xi_{n,i}$ is the number of children of the $i$-th member of generation $n$. We write $\mu = \sum_k k p_k$ for the mean number of children, which may be $+\infty$.

The size $Z_{n+1}$ is a random sum. Its number of terms $Z_n$ depends only on the variables $\xi_{m,i}$ with $m < n$, so it is independent of the terms $\xi_{n,1}, \xi_{n,2}, \ldots$. So @prop:gf-random-sum applies with $N = Z_n$ and gives $G_{Z_{n+1}}(s) = G_{Z_n}(G(s))$. Since $G_{Z_0}(s) = s$, induction gives the next proposition.

::: proposition prop:gf-generation-pgf (The pgf of a generation)
Let $G_n$ be the $n$-th iterate of $G$: $G_0(s) = s$ and $G_{n+1}(s) = G_n(G(s))$. Then $G_{Z_n} = G_n$ for each $n$, and $G_{n+1} = G(G_n)$ as well. If $\mu < \infty$, then $\mathbb{E}[Z_n] = \mu^n$.
:::

::: proof
The first claim is the induction above. Composition of functions is associative, so the iterate $G \circ G \circ \cdots \circ G$ with $n + 1$ factors is both $G_n \circ G$ and $G \circ G_n$. For the mean, @prop:gf-random-sum and Wald's identity (@thm:wald-identity) give $\mathbb{E}[Z_{n+1}] = \mathbb{E}[Z_n] \, \mu$, and $\mathbb{E}[Z_0] = 1$.
:::

::: lean prop:gf-generation-pgf
:::

## The probability of extinction

Once $Z_n = 0$, all later generations are empty. So the events $\{Z_n = 0\}$ increase with $n$, and their union is the event of extinction. By the continuity of probability (@thm:continuity-of-probability),
$$ q = \lim_{n \to \infty} \mathbb{P}(Z_n = 0) = \lim_{n \to \infty} G_n(0) . $$
Write $q_n = G_n(0)$, the chance that the family is extinct by generation $n$. Then $q_0 = 0$ and $q_{n+1} = G(G_n(0)) = G(q_n)$. So the numbers $q_n$ come from the iteration of $G$, started at 0.

::: example ex:gf-extinction-example (Example: a family with at most two sons)
For the law of the opening, $G(s) = \frac14 + \frac14 s + \frac12 s^2$. The iteration gives
$$ q_1 = 0.25, \quad q_2 = 0.3438, \quad q_3 = 0.3950, \quad q_4 = 0.4268, \quad q_5 = 0.4478, \quad \ldots $$
The numbers increase and seem to approach $\frac12$. The fixed points of $G$ solve $\frac14 + \frac14 s + \frac12 s^2 = s$, that is $2s^2 - 3s + 1 = 0$, so $s = \frac12$ or $s = 1$. The next theorem shows that $q$ is the smaller one: the name dies out with the probability $\frac12$.
:::

@fig:gf-extinction-fixed-point draws the iteration. Each step goes up to the graph of $G$ and across to the diagonal. The steps stop at the first point where the graph meets the diagonal.

::: figure fig:gf-extinction-fixed-point {fig=p1-extinction-fixed-point width=1}
The extinction probability as a fixed point. (a) The pgf $G(s) = \frac14 + \frac14 s + \frac12 s^2$ and the diagonal. The staircase from $s = 0$ gives $q_1 = G(0)$, $q_2 = G(q_1)$, and so on, and it climbs to the smallest fixed point $q = \frac12$. (b) The numbers $q_n = \mathbb{P}(Z_n = 0)$ for three Poisson offspring laws. For the means 0.8 and 1 they tend to 1, slowly when the mean is 1. For the mean 1.5 they tend to $q \approx 0.417$.
:::

::: theorem thm:extinction-probability (Extinction probability)
Let $Z_0, Z_1, \ldots$ be a branching process with the offspring pgf $G$ and the mean $\mu \in [0, \infty]$, and let $p_1 < 1$.

1. The extinction probability $q$ is the smallest solution of $G(s) = s$ in $[0, 1]$.
2. $q = 1$ if $\mu \le 1$, and $q < 1$ if $\mu > 1$.
:::

::: proof
Part 1. The numbers $q_n$ increase to $q$, and $G$ is continuous on $[0, 1]$ (@prop:gf-pgf-properties). So $q = \lim q_{n+1} = \lim G(q_n) = G(q)$, and $q$ is a fixed point. Let $r \in [0, 1]$ be any fixed point. Then $q_0 = 0 \le r$. If $q_n \le r$, then $q_{n+1} = G(q_n) \le G(r) = r$, because $G$ is increasing. By induction $q_n \le r$ for all $n$, so $q \le r$.

Part 2. Let $h(s) = G(s) - s$ on $[0, 1]$, so that $h(1) = 0$ and $h(0) = p_0 \ge 0$. The fixed points of $G$ are the zeros of $h$.

First let $p_0 + p_1 = 1$. Then $G(s) = p_0 + p_1 s$ and $\mu = p_1 < 1$. Since $p_0 = 1 - p_1 > 0$, the equation $p_0 + p_1 s = s$ has the only solution $s = 1$. So $q = 1$.

Now let $p_k > 0$ for some $k \ge 2$. Then $G''(s) > 0$ for $0 < s < 1$, so $G'$ is strictly increasing on $[0, 1)$, and $G'(s)$ increases to $\mu$ as $s \to 1$ (@prop:gf-pgf-moments). The function $h$ is continuous on $[0, 1]$ and differentiable on $(0, 1)$, with $h' = G' - 1$.

Let $\mu \le 1$, and let $0 \le s < 1$. By the mean value theorem (@thm:mean-value) there is $c \in (s, 1)$ with $h(1) - h(s) = h'(c)(1 - s)$. Here $G'(c) < \mu \le 1$, so $h'(c) < 0$ and $h(s) > h(1) = 0$. So $h$ has no zero in $[0, 1)$, and $q = 1$.

Let $\mu > 1$. Choose $s_0 < 1$ with $G'(s_0) > 1$, and let $s_0 < s < 1$. The mean value theorem gives $c \in (s, 1)$ with $h(1) - h(s) = h'(c)(1 - s)$, and $h'(c) > G'(s_0) - 1 > 0$. So $h(s) < 0$. Since $h(0) \ge 0$, the intermediate value theorem (@thm:intermediate-value) gives a zero of $h$ in $[0, s]$. So $G$ has a fixed point below 1, and $q < 1$ by part 1.
:::

::: lean thm:extinction-probability
:::

The case $p_1 = 1$ is left out because it is trivial: each man has exactly one son, $Z_n = 1$ for all $n$, and $q = 0$ although $\mu = 1$. For the law of the opening $\mu = 1.25 > 1$, and the theorem confirms $q = \frac12$.

## Simulation

The theorem can be tested by simulation. We run the process many times and count the runs that die out. A run cannot go on forever, so we stop it after $n$ generations, or earlier when the generation reaches a size $M$. A large generation is unlikely to die out: each of its $M$ lines dies out independently, so the chance is $q^M$.

::: algorithm alg:branching (Extinction frequency of a branching process)
1. given the offspring law $p_0, \ldots, p_m$, a number $n$ of generations, a cap $M$ and a number $N$ of runs
2. set $e = 0$
3. repeat $N$ times
4. | set $z = 1$
5. | for $g = 1, \ldots, n$, while $0 < z < M$
6. | | draw $z$ values from the offspring law, and set $z$ to their sum
7. | if $z = 0$ then add 1 to $e$
8. return $e / N$, the fraction of runs that died out
:::

::: lean alg:branching
:::

The Go version draws each value by inversion: it compares a uniform number with the partial sums $p_0, p_0 + p_1, \ldots$ of the law.

```go file=examples/P1/branching/branching.go region=simulate
z := 1
for g := 1; g <= gens && z > 0 && z < maxSize; g++ {
    next := 0
    for i := 0; i < z; i++ {
        next += p.Draw(rng) // the children of member i
    }
    z = next
}
if z == 0 {
    extinct++
}
```

The package also computes $q$ as the limit of $q_{k+1} = G(q_k)$ from $q_0 = 0$. For the law of the opening, with $n = 100$, $M = 1000$ and $N = 10000$ runs, the fraction of extinct runs is 0.5026, against $q = \frac12$. @exr:gf-branching-compute asks you to run it for other laws.

::: pitfall pit:gf-critical (A mean of 1 does not keep a population stable)
If each member has on average one child, then $\mathbb{E}[Z_n] = 1$ for every $n$. It is tempting to conclude that the population stays near its first size. But by @thm:extinction-probability it dies out with probability 1 when $p_1 < 1$. The mean stays 1 because the rare families that survive become large.
:::

::: check chk:gf-branching
1. Each cell divides into two cells with the probability $\frac12$ and dies with the probability $\frac12$. Find $\mu$ and the extinction probability.
2. The offspring law is $\operatorname{Bin}(2, \frac34)$. Find the extinction probability.
3. A process starts with three members instead of one, and each starts its own independent family with the same offspring law. Why is the extinction probability $q^3$?
:::
