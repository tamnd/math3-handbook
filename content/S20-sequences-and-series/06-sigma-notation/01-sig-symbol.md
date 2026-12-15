---
title: "The sign of a sum"
---

The capital Greek letter $\Sigma$, sigma, is the Greek S. The S stands for "sum". This section explains how the sign works and how to read it aloud.

## The parts of the sign

::: definition def:sig-sigma (Sigma notation)
Let $a_1, a_2, a_3, \dots$ be a sequence, and let $m \le n$ be whole numbers. We write
$$ \sum_{k=m}^{n} a_k = a_m + a_{m+1} + a_{m+2} + \dots + a_n. $$
This way to write a sum is **sigma notation**. The letter $k$ is the **index of summation**. The number $m$ under the sign is the lower limit, and the number $n$ above the sign is the upper limit.
:::

Read $\sum_{k=1}^{20} k^2$ as "the sum of $k^2$ for $k$ from 1 to 20". @fig:sig-parts names the parts. To compute the sum, let $k$ take the values $m, m + 1, m + 2, \dots, n$ in turn. For each value, compute the term. Then add all the terms.

::: figure fig:sig-parts {fig=s20-sig-parts width=0.65}
The parts of $\sum_{k=1}^{6} (2k - 1)$. The index $k$ starts at the lower limit 1 and stops at the upper limit 6. The rule $2k - 1$ gives the term for each $k$.
:::

::: example ex:sig-read (Write out and add)
(a) $\displaystyle\sum_{k=1}^{6} (2k - 1)$. For $k = 1, 2, \dots, 6$ the terms are $1, 3, 5, 7, 9, 11$. The sum is 36.

(b) $\displaystyle\sum_{k=3}^{7} k^2 = 9 + 16 + 25 + 36 + 49 = 135$. Here $k$ starts at 3, not at 1.

(c) $\displaystyle\sum_{j=0}^{4} 3^j = 1 + 3 + 9 + 27 + 81 = 121$. The index is $j$, and it starts at 0. Recall that $3^0 = 1$.

(d) $\displaystyle\sum_{k=1}^{4} \frac{1}{k} = 1 + \frac12 + \frac13 + \frac14 = \frac{25}{12}$.
:::

@fig:sig-unfold shows the work of part (b) as a machine. The index runs through its values in the top row. The rule of the term turns each value into a term in the bottom row. The sign adds the bottom row. The rule is the [[nth-term|formula for the n-th term]] of Chapter 1, with the letter $k$ in place of $n$.

::: figure fig:sig-unfold {fig=s20-sig-unfold width=0.7}
How to compute $\sum_{k=3}^{7} k^2$. The index takes the values 3 to 7, the rule $k^2$ turns each value into a term, and the sign adds the five terms to 135.
:::

## The index is a dummy letter

The letter of the index is not important. The sums $\sum_{k=1}^{4} k^2$ and $\sum_{j=1}^{4} j^2$ both mean $1 + 4 + 9 + 16$. We can use any letter that does not have another meaning in the sum. The usual letters are $i$, $j$, $k$ and $m$. In the same way, the name of a variable in a [[function-machine|function]] of S17 is not important: $f(x) = x^2$ and $f(t) = t^2$ give the same function.

So the index lives only inside the sum. After the sum is computed, the index is gone. The value of $\sum_{k=1}^{n} k$ depends on $n$, but not on $k$. It would make no sense to ask for "the value of the sum when $k = 3$".

The limits can be letters too. In $\sum_{k=1}^{n} a_k$ the upper limit is $n$, so the sum is the [[sum-of-first-terms|sum of the first n terms]] $S_n$ of Chapter 3:
$$ S_n = \sum_{k=1}^{n} a_k. $$
The result of @prop:gau-first-n reads $\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}$ in the new notation.

::: pitfall pit:sig-letters (Index and limit are different letters)
Lan writes $\sum_{k=1}^{n} n = 1 + 2 + \dots + n$. This is wrong. The term $n$ does not contain the index $k$, so all $n$ terms are equal to $n$, and the sum is $n \cdot n = n^2$. The sum $1 + 2 + \dots + n$ is $\sum_{k=1}^{n} k$. Look at the term: the letter that changes from term to term must be the index.
:::

## From three dots to the sign

To write a sum with the sign, find a rule that gives each term from its position. Then find the first and the last position.

::: example ex:sig-write (Find the rule)
(a) $2 + 4 + 6 + \dots + 100$. The terms are $2k$. The first term has $k = 1$ and the last term $100 = 2 \cdot 50$ has $k = 50$. So the sum is $\sum_{k=1}^{50} 2k$.

(b) $5 + 8 + 11 + \dots + 62$. This is an [[arithmetic-sequence]] with the [[common-difference]] 3, so its terms are $3k + 2$. The first term has $k = 1$, and $3k + 2 = 62$ gives $k = 20$. So the sum is $\sum_{k=1}^{20} (3k + 2)$.

(c) $\frac12 + \frac23 + \frac34 + \dots + \frac{9}{10}$. The terms are $\frac{k}{k + 1}$ for $k = 1$ to 9, so the sum is $\sum_{k=1}^{9} \frac{k}{k + 1}$.

(d) $1 - 2 + 3 - 4 + \dots - 10$. The sizes are $k$, and the signs change. The factor $(-1)^{k+1}$ is $+1$ for odd $k$ and $-1$ for even $k$. So the sum is $\sum_{k=1}^{10} (-1)^{k+1} k$, and its value is $-5$.
:::

There is more than one correct answer. Part (b) is also $\sum_{k=0}^{19} (3k + 5)$, with the index from 0 to 19. @sec:sig-counting shows how to go from one form to the other.

The sign $\sum$ does not give a new method to add. It is a short and exact way to say which numbers to add. The three dots ask the reader to guess the rule; the sign states it.

::: check chk:sig-symbol
1. Write out and compute $\sum_{k=2}^{6} (10 - k)$.
2. Write $1 + 8 + 27 + \dots + 1000$ with the sign $\sum$.
3. Write $\frac13 + \frac19 + \frac{1}{27} + \dots + \frac{1}{729}$ with the sign $\sum$.
4. Is $\sum_{k=1}^{5} k^3$ equal to $\sum_{m=1}^{5} m^3$? Why?
:::
