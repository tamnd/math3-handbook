---
title: Series and their partial sums
---

Walk toward a wall 1 metre away. First cover half the distance, then half of what is left, then half of that. After $n$ steps you have walked
$$ s_n = \frac12 + \frac14 + \dots + \frac1{2^n} = 1 - \frac1{2^n} $$
metres, because the part that is left is $1/2^n$. @fig:ser-geometric-squares shows the same sum as pieces of a unit square: each piece is half of what remains. The numbers $s_1, s_2, s_3, s_4$ are $0.5$, $0.75$, $0.875$, $0.9375$. They never reach 1, but they come as close to 1 as we like, so $s_n \to 1$. It is natural to say that the infinite sum $\tfrac12 + \tfrac14 + \tfrac18 + \dots$ equals 1.

::: figure fig:ser-geometric-squares {fig=n1-geometric-squares width=0.5}
The unit square cut into pieces of area $\tfrac12, \tfrac14, \tfrac18, \dots$: each piece is half of what is left. After $n$ pieces the part left over has area $1/2^n$, so the areas add up to 1.
:::

The general idea is the same. We cannot add infinitely many numbers, but we can add the first $n$ of them for each $n$, and then ask whether these finite sums have a limit.

::: definition def:series (Series)
Let $(a_n)_{n \ge 1}$ be a sequence of real numbers. The **series** with the terms $a_n$ is the pair made of this sequence and the sequence of its partial sums (@def:partial-sum). We write it as
$$ \sum_{n=1}^{\infty} a_n \quad\text{or}\quad a_1 + a_2 + a_3 + \cdots . $$
:::

::: lean def:series
:::

::: definition def:partial-sum (Partial sum)
The $n$-th **partial sum** of the series $\sum_{n=1}^\infty a_n$ is the finite sum
$$ s_n = a_1 + a_2 + \dots + a_n = \sum_{k=1}^{n} a_k . $$
:::

::: lean def:partial-sum
:::

::: definition def:series-converges (Convergent series, sum)
The series $\sum_{n=1}^\infty a_n$ is a **convergent series**, or converges, when its sequence of partial sums $(s_n)$ converges. The limit $L = \lim_{n \to \infty} s_n$ is the sum of the series, and we write $\sum_{n=1}^\infty a_n = L$. A series that does not converge diverges. If $s_n \to \infty$ we say that the series diverges to $\infty$ and write $\sum_{n=1}^\infty a_n = \infty$.
:::

::: lean def:series-converges
:::

So a series is a sequence in another form. The terms give the partial sums by addition, $s_n = s_{n-1} + a_n$, and the partial sums give back the terms by subtraction, $a_n = s_n - s_{n-1}$ (with $s_0 = 0$). Each statement about series is a statement about the sequence $(s_n)$, and @def:sequence-limit says what its limit means: for each $\varepsilon > 0$ there is an $N$ such that $|s_n - L| < \varepsilon$ for all $n \ge N$.

The symbol $\sum_{n=1}^\infty a_n$ has two jobs. It names the series, whether it converges or not, and it names the sum when there is one. The context always tells which. A series may also start at $n = 0$ or at another index, as $\sum_{n=0}^\infty r^n$; then $s_n$ is the sum of the terms up to index $n$.

## The geometric series

The walk to the wall is a case of a family that appears in every chapter that follows. For a real number $r$, the **geometric series** with ratio $r$ is
$$ \sum_{n=0}^{\infty} r^n = 1 + r + r^2 + r^3 + \cdots . $$

