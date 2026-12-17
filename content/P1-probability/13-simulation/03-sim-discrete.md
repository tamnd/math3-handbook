---
title: Discrete laws
---

A law on finitely many values $0, 1, \dots, n - 1$ is a list of probabilities $p(0), \dots, p(n - 1)$. Simulations need such laws all the time: the next state of a Markov chain, the face of a loaded die, a word drawn by its frequency in a text. This section gives two methods. The table method is the inverse transform, and its cost grows with $n$. The alias method of Alastair Walker needs a table that takes some work to build, and then each sample costs a fixed time, whatever $n$ is.

## The table method

The distribution function of the law jumps by $p(i)$ at $i$. Let $c(i) = p(0) + \dots + p(i)$ be the cumulative sums, with $c(n - 1) = 1$. By the switching rule, the quantile function at $u$ is the first $i$ with $u \le c(i)$. So the inverse transform for a discrete law reads: draw $U$, and return the first $i$ with $U < c(i)$. The value $i$ comes out when $c(i - 1) \le U < c(i)$, an interval of the length $p(i)$. Step 3 of @alg:markov-simulate is this method for one row of a transition matrix.

A program can find $i$ in two ways. A linear search runs through $i = 0, 1, 2, \dots$ until $U < c(i)$. It needs $i + 1$ comparisons for the value $i$, so its mean cost is $\mathbb{E}[X] + 1$ comparisons. A binary search in the sorted list $c(0) \le c(1) \le \dots$ needs about $\log_2 n$ comparisons for each sample. The type `Table` of `examples/P1/sampling` keeps the cumulative sums and uses binary search with the function `sort.Search` of Go.

## The alias table

The alias method replaces the search by one uniform choice among $n$ columns. Picture the law as $n$ bars, the bar of $i$ of the height $n \, p(i)$. The mean height is 1. Some bars are higher than 1 and some are lower. Cut pieces from the high bars, and fill the low bars up to the height 1, with this rule: each column receives a piece from at most one other bar. Then each column holds at most two values, its own value at the bottom and one alias at the top.

