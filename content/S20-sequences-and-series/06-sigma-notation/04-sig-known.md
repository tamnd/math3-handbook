---
title: "Sums you know"
---

Chapters 3 and 5 and the book S18 found formulas for a few sums. With the sign $\sum$ they become short lines, and with the rules of @sec:sig-rules they give many more sums.

## A short table

| sum | value | where |
|---|---|---|
| $\displaystyle\sum_{k=1}^{n} 1$ | $n$ | @prop:sig-constant |
| $\displaystyle\sum_{k=1}^{n} k$ | $\dfrac{n(n + 1)}{2}$ | @prop:gau-first-n |
| $\displaystyle\sum_{k=1}^{n} (2k - 1)$ | $n^2$ | @prop:gau-odd |
| $\displaystyle\sum_{k=0}^{n-1} r^k$, $r \ne 1$ | $\dfrac{r^n - 1}{r - 1}$ | @prop:cmpd-sum |

The last line is the sum of powers of S18. Chapter 5 calls such a sum a [[geometric-sum|geometric series]] (@thm:gsm-sum) and uses it for savings and loans. For $r = 2$ it gives $\sum_{k=0}^{n-1} 2^k = 2^n - 1$, the doubling sum of @prop:dbl-sum. Note where the index starts. The sum $\sum_{k=0}^{n-1} r^k$ has the $n$ terms $1, r, \dots, r^{n-1}$. The sum $\sum_{k=1}^{n} r^k$ has the $n$ terms $r, r^2, \dots, r^n$, and it is $r$ times the first sum.

## Linear terms

Each term of an [[arithmetic-sequence]] is $a_k = a_1 + (k - 1)d$. So the rules give a third proof of @thm:gau-sum:
$$ \sum_{k=1}^{n} \left(a_1 + (k - 1)d\right) = n a_1 + d \sum_{k=1}^{n} (k - 1) = n a_1 + d \cdot \frac{(n - 1)n}{2}. $$
Here $\sum_{k=1}^{n} (k - 1) = \sum_{j=0}^{n-1} j$ by a shift, and the term $j = 0$ adds nothing. With the rules, we need not remember the formula for an arithmetic series. We split the term into a constant part and a part with $k$, as in @fig:sig-linear.

::: figure fig:sig-linear {fig=s20-sig-linear width=0.65}
The terms $3k + 2$ for $k = 1$ to 5 as bars. Each bar has a light base of height 2 and a dark part of height $3k$. The bases make a rectangle of $5 \cdot 2 = 10$, and the dark parts make three staircases of $1 + 2 + 3 + 4 + 5 = 15$. The total is $10 + 45 = 55$.
:::

::: example ex:sig-arith-again (Rows of seats)
A hall has 25 rows. Row $k$ has $14 + 2k$ seats. All the seats are
$$ \sum_{k=1}^{25} (14 + 2k) = 25 \cdot 14 + 2 \cdot \frac{25 \cdot 26}{2} = 350 + 650 = 1000. $$
:::

## Mixed terms

A term can mix the kinds of the table. Split it into parts, and use one line of the table for each part.

::: example ex:sig-mixed (Powers and whole numbers)
Compute $\sum_{k=1}^{10} \left(2^k + 4k\right)$. By @prop:sig-add,
$$ \sum_{k=1}^{10} 2^k + 4\sum_{k=1}^{10} k. $$
The first sum is $2 + 4 + \dots + 1024 = 2\sum_{k=0}^{9} 2^k = 2(2^{10} - 1) = 2046$. The second part is $4 \cdot 55 = 220$. The total is 2266.
:::

## Sums with a quadratic answer

In Chapter 3, @prop:gau-quadratic showed that the sums of an arithmetic sequence follow a rule $S_n = pn^2 + qn$. The rules give the same fact in one line. If $a_k = ck + e$, then
$$ \sum_{k=1}^{n} (ck + e) = c \cdot \frac{n(n + 1)}{2} + en = \frac{c}{2} n^2 + \left(\frac{c}{2} + e\right) n. $$

::: example ex:sig-find-n (How many terms?)
For which $n$ is $\sum_{k=1}^{n} (2k + 3) = 165$? By the rules, the sum is $n(n + 1) + 3n = n^2 + 4n$. So $n^2 + 4n - 165 = 0$, which factors as $(n - 11)(n + 15) = 0$. Only $n = 11$ is a whole number at least 1. Check: the terms $5, 7, \dots, 25$ add up to $\frac{11(5 + 25)}{2} = 165$.

For the sum 160 the equation is $n^2 + 4n - 160 = 0$, with the roots $-2 \pm \sqrt{164}$. They are not whole numbers, so no $n$ gives the sum 160. The sums jump from 140 for $n = 10$ to 165 for $n = 11$.
:::

The table has no line for $\sum k^2$ or $\sum k^3$ yet. Chapter 9 finds these sums. Then the rules give the sum of every polynomial in $k$ of degree at most 3.

::: check chk:sig-known
1. Compute $\sum_{k=1}^{40} (5k - 2)$.
2. Compute $\sum_{k=0}^{7} 3^k$.
3. Compute $\sum_{k=1}^{6} \left(2^{k-1} - k\right)$.
4. For which $n$ is $\sum_{k=1}^{n} (2k + 3) = 96$?
:::
