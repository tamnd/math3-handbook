---
title: Twenty cards
---

## Cards, points and lines

We name the three values of each feature $0$, $1$ and $2$. Then a card is a point $x = (x_1, x_2, x_3, x_4)$ of the space $\mathbb{F}_3^4$. Take three elements of $\mathbb{F}_3$. If they are all equal or all different, then their sum is 0, because $3a = 0$ and $0 + 1 + 2 = 0$. In all other cases two are equal and the third is different, $a, a, b$, and the sum $2a + b = b - a$ is not 0. So three different cards form a line if and only if their sum is the zero vector.

This is a line in the sense of geometry too. The line through two different points $x$ and $y$ of $\mathbb{F}_3^n$ is the set of the points $x + t(y - x)$ with $t \in \mathbb{F}_3$. It has three points, for $t = 0, 1, 2$. The third point is $2y - x = -x - y$, and the three points have the sum 0. So any two different points $x$ and $y$ lie on exactly one line, and the third point of this line is $-x - y$. The three points are also an arithmetic progression $x$, $x + d$, $x + 2d$ with $d \ne 0$.

::: definition def:capm-cap-set (Cap set)
Let $n \ge 1$. A **cap set** is a subset $A$ of $\mathbb{F}_3^n$ that contains no line. In other words, there are no three different points $x, y, z \in A$ with $x + y + z = 0$. We write $c(n)$ for the largest number of points of a cap set in $\mathbb{F}_3^n$.
:::

We also say that $A$ *is a cap*. The definition has another form, which we use all the time:
$$ A \text{ is a cap} \iff \text{for all } x, y, z \in A \text{ with } x + y + z = 0 \text{ we have } x = y = z . $$ {#eq:capm-all-equal}
Suppose that $A$ is a cap and $x + y + z = 0$. Then two of the three points are equal, say $x = y$. So $z = -2x = x$, because $-2 = 1$ in $\mathbb{F}_3$, and all three are equal. The other direction is clear.

 A translation $x \mapsto x + v$ and an invertible linear map send lines to lines, so they send caps to caps.

On a line, two points are a cap and three are not. So $c(1) = 2$.

::: example ex:capm-plane (The plane)
In $\mathbb{F}_3^2$ the four points $(0,0)$, $(1,0)$, $(0,1)$, $(1,1)$ are a cap. In the first coordinate only the values 0 and 1 occur. If three of the points form a line, then their first coordinates are all equal or all different, so here they are all equal. The same holds for the second coordinates. So the three points are equal, and they are not a line.

Five points always contain a line. The plane has 9 points, and it has 4 directions with 3 parallel lines each. In a cap with 5 points each line has at most 2 points, so the three parallel lines of a direction have 2, 2 and 1 points. So each direction joins exactly two pairs of points of the cap. The four directions together join $4 \cdot 2 = 8$ pairs. But 5 points have $\binom 52 = 10$ pairs, and each pair lies on one line. So $c(2) = 4$.
:::

The first argument works in each dimension. The $2^n$ points with all coordinates in $\{0, 1\}$ are a cap, so $c(n) \ge 2^n$. In dimension 3 this gives 8 points, but 9 are possible (@exr:capm-bowl), and @prop:capm-small-caps shows that 10 are not. In dimension 4 we get 16, and @fig:capm-opening has 20.

::: proposition prop:capm-twenty (Twenty points without a line)
The set $Q$ of all $x \in \mathbb{F}_3^4$ with $x \ne 0$ and $x_1^2 + x_2^2 + x_3^2 = x_4^2$ is a cap with 20 points.
:::

::: proof
*The count.* A square in $\mathbb{F}_3$ is 0 or 1, and it is 0 only for $x_i = 0$. So $x_1^2 + x_2^2 + x_3^2$ is the number of nonzero coordinates among the first three, modulo 3. If $x_4 = 0$, this number must be 3, since $x \ne 0$. This gives $2^3 = 8$ points. If $x_4 = \pm 1$, it must be 1. This gives $2 \cdot 3 \cdot 2 = 12$ points. The sum is 20.

*No line.* Let $q(x) = x_1^2 + x_2^2 + x_3^2 - x_4^2$ and $b(x, y) = x_1 y_1 + x_2 y_2 + x_3 y_3 - x_4 y_4$. Then $q(x + y) = q(x) + 2 b(x, y) + q(y)$. Suppose that $x, y, z \in Q$ are different and $x + y + z = 0$. Then $0 = q(-z) = q(x + y) = 2 b(x, y)$, so $b(x, y) = 0$. Hence $q(sx + ty) = s^2 q(x) + 2st \, b(x, y) + t^2 q(y) = 0$ for all $s, t \in \mathbb{F}_3$. The vectors $x$ and $y$ are linearly independent: both are nonzero, $y \ne x$, and $y = -x$ would give $z = 0$. So $q$ is 0 on the plane $P$ that they span.

Two dimensions and one equation leave a vector $u \ne 0$ in $P$ with $u_4 = 0$. Since $q(u) = 0$, the count above shows that $u_1$, $u_2$ and $u_3$ are all nonzero. Choose $v \in P$ that is not a multiple of $u$. If $v_4 = 0$, then $v_1, v_2, v_3$ are nonzero too. We may replace $v$ by $-v$, so let $v_1 = u_1$. Then $u - v$ is a nonzero vector of $P$ with fourth coordinate 0 and first coordinate 0, a contradiction. If $v_4 \ne 0$, then exactly one of $v_1, v_2, v_3$ is nonzero, say $v_i$, and $b(u, v) = u_i v_i \ne 0$. But then $q(u + v) = 2 b(u, v) \ne 0$ although $u + v \in P$, again a contradiction.
:::

B. Davis and D. Maclagan tell the history of the game with these cards and give a short proof that 20 is the maximum [@davismaclagan2003]. @exr:capm-dimension-four leads through a version of it. So $c(4) = 20$.

## The question

::: remark rem:capm-rate (The rate)
How fast does $c(n)$ grow? We know $2^n \le c(n) \le 3^n$, so $2 \le c(n)^{1/n} \le 3$. We call $c(n)^{1/n}$ the [rate]{.idx} in dimension $n$. We shall see in @sec:capm-constructions that the rates have a limit for $n \to \infty$ and that no rate is larger than this limit. The cap set problem asks for the limit. In particular, is it smaller than 3?
:::

The answer to the last question is yes. The limit is at most 2.7552 (@thm:capm-ellenberg-gijswijt). The proof needs a few pages and only linear algebra. It counts monomials, and it is best seen as the second step of a method. The first step is a theorem on the zeros of a polynomial, and we begin with it. @sec:capm-nullstellensatz proves this theorem and @sec:capm-regular-subgraph applies it to graphs. @sec:capm-slice-rank to @sec:capm-sunflowers count monomials. @sec:capm-constructions and @sec:capm-limits are about lower bounds and about the limits of the method, and @sec:capm-computing has the programs.

::: check chk:capm-opening
1. Which card completes a line with the cards $(0, 1, 2, 2)$ and $(1, 1, 0, 2)$?
2. How many lines does $\mathbb{F}_3^n$ have? Give the number for $n = 4$.
3. In @fig:capm-opening choose two large points in the middle square. Where is the third point of their line?
:::
