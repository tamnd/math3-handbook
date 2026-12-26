---
title: Shearer's inequality
---

Han's inequality uses all sets with $n - 1$ elements. In a problem from combinatorics other sets can be natural: the edges of a graph, or the neighbourhoods of the vertices. What matters is how often each index occurs.

Take four variables and the sets $S_1 = \{1, 2, 3\}$, $S_2 = \{1, 4\}$, $S_3 = \{2, 4\}$ and $S_4 = \{3\}$. Each index lies in exactly two of them. Expand each entropy $H(X_{S_j})$ with the chain rule, in the order of the indices. @fig:shea-cover shows the terms, one row for each set. In the column of the index 3 stand $H(X_3 \mid X_1, X_2)$ and $H(X_3)$. Both are at least $H(X_3 \mid X_1, X_2)$, because the condition of a set never contains more than all the earlier indices. So each column has at least twice the number at its foot, and the feet have the sum $H(X_1, \ldots, X_4)$.

::: figure fig:shea-cover {fig=p5-shea-cover width=1.0}
A family of four sets in which each index occurs twice. The row of $S_j$ holds the terms of the chain rule for $H(X_{S_j})$, where $H(3 \mid 1, 2)$ is short for $H(X_3 \mid X_1, X_2)$. The last row holds the terms for all four variables. In each column every term is at least the term in the last row.
:::

