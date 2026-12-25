---
title: The Gilbert-Varshamov bound
---

So far we know what codes cannot do. Now we show that large codes exist. The first proof is the simplest search: choose codewords one after the other, and never go back.

::: theorem thm:cbd-gv (Gilbert-Varshamov bound)
For $1 \le d \le n$ and $q \ge 2$,
$$ A_q(n, d) \ge \frac{q^n}{V_q(n, d - 1)} . $$ {#eq:cbd-gv}
This is the **Gilbert-Varshamov bound**.
:::

::: proof
Choose words $c_1, c_2, \dots$ so that each new word has distance at least $d$ from all earlier ones, as long as such a word exists. The space is finite, so the choice stops with a set of $M$ words. Then every word of the space has distance at most $d - 1$ from some $c_i$. So the $M$ balls of radius $d - 1$ cover the space (@fig:cbd-greedy). Each ball has $V_q(n, d - 1)$ words, so $M \, V_q(n, d - 1) \ge q^n$.
:::

::: lean thm:cbd-gv
:::

::: figure fig:cbd-greedy {fig=d5-cbd-greedy width=1}
The greedy choice, drawn in the plane. Each codeword blocks the ball of radius $d - 1$ around it. The balls may overlap, and the choice stops only when they cover all words.
:::

The proof does not depend on the order in which we look at the words. If we take the binary words in increasing order, as numbers in base two, we get one fixed code for each $n$ and $d$.

::: algorithm alg:cbd-lexicode (Greedy code)
Input: $n \ge 1$ and $1 \le d \le n$. Output: a binary code of length $n$ with all distances at least $d$.

1. Let $C$ be the empty list.
2. For $x = 0, 1, \dots, 2^n - 1$, read as words of length $n$ in base two:
   | if $d(x, c) \ge d$ for all $c$ in $C$, add $x$ to $C$.
3. Return $C$.
:::

::: lean alg:cbd-lexicode
:::

```go file=examples/D5/bounds/bounds.go region=lexicode
var code []uint64
for x := uint64(0); x < 1<<n; x++ {
    keep := true
    for _, c := range code {
        if bits.OnesCount64(x^c) < d {
            keep = false
            break
        }
    }
    if keep {
        code = append(code, x)
    }
}
return code
```

The program compares each of the $2^n$ words with at most $|C|$ codewords. For $n = 7$ and $d = 3$ it returns 16 words. They form a linear code, and the code has the parameters of the Hamming code of A1. For $n = 8$ and $d = 4$ it also returns 16 words, the largest possible number. But a greedy code can be too small. For $n = 9$ and $d = 5$ the program finds 4 words, while $A_2(9, 5) = 6$.

::: example ex:cbd-gap (The gap)
For $n = 10$ and $d = 5$ we have $V_2(10, 4) = 386$, so the lower bound is $1024/386 \approx 2.7$, which means 3 words. The greedy program finds 8, and the largest code has 12 words. For $n = 100$ and $d = 11$ the lower bound is about $2^{55.9}$ and the Hamming bound about $2^{73.8}$.
:::

## Linear codes, one column at a time

The greedy code of the proof is not linear in general. Varshamov's method gives a linear code. It chooses the columns of a check matrix, and @thm:lcod-columns tells which choices are allowed.

::: theorem thm:cbd-varshamov (Varshamov's bound) {lean="none: a construction column by column with a count of the sums of few columns; the proof is long"}
Let $q$ be a prime power, $1 \le k \le n - 1$ and $2 \le d \le n$. If
$$ V_q(n - 1, d - 2) < q^{n - k} , $$ {#eq:cbd-varshamov}
then there is an $[n, k]_q$ code with minimum distance at least $d$.
:::

::: proof
Put $r = n - k$, so $1 \le r \le n - 1$. We choose columns $h_1, \dots, h_n$ in $\mathbb{F}_q^r$ so that no $h_i$ is a linear combination of $d - 2$ or fewer earlier columns.

Take the $r$ unit vectors first. They are independent, so they satisfy the condition. Now let $r < i \le n$, and suppose that $h_1, \dots, h_{i-1}$ are chosen. A combination of at most $d - 2$ of them is given by its $i - 1$ coefficients, a word of length $i - 1$ and weight at most $d - 2$. There are $V_q(i - 1, d - 2) \le V_q(n - 1, d - 2) < q^r$ such words. So the combinations do not fill $\mathbb{F}_q^r$, and we can choose $h_i$ outside (@fig:cbd-varshamov).

Suppose that some $d - 1$ or fewer of the columns are dependent. Then in a relation between them the last column with a nonzero coefficient is a combination of at most $d - 2$ earlier ones, which is impossible. So every $d - 1$ columns are independent. The matrix $H$ with these columns has rank $r$, because of the unit vectors. So it is a check matrix of an $[n, k]_q$ code, and by @thm:lcod-columns its minimum distance is at least $d$.
:::

The theorem says "at least $d$", because the choice may do better than we ask. The two cases that it leaves out are easy. For $d = 1$ every code will do, and for $k = n$ the only code is $\mathbb{F}_q^n$, with $d = 1$.

::: figure fig:cbd-varshamov {fig=d5-cbd-varshamov width=1}
The choice of columns for $q = 2$, $r = 4$ and $d = 4$, after five columns $h_1, \dots, h_5$. The gray columns are 0 and the sums of two chosen columns, so they are blocked. Three columns are free.
:::

::: algorithm alg:cbd-varshamov (Columns of a check matrix)
Input: a prime $p$, $r \ge 1$, $d \ge 2$ and a length $n$. Output: at most $n$ columns of $\mathbb{F}_p^r$, any $d - 1$ of them independent.

1. For each $x \in \mathbb{F}_p^r$ store $w(x)$, the least number of chosen columns that combine to $x$, or $d - 1$ if this number is larger than $d - 2$.
2. Choose the unit vectors, and update $w$ after each choice $h$: for $x \in \mathbb{F}_p^r$ and $a \ne 0$, replace $w(x + ah)$ by $w(x) + 1$ if this is smaller.
3. While there are fewer than $n$ columns and some $x$ has $w(x) = d - 1$:
   | choose the first such $x$ as the next column, and update $w$.
:::

The table has $p^r$ entries, and each new column costs about $p^{r+1}$ steps. For $p = 2$, $r = 4$ and $d = 4$, @thm:cbd-varshamov promises 5 columns, since $V_2(4, 2) = 11 < 16$ and $V_2(5, 2) = 16$. The program finds 8, the check matrix of an $[8, 4, 4]$ code. The proof is pessimistic because many combinations coincide.

## A random linear code

A third proof takes a code at random. It gives a little less than Varshamov's bound, but it shows that most linear codes are as good.

::: proposition prop:cbd-random-linear (Random linear codes) {lean="none: rests on prop:lcod-random-contains"}
Let $q$ be a prime power, $1 \le k \le n$ and $1 \le d_0 \le n$, and let $C$ be a uniformly random $[n, k]_q$ code. Then
$$ \mathbb{P}(C \text{ has minimum distance less than } d_0) \le \frac{(q^k - 1)(V_q(n, d_0 - 1) - 1)}{q^n - 1} . $$ {#eq:cbd-random-linear}
So if $(q^k - 1)(V_q(n, d_0 - 1) - 1) < q^n - 1$, there is an $[n, k]_q$ code with minimum distance at least $d_0$.
:::

::: proof
The minimum distance of $C$ is its least nonzero weight (@thm:lcod-min-weight). So it is less than $d_0$ exactly when $C$ contains one of the $V_q(n, d_0 - 1) - 1$ nonzero words of weight at most $d_0 - 1$. Each of them lies in $C$ with probability $(q^k - 1)/(q^n - 1)$, by @prop:lcod-random-contains. By linearity of expectation (@thm:linearity-expectation-finite) the right side of @eq:cbd-random-linear is the mean number of such words in $C$. By Markov's inequality (@prop:dp-markov) it bounds the probability that there is at least one. If it is less than 1, some code has none.
:::

The word 0 lies in every linear code, so it must not be counted. Here $C$ always has dimension $k$. In the other model of Chapter 2, a uniformly random $k \times n$ matrix $G$, the rank can be smaller than $k$. The argument still works there. If $mG$ has weight at least $d_0 \ge 1$ for every $m \ne 0$, then no nonzero $m$ has $mG = 0$, so $G$ has rank $k$ (@exr:cbd-random-linear).

For $q = 2$, $n = 100$ and $d = 11$, the random code argument gives $k = 55$, and Varshamov's condition gives $k = 59$. The Hamming bound excludes $k \ge 74$.

::: check chk:cbd-gv
1. Compute the Gilbert-Varshamov bound for $A_2(7, 3)$ and compare it with the true value.
2. What does @thm:cbd-varshamov say for $d = 3$ and $q = 2$? Compare with the Hamming codes.
3. In the proof of @thm:cbd-gv, why do we use balls of radius $d - 1$ and not $\lfloor (d - 1)/2 \rfloor$?
:::