::: proposition prop:ser-geometric (The geometric series)
Let $r$ be a real number. If $|r| < 1$, the geometric series converges and
$$ \sum_{n=0}^{\infty} r^n = \frac{1}{1 - r} . $$ {#eq:ser-geometric}
If $|r| \ge 1$, the geometric series diverges.
:::

::: proof
For $r \neq 1$, multiply the partial sum $s_n = 1 + r + \dots + r^n$ by $1 - r$. All terms cancel in pairs except the first and the last:
$$ (1 - r)s_n = (1 + r + \dots + r^n) - (r + r^2 + \dots + r^{n+1}) = 1 - r^{n+1} . $$
So $s_n = (1 - r^{n+1})/(1 - r)$. If $|r| < 1$, then $r^{n+1} \to 0$ by @prop:geometric-sequence-limit, and the rules for limits (@thm:limit-algebra) give $s_n \to 1/(1 - r)$.

If $|r| \ge 1$, then $|r^n| = |r|^n \ge 1$ for every $n$, so the terms do not tend to 0. A series whose terms do not tend to 0 diverges, as @prop:ser-terms-to-zero in the next section shows. (For $r = 1$ we can also see it directly: $s_n = n + 1 \to \infty$.)
:::

::: lean prop:ser-geometric
:::

The walk is the case $r = \tfrac12$ without the first term: $\sum_{n=1}^\infty (1/2)^n = 1/(1 - \tfrac12) - 1 = 1$. Two more examples show the formula at work.

::: example ex:ser-decimal (A repeating decimal)
The decimal $0.\overline{36} = 0.363636\ldots$ means the series $\tfrac{36}{100} + \tfrac{36}{100^2} + \tfrac{36}{100^3} + \cdots$. This is $\tfrac{36}{100}$ times the geometric series with $r = \tfrac1{100}$, so its sum is
$$ \frac{36}{100} \cdot \frac{1}{1 - \frac{1}{100}} = \frac{36}{99} = \frac{4}{11} . $$
In the same way $0.999\ldots = \tfrac{9}{10} \cdot \tfrac{1}{1 - 1/10} = 1$. The two decimals $0.999\ldots$ and $1.000\ldots$ name the same real number.
:::

::: example ex:ser-telescoping (A telescoping series)
The terms of $\sum_{n=1}^\infty \frac{1}{n(n + 1)}$ split as $\frac{1}{n(n+1)} = \frac1n - \frac1{n+1}$. In the partial sum each $-\tfrac1{k+1}$ cancels the next $+\tfrac1{k+1}$:
$$ s_n = \Bigl(1 - \frac12\Bigr) + \Bigl(\frac12 - \frac13\Bigr) + \dots + \Bigl(\frac1n - \frac1{n+1}\Bigr) = 1 - \frac{1}{n + 1} . $$
So $s_n \to 1$ and $\sum_{n=1}^\infty \frac{1}{n(n+1)} = 1$. A series whose partial sums collapse like this is called telescoping. It is one of the few kinds of series whose sum we can compute by hand.
:::

::: example ex:ser-grandi (A series with bounded partial sums that diverges)
The partial sums of $1 - 1 + 1 - 1 + \cdots$ are $1, 0, 1, 0, \dots$. They stay between 0 and 1, but they have no limit, so the series diverges. Grouping the terms in pairs as $(1 - 1) + (1 - 1) + \cdots$ gives 0, and grouping as $1 + (-1 + 1) + \cdots$ gives 1. Both groupings are new series with other partial sums, so they say nothing about the original one.
:::

## Rules for convergent series

Two convergent series can be added term by term, and a convergent series can be multiplied by a constant. Both rules come from the same rules for sequences.

::: proposition prop:ser-linear (Sums and multiples of series)
Let $\sum a_n = A$ and $\sum b_n = B$ be convergent series, and let $c$ be a real number. Then $\sum (a_n + b_n)$ and $\sum c\,a_n$ converge, with
$$ \sum_{n=1}^\infty (a_n + b_n) = A + B, \qquad \sum_{n=1}^\infty c\,a_n = cA . $$
:::

::: proof
The partial sums of $\sum (a_n + b_n)$ are $\sum_{k=1}^n (a_k + b_k) = \sum_{k=1}^n a_k + \sum_{k=1}^n b_k$, the sum of the partial sums of the two series. By @thm:limit-algebra they tend to $A + B$. The partial sums of $\sum c\,a_n$ are $c$ times those of $\sum a_n$, and tend to $cA$.
:::

::: lean prop:ser-linear
:::

The first terms of a series change its sum but not its convergence. This lets us say "the terms satisfy this for $n \ge N$" in the tests that follow.

::: proposition prop:ser-tail (A series and its tails)
Let $N \ge 1$. The series $\sum_{n=1}^\infty a_n$ converges exactly when the tail $\sum_{n=N+1}^\infty a_n$ converges, and then
$$ \sum_{n=1}^\infty a_n = (a_1 + \dots + a_N) + \sum_{n=N+1}^\infty a_n . $$
In particular, the tails $\sum_{n=N+1}^\infty a_n$ of a convergent series tend to 0 as $N \to \infty$.
:::

::: proof
For $n > N$ the partial sum $t_n = a_{N+1} + \dots + a_n$ of the tail is $s_n - s_N$, where $s_N$ is a fixed number. So $(t_n)$ converges exactly when $(s_n)$ does, and $\lim t_n = \lim s_n - s_N$. If the sum is $L$, the tail after $N$ has the sum $L - s_N$, which tends to $L - L = 0$.
:::

::: lean prop:ser-tail
:::

::: pitfall pit:ser-sequence-or-series
A series and the sequence of its terms are different things. The sequence $1/n$ converges to 0; the series $\sum 1/n$ diverges, as the next section shows. The sequence $1, -1, 1, -1, \dots$ diverges, and so does the series. When you read "converges", check whether it is said of the terms $a_n$ or of the partial sums $s_n$.
:::

::: check chk:ser-partial-sums
1. Find the first four partial sums of $\sum_{n=1}^\infty (-\tfrac13)^n$, and its sum.
2. Write $0.\overline{7}$ and $0.1\overline{2} = 0.1222\ldots$ as fractions with a geometric series.
3. The partial sums of a series are $s_n = 3 - 2/n$. Find $a_1$, the general term $a_n$ for $n \ge 2$, and the sum.
:::
