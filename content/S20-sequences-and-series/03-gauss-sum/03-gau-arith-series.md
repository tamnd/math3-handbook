---
title: "The sum of an arithmetic sequence"
---

The class of Büttner had to add an arithmetic series, and the numbers need not have been 1 to 100. In this section we add the [[sequence-term|terms]] of any [[arithmetic-sequence|arithmetic sequence]]. The trick of the two rows works again.

## The sums of a sequence

::: definition def:gau-first-terms (The sum of the first $n$ terms)
Let $a_1, a_2, a_3, \dots$ be a [[number-sequence|sequence]]. The **sum of the first n terms** is
$$ S_n = a_1 + a_2 + \dots + a_n. $$
So $S_1 = a_1$, $S_2 = a_1 + a_2$, $S_3 = a_1 + a_2 + a_3$, and so on. The sums make a new sequence $S_1, S_2, S_3, \dots$. You get each term back from two sums: $S_n$ has the term $a_n$ and $S_{n - 1}$ does not, so $a_n = S_n - S_{n - 1}$ for $n \ge 2$.
:::

For the sequence $1, 2, 3, \dots$ the sums are the triangle numbers 1, 3, 6, 10, ... of @sec:gau-triangular.

::: definition def:gau-arith-series (Arithmetic series)
An **arithmetic series** is the sum of the terms of an arithmetic sequence, such as $3 + 5 + 7 + \dots + 13$. In this chapter the series has a last term. Chapter 10 asks what a sum with no last term means.
:::

## Two formulas

@fig:gau-bars shows the sequence $3, 5, 7, 9, 11, 13$ as bars. A copy, turned upside down, fits on top. Each column then has the height $3 + 13 = 16$, because the bars go up by 2 and the copy goes down by 2. So the two sets of bars fill a rectangle of $6 \cdot 16 = 96$ squares, and the sum is $\frac{96}{2} = 48$.

::: figure fig:gau-bars {fig=s20-gau-bars width=0.85}
The bars of $3, 5, 7, 9, 11, 13$, dark, and a copy turned upside down, light. Each of the 6 columns has the height $3 + 13 = 16$, so $2S_6 = 6 \cdot 16$ and $S_6 = 48$.
:::

::: theorem thm:gau-sum (The sum of an arithmetic series)
Let $a_1, a_2, \dots$ be an arithmetic sequence with the step $d$. For every whole number $n \ge 1$,
$$ S_n = \frac{n(a_1 + a_n)}{2} = \frac{n\left(2a_1 + (n - 1)d\right)}{2}. $$
:::

::: proof
The terms are $a_k = a_1 + (k - 1)d$. Write the sum forwards and backwards:
$$ S_n = a_1 + a_2 + \dots + a_n, \qquad S_n = a_n + a_{n - 1} + \dots + a_1. $$
In column $k$ stand $a_k$ and $a_{n + 1 - k}$, and
$$ a_k + a_{n + 1 - k} = a_1 + (k - 1)d + a_1 + (n - k)d = 2a_1 + (n - 1)d = a_1 + a_n. $$
So each of the $n$ columns adds up to $a_1 + a_n$, and $2S_n = n(a_1 + a_n)$. For the second form, put $a_n = a_1 + (n - 1)d$ in the first.
:::

Use the first form when you know the first and the last term, and the second form when you know the first term and the step. For $a_1 = 1$ and $d = 1$ both forms give $\frac{n(n + 1)}{2}$, the formula of @prop:gau-first-n.

There is a second proof, which uses @prop:gau-first-n. Each term is $a_1$ plus some steps of size $d$:
$$ S_n = n a_1 + d\left(0 + 1 + 2 + \dots + (n - 1)\right) = n a_1 + d \cdot \frac{(n - 1)n}{2}. $$
This is the second form again.

## The mean of the terms

Divide the first formula by $n$: the [[mean]] of the $n$ terms is $\frac{S_n}{n} = \frac{a_1 + a_n}{2}$. So the mean of all the terms is the mean of the first and the last term. @fig:gau-balance shows why. The terms stand in pairs at equal distances above and below the mean, so the distances cancel. In words, the sum is the number of terms times the mean of the first and the last term.

::: figure fig:gau-balance {fig=s20-gau-balance width=0.85}
The terms of $4, 7, 10, 13, 16, 19, 22$ as dots. The dashed line is at the mean $\frac{4 + 22}{2} = 13$. The first and the last term lie 9 from it, the second and the second last lie 6 from it, and so on. The sum is $7 \cdot 13 = 91$.
:::

