---
title: Discrete laws
---

A law on finitely many values $0, 1, \dots, n - 1$ is a list of probabilities $p(0), \dots, p(n - 1)$. Simulations need such laws all the time: the next state of a Markov chain, the face of a loaded die, a word drawn by its frequency in a text. This section gives two methods. The table method is the inverse transform, and its cost grows with $n$. The alias method of Alastair Walker needs a table that takes some work to build, and then each sample costs a fixed time, whatever $n$ is.

## The table method

The distribution function of the law jumps by $p(i)$ at $i$. Let $c(i) = p(0) + \dots + p(i)$ be the cumulative sums, with $c(n - 1) = 1$. By the switching rule, the quantile function at $u$ is the first $i$ with $u \le c(i)$. So the inverse transform for a discrete law reads: draw $U$, and return the first $i$ with $U < c(i)$. The value $i$ comes out when $c(i - 1) \le U < c(i)$, an interval of the length $p(i)$. Step 3 of @alg:markov-simulate is this method for one row of a transition matrix.

A program can find $i$ in two ways. A linear search runs through $i = 0, 1, 2, \dots$ until $U < c(i)$. It needs $i + 1$ comparisons for the value $i$, so its mean cost is $\mathbb{E}[X] + 1$ comparisons. This is fast when the large probabilities come first, and slow for $n$ equal values, with the mean cost $\frac{n + 1}{2}$. A binary search in the sorted list $c(0) \le c(1) \le \dots$ needs about $\log_2 n$ comparisons for each sample. The type `Table` of `examples/P1/sampling` keeps the cumulative sums and uses binary search with the function `sort.Search` of Go.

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

::: proof
We prove a stronger claim by induction on the number $m$ of values: let $h(j) \ge 0$ be heights on a set $J$ of $m \ge 1$ values with $\sum_{j \in J} h(j) = m$. Then there are $m$ columns, one for each $i \in J$, each of the height 1. Each column is cut into at most two pieces, a lower piece for $i$ and an upper piece for one other value. The pieces of each value $j$ add up to $h(j)$. At most $m - 1$ columns have two pieces.

For $m = 1$ the single height is 1, and one full column works. Let $m \ge 2$. If all heights are 1, take $m$ full columns. Otherwise some height is below 1, since the mean is 1, and then some height is above 1. Pick $s$ with $h(s) < 1$ and $l$ with $h(l) \ge 1$. Let the column of $s$ have the lower piece $h(s)$ for $s$ and the upper piece $1 - h(s)$ for $l$. Remove $s$ from $J$ and give $l$ the new height $h'(l) = h(l) - (1 - h(s))$. It is at least $h(s) \ge 0$, since $h(l) \ge 1$. The other heights stay. The $m - 1$ remaining values have the heights with the sum $m - h(s) - (1 - h(s)) = m - 1$. By induction they have $m - 1$ columns, with at most $m - 2$ columns in two pieces. Add the column of $s$. Then the value $l$ has the pieces $h'(l) + (1 - h(s)) = h(l)$, the value $s$ has $h(s)$, and the other values are not changed. At most $m - 1$ columns have two pieces.

Apply the claim to $J = \{0, \dots, n - 1\}$ and $h(j) = n \, p(j)$, with the sum $n$. Set $\mathrm{Prob}(i)$ to the height of the lower piece of column $i$ and $\mathrm{Alias}(i)$ to the value of its upper piece, or to $i$ if there is none. The pieces of $j$ add up to $n \, q(j)$ by @eq:sim-alias-law, and to $h(j) = n \, p(j)$ by the claim. So $q = p$. Each step of the induction removes one value with a fixed number of operations, so there are $O(n)$ steps if the program can find a low and a high value at once. Two lists of the low and the high values do this.
:::

The algorithm below is the levelling of the proof in the form of Michael Vose (1991), who keeps the low and the high values in two lists [@walker1977; @vose1991].

::: algorithm alg:alias-method (The alias method)
Input: a law $p$ on $\{0, \dots, n - 1\}$. Output: an alias table, and one sample for each call of the sampler.

