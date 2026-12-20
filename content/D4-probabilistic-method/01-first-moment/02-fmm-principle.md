---
title: The first moment principle
---

The proof of @thm:fmm-erdos-tournament has a pattern that this volume uses again and again. We choose a random object, we count the bad features of it, and we show that the mean count is less than 1. This section states the pattern, recalls its two tools from D1 and P1, and uses it to sharpen the lower bound for the Ramsey numbers.

## Counts and their means

Let $A_1, \dots, A_m$ be events in a probability space, and let $X = \mathbf{1}_{A_1} + \dots + \mathbf{1}_{A_m}$ be the number of them that occur. Each [[indicator-variable|indicator]] has the mean $\mathbb{E}\,\mathbf{1}_{A_i} = P(A_i)$. By linearity of expectation (@thm:linearity-expectation, and @thm:linearity-expectation-finite on a finite space),
$$
\mathbb{E} X = P(A_1) + \dots + P(A_m).
$$ {#eq:fmm-mean-count}
This holds for any events, independent or not, and we never need the law of $X$.

A random variable on a finite space takes a value at least its mean and a value at most its mean (@prop:dp-first-moment). The same holds on any probability space where $\mathbb{E} X$ exists. For a count we have a sharper form. A count takes its values in $\{0, 1, 2, \dots\}$, so $X > 0$ means $X \ge 1$, and Markov's inequality (@thm:markov-inequality) gives
$$
P(X > 0) = P(X \ge 1) \le \mathbb{E} X.
$$ {#eq:fmm-first-moment}
So if $\mathbb{E} X < 1$, then $P(X = 0) > 0$, and some outcome has none of the events $A_i$. The union bound (@thm:union-bound) is @eq:fmm-first-moment for the count of the events that occur.

::: remark rem:fmm-method
The **first moment method** proves that an object with a property exists in four steps. First, choose a probability space of objects. Second, write the number of bad features of a random object as a sum of indicators $X$. Third, compute $\mathbb{E} X$ with @eq:fmm-mean-count. Fourth, conclude from $\mathbb{E} X < 1$ that some object has no bad feature, or from $\mathbb{E} X \ge t$ that some object has at least $t$ good features. The word "first" refers to the first moment $\mathbb{E} X$; Chapter 3 uses the second moment $\mathbb{E} X^2$.
:::

The method has two forms. The form with $\mathbb{E} X < 1$ proves that a count can be zero, as in @thm:fmm-erdos-tournament. The form with the mean itself proves that a count can be large or small. The large cut of D1 is the second form: a random set of vertices cuts each edge with probability $1/2$, so some set cuts at least half of the edges (@prop:large-cut).

## Monochromatic cliques

Color each edge of the complete graph $K_n$ red or blue by a fair coin. A set of 4 vertices spans a monochromatic $K_4$ when its 6 edges have one color, which has probability $2 \cdot 2^{-6} = 1/32$. Let $X$ be the number of monochromatic $K_4$. By @eq:fmm-mean-count,
$$
\mathbb{E} X = \binom{n}{4} \frac{1}{32}.
$$
For $n = 17$ this is $2380/32 = 74.375$. So some coloring of $K_{17}$ has at most 74 monochromatic $K_4$, and some coloring has at least 75. @fig:fmm-mean compares this mean with the truth.

::: figure fig:fmm-mean {fig=d4-fmm-mean width=0.95}
The number $X$ of monochromatic $K_4$ in colorings of $K_{17}$. (a) The Paley coloring, with the vertices $0, \dots, 16$: the edge $\{i, j\}$ is red when $i - j$ is a nonzero square modulo 17, and blue otherwise. It has no monochromatic $K_4$. (b) The law of $X$ in 2000 random colorings (numpy seed 2), with the mean $\mathbb{E} X = 74.375$ dashed. The sample has no coloring with $X = 0$.
:::

The gap is large. Since $R(4,4) = 18$, some coloring of $K_{17}$ has no monochromatic $K_4$, and the Paley coloring is one. A random coloring is far from it: in the sample of 2000 colorings (numpy seed 2), the fewest monochromatic $K_4$ is 31. The first moment method gives the value 74 and no better. To prove that $X$ can be zero, we need a mean below 1, and here the mean is above 1 for every $n \ge 7$.

## Ramsey numbers

The [[ramsey-number|Ramsey number]] $R(k,k)$ is the least $n$ such that every red and blue coloring of the edges of $K_n$ has a monochromatic $K_k$. Erdős proved $R(k,k) > 2^{k/2}$ for $k \ge 3$ by counting colorings (@thm:erdos-lower-bound), and D1 gave the same proof with a random graph (@prop:dp-random-graph). It is the first moment method: the mean number of monochromatic $k$-sets in a random coloring of $K_n$ is
$$
\mathbb{E} X = \binom{n}{k} 2^{1 - \binom{k}{2}},
$$ {#eq:fmm-ramsey-mean}
and $\mathbb{E} X < 1$ gives a coloring with no monochromatic $K_k$, so $R(k,k) > n$. D1 bounded $\binom{n}{k}$ by $n^k/k!$ and then dropped the factor $k!$. A better bound on $k!$ gives more.

::: proposition prop:fmm-ramsey-sharper (A sharper Ramsey bound)
Let $k \ge 2$. Then $R(k,k) > n$ for every integer $n$ with
$$
n \le 2^{-1/k} \frac{k \, 2^{k/2}}{e \sqrt{2}}.
$$
Hence $R(k,k) > (1 + o(1)) \, k \, 2^{k/2} / (e \sqrt{2})$ as $k \to \infty$.
:::

::: proof
First, $k! > (k/e)^k$ for $k \ge 1$, since $e^k = \sum_{j \ge 0} k^j/j!$ is larger than its term $k^k/k!$.

If $n < k$, then $K_n$ has no $K_k$ and $R(k,k) > n$. Let $n \ge k$. In a random coloring of $K_n$, the mean number of monochromatic $k$-sets is @eq:fmm-ramsey-mean. With $\binom{n}{k} \le n^k/k!$ and $k! > (k/e)^k$,
$$
\binom{n}{k} 2^{1 - \binom{k}{2}} < 2 \left(\frac{e n}{k}\right)^k 2^{-k(k-1)/2} = 2 \left(\frac{e n \, 2^{-(k-1)/2}}{k}\right)^k.
$$
The bound on $n$ says $e n \, 2^{-(k-1)/2}/k \le 2^{-1/k}$, so the right side is at most $2 \cdot 2^{-1} = 1$. So the mean is less than 1, and by @eq:fmm-first-moment some coloring of $K_n$ has no monochromatic $K_k$. Hence $R(k,k) > n$.

The largest such $n$ is the integer part of $2^{-1/k} k 2^{k/2}/(e\sqrt 2)$, which is at least this number minus 1. Since $2^{-1/k} \to 1$, we get $R(k,k) > (1 + o(1)) k 2^{k/2}/(e\sqrt 2)$.
:::

The curve $k 2^{k/2}/(e\sqrt 2)$ is larger than $2^{k/2}$ by the factor $k/(e\sqrt 2) \approx 0.26 k$, so the curve lies above $2^{k/2}$ for $k \ge 4$, and the proposition beats Erdős's bound from $k = 5$ on. @fig:fmm-ramsey compares the bounds. The exact mean @eq:fmm-ramsey-mean does a little better than the proposition: the largest $n$ with $\mathbb{E} X < 1$ is $6$, $11$, $17$ and $27$ for $k = 4, 5, 6, 7$, and $5817$ for $k = 20$.

::: figure fig:fmm-ramsey {fig=d4-fmm-ramsey width=0.85}
Bounds for $R(k,k)$ on a logarithmic scale with base 2, for $k = 3, \dots, 20$. The dots are the largest $n$ with $\binom{n}{k} 2^{1 - \binom{k}{2}} < 1$. They follow the curve $k 2^{k/2}/(e\sqrt 2)$ of @prop:fmm-ramsey-sharper and stay above the dashed curve $2^{k/2}$. The upper curve is the bound $\binom{2k-2}{k-1}$ of @thm:ramsey-upper-bound. The hollow dots are $R(k,k) - 1$ for $k = 3, 4$, and the known range for $k = 5$.
:::

The known values are $R(3,3) = 6$ and $R(4,4) = 18$, and $43 \le R(5,5) \le 46$. The gap between $2^{k/2}$ and the upper bound $4^k$ of @thm:ramsey-upper-bound is still open in its exponent: nobody has found a constant $c > 1/2$ with $R(k,k) > 2^{ck}$ for large $k$. Chapter 2 gains a factor $\sqrt 2$ by deleting bad cliques, and Chapter 5 gains a factor 2 with the local lemma [@spencer1977]. No construction is known that comes close: the best explicit colorings without a monochromatic $K_k$ have far fewer than $2^{k/2}$ vertices.

::: check chk:fmm-principle
1. Let $X$ count the fixed points of a random permutation of $\{1, \dots, n\}$. What is $\mathbb{E} X$?
2. A count $X$ has $\mathbb{E} X = 0.3$. What does @eq:fmm-first-moment say about $P(X = 0)$?
3. What is the mean number of monochromatic triangles in a random coloring of $K_5$? Does it prove $R(3,3) > 5$?
:::
