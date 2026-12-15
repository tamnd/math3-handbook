---
title: "The n-th term"
---

To find row 30 of the theatre, we did not walk through the rows. We counted the steps from row 1 to row 30 and added them at once. This idea gives a formula for every term of an arithmetic sequence.

## The formula

::: proposition prop:ari-nth (The n-th term)
Let $a_1, a_2, \dots$ be an arithmetic sequence with common difference $d$. Then for every $n \ge 1$,
$$ a_n = a_1 + (n - 1)d. $$
:::

::: proof
Write $a_n - a_1$ as a sum of the differences of neighbours:
$$ a_n - a_1 = (a_2 - a_1) + (a_3 - a_2) + \dots + (a_n - a_{n-1}). $$
On the right, each term except $a_1$ and $a_n$ comes once with a plus sign and once with a minus sign, so they cancel. The right side has $n - 1$ differences, and each of them is $d$. So $a_n - a_1 = (n - 1)d$. For $n = 1$ the sum is empty and both sides are 0.
:::

The factor is $n - 1$ and not $n$: from the first term to the $n$-th term there are $n - 1$ steps. @fig:ari-staircase shows this as bars.

::: figure fig:ari-staircase {fig=s20-ari-staircase width=0.75}
The terms $3, 5, 7, 9, 11, 13$ with $a_1 = 3$ and $d = 2$. Each bar is the first term with $n - 1$ blocks of height $d$ on top. The sixth bar has 5 blocks, so $a_6 = 3 + 5 \cdot 2 = 13$.
:::

For the theatre, $a_1 = 20$ and $d = 2$, so row $n$ has $a_n = 20 + 2(n - 1) = 2n + 18$ seats. For the houses of @ex:ari-houses, $a_n = 6 + 5(n - 1) = 5n + 1$. When we multiply out $a_1 + (n - 1)d$, we get $dn + (a_1 - d)$. This is the general rule of the sequence in the sense of S8.

## Is this number a term?

A number $x$ is a term of the sequence when $a_1 + (n - 1)d = x$ for a whole number $n \ge 1$. We solve this linear equation for $n$ and look at the answer.

::: example ex:ari-is-term (Rows with 50 and 51 seats)
Row $n$ of the theatre has $2n + 18$ seats. From $2n + 18 = 50$ we get $n = 16$, so row 16 has 50 seats. From $2n + 18 = 51$ we get $n = 16.5$. No row has the number 16.5, so no row has 51 seats. All the rows have an even number of seats.
:::

::: example ex:ari-term-403
Is 403 a term of $7, 11, 15, \dots$? Is 500?

Here $a_n = 7 + 4(n - 1) = 4n + 3$. From $4n + 3 = 403$ we get $n = 100$, so 403 is the 100th term. From $4n + 3 = 500$ we get $n = 124.25$, which is not a whole number. So 500 is not a term. You can also see this from remainders: every term leaves the remainder 3 on division by 4, and 500 leaves 0.
:::

## Two terms fix the sequence

Often we do not know $a_1$ and $d$, but we know two terms. The same argument as in @prop:ari-nth, with the steps from term $m$ to term $n$, gives the next result.

::: proposition prop:ari-two-terms (From two terms)
In an arithmetic sequence with common difference $d$, for all $m, n \ge 1$,
$$ a_n = a_m + (n - m)d. $$
So if $m \ne n$, then $d = \dfrac{a_n - a_m}{n - m}$.
:::

::: proof
By @prop:ari-nth, $a_n - a_m = \left(a_1 + (n - 1)d\right) - \left(a_1 + (m - 1)d\right) = (n - m)d$. If $m \ne n$, we divide by $n - m$.
:::

::: example ex:ari-two-terms (Find the sequence)
The 4th term of an arithmetic sequence is 17 and the 10th term is 35. Find $a_1$, $d$ and $a_n$.

From term 4 to term 10 there are 6 steps, so $d = \frac{35 - 17}{10 - 4} = \frac{18}{6} = 3$. Going back 3 steps from $a_4$ gives $a_1 = 17 - 3 \cdot 3 = 8$, as in @fig:ari-two-terms. So $a_n = 8 + 3(n - 1) = 3n + 5$. Check: $a_{10} = 35$.
:::

::: figure fig:ari-two-terms {fig=s20-ari-two-terms width=1}
The given terms $a_4 = 17$ and $a_{10} = 35$ (filled dots). The 6 equal hops between them are 3 each, and 3 hops back from $a_4$ give $a_1 = 8$.
:::

## How many terms?

How many numbers are in the list $13, 17, 21, \dots, 405$? A list like this is a finite arithmetic sequence. It starts at $p$, moves by $d$, and stops at $q$.

::: proposition prop:ari-count (Counting the terms)
Let $d \ne 0$. If the list $p, p + d, p + 2d, \dots, q$ is an arithmetic sequence that starts at $p$ and ends at $q$, then it has
$$ \frac{q - p}{d} + 1 \text{ terms.} $$
:::

::: proof
Let the list have $k$ terms. Its last term is the $k$-th term, so $q = p + (k - 1)d$ by @prop:ari-nth. Then $k - 1 = \frac{q - p}{d}$, and $k = \frac{q - p}{d} + 1$.
:::

For $13, 17, \dots, 405$ we get $\frac{405 - 13}{4} + 1 = 98 + 1 = 99$ terms. The number $\frac{q - p}{d}$ counts the gaps between the terms, and the terms are one more than the gaps. @fig:ari-fence shows the same fact with a fence.

::: figure fig:ari-fence {fig=s20-ari-fence width=0.85}
A fence of 50 m with a post every 10 m, from the first metre to the last. The posts stand at $0, 10, 20, 30, 40, 50$: 5 gaps, but 6 posts.
:::

::: pitfall pit:ari-off-by-one (The error of one)
How many pages are there from page 23 to page 57 of a book, with both pages counted? The answer $57 - 23 = 34$ is wrong. It counts the gaps between the pages. The pages are $23, 24, \dots, 57$, and @prop:ari-count gives $\frac{57 - 23}{1} + 1 = 35$. We call it the fence post error, after @fig:ari-fence.
:::

::: example ex:ari-multiples-of-7 (Multiples of 7)
How many three-digit numbers are multiples of 7?

The smallest is $105 = 7 \cdot 15$, and the largest is $994 = 7 \cdot 142$. The multiples form the list $105, 112, \dots, 994$ with $d = 7$. It has $\frac{994 - 105}{7} + 1 = 127 + 1 = 128$ terms. The same count comes from the factors: $15, 16, \dots, 142$ are $142 - 15 + 1 = 128$ numbers.
:::

::: check chk:ari-nth-term
1. Find $a_{25}$ for the arithmetic sequence $-6, -1, 4, 9, \dots$.
2. An arithmetic sequence has $a_3 = 10$ and $a_7 = 30$. Find $a_1$, $d$ and $a_{20}$.
3. Is 200 a term of $2, 9, 16, 23, \dots$? Is 205?
4. How many terms has the list $100, 97, 94, \dots, 1$?
:::
