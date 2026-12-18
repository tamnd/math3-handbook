---
title: Pairs and triples
---

In Section 1 the counts were exact. In most olympiad problems one side of @eq:dbc-pairs is known only as a bound. If each pair of points lies in at most $\lambda$ sets, then the right side is at most $\lambda \binom{n}{2}$, and so is the left side. If the sets are large, the left side is large, and the two facts fight. This section makes "large" precise.

## Sets that meet at most once

::: example ex:dbc-packing (Triples that share at most one point)
How many 3-element subsets of a 7-element set can we choose, so that each two of them share at most one element? Two subsets that share at most one element have no pair of points in common. So each of the $\binom{7}{2} = 21$ pairs lies in at most one chosen set, and @eq:dbc-pairs gives $3m \le 21$, so $m \le 7$. The seven lines of the Fano plane share at most one point each, so 7 is the answer.
:::

Here every set had the same size, so the left side of @eq:dbc-pairs was a known number. When the sizes differ, or when the sizes are the unknowns, we need a lower bound for a sum of $\binom{x_i}{2}$ with a known total of the $x_i$. The function $x \mapsto \binom{x}{2} = x(x - 1)/2$ grows faster and faster, so the sum is least when the $x_i$ are equal. The next lemma says this for real numbers.

::: lemma lem:dbc-convex (The sum of $\binom{x}{2}$)
Let $x_1, \dots, x_n$ be real numbers with mean $\bar{x} = (x_1 + \dots + x_n)/n$, and write $\binom{x}{2} = x(x - 1)/2$. Then
$$ \sum_{i=1}^{n} \binom{x_i}{2} \ge n \binom{\bar{x}}{2} , $$
with equality exactly when all the $x_i$ are equal.
:::

::: proof
The squares $(x_i - \bar{x})^2$ are at least 0, and their sum is
$$ \sum_{i=1}^{n} (x_i - \bar{x})^2 = \sum_{i=1}^{n} x_i^2 - 2 \bar{x} \sum_{i=1}^{n} x_i + n \bar{x}^2 = \sum_{i=1}^{n} x_i^2 - n \bar{x}^2 , $$
since $\sum x_i = n \bar{x}$. So $\sum x_i^2 \ge n \bar{x}^2$, with equality exactly when every $x_i$ equals $\bar{x}$. Subtract $\sum x_i = n \bar{x}$ from both sides and divide by 2.
:::

::: lean lem:dbc-convex
:::

The form $\sum x_i^2 \ge (\sum x_i)^2 / n$ of the same inequality comes up again in Section 4. For integers there is a sharper statement: with a fixed sum, the least value of $\sum \binom{x_i}{2}$ comes when any two of the $x_i$ differ by at most 1 (@exr:dbc-balanced). For most problems the real form is enough.

::: example ex:dbc-overlap (Two committees with three common members)
A club of ten people has seven committees, each with five members. Then some two committees have at least three common members. Let $x_p$ be the number of committees of person $p$. By @eq:dbc-rows-columns, $\sum x_p = 7 \cdot 5 = 35$, so the mean is $3.5$. Count the triples (person, two committees of that person). By people, the number is $\sum \binom{x_p}{2}$, which @lem:dbc-convex bounds below by $10 \binom{3.5}{2} = 43.75$. By pairs of committees, it is the sum of the $\binom{7}{2} = 21$ sizes of the intersections. If each intersection had at most 2 members, the sum would be at most $42 < 43.75$.
:::

The proof never found the two committees. It showed that the intersections are too large on average to be all small. This is the pigeonhole principle of Chapter 5 in the form "some number is at least the average", and double counting computed the average.

## The judges

The judges of IMO 1998 count pairs of judges, not pairs of points, and the convexity enters through each contestant.

::: proposition prop:dbc-judges (IMO 1998, Problem 2)
In a competition there are $a$ contestants and $b$ judges, where $b \ge 3$ is an odd integer. Each judge rates each contestant as either "pass" or "fail". Suppose that $k$ is a number such that, for any two judges, their ratings agree on at most $k$ contestants. Then
$$ \frac{k}{a} \ge \frac{b - 1}{2b} $$
[@imo1998].
:::

@fig:dbc-judges shows the table of the problem, with a row for each judge and a column for each contestant. The proof counts the triples (contestant, pair of judges that agree on the contestant) in two ways.

::: figure fig:dbc-judges {fig=d11-dbc-judges}
Five judges rate eight contestants; a shaded cell is a pass. A column with two ratings of one kind and three of the other has $\binom{2}{2} + \binom{3}{2} = 4$ pairs of judges that agree on it. The eight columns give 32 agreements, shared by $\binom{5}{2} = 10$ pairs of judges, so some pair agrees on at least 4 contestants. Here $k = 4$ meets the bound $k \ge 8 \cdot 4/10 = 3.2$.
:::

::: proof
Write $b = 2m + 1$ with $m \ge 1$. Let $N$ be the number of triples $(c, \{J, J'\})$ where $c$ is a contestant and $J \ne J'$ are judges with the same rating of $c$.

Count by the pairs of judges. There are $\binom{b}{2} = m(2m + 1)$ pairs, and each pair agrees on at most $k$ contestants. So $N \le k m (2m + 1)$.

Count by the contestants. Suppose that $x$ judges pass the contestant $c$ and $b - x$ fail $c$. Two judges agree on $c$ when both pass or both fail, so $c$ gives $\binom{x}{2} + \binom{b - x}{2}$ triples. Expand:
$$ \binom{x}{2} + \binom{b - x}{2} = x^2 - bx + \frac{b^2 - b}{2} = \Bigl( x - \frac{b}{2} \Bigr)^2 + \frac{b^2 - 2b}{4} . $$
Since $b = 2m + 1$ is odd and $x$ is an integer, $\lvert x - b/2 \rvert \ge \frac12$, so the square is at least $\frac14$. Then the right side is at least $\frac{1 + b^2 - 2b}{4} = \frac{(b - 1)^2}{4} = m^2$. So $N \ge a m^2$.

Together, $a m^2 \le k m (2m + 1)$. Divide by $a m (2m + 1)$, which is positive:
$$ \frac{k}{a} \ge \frac{m}{2m + 1} = \frac{b - 1}{2b} . $$
:::

The bound of each column is the convexity of @lem:dbc-convex for the two numbers $x$ and $b - x$, with the gain from integers. The real form of the lemma gives only $\frac{(b - 1)^2 - 1}{4} = m^2 - \frac14$ for each column. That is still enough here. The number of pairs that agree on a column is an integer, and an integer that is at least $m^2 - \frac14$ is at least $m^2$.

Is the bound sharp? For $b = 3$ and $a = 4$ it says $k \ge \frac43$, so $k \ge 2$, and @exr:dbc-judges-small finds a table with $k = 2$. A search over all tables with $b = 3$ and $a \le 7$ finds the least $k$ to be $\lceil a/3 \rceil$ each time, which is the bound. The function `Agreement` of examples/D11/doublecount computes $k$ for a table. The tests run it on 2000 random tables and check the inequality on each, and @exr:dbc-random-judges asks how close random tables come to the bound.

::: check chk:dbc-pairs
1. In @ex:dbc-packing, replace 7 by 9. What bound does the count give for the number of 3-element subsets that pairwise share at most one element? Which example of Section 1 meets it?
2. Compute $\binom{x}{2} + \binom{7 - x}{2}$ for $x = 0, 1, \dots, 7$, and check that the least value is $m^2 = 9$.
3. In @fig:dbc-judges, list the 10 pairs of judges and the number of contestants on which each pair agrees. Check that the total is 32.
:::
