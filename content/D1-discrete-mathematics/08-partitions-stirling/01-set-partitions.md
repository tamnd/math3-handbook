---
title: Set partitions and the Stirling numbers of the second kind
---

A partition of a set $A$ is a set of nonempty blocks that are pairwise disjoint and cover $A$ (@def:partition). F1 Chapter 6 showed that the partitions of $A$ are the same thing as the equivalence relations on $A$ (@thm:equivalence-partition). In this chapter we count them. The names of the elements do not matter for the count, so we take $A = [n] = \{1, \dots, n\}$.

## Partitions into $k$ blocks

::: definition def:set-partition (Partitions of $[n]$ into $k$ blocks)
Let $n, k \ge 0$ be integers. A partition of $[n]$ into $k$ blocks is a [[partition]] of $[n]$ with exactly $k$ blocks. We write it as a word with bars: each block lists its elements in increasing order, and the blocks follow in the order of their least elements.
:::

::: lean def:set-partition
:::

So $13|24$ is the partition $\{\{1, 3\}, \{2, 4\}\}$ of $[4]$ into two blocks, and $1|2|34$ has three blocks. With these rules each partition has exactly one word. For $n = 0$ the empty set has exactly one partition, the empty set of blocks, and it has $k = 0$ blocks.

::: definition def:stirling-second (Stirling numbers of the second kind)
Let $n, k \ge 0$ be integers. The **Stirling number of the second kind** $S(n, k)$ is the number of partitions of $[n]$ into $k$ blocks.
:::

::: lean def:stirling-second
:::

A bijection between two sets carries the partitions of one onto the partitions of the other, block by block. So each set with $n$ elements has $S(n, k)$ partitions into $k$ blocks. Some values follow at once from the definition:

- $S(0, 0) = 1$, and $S(n, 0) = 0$ for $n \ge 1$, since a nonempty set needs at least one block;
- $S(n, k) = 0$ for $k > n$, since each block holds at least one element;
- $S(n, 1) = 1$ and $S(n, n) = 1$ for $n \ge 1$: one block with all elements, or $n$ blocks with one element each.

@fig:ptn-set-partitions lists the partitions of $[4]$, and it gives $S(4, 1), \dots, S(4, 4) = 1, 7, 6, 1$. Chapter 5 found the formula
$$ S(n, k) = \frac{1}{k!} \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n $$
by counting surjections (@prop:ie-stirling-formula). The formula has signs and a division, so it does not show that $S(n, k)$ is a nonnegative integer. A recurrence with additions only gives a better way to compute.

## The recurrence