::: theorem thm:shea-shearer (Shearer's inequality) {lean="none: not in Mathlib"}
Let $X_1, \ldots, X_n$ have values in finite alphabets. Let $S_1, \ldots, S_m \subseteq [n]$ be sets, where the same set may occur more than once, and let $t \ge 1$ be an integer. If each $i \in [n]$ lies in at least $t$ of the sets, then
$$ t \, H(X_1, \ldots, X_n) \le \sum_{j=1}^m H(X_{S_j}) . $$ {#eq:shea-shearer}
:::

This is **Shearer's inequality**.

::: proof
Put $a_i = H(X_i \mid X_1, \ldots, X_{i-1})$. By the chain rule (@thm:entr-chain-rule), $H(X_1, \ldots, X_n) = a_1 + \cdots + a_n$. For a set $S$ the chain rule in the order of the indices gives
$$ H(X_S) = \sum_{i \in S} H(X_i \mid X_{S \cap [i-1]}) \ge \sum_{i \in S} a_i . $$ {#eq:shea-expand}
Here we used part 2 of @thm:entr-conditioning: the condition $X_{S \cap [i-1]}$ is a part of $X_{[i-1]}$, so it leaves at least as much entropy. Add @eq:shea-expand for $S_1, \ldots, S_m$. On the right side $a_i$ occurs once for each set that contains $i$, so at least $t$ times. Since $a_i \ge 0$, more than $t$ times is no loss, and the sum is at least $t (a_1 + \cdots + a_n)$.
:::

If every index lies in *exactly* $t$ sets, the proof does not use $a_i \ge 0$. The two earlier inequalities are special cases. The sets $[n] \setminus \{i\}$ with $t = n - 1$ give Han's inequality. The sets $\{1\}, \ldots, \{n\}$ with $t = 1$ give subadditivity.

## Weights

The family can carry weights in place of repeated sets. For the three pairs of three variables, the weight $\frac12$ on each pair is enough.

::: corollary cor:shea-weighted (Shearer's inequality with weights) {lean="none: not in Mathlib"}
Let $X = (X_1, \ldots, X_n)$ have values in finite alphabets, let $S_1, \ldots, S_m \subseteq [n]$, and let $w_1, \ldots, w_m \ge 0$ be real numbers. If $\sum_{j : i \in S_j} w_j \ge 1$ for each $i \in [n]$, then
$$ H(X) \le \sum_{j=1}^m w_j H(X_{S_j}) . $$
:::

::: proof
Multiply @eq:shea-expand for $S = S_j$ by $w_j \ge 0$ and add over $j$. On the right side the number $a_i \ge 0$ has the factor $\sum_{j : i \in S_j} w_j \ge 1$. So the sum is at least $a_1 + \cdots + a_n = H(X)$.
:::

## Counting with projections

Let $A$ be a set of vectors $x = (x_1, \ldots, x_n)$. For $S \subseteq [n]$ let $A_S$ be the set of all lists $x_S = (x_i)_{i \in S}$ with $x \in A$. We call $A_S$ the shadow, or *projection*, of $A$ on the coordinates in $S$.

::: corollary cor:shea-projections (Counting with projections) {lean="none: the case of three pairs is the Lean exercise of this chapter"}
Let $A$ be a finite set of vectors with $n$ coordinates, and let $A$ be not empty.

1. If each $i \in [n]$ lies in at least $t \ge 1$ of the sets $S_1, \ldots, S_m$, then $|A|^t \le |A_{S_1}| \cdots |A_{S_m}|$.
2. If $w_1, \ldots, w_m \ge 0$ and $\sum_{j : i \in S_j} w_j \ge 1$ for each $i$, then $|A| \le |A_{S_1}|^{w_1} \cdots |A_{S_m}|^{w_m}$.
:::

::: proof
Let $X$ be a uniform random element of $A$. Then $H(X) = \log |A|$. The variable $X_{S_j}$ has its values in $A_{S_j}$, so $H(X_{S_j}) \le \log |A_{S_j}|$ by @thm:entr-bounds. Part 1 follows from @thm:shea-shearer and part 2 from @cor:shea-weighted, by taking $2$ to the power of both sides.
:::

The law of $X_{S_j}$ is not uniform on $A_{S_j}$ in general, and then the bound is strict. For three coordinates and the three pairs, part 1 is the bound $|A|^2 \le |A_{12}| \, |A_{13}| \, |A_{23}|$ of @sec:shea-opening. For $n$ coordinates and the sets $[n] \setminus \{i\}$, it is the discrete inequality of Loomis and Whitney:
$$ |A|^{n-1} \le \prod_{i=1}^n |A_{[n] \setminus \{i\}}| . $$ {#eq:shea-loomis-whitney}

::: example ex:shea-tables (Three tables)
A shop has three tables. One lists which customer bought which article, one lists which customer pays in which way, and one lists which article may be paid in which way. Each table has 1000 rows. A program joins them: it lists all triples (customer, article, way) whose three pairs stand in the tables. How long can the list be? The triples form a set $A$ whose three projections lie in the tables. So $|A| \le \sqrt{1000^3} < 31{,}623$, and the list has at most 31,622 rows. Two tables with 1000 rows can give $1000^2$ joined rows, if all rows have the same customer. The third table saves at least the factor 31.
:::

## How good is the bound?

For the shadows 4, 6 and 9 the bound is 14. The set of @ex:shea-twelve has 12 points. Is there a set with 13 or 14? We count a second time, without entropy.

Let $A \subset \mathbb{Z}^3$ be finite, and let $c(x, y)$ be the number of points of $A$ above the floor point $(x, y)$. Push every column down: replace the points above $(x, y)$ by the heights $0, 1, \ldots, c(x, y) - 1$. The number of points and the floor shadow stay the same. In the shadow $A_{13}$, the part with a fixed $x$ now has $\max_y c(x, y)$ points. Before the push it had at least so many, because it contains the heights of the highest column. The same holds for $A_{23}$. So no shadow grows.

It is enough to look at stacks. A stack is given by a floor set with 4 points and a positive number $c$ at each of them. Its other shadows have $\sum_x \max_y c(x, y)$ and $\sum_y \max_x c(x, y)$ points. Only the pattern of the floor matters, that is, which points share a row or a column. No column is higher than the smaller of the other two shadows. The program lists all patterns and all heights up to 6, and the largest stack with the two shadows at most 6 and 9 has 12 points. So the answer to the question of the opening is 12, and entropy gives 14.

The small loss comes from whole numbers. For boxes with the sides $a$, $b$ and $c$ the bound is exact, and boxes have all sizes. So the exponent $\frac12$ in $\sqrt{|A_{12}| \, |A_{13}| \, |A_{23}|}$ cannot be smaller.

::: check chk:shea-shearer
1. Where does the proof of @thm:shea-shearer use that entropy is not negative? Give a family of sets for which this step loses something.
2. The sets $\{1, 2\}, \{2, 3\}, \{3, 4\}, \{4, 5\}, \{5, 1\}$ and the numbers $|A_{S_j}| = 4$ are given. How large can $|A|$ be by @cor:shea-projections? Give a set of this size.
3. Someone uses the weights $w_{12} = 1$ and $w_{13} = w_{23} = 0$ for three coordinates. Which condition fails?
:::
