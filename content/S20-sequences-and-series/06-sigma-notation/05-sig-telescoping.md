---
title: "Sums that fold up"
---

An old telescope is made of tubes that slide into each other. When you push it together, a long telescope becomes a short one. Some sums do the same: almost all their terms cancel, and only a short expression stays.

## Differences cancel

Look at this sum, with its terms written as differences:
$$ (2^2 - 1^2) + (3^2 - 2^2) + (4^2 - 3^2) + (5^2 - 4^2). $$
The $+2^2$ of the first bracket cancels the $-2^2$ of the second bracket. The $+3^2$ cancels the $-3^2$, and the $+4^2$ cancels the $-4^2$. Only $5^2 - 1^2 = 24$ stays. Check: the brackets are $3 + 5 + 7 + 9 = 24$.

::: definition def:sig-telescoping (Telescoping sum)
A **telescoping sum** is a sum of the form
$$ \sum_{k=1}^{n} \left(b_{k+1} - b_k\right), $$
where each term is the difference of two neighbour terms of one sequence $(b_k)$.
:::

::: theorem thm:sig-telescope (A telescoping sum folds up)
For every sequence $(b_k)$ and every whole number $n \ge 1$,
$$ \sum_{k=1}^{n} \left(b_{k+1} - b_k\right) = b_{n+1} - b_1. $$
:::

::: proof
By @prop:sig-add, the sum is $\sum_{k=1}^{n} b_{k+1} - \sum_{k=1}^{n} b_k$. Shift the index of the first sum by @prop:sig-shift: it is $\sum_{k=2}^{n+1} b_k$. Now split off the last term of the first sum and the first term of the second sum by @prop:sig-split:
$$ \sum_{k=2}^{n+1} b_k - \sum_{k=1}^{n} b_k = \left(\sum_{k=2}^{n} b_k + b_{n+1}\right) - \left(b_1 + \sum_{k=2}^{n} b_k\right) = b_{n+1} - b_1. $$
For $n = 1$ the two middle sums are empty and equal to 0, and the result is the term $b_2 - b_1$ itself.
:::

@fig:sig-telescope shows the theorem as hops on a number line. The term $b_{k+1} - b_k$ is the hop from $b_k$ to $b_{k+1}$. Some hops go to the right and some to the left. All the hops together take us from the start $b_1$ to the end $b_{n+1}$, so their sum is $b_{n+1} - b_1$.

::: figure fig:sig-telescope {fig=s20-sig-telescope width=0.75}
The values $b_1 = 2$, $b_2 = 5$, $b_3 = 4$, $b_4 = 8$, $b_5 = 7$ on a number line, and the hops $b_{k+1} - b_k$ between them: $3, -1, 4, -1$. The hops add up to 5, the distance from the start $b_1 = 2$ to the end $b_5 = 7$.
:::

## Find the differences

To use the theorem, we must see the term $a_k$ as a difference $b_{k+1} - b_k$. Often an algebra step shows it.

::: example ex:sig-unit-fractions (Fractions that fold up)
Compute $\sum_{k=1}^{n} \frac{1}{k(k + 1)}$. For every $k \ge 1$,
$$ \frac1k - \frac{1}{k + 1} = \frac{(k + 1) - k}{k(k + 1)} = \frac{1}{k(k + 1)}. $$
So the term is $b_k - b_{k+1}$ with $b_k = \frac1k$. This is the negative of the form in @thm:sig-telescope, so
$$ \sum_{k=1}^{n} \frac{1}{k(k + 1)} = -\left(b_{n+1} - b_1\right) = 1 - \frac{1}{n + 1} = \frac{n}{n + 1}. $$
For $n = 4$: $\frac12 + \frac16 + \frac{1}{12} + \frac{1}{20} = \frac{30 + 10 + 5 + 3}{60} = \frac{48}{60} = \frac45$.
:::

@fig:sig-unit shows the pieces $\frac12, \frac16, \frac{1}{12}, \dots$ on a segment of length 1. The first $n$ pieces fill the segment up to $1 - \frac{1}{n + 1}$, and the gap at the end is $\frac{1}{n + 1}$. The gap gets smaller as $n$ grows. Chapter 10 asks what happens to this sum when $n$ goes on without end.

