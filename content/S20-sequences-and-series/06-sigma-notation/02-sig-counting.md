---
title: "Count the terms, move the index"
---

Before you add, count. A sum with a wrong number of terms gives a wrong answer, and the error is often exactly one term. This section counts the terms of a sum, and then changes the index without a change of the sum.

## The number of terms

::: proposition prop:sig-count (The number of terms)
For whole numbers $m \le n$, the sum $\sum_{k=m}^{n} a_k$ has $n - m + 1$ terms.
:::

::: proof
The index takes the values $m, m + 1, \dots, n$. Subtract $m - 1$ from each value. This gives $1, 2, \dots, n - m + 1$, a list with the same number of values. So there are $n - m + 1$ values of $k$, and one term for each value.
:::

This is the count of @prop:ari-count for the arithmetic sequence of the values of $k$, with the step 1. @fig:sig-count shows it with posts and gaps. From $k = 4$ to $k = 10$ the index makes $10 - 4 = 6$ steps, but it stops at $10 - 4 + 1 = 7$ values.

::: figure fig:sig-count {fig=s20-sig-count width=0.7}
The values of the index in $\sum_{k=4}^{10} a_k$ as dots on a number line. There are 6 gaps between the dots and 7 dots, so the sum has 7 terms.
:::

::: example ex:sig-constant-sum (A sum of a constant)
How large is $\sum_{k=5}^{24} 3$? The term is 3 for each $k$. There are $24 - 5 + 1 = 20$ terms, so the sum is $20 \cdot 3 = 60$. The answer $19 \cdot 3 = 57$ is the usual error.
:::

## The empty sum

What does $\sum_{k=1}^{0} a_k$ mean? The index should go from 1 up to 0, so it takes no value, and the sum has no terms. By the formula, it has $0 - 1 + 1 = 0$ terms. We agree that a sum with no terms, an empty sum, is 0.

This agreement is useful. A sum with one more term is the old sum plus the new term:
$$ \sum_{k=1}^{n+1} a_k = \sum_{k=1}^{n} a_k + a_{n+1}. $$
With the empty sum equal to 0, this rule holds for $n = 0$ too: $\sum_{k=1}^{1} a_k = 0 + a_1$. In the same way, the empty product is 1, so that $2^0 = 1$. In Chapter 3 the sum of the first $n$ terms satisfies $S_n = S_{n-1} + a_n$, and the empty sum gives $S_0 = 0$.

## Shift the index

The terms of a sum can be numbered in more than one way. In @fig:sig-shift the same five terms $3, 5, 7, 9, 11$ are numbered from 1 to 5 in the top row, and from 0 to 4 in the bottom row.

::: figure fig:sig-shift {fig=s20-sig-shift width=0.7}
The terms $3, 5, 7, 9, 11$ with two numberings. In the top row the index is $k = 1$ to 5 and the term is $2k + 1$. In the bottom row the index is $j = k - 1 = 0$ to 4 and the term is $2j + 3$.
:::

With the index $k$ from 1 to 5, the term is $2k + 1$. With the new index $j = k - 1$, we have $k = j + 1$, so the term is $2(j + 1) + 1 = 2j + 3$, and $j$ runs from $1 - 1 = 0$ to $5 - 1 = 4$. So
$$ \sum_{k=1}^{5} (2k + 1) = \sum_{j=0}^{4} (2j + 3). $$

::: proposition prop:sig-shift (A shift of the index)
For every whole number $p$,
$$ \sum_{k=m}^{n} a_k = \sum_{j=m-p}^{n-p} a_{j+p}. $$
:::

::: proof
Both sides have $n - m + 1$ terms. On the right, the index $j$ runs from $m - p$ to $n - p$, so $j + p$ runs from $m$ to $n$. So the terms on the right are $a_m, a_{m+1}, \dots, a_n$, the same terms as on the left, in the same order.
:::

To shift, do three things together: put $j + p$ for $k$ in the term, subtract $p$ from the lower limit, and subtract $p$ from the upper limit. Then rename $j$ as $k$ if you like, since the index is a dummy letter.

::: example ex:sig-start-one (Start at 1)
Write $\sum_{k=4}^{12} (k - 3)^2$ with the index from 1. Put $k = j + 3$. The term becomes $j^2$, and $j$ runs from 1 to 9. So the sum is $\sum_{j=1}^{9} j^2 = 285$.
:::

::: pitfall pit:sig-half-shift (Shift all three parts)
Kenji writes $\sum_{k=1}^{10} k^2 = \sum_{k=0}^{9} k^2$. He moved the limits but not the term. The left sum has the terms $1, 4, \dots, 100$, and the right sum has $0, 1, \dots, 81$. The correct shift is $\sum_{k=0}^{9} (k + 1)^2$. Check a shift with the first term and the last term on both sides.
:::

## Reverse the order

A sum does not change when we add its terms in the other order. In sigma notation, the reversal puts $n + 1 - k$ in place of $k$. When $k$ goes up from 1 to $n$, the new position $n + 1 - k$ goes down from $n$ to 1.

::: proposition prop:sig-reverse (Reversal)
For every whole number $n \ge 1$,
$$ \sum_{k=1}^{n} a_k = \sum_{k=1}^{n} a_{n+1-k}. $$
:::

::: proof
The right side is $a_n + a_{n-1} + \dots + a_1$. These are the terms of the left side in the other order, and addition does not depend on the order.
:::

This is the trick of the two rows in @thm:gau-sum, written with the sign. Add the two forms of the sum and use the rule for a sum of two sums from @sec:sig-rules:
$$ 2\sum_{k=1}^{n} a_k = \sum_{k=1}^{n} \left(a_k + a_{n+1-k}\right). $$
@fig:sig-reverse shows the pairs for $\sum_{k=1}^{6} k$. Each pair $k + (7 - k)$ is 7, so the right side is $6 \cdot 7 = 42$, and the sum is 21.

::: figure fig:sig-reverse {fig=s20-sig-reverse width=0.7}
The terms $1, 2, \dots, 6$ and the same terms in the other order. The term at the position $k$ meets the term $7 - k$, and each of the 6 columns adds up to 7.
:::

::: check chk:sig-counting
1. How many terms has $\sum_{k=0}^{30} a_k$? How many has $\sum_{k=15}^{40} a_k$?
2. Compute $\sum_{k=11}^{30} 5$.
3. Write $\sum_{k=1}^{8} 2^{k-1}$ with the index from 0.
4. Write $\sum_{k=5}^{20} \frac{1}{k - 4}$ with the index from 1.
:::
