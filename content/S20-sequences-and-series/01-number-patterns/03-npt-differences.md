---
title: "Differences"
---

To find the rule of a pattern, look at the steps from each term to the next. In this section we make these steps into a new sequence, and we prove what they tell us about the formula.

## The sequence of differences

::: definition def:npt-differences (Differences)
Let $a_1, a_2, a_3, \dots$ be a sequence. Its **sequence of differences** is the sequence $d_1, d_2, d_3, \dots$ with
$$ d_n = a_{n+1} - a_n. $$
The differences of the sequence $(d_n)$ are the **second differences** of $(a_n)$.
:::

A table shows the differences well. Write the terms in a row. Write each difference below and between the two terms that make it. @fig:npt-table does this for the tiles of the opening question.

::: figure fig:npt-table {fig=s20-npt-table width=0.85}
The difference table of the tile numbers $1, 5, 13, 25, 41, 61$. Each number of a lower row is the number above it on the right minus the number above it on the left. The first differences grow by 4, and all the second differences are 4.
:::

The first differences of the tiles are $4, 8, 12, 16, 20$, and the second differences are all 4. A finite list of $k$ terms has $k - 1$ differences and $k - 2$ second differences. Each row of the table is one place shorter than the row above it.

@fig:npt-rises shows the differences in a graph. The difference $d_n$ is the rise from the dot at $n$ to the dot at $n + 1$. For $3n + 1$ all the rises are 3. For $n^2$ the rises are $3, 5, 7, 9, 11$, and they grow by 2 at each step.

::: figure fig:npt-rises {fig=s20-npt-rises width=1}
Differences as rises. (a) The dots of $3n + 1$ rise by 3 at each step. (b) The dots of $n^2$ rise by 3, 5, 7, 9 and 11, so the second differences are all 2.
:::

## Constant differences

When all the differences are the same number, the formula is linear.

::: proposition prop:npt-linear (Constant differences)
Let $(a_n)$ be a sequence and let $d$ be a number. All the differences $a_{n+1} - a_n$ are equal to $d$ exactly when
$$ a_n = a_1 + (n - 1)d \quad \text{for every } n \ge 1. $$
:::

::: proof
Suppose first that $a_n = a_1 + (n - 1)d$ for every $n$. Then
$$ a_{n+1} - a_n = \left(a_1 + nd\right) - \left(a_1 + (n - 1)d\right) = d. $$

Now suppose that all the differences are $d$. Write $a_n$ as the first term plus the steps up to $a_n$:
$$ a_n = a_1 + (a_2 - a_1) + (a_3 - a_2) + \dots + (a_n - a_{n-1}). $$
This is true, because on the right each term from $a_2$ to $a_{n-1}$ is added once and taken away once. Only $a_n$ is left. There are $n - 1$ brackets, and each one is $d$. So $a_n = a_1 + (n - 1)d$.
:::

The formula $a_1 + (n - 1)d$ is $dn + (a_1 - d)$, a linear formula $pn + q$ with $p = d$. In the other direction, the differences of $pn + q$ are all $p$. So a sequence has constant differences exactly when its formula is linear, and the slope of the dots is the difference. Chapter 2 studies these sequences, the arithmetic sequences (@thm:ari-linear).

## Constant second differences

The squares have the second differences 2. We now show that every quadratic formula has constant second differences.

::: proposition prop:npt-quadratic (The differences of a quadratic)
Let $p$, $q$ and $r$ be numbers, and let $a_n = pn^2 + qn + r$. Then
$$ a_{n+1} - a_n = 2pn + p + q, $$
and every second difference of $(a_n)$ is $2p$.
:::

::: proof
We expand $(n + 1)^2 = n^2 + 2n + 1$:
$$ a_{n+1} - a_n = p(n^2 + 2n + 1) + q(n + 1) + r - (pn^2 + qn + r) = 2pn + p + q. $$
This is a linear formula in $n$ with the slope $2p$. By @prop:npt-linear its differences are all $2p$.
:::

The converse is the useful part. It turns a table into a formula.