::: definition def:alias-table (Alias table)
An **alias table** with $n$ columns is a pair of lists $\mathrm{Prob}(0), \dots, \mathrm{Prob}(n - 1)$ in $[0, 1]$ and $\mathrm{Alias}(0), \dots, \mathrm{Alias}(n - 1)$ in $\{0, \dots, n - 1\}$. It gives the law
$$ q(j) = \frac1n \Big( \mathrm{Prob}(j) + \sum_{i \,:\, \mathrm{Alias}(i) = j} \big( 1 - \mathrm{Prob}(i) \big) \Big) , \qquad j = 0, \dots, n - 1 . $$ {#eq:sim-alias-law}
The table is an alias table for the law $p$ if $q = p$.
:::

The sampler draws a column $I$ uniform on $\{0, \dots, n - 1\}$ and a uniform $V$ on $[0, 1)$, independent. It returns $I$ if $V < \mathrm{Prob}(I)$ and $\mathrm{Alias}(I)$ otherwise. The value $j$ comes out in two ways. The column $j$ keeps its own value with the probability $\frac1n \mathrm{Prob}(j)$. And each column $i$ with the alias $j$ gives $j$ with the probability $\frac1n (1 - \mathrm{Prob}(i))$. The total is $q(j)$ of @eq:sim-alias-law. So the sampler draws from $q$, and from $p$ when the table is an alias table for $p$.

::: proposition prop:alias-correct (Every law has an alias table)
Let $p$ be a law on $\{0, \dots, n - 1\}$. Then $p$ has an alias table, and the levelling below builds one in $O(n)$ steps. At most $n - 1$ columns of the table have $\mathrm{Prob}(i) < 1$.
:::

::: lean prop:alias-correct
:::

We leave the proof to @exr:sim-alias-split. Its plan is to show that the heights of the columns that are not yet finished always add up to their number. The algorithm below is the levelling in the form of Michael Vose (1991), who keeps the low and the high values in two lists [@walker1977; @vose1991].

::: algorithm alg:alias-method (The alias method)
Input: a law $p$ on $\{0, \dots, n - 1\}$. Output: an alias table, and one sample for each call of the sampler.

1. For each $i$ set $h(i) = n \, p(i)$. Put $i$ in the list Small if $h(i) < 1$, and in the list Large otherwise.
2. While Small and Large are both not empty:
3. | Take $s$ from Small and $l$ from Large. Set $\mathrm{Prob}(s) = h(s)$ and $\mathrm{Alias}(s) = l$.
4. | Set $h(l) = h(l) - (1 - h(s))$. If $h(l) < 1$, move $l$ from Large to Small.
5. For each $i$ left in Small or Large, set $\mathrm{Prob}(i) = 1$ and $\mathrm{Alias}(i) = i$.
6. To sample: draw $I$ uniform on $\{0, \dots, n - 1\}$ and $V$ uniform on $[0, 1)$. Return $I$ if $V < \mathrm{Prob}(I)$, else $\mathrm{Alias}(I)$.
:::

In exact arithmetic, step 2 stops with both lists empty or with only values of the height exactly 1 left. In floating point, a value can be left with a height such as $0.9999999999999998$, and step 5 sets its column to full. The error is of the size of the rounding error.

The sampler uses one call of `IntN` and one of `Float64`.

```go file=examples/P1/sampling/sampling.go region=alias-sample
i := rng.IntN(len(a.Prob))
if rng.Float64() < a.Prob[i] {
    return i
}
return a.Alias[i]
```

::: example ex:sim-alias-five (A worked example: an alias table for five values)
Take $p = (0.30, 0.25, 0.20, 0.15, 0.10)$ on $\{0, 1, 2, 3, 4\}$. The heights $5 p(i)$ are $1.5, 1.25, 1, 0.75, 0.5$. So Small is $(3, 4)$ and Large is $(0, 1, 2)$, since a height of exactly 1 goes to Large. The Go code takes the last element of each list.

1. $s = 4$, $l = 2$: $\mathrm{Prob}(4) = 0.5$, $\mathrm{Alias}(4) = 2$. Now $h(2) = 1 - 0.5 = 0.5 < 1$, so 2 moves to Small.
2. $s = 2$, $l = 1$: $\mathrm{Prob}(2) = 0.5$, $\mathrm{Alias}(2) = 1$, and $h(1) = 1.25 - 0.5 = 0.75$ moves to Small.
3. $s = 1$, $l = 0$: $\mathrm{Prob}(1) = 0.75$, $\mathrm{Alias}(1) = 0$, and $h(0) = 1.5 - 0.25 = 1.25$.
4. $s = 3$, $l = 0$: $\mathrm{Prob}(3) = 0.75$, $\mathrm{Alias}(3) = 0$, and $h(0) = 1.25 - 0.25 = 1$.
5. Small is empty, and 0 is left in Large: $\mathrm{Prob}(0) = 1$, $\mathrm{Alias}(0) = 0$.

The table is $\mathrm{Prob} = (1, 0.75, 0.5, 0.75, 0.5)$ and $\mathrm{Alias} = (0, 0, 1, 0, 2)$, as @fig:alias-table shows. Check it with @eq:sim-alias-law: the value 0 gets $\frac15 (1 + 0.25 + 0.25) = 0.30$, the value 1 gets $\frac15 (0.75 + 0.5) = 0.25$, the value 2 gets $\frac15 (0.5 + 0.5) = 0.20$, and the values 3 and 4 get $\frac{0.75}{5} = 0.15$ and $\frac{0.5}{5} = 0.10$.
:::

::: figure fig:alias-table {fig=p1-alias-table width=1}
The alias method for $p = (0.30, 0.25, 0.20, 0.15, 0.10)$. (a) The bars of the heights $5 \, p(i)$, with the mean height 1 (dashed). (b) The alias table after the levelling of @ex:sim-alias-five. Each column has the height 1. Its lower part keeps the value $i$, and its upper part, marked with its value, gives $\mathrm{Alias}(i)$. The area of each colour is $5 \, p(i)$, as in (a).
:::

## Which method to use

| method | preparation | one sample | memory |
|---|---|---|---|
| linear search | $O(n)$ | $\mathbb{E}[X] + 1$ comparisons | $n$ numbers |
| binary search | $O(n)$ | about $\log_2 n$ comparisons | $n$ numbers |
| alias table | $O(n)$ | 2 uniform numbers, 1 comparison | $2n$ numbers |

For a law that is used once, the preparation dominates, and a linear search is simplest. For many samples from one law with many values, such as the words of a language model, the alias method is the fastest. When the law changes after each sample, as the rows of a Markov chain do when each row is used a few times, the table method is the usual choice.

::: pitfall pit:sim-modulo-bias (The modulo bias)
A program needs a uniform value in $\{0, \dots, 5\}$ and computes $x \bmod 6$ from a random integer $x$ of 32 bits. The $2^{32}$ values of $x$ do not split into six classes of equal size, because $2^{32} = 6 \cdot 715827882 + 4$. The values 0 to 3 have the probability $715827883 / 2^{32}$ and the values 4 and 5 have $715827882 / 2^{32}$. The bias is small here, but for a range near $2^{31}$ it is near a factor 2. The method `IntN` of Go avoids the bias by rejection, the method of @sec:sim-rejection.
:::

::: check chk:sim-discrete
1. Draw the law $(0.1, 0.2, 0.7)$ on $\{0, 1, 2\}$ by the table method with a linear search, for $U = 0.05$, $0.25$ and $0.95$. What is the mean number of comparisons?
2. An alias table has $\mathrm{Prob} = (1, 0.6, 0.3)$ and $\mathrm{Alias} = (0, 0, 1)$. Find the law that it gives.
3. Why does a column of an alias table never need more than two values?
:::
