---
title: Derangements
---

At a party, $n$ guests leave their hats at the door. At the end the hats come back in a random order. In how many of the $n!$ orders does nobody get their own hat? This question was asked and answered by P. R. de Montmort and N. Bernoulli early in the eighteenth century, and it was the first great success of inclusion and exclusion.

## Permutations with no fixed point

Number the guests and their hats $1, \dots, n$. A return of the hats is a permutation $\sigma$ of $[n]$: guest $i$ gets hat $\sigma(i)$. Guest $i$ gets their own hat when $\sigma(i) = i$.

::: definition def:derangement (Derangement)
Let $\sigma$ be a permutation of a finite set $A$. A fixed point of $\sigma$ is an element $a \in A$ with $\sigma(a) = a$. A **derangement** of $A$ is a permutation of $A$ with no fixed point. We write $D_n$ for the number of derangements of $[n]$.
:::

::: lean def:derangement
:::

The identity permutation of $[n]$ is not a derangement when $n \ge 1$, since each element is a fixed point. The permutation $\sigma$ of $[4]$ with $\sigma(1), \sigma(2), \sigma(3), \sigma(4) = 2, 1, 4, 3$, which we write as the word 2143 as in Chapter 2, is a derangement. The word 2134 is not, since $\sigma(3) = 3$. The only permutation of $\varnothing$ is the empty function, and it has no fixed point, so $D_0 = 1$. Also $D_1 = 0$, $D_2 = 1$ (the word 21) and $D_3 = 2$ (the words 231 and 312). @fig:ie-hats lists the derangements of $[4]$.

::: figure fig:ie-hats {fig=d1-derangements-hats width=0.85}
The nine derangements of $[4]$. In each panel a line joins guest $i$ (above) to the hat $\sigma(i)$ that guest gets (below), and no line goes straight down. The words under the panels are in lexicographic order.
:::

## The count

::: theorem thm:derangement-count (Counting derangements)
For each $n \ge 0$,
$$ D_n = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!} = n! \left( 1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \dots + \frac{(-1)^n}{n!} \right) . $$ {#eq:ie-derangements}
:::

::: proof
Let $U$ be the set of permutations of $[n]$, and for $i \in [n]$ let $A_i$ be the set of permutations with $\sigma(i) = i$. The derangements are the permutations in none of the $A_i$. For $J \subseteq [n]$, a permutation lies in $A_J$ when it fixes each element of $J$. Such a permutation is the same as a permutation of the other $n - \lvert J \rvert$ elements, since it must send $[n] \setminus J$ onto itself. So $\lvert A_J \rvert = (n - \lvert J \rvert)!$ by @thm:count-permutations, which depends only on $\lvert J \rvert$. By @cor:ie-symmetric,
$$ D_n = \sum_{k=0}^{n} (-1)^k \binom{n}{k} (n - k)! = \sum_{k=0}^{n} (-1)^k \frac{n!}{k!} . $$
:::

::: lean thm:derangement-count
:::

For $n = 4$ the formula gives $24 - 24 + 12 - 4 + 1 = 9$, in agreement with @fig:ie-hats. The first values are below.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $D_n$ | 1 | 0 | 1 | 2 | 9 | 44 | 265 | 1854 | 14833 |

The formula also gives a quick way to pass from one value to the next.

::: proposition prop:ie-derangement-step (A first recurrence)
For $n \ge 1$, $D_n = n D_{n-1} + (-1)^n$.
:::

::: proof
By @eq:ie-derangements, $D_n$ is the sum of $(-1)^k n!/k!$ for $k = 0, \dots, n$. The terms with $k \le n - 1$ are $n$ times the terms of $D_{n-1}$, since $n!/k! = n \cdot (n-1)!/k!$. The last term is $(-1)^n n!/n! = (-1)^n$.
:::

::: lean prop:ie-derangement-step
:::

So $D_5 = 5 \cdot 9 - 1 = 44$ and $D_6 = 6 \cdot 44 + 1 = 265$. @exr:ie-derangement-recurrence proves a second recurrence by counting, without the formula, and Chapter 7 finds the formula again with a generating function.

::: example ex:ie-fixed-points (Exactly $k$ fixed points)
How many permutations of $[n]$ have exactly $k$ fixed points? Choose the set $K$ of fixed points in $\binom{n}{k}$ ways. The permutation must then move every element of $[n] \setminus K$, and it maps this set onto itself, so it is a derangement of a set with $n - k$ elements. By the product rule there are $\binom{n}{k} D_{n-k}$ such permutations. For $n = 4$ the counts for $k = 0, 1, 2, 3, 4$ are $9$, $4 \cdot 2 = 8$, $6 \cdot 1 = 6$, $4 \cdot 0 = 0$ and $1$. They add up to $24 = 4!$, as they must, and no permutation has exactly $n - 1$ fixed points.
:::

The tests of `examples/D1/sieve` compute $D_n$ by @prop:ie-derangement-step and compare it with a count of all permutations for $n \le 9$. The example in the same package prints

```text
[0 1 2 9 44 265 1854 14833 133496 1334961]
```

for $D_1, \dots, D_{10}$.

::: check chk:ie-derangements
1. List the derangements of $[3]$ as words.
2. Compute $D_7$ from the table and @prop:ie-derangement-step.
3. How many permutations of $[5]$ have exactly two fixed points?
:::

## The proportion $1/e$ {#sec:ie-derangement-limit link=N1}

This part uses the number $e$ and the [[exponential-function|exponential function]] of N1, and nothing later in the chapter depends on it. Divide @eq:ie-derangements by $n!$:
$$ \frac{D_n}{n!} = \sum_{k=0}^{n} \frac{(-1)^k}{k!} . $$
The right side is a partial sum of the series of $\exp(-1) = 1/e$ (N1, @prop:elem-exp-one and @thm:exp-add). If the hats come back in a random order with all orders equally likely, $D_n / n!$ is the chance that nobody gets their own hat, and it tends to $1/e \approx 0.3679$.

::: proposition prop:ie-derangement-limit (Derangements and $1/e$)
For each $n \ge 1$,
$$ \left\lvert \frac{D_n}{n!} - \frac{1}{e} \right\rvert \le \frac{1}{(n+1)!} , $$
and $D_n$ is the integer nearest to $n!/e$.
:::

::: proof
The series $\sum_k (-1)^k / k!$ is an [[alternating-series|alternating series]] whose terms $1/k!$ decrease to 0. By the alternating series test (N1, @thm:alternating-series-test) the distance from its sum $1/e$ to the partial sum up to $k = n$ is at most the next term, $1/(n+1)!$. Multiply by $n!$: $\lvert D_n - n!/e \rvert \le 1/(n+1)$, which is less than $1/2$ for $n \ge 2$. For $n = 1$, $D_1 = 0$ and $1/e < 1/2$. So no integer other than $D_n$ is as close to $n!/e$.
:::

::: lean prop:ie-derangement-limit
:::

@fig:ie-ratio shows how fast the proportion settles. Already for 6 guests the chance that nobody gets their own hat is $265/720 = 0.3681$, and with a hundred guests it is the same to more than one hundred decimal places. The answer hardly depends on the number of guests, which surprises most people the first time they meet it.

::: figure fig:ie-ratio {fig=d1-derangement-ratio width=0.8}
The proportion $D_n / n!$ for $n = 1, \dots, 10$ and the dashed line at $1/e$. The proportions lie above and below the line in turn, at distance at most $1/(n+1)!$.
:::