::: example ex:gau-seats (Seats in a theatre)
A theatre has 30 rows. Row 1 has 20 seats, and each row has 2 seats more than the row in front of it. How many seats are there?

The rows make an arithmetic sequence with $a_1 = 20$ and $d = 2$. The last row has $a_{30} = 20 + 29 \cdot 2 = 78$ seats. So the theatre has $\frac{30(20 + 78)}{2} = 15 \cdot 98 = 1470$ seats.
:::

## Count the terms first

Each formula needs the number of terms $n$. Count it with care. In Chapter 2 you saw that from $a_1$ to $a_n$ the sequence takes $n - 1$ steps. So $n = \frac{a_n - a_1}{d} + 1$.

::: example ex:gau-count (The sum $5 + 8 + 11 + \dots + 95$)
The step is 3. From 5 to 95 the sequence goes up by 90, which is $\frac{90}{3} = 30$ steps. So it has $30 + 1 = 31$ terms, and the sum is $\frac{31(5 + 95)}{2} = 1550$.

In the same way, the two-digit multiples of 7 are $14, 21, \dots, 98$. They take $\frac{98 - 14}{7} = 12$ steps, so there are 13 of them, and their sum is $\frac{13(14 + 98)}{2} = 728$.
:::

::: pitfall pit:gau-steps (Steps are not terms)
Ana writes: "From 5 to 95 in steps of 3 there are $\frac{95 - 5}{3} = 30$ terms, so the sum is $\frac{30 \cdot 100}{2} = 1500$." She counted the steps, not the terms. A fence with 30 gaps has 31 posts. Test the rule on a short case: from 5 to 11 in steps of 3 there are the 3 terms 5, 8, 11, but only 2 steps.
:::

## The sums follow a quadratic rule

Multiply out the second form of @thm:gau-sum:
$$ S_n = \frac{d}{2} n^2 + \left(a_1 - \frac{d}{2}\right) n. $$
So $S_n = pn^2 + qn$ with fixed numbers $p$ and $q$. The rule is quadratic in $n$, with no constant term. The converse is true too.

::: proposition prop:gau-quadratic (Sums with a quadratic rule)
Let $p$ and $q$ be numbers. If the sums of a sequence are $S_n = pn^2 + qn$ for every $n \ge 1$, then the sequence is arithmetic, with $a_1 = p + q$ and the step $d = 2p$.
:::

::: proof
First, $a_1 = S_1 = p + q$. For $n \ge 2$,
$$ a_n = S_n - S_{n - 1} = pn^2 + qn - p(n - 1)^2 - q(n - 1) = 2pn - p + q. $$
This also gives $a_1 = p + q$ for $n = 1$. Then $a_{n + 1} - a_n = 2p(n + 1) - 2pn = 2p$ for every $n$, so the sequence is arithmetic with the step $2p$.
:::

For example, if $S_n = 3n^2 + n$, then $a_1 = 4$, $d = 6$, and the sequence is $4, 10, 16, \dots$. Check: $S_2 = 3 \cdot 4 + 2 = 14 = 4 + 10$.

::: example ex:gau-largest (When is the sum largest?)
The sequence $19, 17, 15, \dots$ has $a_1 = 19$ and $d = -2$. Its sums are
$$ S_n = \frac{n\left(38 - 2(n - 1)\right)}{2} = n(20 - n) = 20n - n^2. $$
The terms are positive up to $a_{10} = 1$, and negative from $a_{11} = -1$ on. So the sums grow up to $S_{10}$ and then fall. The largest sum is $S_{10} = 10 \cdot 10 = 100$. Since $S_{20} = 0$, the 20 terms cancel in pairs, as $19 + (-19)$. @fig:gau-parabola shows the sums as dots on a parabola.
:::

::: figure fig:gau-parabola {fig=s20-gau-parabola width=0.85}
The sums $S_n = 20n - n^2$ of the sequence $19, 17, 15, \dots$ for $n = 1$ to 21. The dots lie on the parabola $y = 20x - x^2$. They rise to the largest sum $S_{10} = 100$, fall back to $S_{20} = 0$ and go below 0.
:::

::: check chk:gau-arith-series
1. Find $2 + 6 + 10 + \dots + 98$.
2. An arithmetic sequence has $a_1 = 7$ and $d = 4$. Find $S_{20}$.
3. The sums of a sequence are $S_n = 2n^2 + 5n$. Find $a_1$, $d$ and $a_{10}$.
4. How many terms has the sequence $12, 17, 22, \dots, 497$?
:::
