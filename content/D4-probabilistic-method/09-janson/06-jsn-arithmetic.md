---
title: Random sets of integers
---

Janson's setting needs a random subset of a finite set, and the set need not be the edges of a graph. Here it is a random subset of $[n]$, and the events are its $3$-term arithmetic progressions. The order of the exponent changes at $p = n^{-1/2}$, as it does for the triangles of @prop:jsn-triangle-free.

## Progressions of length 3

A $3$-term progression in $[n]$ is a set $\{a, a + d, a + 2d\} \subseteq [n]$ with $d \ge 1$. Let $N_3$ be their number. For a fixed $d$ there are $n - 2d$ of them, so
$$ N_3 = \sum_{d \ge 1, \; 2d < n} (n - 2d) = \begin{cases} n(n - 2)/4 & \text{for even } n , \\ (n - 1)^2/4 & \text{for odd } n , \end{cases} $$
and $n^2/8 \le N_3 \le n^2/4$ for $n \ge 4$. Let $R$ be the random subset of $[n]$ that holds each number with probability $p$, independently. For each progression $P$ let $A_P$ be the event $P \subseteq R$. Then $\mu = N_3 \, p^3$.

Two progressions are dependent when they share one or two numbers, and then their union has $5$ or $4$ numbers. A number $x$ lies in at most $n - 1$ progressions: at most $(n - x)/2$ start at $x$, at most $(x - 1)/2$ end at $x$, and at most $\min(x - 1, n - x)$ have $x$ in the middle. So a progression $P$ meets at most $3(n - 2)$ others. Two numbers $x < y$ lie in at most three progressions, with the third number $2x - y$, $(x + y)/2$ or $2y - x$. So $P$ shares two numbers with at most $6$ others, and
$$ \Delta \le N_3 \big( 3(n - 2) p^5 + 6 p^4 \big) = \mu \big( 3(n - 2) p^2 + 6p \big) . $$ {#eq:jsn-ap-delta}

::: proposition prop:jsn-progressions (No progression in a random set) {lean="none: rests on thm:jsn-janson"}
Let $X$ be the number of $3$-term progressions in $R$.

1. If $n \ge 81$ and $0 \le p \le 1/(3 \sqrt{n})$, then $e^{-p^3 n^2 / 2} \le \mathbb{P}(X = 0) \le e^{-p^3 n^2 / 16}$.
2. If $n \ge 36$ and $1/(3 \sqrt{n}) \le p \le 1$, then $(1 - p)^n \le \mathbb{P}(X = 0) \le e^{-np/144}$.
:::

::: proof
1. Here $3(n - 2)p^2 + 6p \le 1/3 + 2/\sqrt{n} \le 5/9$, so $\Delta \le 5\mu/9$ by @eq:jsn-ap-delta. So @thm:jsn-janson gives $\mathbb{P}(X = 0) \le e^{-\mu + 5\mu/18} = e^{-13\mu/18}$. With $\mu \ge n^2 p^3 / 8$ and $13/144 \ge 1/16$, this is at most $e^{-p^3 n^2/16}$. For the lower bound, each $\mathbb{P}(A_P) = p^3 \le 1/27$, so @eq:jsn-harris gives $\mathbb{P}(X = 0) \ge e^{-\mu/(1 - p^3)} \ge e^{-2\mu}$, and $2\mu \le n^2 p^3 / 2$.
2. The empty set has no progression, and this gives the lower bound. For the upper bound, $np \ge \sqrt{n}/3 \ge 2$, so $3(n - 2)p + 6 \le 6np$. By @eq:jsn-ap-delta, $\mu^2/\Delta \ge N_3 p^2 / (6np) \ge np/48$. Also $\mu \ge n^2 p^3 / 8 \ge np/72$, since $9np^2 \ge 1$. So @eq:jsn-combined gives $\mathbb{P}(X = 0) \le e^{-np/144}$.
:::

So $-\ln \mathbb{P}(X = 0)$ is of the order $n^2 p^3$ below $p = n^{-1/2}$. Above it, and for $p \le 1/2$, it is of the order $np$, since $(1 - p)^n \ge e^{-2np}$ there. Below the threshold the progressions are rare and nearly independent. Above it, a cheap way to have no progression is to have few numbers in $R$, and this costs a factor $e^{-\Theta(np)}$.

## Numbers for n = 100

For $n = 100$ the program of @fig:jsn-progressions lists the $N_3 = 2450$ progressions, and it counts the dependent pairs. It finds
$$ \Delta = 537632 \, p^5 + 8034 \, p^4 , $$
below the bound $N_3 (294 p^5 + 6 p^4)$ of @eq:jsn-ap-delta. The two sums are equal at $p = 0.0604$. At $p = 0.04$ the bounds are $0.8549$ and $0.8878$, and the estimate is $0.874$.

::: figure fig:jsn-progressions {fig=d4-jsn-progressions width=1}
The probability that a random subset of $[100]$ of density $p$ has no $3$-term progression. The dots are estimates from $20000$ samples for each $p = 0.02, 0.04, \dots, 0.24$ (seed 5): $0.874$ at $p = 0.04$, $0.133$ at $p = 0.12$ and $0.00015$ at $p = 0.24$. The upper curve (blue) is Janson's bound, and its extended form after the dashed line $\Delta = \mu$ at $p = 0.0604$. It is $0.8878$, $0.5512$ and $0.2833$ at the same three points. The lower curve (gray) is the larger of Harris's bound and $(1 - p)^{100}$.
:::

At $n = 100$ the upper bound is far from the estimates for large $p$. The constants of part 2 are weak, but the order $np$ in the exponent is correct.

::: check chk:jsn-arithmetic
1. Count the $3$-term progressions in $[6]$, and compare with $n(n - 2)/4$.
2. Which progressions in $[7]$ contain both $2$ and $4$?
3. Why is the lower bound of part 2 not of the order $e^{-n^2 p^3}$?
:::
