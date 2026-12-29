---
title: Twenty-three people
---

Twenty-three people meet in a room. Each birthday is one of $365$ days, all days are equally likely, and the birthdays are independent. Then the probability that two of the people share a birthday is $0.5073$. With $22$ people it is $0.4757$. So $23$ is the smallest group in which a shared birthday is more likely than not. In D1 Chapter 15, @prop:birthday gives the exact value. The probability that $k$ people have $k$ different birthdays is

$$ q_k = \prod_{i=0}^{k-1} \Bigl(1 - \frac{i}{365}\Bigr) \le \exp\Bigl(-\frac{k(k-1)}{730}\Bigr) . $$ {#eq:bins-birthday}

For $k = 23$ the product is $0.4927$, and the bound is $e^{-506/730} = 0.5000$. The bound is $\frac{1}{2}$ when $k(k-1) = 730 \ln 2$, and this happens near $k = 23$. @fig:bins-birthday draws the exact probability $1 - q_k$ and the curve $1 - \exp(-k(k-1)/730)$. The two are close, since $1 - x$ is close to $e^{-x}$ for small $x$.

::: figure fig:bins-birthday {fig=d15-bins-birthday width=0.85}
The probability $1 - q_k$ that two of $k$ people share a birthday, for $k = 1, \dots, 60$ (dots), and the curve $1 - \exp(-k(k-1)/730)$ from the bound of @eq:bins-birthday (dashed). The dashed lines mark $k = 23$, where the probability is $0.5073$.
:::

The same count matters in cryptography. A hash function with $N$ values gives two inputs with the same value after about $\sqrt{N}$ random inputs. The volume C9 Cryptography calls this the birthday attack.

Now give each person a ball and each day a bin. A person with a birthday on day $j$ is a ball in the bin $j$. A shared birthday is a bin with two balls. This chapter asks a stronger question: how many balls does the fullest bin hold?

::: definition def:bins-model (Balls into bins) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Let $m \ge 0$ and $n \ge 1$ be integers. In the model of **balls into bins**, $m$ balls are thrown one by one into $n$ bins. Each ball goes into a bin that is chosen uniformly at random from the $n$ bins, and the choices of the $m$ balls are independent. The load $X_j$ of the bin $j$ is the number of balls in it, so $X_1 + \dots + X_n = m$. The **maximum load** is the largest load, $\max_j X_j$.
:::

Each ball is in the bin $j$ with probability $\frac{1}{n}$, independently of the other balls. So the load $X_j$ has the [[binomial-distribution|binomial law]] $\operatorname{Bin}(m, \frac{1}{n})$, with the mean $\frac{m}{n}$. The loads are not independent, since their sum is $m$. In this chapter $m$ is always the number of balls and $n$ the number of bins. Each statement names its $m$ and $n$ again.

The model appears in many places. In a [[hash-table|hash table]] with chaining (D12 Chapter 4), the keys are the balls and the slots are the bins, so the longest chain is the maximum load. When a server farm sends each job to a random server, the jobs are the balls and the servers are the bins. Then the maximum load is the work of the busiest server.

Throw $n = 1000$ balls into $1000$ bins. The mean load is $1$. How full is the fullest bin? Make a guess before you read on. In one run, $367$ bins stayed empty, $369$ bins got one ball, $181$ got two, $66$ got three, $14$ got four and $3$ got five balls. So the maximum load was $5$. Then we threw the balls again with a different rule. Each ball looked at two random bins and went into the one with fewer balls. Now the maximum load was $3$. @fig:bins-loads shows the two runs.

::: figure fig:bins-loads {fig=d15-bins-loads width=0.8}
The number of bins with each load after $1000$ balls are thrown into $1000$ bins. One run uses one random bin per ball. The other run uses two random bins per ball, and the ball goes into the bin with fewer balls. The program draws both runs with the generator `random.Random(2026)` of Python. The largest load is $5$ with one choice and $3$ with two.
:::

The chapter explains both numbers. With one choice the maximum load is about $\ln n/\ln \ln n$. @sec:bins-max-load proves an upper bound of this order, and @sec:bins-poisson proves the lower bound. With two choices the maximum load is about $\ln \ln n/\ln 2$, by @sec:bins-two-choices. For $n = 10^3$ these numbers are $3.574$ and $2.788$. They are only the leading terms, so the runs above give a little more.

The tools come first. @sec:bins-chernoff proves the Chernoff bound for sums of independent coins in the form that small means need. @sec:bins-median uses a related bound to make an estimate reliable by the median of a few copies. @sec:bins-max-load and @sec:bins-poisson bound the maximum load from above and from below, and the second needs the Poisson approximation. @sec:bins-empty counts the empty bins and the balls that are needed to fill every bin. @sec:bins-two-choices proves the bound for two choices by layered induction, and @sec:bins-known states the sharper results that are known.

::: check chk:bins-opening

1. A room holds $23$ people. How many pairs of people are there, and what is the expected number of pairs with a shared birthday?
2. In @def:bins-model with $m$ balls and $n$ bins, what is the law of the load $X_1$? What is its mean?
3. Show that the loads of $m = 1$ ball in $n = 2$ bins are not independent.
:::
