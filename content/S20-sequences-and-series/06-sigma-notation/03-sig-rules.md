---
title: "Rules for sums"
---

A long sum is often made of simpler sums that we know. The rules of this section take a sum apart. Each rule is a law of addition or multiplication from S1 to S10, used many times at once.

## Constants and factors

::: proposition prop:sig-constant (A constant term)
For every number $c$ and every whole number $n \ge 1$,
$$ \sum_{k=1}^{n} c = nc. $$
:::

::: proof
The sum has $n$ terms by @prop:sig-count, and each term is $c$. A sum of $n$ terms that are all equal to $c$ is $n \cdot c$.
:::

::: proposition prop:sig-factor (A common factor)
For every number $c$,
$$ \sum_{k=m}^{n} c\,a_k = c \sum_{k=m}^{n} a_k. $$
:::

::: proof
The left side is $c a_m + c a_{m+1} + \dots + c a_n$. By the distributive law, this is $c(a_m + a_{m+1} + \dots + a_n)$, which is the right side.
:::

So a factor that does not depend on the index can go out of the sum. For example, $\sum_{k=1}^{10} 5k = 5 \sum_{k=1}^{10} k = 5 \cdot 55 = 275$. A factor that contains the index cannot go out: $\sum_{k=1}^{3} k \cdot k$ is $1 + 4 + 9 = 14$, but $3 \sum_{k=1}^{3} k = 18$.

## A sum of two sums

::: proposition prop:sig-add (A sum of two sums)
$$ \sum_{k=m}^{n} \left(a_k + b_k\right) = \sum_{k=m}^{n} a_k + \sum_{k=m}^{n} b_k. $$
The same holds with $-$ in place of $+$ on both sides.
:::

::: proof
The left side is $(a_m + b_m) + (a_{m+1} + b_{m+1}) + \dots + (a_n + b_n)$. Addition does not depend on the order or on the brackets. So we can first add all the $a_k$, then all the $b_k$, and then add the two results. For $-$, use $a_k - b_k = a_k + (-1)b_k$ and @prop:sig-factor.
:::

@fig:sig-add shows the rule with bars. Each column has a dark part $a_k$ and a light part $b_k$ on top. We can count the whole area by columns, or we can count all the dark parts and then all the light parts.

::: figure fig:sig-add {fig=s20-sig-add width=0.65}
Five columns. Column $k$ has a dark part $a_k = k$ and a light part $b_k = 2$ on top. The total area is $\sum_{k=1}^{5} (k + 2) = 25$. The dark parts give $\sum_{k=1}^{5} k = 15$, and the light parts give $\sum_{k=1}^{5} 2 = 10$.
:::

The three rules together say that the sum is linear: for numbers $c$ and $d$,
$$ \sum_{k=m}^{n} \left(c\,a_k + d\,b_k\right) = c\sum_{k=m}^{n} a_k + d\sum_{k=m}^{n} b_k. $$

::: example ex:sig-linear (Use the rules)
Compute $\sum_{k=1}^{20} (3k + 2)$. By the rules,
$$ \sum_{k=1}^{20} (3k + 2) = 3 \sum_{k=1}^{20} k + \sum_{k=1}^{20} 2 = 3 \cdot \frac{20 \cdot 21}{2} + 20 \cdot 2 = 630 + 40 = 670. $$
Check with @thm:gau-sum: the terms go from 5 to 62, so the sum is $\frac{20(5 + 62)}{2} = 670$.
:::

## Split the range

::: proposition prop:sig-split (Split the range)
For whole numbers $m \le p < n$,
$$ \sum_{k=m}^{n} a_k = \sum_{k=m}^{p} a_k + \sum_{k=p+1}^{n} a_k. $$
:::

::: proof
The left side is $a_m + \dots + a_p + a_{p+1} + \dots + a_n$. Put brackets around the terms up to $a_p$ and around the terms from $a_{p+1}$. The first bracket is the first sum on the right and the second bracket is the second sum.
:::

The rule is most useful the other way round. A sum that does not start at 1 is the difference of two sums that start at 1:
$$ \sum_{k=p+1}^{n} a_k = \sum_{k=1}^{n} a_k - \sum_{k=1}^{p} a_k. $$
Note that the second sum stops at $p$, one before the start $p + 1$. @fig:sig-split shows this for $\sum_{k=5}^{12} k$.

::: figure fig:sig-split {fig=s20-sig-split width=0.65}
A staircase with the steps $1, 2, \dots, 12$. The light steps 1 to 4 make $\sum_{k=1}^{4} k = 10$, and the dark steps 5 to 12 make $\sum_{k=5}^{12} k$. The whole staircase is $\sum_{k=1}^{12} k = 78$, so the dark part is $78 - 10 = 68$.
:::

::: example ex:sig-middle-range (From 10 to 50)
$$ \sum_{k=10}^{50} k = \sum_{k=1}^{50} k - \sum_{k=1}^{9} k = \frac{50 \cdot 51}{2} - \frac{9 \cdot 10}{2} = 1275 - 45 = 1230. $$
A wrong answer is $1275 - 55 = 1220$, which also removes the term 10. There are $50 - 10 + 1 = 41$ terms, and their mean is $\frac{10 + 50}{2} = 30$, so the sum is $41 \cdot 30 = 1230$.
:::

## What the rules do not say

The rules are about sums and constant factors. There is no rule for a product of terms, for a square of a sum or for a quotient.

::: pitfall pit:sig-product (A sum of products is not a product of sums)
Sara writes $\sum_{k=1}^{3} k^2 = \left(\sum_{k=1}^{3} k\right)^2$. The left side is $1 + 4 + 9 = 14$, but the right side is $6^2 = 36$. In the same way, $\sum a_k b_k$ is not $\left(\sum a_k\right)\left(\sum b_k\right)$, and $\sum \frac{1}{a_k}$ is not $\frac{1}{\sum a_k}$. One [[counterexample]] is enough to show that a rule is false.
:::

@fig:sig-product shows why. Multiply $(a_1 + a_2 + a_3)(b_1 + b_2 + b_3)$ out. Each $a_i$ meets each $b_j$, so the product has 9 terms, one for each cell of a 3 by 3 grid. The sum $a_1 b_1 + a_2 b_2 + a_3 b_3$ has only the 3 cells on the diagonal. The other 6 cells are missing.

::: figure fig:sig-product {fig=s20-sig-product width=0.6}
The product $(a_1 + a_2 + a_3)(b_1 + b_2 + b_3)$ as a grid of 9 cells. The cell in row $i$ and column $j$ is $a_i b_j$. The dark cells on the diagonal make $\sum_{k=1}^{3} a_k b_k$, only 3 of the 9 cells.
:::

::: check chk:sig-rules
1. Compute $\sum_{k=1}^{30} (2k - 1)$ with the rules.
2. Compute $\sum_{k=21}^{40} k$.
3. You know that $\sum_{k=1}^{10} a_k = 12$ and $\sum_{k=1}^{10} b_k = 5$. Find $\sum_{k=1}^{10} (4a_k - b_k + 1)$.
4. Is $\sum_{k=1}^{4} (k + 1)^2$ equal to $\sum_{k=1}^{4} k^2 + \sum_{k=1}^{4} 1$? Compute both sides.
:::
