---
title: Seven lines through seven points
---

So far we counted the codewords of each weight. Now we ask where their nonzero letters are.

::: definition def:asm-support (Support)
The **support of a codeword** $c \in \mathbb{F}_q^n$ is the set $\operatorname{supp}(c) = \{ i : c_i \ne 0 \}$ of its nonzero positions.
:::

::: lean def:asm-support
:::

The support has $\operatorname{wt}(c)$ elements. For $q = 2$ a word is determined by its support, and the support of $x + y$ consists of the positions that lie in exactly one of the supports of $x$ and $y$. For $q > 2$ the words $c$ and $ac$ with $a \in \mathbb{F}_q$, $a \ne 0$, have the same support. Words that are not multiples of each other can have the same support too, such as $11$ and $12$ over $\mathbb{F}_3$.

::: algorithm alg:asm-supports (The supports of a code)
1. input: a generator matrix of a linear code of length $n$
2. for each codeword $c$: compute $\operatorname{supp}(c)$ and add it to a set $S_w$, where $w = \operatorname{wt}(c)$; if it is there already, change nothing
3. output: the sets $S_0, \dots, S_n$
:::

::: lean alg:asm-supports
:::

Take the $[7, 4]$ Hamming code with the check matrix @eq:hamming-matrix, whose column $j$ is the number $j$ in binary. It has the weights $0, 3, 4, 7$ with the counts $1, 7, 7, 1$ (@ex:hgol-three-ways). The supports of the seven words of weight 3 are
$$ 123, \quad 145, \quad 167, \quad 246, \quad 257, \quad 347, \quad 356 . $$ {#eq:asm-seven}
Here $123$ is short for $\{1, 2, 3\}$. In @fig:asm-opening the seven positions are points and the seven supports are lines.

::: proposition prop:asm-fano (Seven points and seven lines)
For the seven supports @eq:asm-seven of the words of weight 3 of the $[7, 4]$ Hamming code:

1. two different supports have exactly one common position;
2. two different positions lie together in exactly one support.
:::

::: proof
Let $x$ and $y$ be two different codewords of weight 3 whose supports have $m$ common positions. Then $x + y$ is a nonzero codeword of weight $6 - 2m$. The code has minimum distance 3, so $m \le 1$. It has no word of weight 6, so $m \ne 0$. This proves part 1.

Two positions cannot lie together in two supports, since then $m \ge 2$. Each support contains 3 pairs of positions, so the seven supports contain $7 \cdot 3 = 21$ different pairs. There are $\binom{7}{2} = 21$ pairs of positions, so each one occurs.
:::

::: lean prop:asm-fano
:::

In a projective plane two points lie on one line and two lines meet in one point, and some four points have no three on a line. Here the points $1, 2, 4, 7$ have this last property. So the seven lines form a projective plane, the plane of order 2.

The seven words of weight 4 have a pattern too. The code contains $1111111$, so their supports are the complements of the lines. We find two of them through each pair of positions, for instance $1247$ and $1256$ through $1, 2$. The proof above used one missing weight and an exact count. For longer codes we need a better method.

::: check chk:asm-opening
1. Find the third point of the line through 3 and 6, and the common point of the lines 145 and 246.
2. Let $x, y \in \mathbb{F}_2^n$ have supports of sizes 8 and 8 with 4 common positions. What is the weight of $x + y$?
3. In $\mathbb{F}_3^3$, how many words have the support $\{1, 2, 3\}$? How many of them are multiples of $111$?
:::