::: theorem thm:stirling-second-recurrence (The recurrence for $S(n, k)$)
For all integers $n, k \ge 1$,
$$ S(n, k) = k \, S(n - 1, k) + S(n - 1, k - 1) . $$ {#eq:ptn-second-rule}
:::

::: proof
Sort the partitions of $[n]$ into $k$ blocks by the block that contains $n$.

In the first class, the block of $n$ is $\{n\}$. Remove this block. What remains is a partition of $[n - 1]$ into $k - 1$ blocks. Conversely, add the block $\{n\}$ to a partition of $[n - 1]$ into $k - 1$ blocks, and you get a partition of the first class. The two maps undo each other, so the first class has $S(n - 1, k - 1)$ elements.

In the second class, the block of $n$ has other elements too. Remove $n$ from its block. The block stays nonempty, so the result is a partition $\pi$ of $[n - 1]$ into $k$ blocks. Each $\pi$ arises in exactly $k$ ways, since $n$ may have been in any of the $k$ blocks of $\pi$, and the $k$ ways give different partitions. So the second class has $k \, S(n - 1, k)$ elements. The sum rule (@thm:sum-rule) adds the two classes.
:::

::: lean thm:stirling-second-recurrence
:::

For $n = 4$ and $k = 2$ the proof reads as follows. The block $\{4\}$ with a partition of $[3]$ into one block gives $123|4$. Put 4 into one of the two blocks of each of the three partitions $1|23$, $12|3$ and $13|2$ of $[3]$, and you get six more. So $S(4, 2) = 2 \cdot 3 + 1 = 7$.

The recurrence and the values $S(0, 0) = 1$ and $S(n, 0) = 0$ for $n \ge 1$ fix all the numbers. Write them in a triangle, with the row $n$ holding $S(n, 0), \dots, S(n, n)$. Then each entry is $k$ times the entry above it plus the entry above it to the left, as in Pascal's triangle with a weight. @fig:ptn-stirling-triangle shows rows 0 to 7.

::: figure fig:ptn-stirling-triangle {fig=d1-stirling-triangle width=0.85}
The Stirling numbers $S(n, k)$ of the second kind for $n \le 7$. The entry $S(6, 3) = 90$ comes from the two entries above it: $3 \cdot 25 + 15 = 90$, by @eq:ptn-second-rule with $k = 3$.
:::

::: example ex:ptn-toys-again (Toys in bags)
Chapter 5 put six different toys into three plain bags, with no bag empty, in $S(6, 3) = 90$ ways (@ex:ie-toys). The triangle gives the same number with no division: $S(6, 3) = 3 \, S(5, 3) + S(5, 2) = 3 \cdot 25 + 15 = 90$.
:::

The second column has a simple form: $S(n, 2) = 2^{n-1} - 1$ for $n \ge 1$, as Chapter 5 found. The diagonal next to the edge is $S(n, n - 1) = \binom{n}{2}$, since such a partition has one block of two elements and all other blocks of one element.

## Powers and falling factorials

Chapter 2 defined the falling factorial $n^{\underline{k}}$ for integers $n$ (@def:falling-factorial). The same product makes sense for each number $x$: $x^{\underline{k}} = x (x - 1) \cdots (x - k + 1)$, with $x^{\underline{0}} = 1$. It is a polynomial in $x$ of degree $k$. The Stirling numbers of the second kind convert powers into falling factorials.

::: proposition prop:powers-by-falling-factorials (Powers by falling factorials)
For each integer $n \ge 0$ and each number $x$,
$$ x^n = \sum_{k=0}^{n} S(n, k) \, x^{\underline{k}} . $$ {#eq:ptn-powers}
:::

::: proof
First let $x = m$ be a positive integer, and count the functions $f \colon [n] \to [m]$ in two ways. By @thm:count-functions there are $m^n$ of them. Now sort them by the size $k$ of their image. Such an $f$ gives a partition of $[n]$ into $k$ blocks, the nonempty sets $f^{-1}(y)$. It also gives an injective map from the set of blocks to $[m]$, which sends each block to the common value of $f$ on it. Conversely, a partition into $k$ blocks and an injective map of its blocks to $[m]$ give exactly one function with an image of size $k$. By the product rule and @thm:count-injections there are $S(n, k) \, m^{\underline{k}}$ such functions, and the sum rule gives @eq:ptn-powers for $x = m$.

Both sides of @eq:ptn-powers are polynomials in $x$. Their difference is a polynomial with infinitely many roots, all the positive integers. A nonzero polynomial has at most as many roots as its degree, so the difference is the zero polynomial.
:::

::: lean prop:powers-by-falling-factorials
:::

For $n = 3$ the proposition says that $x^3 = x + 3 x (x - 1) + x (x - 1) (x - 2)$, which you can check by expanding. The proof of the second part has a name, the polynomial argument: an identity of polynomials holds for all $x$ as soon as it holds for infinitely many values.

Falling factorials are easy to sum. Since $j^{\underline{k}} = k! \binom{j}{k}$, the hockey stick (@thm:hockey-stick) gives
$$ \sum_{j=0}^{m-1} j^{\underline{k}} = k! \binom{m}{k+1} = \frac{m^{\underline{k+1}}}{k + 1} . $$
Together with @eq:ptn-powers this sums any power.

::: example ex:ptn-sum-cubes (The sum of the cubes)
By @eq:ptn-powers with $n = 3$,
$$ \sum_{j=0}^{m-1} j^3 = \sum_{j=0}^{m-1} \bigl( j^{\underline{1}} + 3 j^{\underline{2}} + j^{\underline{3}} \bigr) = \frac{m^{\underline{2}}}{2} + m^{\underline{3}} + \frac{m^{\underline{4}}}{4} . $$
For $m = 4$ the left side is $0 + 1 + 8 + 27 = 36$, and the right side is $6 + 24 + 6 = 36$. Expanded, the right side is $\bigl( m (m - 1) / 2 \bigr)^2$.
:::

The first part of the proof also explains the formula of Chapter 5. A surjection from $[n]$ onto $[k]$ is a function with an image of size $k$, so there are $S(n, k) \, k^{\underline{k}} = k! \, S(n, k)$ of them, as @prop:ie-stirling-formula says.

::: check chk:ptn-set-partitions
1. Use row 7 of @fig:ptn-stirling-triangle to compute $S(8, 3)$.
2. Write $x^4$ as a sum of falling factorials.
3. In how many ways can 5 people split into two groups, with no group empty and no names for the groups?
:::
