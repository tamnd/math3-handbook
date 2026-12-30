---
title: Spreads
---

We return to the fifteen girls. Each day of the solution is a set of five lines of $\mathbf{P}^3(\mathbb{F}_2)$ that cover each point exactly once. Two lines of a plane always meet, so in a plane there is no such set. For which spaces does it exist? In the language of vectors, we want to divide the nonzero vectors into subspaces.

::: definition def:vebl-spread (Spread of subspaces) {lean="none: Mathlib has no spreads of a vector space; the tie waits for Math3/G25/Ch03ProjectiveSpaceAxioms.lean"}
Let $V$ be a vector space and $m \ge 1$. An $m$-spread of $V$, or a **spread of subspaces** of dimension $m$, is a set of subspaces of dimension $m$ of $V$. Each nonzero vector of $V$ must be in exactly one of them.
:::

A $2$-spread of $\mathbb{F}_q^4$ is a set of lines of $\mathbf{P}^3(\mathbb{F}_q)$ that covers each point once. All points of a space form a $1$-spread. The vector space $V$ itself is a spread of $V$ with one element.

::: example ex:vebl-f4-spread (Day 1 from the field with four elements)
Let $\mathbb{F}_4 = \{0, 1, \omega, \omega + 1\}$ with $\omega^2 = \omega + 1$. As a vector space over $\mathbb{F}_2$ it has the dimension $2$, so $\mathbb{F}_4^2$ has the dimension $4$ over $\mathbb{F}_2$. Write $0, 1, 2, 3$ for the four elements, in this order. Then the sum is the sum of binary digits without a carry, and $2 \cdot 2 = 3$ and $2 \cdot 3 = 1$. Write the pair $(a, b)$ as the number $4a + b$.

The multiples of one vector over $\mathbb{F}_4$ are four vectors, so they are a subspace of dimension $2$ over $\mathbb{F}_2$. The vector $(1, 2)$ has the number $6$. Its multiples by $2$ and $3$ are $(2, 3)$ and $(3, 1)$, with the numbers $11$ and $13$. This is the row $6, 11, 13$ of day 1. The other four rows come from $(0, 1)$, $(1, 0)$, $(1, 1)$ and $(1, 3)$:
$$ \{1, 2, 3\}, \qquad \{4, 8, 12\}, \qquad \{5, 10, 15\}, \qquad \{7, 9, 14\} . $$
Two different lines through $0$ in $\mathbb{F}_4^2$ have only $0$ in common, and each vector is on one. So this is a spread. @fig:vebl-spread shows it.
:::

::: figure fig:vebl-spread {fig=g25-vebl-spread width=0.8}
A spread of $\mathbf{P}^3(\mathbb{F}_2)$, day 1 of the puzzle. Five disjoint lines cover the fifteen points. They are the five points of the line $\mathbf{P}^1(\mathbb{F}_4)$, seen over $\mathbb{F}_2$. Two of the lines are drawn with bends.
:::

::: theorem thm:vebl-spread (When spreads exist) {lean="none: this library has not stated it yet"}
Let $q$ be a prime power and $n, m \ge 1$. The space $\mathbb{F}_q^n$ has an $m$-spread if and only if $m$ divides $n$. Each $m$-spread of $\mathbb{F}_q^n$ has $(q^n - 1) / (q^m - 1)$ elements.
:::

::: proof
Let there be an $m$-spread with $N$ elements. Each of them has $q^m - 1$ nonzero vectors, and together they have each nonzero vector once. So $N (q^m - 1) = q^n - 1$. Divide $n$ by $m$ with the remainder $r$, so $n = am + r$ with $0 \le r < m$. Then
$$ q^n - 1 = q^r (q^{am} - 1) + (q^r - 1) . $$ {#eq:vebl-remainder}
The number $q^m - 1$ is a divisor of $q^{am} - 1$, by the sum of a geometric series. So it is a divisor of $q^r - 1$. But $0 \le q^r - 1 < q^m - 1$, so $q^r - 1 = 0$ and $r = 0$.

Conversely, let $n = am$. By @thm:ffld-existence there is a field $L$ with $q^m$ elements, and by @thm:ffld-subfields it contains a field with $q$ elements, which we take as $\mathbb{F}_q$. So $L$ is a vector space of dimension $m$ over $\mathbb{F}_q$. The space $L^a$ has the dimension $am = n$ over $\mathbb{F}_q$, so it is isomorphic to $\mathbb{F}_q^n$. The subspaces of dimension $1$ of $L^a$ over $L$ have the dimension $m$ over $\mathbb{F}_q$. Each nonzero vector of $L^a$ is in exactly one of them. So they are an $m$-spread.
:::

So $\mathbf{P}^3(\mathbb{F}_q)$ has a spread of $q^2 + 1$ lines, and $\mathbf{P}^4(\mathbb{F}_q)$ has no set of disjoint lines that covers all points. In the first case this is a model of the line over $\mathbb{F}_{q^2}$ inside the space over $\mathbb{F}_q$.

::: example ex:vebl-kirkman (The seven days)
The table of @sec:vebl-opening consists of seven spreads of $\mathbf{P}^3(\mathbb{F}_2)$. You can check it by hand. In each row the third number is the sum of the other two without a carry, so the row is a line. On each day all fifteen numbers appear, so the day is a spread. And no row comes twice, so the $7 \cdot 5 = 35$ rows are all lines. Each two girls are on exactly one line. So they walk together exactly once.

A set of spreads that uses each line exactly once is called a packing. The program finds all spreads and all packings of $\mathbf{P}^3(\mathbb{F}_2)$ by search. There are $56$ spreads and $240$ packings, and our table is one of these.
:::

::: remark rem:vebl-other-solutions (Other solutions)
The puzzle does not ask that the rows are lines of $\mathbf{P}^3(\mathbb{F}_2)$. A solution is any set of $35$ triples of fifteen points with each pair in exactly one triple, divided into seven days. Such a set of triples satisfies V1 and V3, with three points on each line. If it also satisfies V2, it is a synthetic projective space with $15$ points. This is too many for a line with three points, and too many for a plane, since a plane with three points on each line has seven (@thm:rpp-counts). So its dimension is at least $3$, and by @cor:vebl-finite it is $\mathbf{P}^3(\mathbb{F}_2)$. There are solutions in which V2 fails, and @exr:vebl-not-a-space gives one of them.
:::

Spreads come back in Chapter 6. There a spread of a vector space of dimension $2m$ by subspaces of dimension $m$ gives an affine plane. The vectors are the points, and the subspaces of the spread with their translates are the lines. The spreads of @thm:vebl-spread give planes over fields, and other spreads give planes in which Desargues fails.

::: check chk:vebl-spreads
1. How many lines has a spread of $\mathbf{P}^3(\mathbb{F}_3)$? How many planes has a $3$-spread of $\mathbb{F}_2^6$?
2. Can the points of $\mathbf{P}^4(\mathbb{F}_2)$ be divided into disjoint lines? Give a reason that uses only the number of points.
3. In a spread of lines of $\mathbf{P}^3(\mathbb{F}_q)$, show that each plane contains exactly one line of the spread.
:::
