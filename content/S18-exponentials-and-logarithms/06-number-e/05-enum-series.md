---
title: A fast road to e
---

The rows $a_n$ and $b_n$ catch $e$, but slowly: $a_{1000}$ gives only two correct decimals. In this section we open the brackets of $a_n$ and find a sum that gives $e$ to many decimals with little work.

## Opening the brackets

For a whole number $k \ge 1$, the product $1 \cdot 2 \cdot 3 \cdots k$ is written $k!$ and read "$k$ factorial". So $1! = 1$, $2! = 2$, $3! = 6$, $4! = 24$ and $5! = 120$. We also put $0! = 1$. The number $k!$ counts the orders of $k$ things in a row: $k$ choices for the first place, then $k - 1$ for the second, and so on.

Now take $n = 3$ and write $a_3 = \left(1 + \frac13\right)\left(1 + \frac13\right)\left(1 + \frac13\right)$. To multiply out, choose either 1 or $\frac13$ from each bracket, and add the products of all $2^3 = 8$ choices (@fig:enum-tree). One choice takes no $\frac13$, three choices take one, three take two, and one takes three. So
$$ a_3 = 1 + 3 \cdot \frac13 + 3 \cdot \frac19 + 1 \cdot \frac{1}{27} = \frac{64}{27}. $$

::: figure fig:enum-tree {fig=s18-enum-tree width=0.9}
The eight ways to choose 1 or $\frac13$ from each of the three brackets of $\left(1 + \frac13\right)^3$. The column on the right sorts them by the number of factors $\frac13$: 1 way with none, 3 with one, 3 with two and 1 with three. The sum is $\frac{64}{27} \approx 2.370$.
:::

::: proposition prop:enum-expand (The brackets of $a_n$ opened)
For every whole number $n \ge 1$,
$$ a_n = 1 + 1 + \frac{1}{2!}\left(1 - \frac1n\right) + \frac{1}{3!}\left(1 - \frac1n\right)\left(1 - \frac2n\right) + \dots + \frac{1}{n!}\left(1 - \frac1n\right)\cdots\left(1 - \frac{n-1}{n}\right). $$
:::

::: proof
Multiply out the $n$ brackets of $\left(1 + \frac1n\right)^n$. Each term of the result chooses 1 or $\frac1n$ from each bracket. A term that takes $\frac1n$ from exactly $k$ brackets is $\frac{1}{n^k}$. To count these terms, first count the ordered lists of $k$ different brackets: $n$ choices for the first, $n - 1$ for the second, down to $n - k + 1$ for the last. Each set of $k$ brackets appears in $k!$ orders in these lists. So there are $\frac{n(n-1)\cdots(n-k+1)}{k!}$ terms, and together they give
$$ \frac{n(n-1)\cdots(n-k+1)}{k! \, n^k} = \frac{1}{k!} \cdot \frac{n}{n} \cdot \frac{n-1}{n} \cdots \frac{n-k+1}{n} = \frac{1}{k!}\left(1 - \frac1n\right)\cdots\left(1 - \frac{k-1}{n}\right). $$
For $k = 0$ and $k = 1$ this is 1. Add over $k = 0, 1, \dots, n$.
:::

## The series

Each bracket $\left(1 - \frac{i}{n}\right)$ is less than 1, so each term of @prop:enum-expand is less than $\frac{1}{k!}$. When $n$ grows, each bracket comes close to 1, and the term comes close to $\frac{1}{k!}$. This suggests that $e$ is the sum of all the numbers $\frac{1}{k!}$:
$$ e = 1 + 1 + \frac{1}{2!} + \frac{1}{3!} + \frac{1}{4!} + \dots $$
Let $s_j = 1 + 1 + \frac{1}{2!} + \dots + \frac{1}{j!}$ be the sum of the first terms. The theorem says how close $s_j$ is to $e$.

::: theorem thm:enum-series (The series of e)
For every whole number $j \ge 1$,
$$ s_j < e \le s_j + \frac{1}{j! \cdot j}. $$
:::

