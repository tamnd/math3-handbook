---
title: "Sequences with the same step"
---

Look at these four sequences and at the differences between their neighbours.

| sequence | differences |
|---|---|
| $3, 7, 11, 15, 19, \dots$ | $4, 4, 4, 4, \dots$ |
| $50, 45, 40, 35, \dots$ | $-5, -5, -5, \dots$ |
| $6, 6, 6, 6, \dots$ | $0, 0, 0, \dots$ |
| $1, 4, 9, 16, \dots$ | $3, 5, 7, \dots$ |

In the first three sequences, each term is the term before plus a fixed number: plus 4, plus $-5$, plus 0. The squares in the last row do not have this property. Their differences grow, as @fig:ari-hops shows.

::: figure fig:ari-hops {fig=s20-ari-hops width=0.95}
Two sequences as hops on a number line. (a) The sequence $3, 7, 11, 15, 19$ moves by the same hop of 4 each time. (b) The squares $1, 4, 9, 16$ move by hops of 3, 5 and 7.
:::

## The definition

::: definition def:ari-sequence (Arithmetic sequence)
A sequence $a_1, a_2, a_3, \dots$ is an **arithmetic sequence** if there is a number $d$ such that
$$ a_{n+1} = a_n + d \quad \text{for every } n \ge 1. $$
The number $d$ is the **common difference** of the sequence.
:::

In S8 you called "add $d$" a [[step-rule|step rule]]. An arithmetic sequence is a sequence with the step rule "add $d$", where $d$ is the same at every step. It is fixed by two numbers: the first term $a_1$, which says where we start, and the common difference $d$, which says how we move. The common difference is $d = a_{n+1} - a_n$ for any $n$, so it can be positive, negative or 0.

In the language of Chapter 1, a sequence is arithmetic exactly when its sequence of differences is constant. This gives a test: compute the differences, and check that they are all the same number. A test with a few terms can only show that a sequence is not arithmetic. To show that it is arithmetic, we must know a rule for all the terms.

::: example ex:ari-tests (Four tests)
Which of these sequences are arithmetic?

(a) $2, 5, 8, 11, 14, \dots$ with $a_n = 3n - 1$. (b) $\frac12, \frac56, \frac76, \frac32, \dots$ with $a_n = \frac{2n + 1}{6}$. (c) $1, 2, 4, 8, \dots$ with $a_n = 2^{n-1}$. (d) $10, 7.5, 5, 2.5, \dots$ with $a_n = 12.5 - 2.5n$.

(a) $a_{n+1} - a_n = 3(n + 1) - 1 - (3n - 1) = 3$ for every $n$. It is arithmetic with $d = 3$.

(b) $a_{n+1} - a_n = \frac{2n + 3}{6} - \frac{2n + 1}{6} = \frac26 = \frac13$. It is arithmetic with $d = \frac13$.

(c) The differences are $1, 2, 4, \dots$, so $a_2 - a_1 = 1$ and $a_3 - a_2 = 2$. Two differences are not equal, so the sequence is not arithmetic. It is a geometric sequence, the subject of Chapter 4.

(d) $a_{n+1} - a_n = -2.5$. It is arithmetic with $d = -2.5$.
:::

In (a), (b) and (d) we did not compare a few differences. We computed $a_{n+1} - a_n$ with the letter $n$, so the result holds for every $n$.

::: pitfall pit:ari-few-terms (A few equal differences prove nothing)
The sequence $a_n = n + (n - 1)(n - 2)(n - 3)(n - 4)$ starts $1, 2, 3, 4$, with the differences $1, 1, 1$. But $a_5 = 5 + 4 \cdot 3 \cdot 2 \cdot 1 = 29$. Chapter 1 showed that a finite start can go on in many ways. "The sequence is arithmetic" is a claim about all its terms. A table of terms cannot prove it, but a formula for $a_{n+1} - a_n$ can.
:::

## Patterns with the same step

Many growing patterns of S8 are arithmetic sequences. @fig:ari-houses shows rows of houses made from matches.

::: figure fig:ari-houses {fig=s20-ari-houses width=1}
Rows of 1, 2, 3 and 4 houses made from matches. Neighbours share a wall, so each new house adds 5 matches: a floor, a ceiling, a wall and two matches for the roof.
:::

::: example ex:ari-houses (Houses of matches)
How many matches does a row of $n$ houses need?

The first house needs 6 matches: 4 for the square and 2 for the roof. Each new house shares a wall with the house before it, so it adds $6 - 1 = 5$ matches. The counts $6, 11, 16, 21, \dots$ are an arithmetic sequence with $a_1 = 6$ and $d = 5$. In the next section we prove that its $n$-th term is $5n + 1$. A row of 40 houses needs 201 matches.
:::

New arithmetic sequences come from old ones by adding and by multiplying with a number.

::: proposition prop:ari-combine (Sums and multiples)
Let $a_1, a_2, \dots$ be an arithmetic sequence with common difference $d$, and let $b_1, b_2, \dots$ be an arithmetic sequence with common difference $e$. Let $c$ be a number. Then the sequence $a_n + b_n$ is arithmetic with common difference $d + e$, and the sequence $c \, a_n$ is arithmetic with common difference $cd$.
:::

::: proof
For every $n \ge 1$,
$$ (a_{n+1} + b_{n+1}) - (a_n + b_n) = (a_{n+1} - a_n) + (b_{n+1} - b_n) = d + e, $$
and $c \, a_{n+1} - c \, a_n = c(a_{n+1} - a_n) = cd$. Both differences are the same for every $n$.
:::

For example, the whole numbers $1, 2, 3, \dots$ are arithmetic with $d = 1$. Times 2 they give the even numbers $2, 4, 6, \dots$, and the odd numbers $1, 3, 5, \dots$ are the even numbers plus the constant sequence $-1, -1, -1, \dots$. The numbers that leave the remainder 2 on division by 5 are $2, 7, 12, 17, \dots$, with $d = 5$.

::: check chk:ari-same-step
1. Which of these are arithmetic? Give $d$ where it exists. (a) $9, 13, 17, 21, \dots$ with $a_n = 4n + 5$; (b) $1, -1, 1, -1, \dots$ with $a_n = (-1)^{n+1}$; (c) $0.2, 0.5, 0.8, 1.1, \dots$ with $a_n = 0.3n - 0.1$.
2. Write the first five terms of the arithmetic sequence with $a_1 = 4$ and $d = -3$.
3. A sequence starts $5, 10, 15$. Must its next term be 20? Explain.
4. Use @prop:ari-combine: if $a_n$ is arithmetic with $d = 3$, what is the common difference of $5 - 2a_n$?
:::
