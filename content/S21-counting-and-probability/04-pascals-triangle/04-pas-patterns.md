---
title: "Sums along a diagonal"
---

In @fig:pas-opening, add the numbers $1, 3, 6, 10$ that go down and to the left from the end of row 2. The sum is 20, and 20 is in row 6, below and to the right of the 10. The same thing happens on other diagonals: $1 + 4 + 10 = 15$, and 15 is in row 6. This pattern is the **hockey stick identity**.

::: theorem thm:pas-hockey (The hockey stick identity)
Let $k$ and $n$ be whole numbers with $0 \le k \le n$. Then
$$ \binom{k}{k} + \binom{k + 1}{k} + \binom{k + 2}{k} + \dots + \binom{n}{k} = \binom{n + 1}{k + 1}. $$
:::

@fig:pas-hockey shows the identity for $k = 2$ and $n = 5$. The numbers on the left side form a long line, the handle of the stick. The number on the right side is the blade.

::: figure fig:pas-hockey {fig=s21-pas-hockey width=0.6}
The hockey stick for $k = 2$ and $n = 5$: $\binom{2}{2} + \binom{3}{2} + \binom{4}{2} + \binom{5}{2} = 1 + 3 + 6 + 10 = 20 = \binom{6}{3}$.
:::

::: proof
First, a proof by counting. Count the subsets of $k + 1$ elements of $\{1, 2, \dots, n + 1\}$. There are $\binom{n + 1}{k + 1}$ of them. Sort them by their largest element $m$. The value of $m$ is at least $k + 1$ and at most $n + 1$. If the largest element is $m$, then the other $k$ elements are a subset of $\{1, \dots, m - 1\}$, so there are $\binom{m - 1}{k}$ such subsets. For $m = k + 1, k + 2, \dots, n + 1$ these numbers are $\binom{k}{k}, \binom{k + 1}{k}, \dots, \binom{n}{k}$. By the addition principle their sum is $\binom{n + 1}{k + 1}$.

Second, a proof by Pascal's rule. We use induction on $n$, for a fixed $k$. For $n = k$ both sides are 1. Let $n > k$, and suppose that the identity is true for $n - 1$. Then the sum of the first terms up to $\binom{n - 1}{k}$ is $\binom{n}{k + 1}$, so
$$ \binom{k}{k} + \dots + \binom{n - 1}{k} + \binom{n}{k} = \binom{n}{k + 1} + \binom{n}{k} = \binom{n + 1}{k + 1}, $$
by @thm:pas-rule for row $n + 1$ and place $k + 1$.
:::

The proof by Pascal's rule shows the stick in the triangle. The blade $\binom{n + 1}{k + 1}$ is the sum of $\binom{n}{k}$ and the number to its right in row $n$. That number is again a sum, and so on up the handle.

::: example ex:pas-gauss (The sum $1 + 2 + \dots + n$)
For $k = 1$ the handle is $\binom{1}{1} + \binom{2}{1} + \dots + \binom{n}{1} = 1 + 2 + \dots + n$. So
$$ 1 + 2 + \dots + n = \binom{n + 1}{2} = \frac{(n + 1) n}{2}. $$
This is the sum of Gauss from S20, Chapter 3. For $n = 100$ it gives $\binom{101}{2} = 5050$.
:::

::: example ex:pas-pyramid (A pyramid of balls)
Balls are stacked in a pyramid with a triangle as its base. The top layer has 1 ball, and the layers below it have $3, 6, 10, \dots$ balls, the triangle numbers. Layer $m$ from the top has $\binom{m + 1}{2}$ balls. A pyramid of 4 layers has
$$ \binom{2}{2} + \binom{3}{2} + \binom{4}{2} + \binom{5}{2} = \binom{6}{3} = 20 $$
balls, as in @fig:pas-hockey. The numbers $\binom{m + 2}{3} = 1, 4, 10, 20, 35, \dots$ of balls in these pyramids are the [[tetrahedral-number>|tetrahedral numbers]].
:::

::: pitfall pit:pas-hockey-start (The handle starts at the edge)
The identity needs the sum to start at $\binom{k}{k} = 1$, at the edge of the triangle. If the sum starts lower, subtract the missing part. For example,
$$ \binom{4}{2} + \binom{5}{2} + \binom{6}{2} = \binom{7}{3} - \Bigl(\binom{2}{2} + \binom{3}{2}\Bigr) = 35 - \binom{4}{3} = 35 - 4 = 31, $$
and indeed $6 + 10 + 15 = 31$.
:::

::: check chk:pas-patterns
1. Compute $1 + 4 + 10 + 20 + 35$ with the hockey stick identity.
2. Compute $1 + 2 + 3 + \dots + 30$ with the hockey stick identity.
3. Compute $\binom{5}{2} + \binom{6}{2} + \binom{7}{2} + \binom{8}{2} + \binom{9}{2}$.
4. By symmetry, each hockey stick has a mirror image. Write the mirror image of @fig:pas-hockey as a sum of $\binom{n}{0}$, $\binom{n + 1}{1}$, and so on.
:::