::: theorem thm:npt-second (Constant second differences)
Let $(a_n)$ be a sequence whose second differences are all equal to the number $s$. Then there are numbers $q$ and $r$ with
$$ a_n = \frac{s}{2}\,n^2 + qn + r \quad \text{for every } n \ge 1. $$
:::

::: proof
Let $b_n = a_n - \frac{s}{2}n^2$. A difference of $(b_n)$ is a difference of $(a_n)$ minus a difference of $\left(\frac s2 n^2\right)$, because
$$ b_{n+1} - b_n = \left(a_{n+1} - a_n\right) - \left(\tfrac s2 (n + 1)^2 - \tfrac s2 n^2\right). $$
For the same reason, a second difference of $(b_n)$ is a second difference of $(a_n)$ minus a second difference of $\left(\frac s2 n^2\right)$. The first is $s$ by our assumption, and the second is $2 \cdot \frac s2 = s$ by @prop:npt-quadratic. So all the second differences of $(b_n)$ are 0.

Second differences 0 mean that all the first differences of $(b_n)$ are the same number. Call it $e$. By @prop:npt-linear, $b_n = b_1 + (n - 1)e = en + (b_1 - e)$. So $a_n = \frac s2 n^2 + en + (b_1 - e)$, and we take $q = e$ and $r = b_1 - e$.
:::

The proof is also a method. Take away $\frac s2 n^2$ from the terms, and find the linear rule of what is left.

::: example ex:npt-tiles (The tiles of the opening)
The tile numbers are $1, 5, 13, 25, 41, \dots$ and their second differences are 4. Suppose that the second differences stay 4. Find the formula, and the number of tiles in figure 100.

Here $s = 4$, so we take away $2n^2$. The numbers $a_n - 2n^2$ are $1 - 2 = -1$, $5 - 8 = -3$, $13 - 18 = -5$ and $25 - 32 = -7$. Their differences are all $-2$, so $a_n - 2n^2 = -1 + (n - 1)(-2) = -2n + 1$. So
$$ a_n = 2n^2 - 2n + 1, \qquad a_{100} = 20\,000 - 200 + 1 = 19\,801. $$
:::

The example assumed that the second differences stay 4. For the tiles we can prove the formula with a picture. Colour the tiles of figure $n$ like a chessboard. The tiles of the colour of the four corner tiles make a tilted square of $n$ rows of $n$ tiles. The tiles of the other colour make a tilted square of $n - 1$ rows of $n - 1$ tiles. So figure $n$ has $n^2 + (n - 1)^2 = 2n^2 - 2n + 1$ tiles, for every $n$.

A second method uses three terms and three unknowns. With $a_n = pn^2 + qn + r$, the first three terms give three equations.

::: example ex:npt-system
A sequence has a quadratic formula and starts $3, 8, 15, \dots$ Find the formula.

We need $p + q + r = 3$, $4p + 2q + r = 8$ and $9p + 3q + r = 15$. Subtract the first equation from the second, and the second from the third: $3p + q = 5$ and $5p + q = 7$. Subtract again: $2p = 2$, so $p = 1$. Then $q = 2$ and $r = 0$. The formula is $a_n = n^2 + 2n$, and $a_4 = 24$.
:::

The subtractions in @ex:npt-system are the differences of the table in a new dress: $5$ and $7$ are the first differences, and $2 = 2p$ is the second difference.

::: pitfall pit:npt-constant-check (Check the whole row)
The sequence $1, 2, 4, 8, 16, \dots$ has the differences $1, 2, 4, 8, \dots$, the same numbers again. The second differences are $1, 2, 4, \dots$ as well, and no row of the table is constant. So no quadratic formula fits the powers of 2. Before you use @thm:npt-second, check that the whole row of second differences is constant, not only its first two numbers.
:::

::: check chk:npt-differences
1. Write the differences and the second differences of $2, 7, 14, 23, 34$.
2. Find the formula of the sequence in question 1, if its second differences stay the same.
3. The differences of a sequence are all $-4$, and $a_1 = 30$. Find $a_n$ and $a_{20}$.
4. Compute the second differences of $a_n = 5n^2 - n + 7$ without a table.
:::