::: proof
The upper bound. For $n > j$, @prop:enum-expand gives $a_n < s_n = s_j + \frac{1}{(j+1)!} + \dots + \frac{1}{n!}$. Each term of this tail is at most $q = \frac{1}{j+1}$ times the term before it, so the tail is less than
$$ \frac{1}{(j+1)!}\left(1 + q + \dots + q^{n-j-1}\right) < \frac{1}{(j+1)!} \cdot \frac{1}{1 - q} = \frac{1}{(j+1)!} \cdot \frac{j+1}{j} = \frac{1}{j! \cdot j}. $$
Here we used $1 + q + \dots + q^m = \frac{1 - q^{m+1}}{1 - q} < \frac{1}{1 - q}$, as in Chapter 1. Put $c = s_j + \frac{1}{j! \, j}$. Then $a_n < c$ for every $n$, since the row rises. Suppose that $e > c$. Then $e - a_n > e - c$ for every $n$. But $e - a_n < b_n - a_n < \frac3n$, and $\frac3n < e - c$ for large $n$. This is impossible, so $e \le c$.

The lower bound. Fix $k \le j < n$. For numbers $x$ and $y$ between 0 and 1, $(1 - x)(1 - y) = 1 - x - y + xy \ge 1 - x - y$. Used again and again, this gives
$$ \left(1 - \frac1n\right)\cdots\left(1 - \frac{k-1}{n}\right) \ge 1 - \frac{1 + 2 + \dots + (k - 1)}{n} \ge 1 - \frac{j^2}{n}. $$
So the terms of @prop:enum-expand for $k \le j$ are at least $\left(1 - \frac{j^2}{n}\right)\frac{1}{k!}$, and $e > a_n \ge \left(1 - \frac{j^2}{n}\right) s_j > s_j - \frac{3j^2}{n}$, since $s_j < 3$. The same holds with $j + 1$ in place of $j$. If $e$ were less than $s_{j+1}$, a large $n$ would give $\frac{3(j+1)^2}{n} < s_{j+1} - e$, which is impossible. So $e \ge s_{j+1} > s_j$.
:::

The bound $\frac{1}{j! \, j}$ shrinks fast. For $j = 10$ it is less than $0.000\,000\,03$, so the eleven terms from $\frac{1}{0!}$ to $\frac{1}{10!}$ give $e$ to seven decimals. Compare this with the row $a_n$, which needs $n$ in the millions for six decimals (@fig:enum-race).

| $j$ | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|
| $s_j$ | 2.5 | 2.708 33 | 2.718 06 | 2.718 279 | 2.718 281 80 |
| $\frac{1}{j! \, j}$ | 0.25 | 0.0104 | 0.000 23 | 0.000 003 1 | 0.000 000 028 |

::: figure fig:enum-race {fig=s18-enum-race width=0.85}
Two roads to $e$. The sums $s_j$ for $j = 1, \dots, 8$ (squares) reach the dashed line $y = e$ in a few steps. The amounts $a_n$ for $n = 1, \dots, 8$ (dots) are still far below it.
:::

::: example ex:enum-three-decimals (e to three decimals)
How many terms of the series give $e$ to three decimals?

We need the bound $\frac{1}{j! \, j}$ below $0.0005$. For $j = 6$ it is $\frac{1}{4320} \approx 0.000\,23$. So $2.718\,05 < e < 2.718\,29$, and $e = 2.718$ to three decimals. Seven terms, from $\frac{1}{0!}$ to $\frac{1}{6!}$, were enough.
:::

::: check chk:enum-series
1. Compute $5!$, $6!$ and $\frac{8!}{6!}$.
2. Write out @prop:enum-expand for $n = 4$, and check that it gives $\left(\frac54\right)^4 = \frac{625}{256}$.
3. Compute $s_5$ as a fraction, and use @thm:enum-series to give an interval for $e$.
4. Why is each term of @prop:enum-expand less than the matching term $\frac{1}{k!}$ of the series?
:::