1. For each $i$ set $h(i) = n \, p(i)$. Put $i$ in the list Small if $h(i) < 1$, and in the list Large otherwise.
2. While Small and Large are both not empty:
3. | Take $s$ from Small and $l$ from Large. Set $\mathrm{Prob}(s) = h(s)$ and $\mathrm{Alias}(s) = l$.
4. | Set $h(l) = h(l) - (1 - h(s))$. If $h(l) < 1$, move $l$ from Large to Small.
5. For each $i$ left in Small or Large, set $\mathrm{Prob}(i) = 1$ and $\mathrm{Alias}(i) = i$.
6. To sample: draw $I$ uniform on $\{0, \dots, n - 1\}$ and $V$ uniform on $[0, 1)$. Return $I$ if $V < \mathrm{Prob}(I)$, else $\mathrm{Alias}(I)$.
:::

In exact arithmetic, step 2 stops with both lists empty or with only values of the height exactly 1 left. In floating point, a value can be left with a height such as $0.9999999999999998$, and step 5 sets its column to full. The error is of the size of the rounding error. The Go code follows the algorithm line by line.

```go file=examples/P1/sampling/sampling.go region=alias-build
n := len(p)
a := &Alias{Prob: make([]float64, n), Alias: make([]int, n)}
h := make([]float64, n) // the heights n p(i); the mean height is 1
var small, large []int
for i, x := range p {
    h[i] = float64(n) * x
    if h[i] < 1 {
        small = append(small, i)
    } else {
        large = append(large, i)
    }
}
for len(small) > 0 && len(large) > 0 {
    s, l := small[len(small)-1], large[len(large)-1]
    small = small[:len(small)-1]
    a.Prob[s], a.Alias[s] = h[s], l // l fills the top of column s
    h[l] -= 1 - h[s]
    if h[l] < 1 {
        large = large[:len(large)-1]
        small = append(small, l)
    }
}
for _, i := range append(small, large...) {
    a.Prob[i], a.Alias[i] = 1, i // full columns, up to rounding
}
return a, nil
```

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

The test of the package draws $10^5$ samples from this table, with a fixed seed. The counts are $30309$, $24993$, $19993$, $14883$ and $9822$, against the expected $30000$, $25000$, $20000$, $15000$ and $10000$. @sec:sim-testing measures such a fit with the chi-squared statistic. Here it is $7.27$, and a value up to $9.49$ is normal for a correct sampler with five values. The table method gives the counts $29774$, $24874$, $20142$, $15057$ and $10153$, with the statistic $5.90$.

## Which method to use

| method | preparation | one sample | memory |
|---|---|---|---|
| linear search | $O(n)$ | $\mathbb{E}[X] + 1$ comparisons | $n$ numbers |
| binary search | $O(n)$ | about $\log_2 n$ comparisons | $n$ numbers |
| alias table | $O(n)$ | 2 uniform numbers, 1 comparison | $2n$ numbers |

For a law that is used once, the preparation dominates, and a linear search is simplest. For many samples from one law with many values, such as the words of a language model, the alias method is the fastest. When the law changes after each sample, as the rows of a Markov chain do when each row is used a few times, the table method is the usual choice.

For laws on infinitely many values, such as the Poisson law, a table cannot hold all values. The inverse transform with a linear search still works: compute $p(0), p(1), \dots$ by a recursion, here $p(k) = p(k - 1) \lambda / k$, and stop at the first $k$ with $U < c(k)$. The mean cost is $\mathbb{E}[X] + 1 = \lambda + 1$ steps.

::: pitfall pit:sim-modulo-bias (The modulo bias)
A program needs a uniform value in $\{0, \dots, 5\}$ and computes $x \bmod 6$ from a random integer $x$ of 32 bits. The $2^{32}$ values of $x$ do not split into six classes of equal size, because $2^{32} = 6 \cdot 715827882 + 4$. The values 0 to 3 have the probability $715827883 / 2^{32}$ and the values 4 and 5 have $715827882 / 2^{32}$. The bias is small here, but for a range near $2^{31}$ it is near a factor 2. The method `IntN` of Go avoids the bias by rejection, the method of @sec:sim-rejection.
:::

::: check chk:sim-discrete
1. Draw the law $(0.1, 0.2, 0.7)$ on $\{0, 1, 2\}$ by the table method with a linear search, for $U = 0.05$, $0.25$ and $0.95$. What is the mean number of comparisons?
2. An alias table has $\mathrm{Prob} = (1, 0.6, 0.3)$ and $\mathrm{Alias} = (0, 0, 1)$. Find the law that it gives.
3. Why does a column of an alias table never need more than two values?
:::
