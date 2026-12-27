---
title: Half a bit for each bit
---

You toss a fair coin 1000 times and want to store the results. But you have room for 500 bits only. Chapter 1 says that you cannot keep everything, because the entropy is 1000 bits. So you accept errors, and you want as few of them as possible.

The first idea is to store the first 500 results and to guess the others. Each guess is wrong with the chance $\frac12$. That makes 250 errors in the mean, a share of 0.25.

Can we do better? We look at a smaller case, with one stored bit for three results.

::: example ex:ratd-three-bits (Three tosses in one bit)
If we store the first of three bits and guess the two others, we make 1 error in the mean. Now store the *majority* of the three bits, and give back three copies of it. The words 000 and 111 come back without an error. Each of the six other words has one bit that differs from its majority. So the mean number of errors is $\frac68 = 0.75$, a share of 0.25.

The rate is $\frac13$ in both cases, and the share of errors falls from 0.333 to 0.25.
:::

The majority uses the stored bit in a better way. The first plan tells the whole truth about one place and nothing about the others. The second plan spreads the errors over all places. It pays with a small lie about each bit, and no place is a pure guess.

For 1000 bits the same idea goes much further. Fill a table with $2^{500}$ words of 1000 bits, all by coin tosses. To store a word, look for the closest word in the table and keep its number. This number has 500 bits. The distance to the closest word is the number of errors.

::: proposition prop:ratd-random-table (The error of a random table) {lean="none: not in Mathlib"}
Draw $M$ words of $n$ fair bits, all bits independent. Let $V_t = 2^{-n} \sum_{k=0}^t \binom nk$ be the chance that a random word differs from a given word at $t$ places or fewer. For each word $x^n$ the mean distance to the closest word of the table is
$$ \sum_{t=0}^{n-1} (1 - V_t)^M . $$ {#eq:ratd-random-table}
:::

::: proof
Let $N$ be the smallest distance. It has values in $\{0, \ldots, n\}$, so $\mathbb{E} N = \sum_{t=0}^{n-1} \mathbb{P}(N > t)$. The event $N > t$ says that each of the $M$ independent words has a distance of more than $t$ from $x^n$. This has the chance $(1 - V_t)^M$.
:::

The program computes the sum for $M = 2^{n/2}$, that is, for half a bit for each bit.

| $n$ | 10 | 20 | 100 | 1000 | 10,000 |
| --- | --- | --- | --- | --- | --- |
| mean errors | 1.84 | 3.06 | 12.19 | 111.72 | 1102.5 |
| share | 0.1845 | 0.1531 | 0.1219 | 0.1117 | 0.1103 |

So 500 bits are enough for 1000 results with 112 errors in the mean, and not 250. We gave no thought to the choice of the table. A better table could make fewer errors. How many fewer? The answer is one of the results of this chapter: no method at all makes fewer than 110.02 errors in the mean. The share $D = 0.11003$ is the solution of
$$ 1 - h(D) = \frac12 , $$ {#eq:ratd-half}
where $h$ is the binary entropy. For words of any length the share cannot fall below this number, and for long words we come as close to it as we like.

There is a price, as in Chapter 9. Nobody can search a table with $2^{500}$ rows. The theorem tells us what is possible. It does not tell us how to do it fast.

## What we need for a theory

The example has three parts, and each of them can change.

- *The source.* The tosses are independent. Other sources have other laws, for example a coin with the chance 0.2 or a normal variable.
- *The measure of damage.* We counted wrong bits. For a temperature the square of the difference is more natural, and for a word with a gap a missing letter hurts less than a wrong one.
- *The answers.* The decoder may use letters that the source does not have, such as "unknown".

@sec:ratd-function defines the function $R(D)$ for all of these. @sec:ratd-converse shows that no code beats it, and @sec:ratd-coding shows that codes reach it.

::: check chk:ratd-opening
1. You have one bit for five fair bits and store the majority. What is the mean share of errors? Compare with the plan that stores the first bit.
2. A coin shows heads with the chance 0.1. You store nothing at all. Which share of errors do you make in the best case?
3. Compute @eq:ratd-random-table for $n = 2$ and $M = 2$.
:::
