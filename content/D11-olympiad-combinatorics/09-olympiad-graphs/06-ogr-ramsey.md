---
title: Ramsey problems at the olympiad
---

D1 proved the party problem: each colouring of the edges of $K_6$ with two colours has a [[monochromatic|monochromatic]] triangle (@thm:r33). It also proved that each colouring of the edges of $K_{17}$ with three colours has one (@prop:ram-r333). These are statements about [[ramsey-number|Ramsey numbers]], $R(3, 3) = 6$ and $R(3, 3, 3) \le 17$. Olympiad problems dress them as letters, as friendships or as coloured segments, and then ask a little more. This section solves three such problems.

## Seventeen scientists

::: proposition prop:ogr-scientists (IMO 1964, Problem 4)
Seventeen people write letters to each other, each to all the others. The letters discuss only three topics, and each two people write to each other about only one topic. Then some three people write to each other about the same topic.
:::

::: proof
Take the people as the vertices of $K_{17}$, and colour each edge by the topic of the two people. Pick a person $v$. The 16 edges at $v$ have three colours, and $16 = 3 \cdot 5 + 1$, so by the [[pigeonhole-principle|pigeonhole principle]] at least 6 of them have one colour, say the first topic. Let $A$ be a set of six people that $v$ writes to about the first topic. If two people of $A$ also use the first topic, they form a triangle of that topic with $v$. Otherwise the edges inside $A$ use only the other two topics, and by @thm:r33 the six people of $A$ hold a triangle of one topic.
:::

@fig:ogr-scientists shows the two steps. The proof is that of @prop:ram-r333, told in the words of the problem. Seventeen is the smallest number that works: Greenwood and Gleason [@greenwood1955] coloured the edges of $K_{16}$ with three colours and no monochromatic triangle.

::: figure fig:ogr-scientists {fig=d11-ogr-scientists}
Left: one person $v$ and the 16 others. The edge colours are the topics, with 6, 5 and 5 edges, and the six edges of the first topic end at the circled people. Right: the six circled people. The edges among them use the other two topics, and a triangle of one topic appears (thick).
:::

## How many triangles of one colour

The party problem promises one monochromatic triangle in $K_6$, and in fact there are always two (@exr:ram-goodman). The same idea counts them for each $n$.

Colour the edges of $K_n$ with two colours. At a vertex $v$, two edges of different colours make a mixed angle. A triangle of one colour has no mixed angle. A triangle with two colours has exactly two mixed angles: its edges have the colours $x, x, y$, and the two angles where the edge of colour $y$ meets an edge of colour $x$ are mixed.

::: proposition prop:ogr-goodman (Goodman)
Each colouring of the edges of $K_n$ with two colours has at least
$$ \binom{n}{3} - \frac{n}{2} \left\lfloor \frac{(n - 1)^2}{4} \right\rfloor $$ {#eq:ogr-goodman}
monochromatic triangles.
:::

::: proof
Let $T$ be the number of triangles with two colours. Count the mixed angles in two ways. By triangles, there are exactly $2T$ of them. By vertices, a vertex with $r$ edges of the first colour and $b = n - 1 - r$ of the second has $r b$ mixed angles. For integers with $r + b = n - 1$, the product $r b$ is largest when $r$ and $b$ differ by at most 1, so $r b \le \lfloor (n - 1)^2/4 \rfloor$. So
$$ 2T \le n \left\lfloor \frac{(n - 1)^2}{4} \right\rfloor , $$
and the number of monochromatic triangles is $\binom{n}{3} - T$, at least the bound in @eq:ogr-goodman.
:::

For $n = 6$ the bound is $20 - 3 \cdot 6 = 2$, which is @exr:ram-goodman. The colouring on the right of @fig:ogr-scientists has exactly two monochromatic triangles, so the bound is attained. For $n = 3, 4, \dots, 9$ the bound, rounded up to an integer, is $0, 0, 0, 2, 4, 8, 12$. A search over all colourings confirms that these are the true minimums. Goodman [@goodman1959] proved that the rounded bound is the exact minimum for every $n$. The bound is about $\binom{n}{3}/4$, so about a quarter of all triangles have one colour, whatever the colouring. @exr:ogr-goodman-sharp builds colourings that attain it for even $n$.

## Nine points in space

::: proposition prop:ogr-imo1992 (IMO 1992, Problem 3)
Nine points in space are given, no four in one plane. Each pair of points is joined by a segment, and each segment is coloured red or blue or left uncoloured. The smallest $n$ such that every colouring of exactly $n$ segments has a triangle with all its sides of one colour is $n = 33$.
:::

The condition on planes only makes sure that the 36 segments are different, and the problem is about $K_9$. There are two parts: 33 coloured segments always give such a triangle, and 32 coloured segments need not.

::: proof
Let exactly 33 segments be coloured, so exactly 3 are uncoloured. For each uncoloured segment, remove one of its ends. At most 3 points are removed, so at least 6 remain, and every segment between them is coloured. By @thm:r33 they hold a triangle of one colour.

For 32 segments, start from the colouring of $K_5$ in which the sides of a regular pentagon are red and its diagonals are blue. It has no monochromatic triangle, as D1 showed: each colour class is a cycle of length 5. Now split the nine points into five groups, $\{1, 2\}$, $\{3, 4\}$, $\{5, 6\}$, $\{7, 8\}$ and $\{9\}$, and place the groups at the five corners of the pentagon, in this order around it. Leave the 4 segments inside a group uncoloured, and give each other segment the colour of the pentagon edge between the two groups. This colours $36 - 4 = 32$ segments. A triangle with all three sides coloured has its corners in three different groups, so it has the colours of a triangle of the pentagon, which are not all the same.
:::

@fig:ogr-nine-points shows the example.

::: figure fig:ogr-nine-points {fig=d11-ogr-nine-points}
Left: a regular pentagon whose sides have one colour and whose diagonals have the other. It has no triangle of one colour. Right: nine points in five groups at the corners of the pentagon. The dotted grey segments inside the groups are uncoloured, and every other segment takes the colour of the pentagon edge between its groups. Of the 36 segments, 32 are coloured, and no triangle has one colour.
:::

The trick of the example is common: blow up each vertex of a good colouring into a group, and leave the edges inside the groups free. The same trick shows that the number 6 in @thm:r33 cannot be lowered, from the pentagon itself.

::: check chk:ogr-ramsey
1. In @prop:ogr-scientists, why does it not help to take 16 people? (Use the result of Greenwood and Gleason.)
2. Evaluate @eq:ogr-goodman for $n = 7$, and round it up.
3. In @prop:ogr-imo1992, why do 34 coloured segments also give a triangle of one colour?
4. In the example with 32 segments, the points 1, 3 and 5 lie in three groups. What are the colours of the triangle 1, 3, 5?
:::