::: figure fig:sig-unit {fig=s20-sig-unit width=0.8}
A segment from 0 to 1. The pieces $\frac{1}{1 \cdot 2}, \frac{1}{2 \cdot 3}, \frac{1}{3 \cdot 4}, \dots$ lie one after the other. After 5 pieces the end is at $\frac56$, and the gap to 1 is $\frac16$.
:::

::: example ex:sig-again-gauss (Gauss a fourth time)
For every $k$, $(k + 1)^2 - k^2 = 2k + 1$. So by @thm:sig-telescope with $b_k = k^2$,
$$ \sum_{k=1}^{n} (2k + 1) = (n + 1)^2 - 1 = n^2 + 2n. $$
By the rules, the left side is $2\sum_{k=1}^{n} k + n$. So $2\sum_{k=1}^{n} k = n^2 + n$, and $\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}$ once more. Chapter 9 uses the same idea with $(k + 1)^3 - k^3$ to find the sum of the squares.
:::

::: example ex:sig-powers-fold (The sum of powers by folding)
Let $r \ne 1$. Then $r^{k+1} - r^k = r^k(r - 1)$. By @thm:sig-telescope with $b_k = r^k$ and the index from 0,
$$ (r - 1)\sum_{k=0}^{n-1} r^k = \sum_{k=0}^{n-1} \left(r^{k+1} - r^k\right) = r^n - 1. $$
Divide by $r - 1$, and you have @prop:cmpd-sum again. The proof of S18, "multiply by $r$ and subtract", is the same cancellation.
:::

::: pitfall pit:sig-gap-two (Look at both ends)
Ana computes $\sum_{k=1}^{n} \left(\frac1k - \frac{1}{k + 2}\right)$ and writes $1 - \frac{1}{n + 2}$. But the terms cancel at a distance of two. Write them out: $\left(1 - \frac13\right) + \left(\frac12 - \frac14\right) + \left(\frac13 - \frac15\right) + \dots$. Two terms stay at the start, $1 + \frac12$, and two terms stay at the end, $-\frac{1}{n + 1} - \frac{1}{n + 2}$. Before you cancel, write out the first three terms and the last three terms.
:::

## Sums undo differences

Every sum is a telescoping sum. Let $S_n = \sum_{k=1}^{n} a_k$ be the sums of a sequence, with $S_0 = 0$. In Chapter 3 we saw that $a_k = S_k - S_{k-1}$. So the term $a_k$ is a difference of two neighbour sums, and @thm:sig-telescope gives back $S_n - S_0 = S_n$.

This has a use. If we can guess a formula $F(n)$ for the sums, we can test it with differences.

::: proposition prop:sig-guess (Test a formula for a sum)
Let $F(0) = 0$, and let $F(k) - F(k - 1) = a_k$ for every $k \ge 1$. Then $\sum_{k=1}^{n} a_k = F(n)$ for every $n \ge 1$.
:::

::: proof
By @thm:sig-telescope with $b_k = F(k - 1)$,
$$ \sum_{k=1}^{n} a_k = \sum_{k=1}^{n} \left(F(k) - F(k - 1)\right) = F(n) - F(0) = F(n). $$
:::

::: example ex:sig-test-guess (Test a guess)
Minh guesses that $\sum_{k=1}^{n} (3k^2 - 3k + 1) = n^3$. Let $F(n) = n^3$. Then $F(0) = 0$, and
$$ F(k) - F(k - 1) = k^3 - (k^3 - 3k^2 + 3k - 1) = 3k^2 - 3k + 1. $$
So the guess is true for every $n$. For $n = 3$: $1 + 7 + 19 = 27$.
:::

In Chapter 1 we took the sequence of differences of a sequence. Here we added a sequence to get its sums. The two operations undo each other, as a subtraction undoes an addition: the differences of the sums give back the terms, and the sum of the differences gives back the change from start to end.

::: check chk:sig-telescoping
1. Compute $\sum_{k=1}^{20} \left(\sqrt{k + 1} - \sqrt{k}\right)$.
2. Compute $\sum_{k=1}^{9} \frac{1}{k(k + 1)}$.
3. Write $\frac{1}{(k + 1)(k + 2)}$ as a difference of two fractions, and compute $\sum_{k=1}^{n} \frac{1}{(k + 1)(k + 2)}$.
4. Use @prop:sig-guess to show that $\sum_{k=1}^{n} 2k = n^2 + n$.
:::
