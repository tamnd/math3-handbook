---
title: Fifteen schoolgirls
---

In 1850 a yearly almanac with puzzles in England asked the following question. We give it in our own words, and the notes have the original.

Fifteen girls of a school go for a walk on each of the seven days of a week. They walk in five rows of three. Can you arrange them so that no two girls walk in the same row on two days?

A girl has two companions on each day. In seven days this makes fourteen, and there are exactly fourteen other girls. So in a solution each two girls walk in one row exactly once. There is no freedom left.

Try it for some minutes. The first two days are not hard. Then the pairs that are still free no longer fit together. Now here is a solution. The girls have the numbers $1$ to $15$.

| Day | Row 1 | Row 2 | Row 3 | Row 4 | Row 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | $1, 2, 3$ | $4, 8, 12$ | $5, 10, 15$ | $6, 11, 13$ | $7, 9, 14$ |
| 2 | $1, 4, 5$ | $2, 8, 10$ | $3, 13, 14$ | $6, 9, 15$ | $7, 11, 12$ |
| 3 | $1, 6, 7$ | $2, 9, 11$ | $3, 12, 15$ | $4, 10, 14$ | $5, 8, 13$ |
| 4 | $1, 8, 9$ | $2, 12, 14$ | $3, 5, 6$ | $4, 11, 15$ | $7, 10, 13$ |
| 5 | $1, 10, 11$ | $2, 13, 15$ | $3, 4, 7$ | $5, 9, 12$ | $6, 8, 14$ |
| 6 | $1, 12, 13$ | $2, 4, 6$ | $3, 9, 10$ | $5, 11, 14$ | $7, 8, 15$ |
| 7 | $1, 14, 15$ | $2, 5, 7$ | $3, 8, 11$ | $4, 9, 13$ | $6, 10, 12$ |

The rows are not random. Write the numbers with four binary digits, and add two of them digit by digit without a carry, so $1 + 1 = 0$. For example, $5 = 0101$ and $10 = 1010$ have the sum $1111 = 15$. This is the third number of the row. In each of the $35$ rows the third number is the sum of the other two.

So the girls are the nonzero vectors of $\mathbb{F}_2^4$. Over $\mathbb{F}_2$ a point of the projective space $\mathbf{P}^3(\mathbb{F}_2)$ is one nonzero vector, and the line through $u$ and $v$ is $\{u, v, u + v\}$. The rows are lines, and each two girls are on exactly one line. The space has $15 \cdot 14 / 6 = 35$ lines, and all of them are used. This explains why no pair comes twice. It leaves one more fact: the $35$ lines fall into seven sets, and each set has five lines that cover all points.

::: example ex:vebl-one-girl (The rows of girl 9)
Girl $9 = 1001$ walks with $1$ and $8$ on day 4, since $0001 + 1000 = 1001$. Her other rows are $\{7, 14\}$ on day 1, $\{6, 15\}$ on day 2, $\{2, 11\}$ on day 3, $\{5, 12\}$ on day 5, $\{3, 10\}$ on day 6 and $\{4, 13\}$ on day 7. These are seven pairs, and each number except $9$ comes once. The seven lines through a point of $\mathbf{P}^3(\mathbb{F}_2)$ correspond to the seven points of a Fano plane.
:::

The first day comes from the field with four elements, and you will see how in @sec:vebl-spreads. The other days were found by a program.

The puzzle is about pairs and triples only. No vector is in its text. Could there be other systems of points and lines, with the same good behaviour, that do not come from vectors? For planes the answer is yes, as Chapters 1 and 2 show. For spaces it is no. To say this precisely, we need axioms for a space, and this is the subject of the next section.

::: check chk:vebl-opening
1. Which third girl walks with $6$ and $12$, and on which day?
2. Nine girls walk in three rows of three on four days, and no two walk in the same row twice. Show that each two walk in the same row exactly once. Which points and lines that you know give a solution?
3. Twelve girls walk in four rows of three on some days. Show that it is not possible that each two of them walk in the same row exactly once.
:::
