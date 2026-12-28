---
title: Sensitivity and block sensitivity
---

Look at $\mathrm{Maj}_3$ at the point $(1, 1, -1)$. The change of $x_1$ gives $(-1, 1, -1)$ and the value $-1$, so the result changes. The same holds for $x_2$. The change of $x_3$ gives $(1, 1, 1)$ and the value stays $1$. So two of the three bits are sensitive here. At $(1, 1, 1)$ no single change helps, but the change of $x_1$ and $x_2$ together does. The two measures of this section count such changes, of one bit and of blocks of bits.

## Definitions

For a set $B \subseteq [n]$ and a point $x$, let $x^{\oplus B}$ be the point $x$ with the signs of all coordinates in $B$ changed. So $x^{\oplus \{i\}} = x^{\oplus i}$.

::: definition def:dsen-sensitivity (Sensitivity and block sensitivity) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Let $f$ be a Boolean function on $n$ bits and $x$ a point. A coordinate $i$ is *sensitive* at $x$ if $f(x^{\oplus i}) \ne f(x)$, and $s(f, x)$ is the number of sensitive coordinates at $x$. The **sensitivity of a Boolean function** $f$ is $s(f) = \max_x s(f, x)$.

A nonempty set $B \subseteq [n]$ is a *sensitive block* at $x$ if $f(x^{\oplus B}) \ne f(x)$. The number $\mathrm{bs}(f, x)$ is the largest number of pairwise disjoint sensitive blocks at $x$, and the **block sensitivity** of $f$ is $\mathrm{bs}(f) = \max_x \mathrm{bs}(f, x)$.
:::

Both numbers are integers from $0$ to $n$, since disjoint nonempty blocks number at most $n$. For a constant function both are $0$. If $f$ is not constant, take two points with different values. A path in $Q_n$ joins them, and some edge of the path has two different values at its ends. So some point has a sensitive coordinate, and $1 \le s(f) \le \mathrm{bs}(f)$. Chapter 2 calls a sensitive coordinate a pivotal coordinate (@def:infl-influence); in this subject the usual word is sensitive.

For $\mathrm{OR}_n$ at $(1, \dots, 1)$ every coordinate is sensitive, so $s(\mathrm{OR}_n) = \mathrm{bs}(\mathrm{OR}_n) = n$. For the parity $\chi_{[n]}$ every coordinate is sensitive at every point.

At one point the block sensitivity can be large while the sensitivity is $0$, as @fig:dsen-blocks shows. For the whole function the gap is smaller: the $f$ of the figure has $s(f) = 3$, at the point $(-1, 1, -1, 1, -1, 1)$, where one more $-1$ in any pair makes $f$ true.

::: figure fig:dsen-blocks {fig=d9-dsen-blocks width=0.7}
The function on six bits that is true when $x_1 = x_2 = -1$, or $x_3 = x_4 = -1$, or $x_5 = x_6 = -1$. At the point $(1, \dots, 1)$ no single bit is sensitive. The three marked pairs are disjoint sensitive blocks, so $s(f, x) = 0$ and $\mathrm{bs}(f, x) = 3$ at this point.
:::

## The chain of inequalities

::: proposition prop:dsen-block (Sensitivity, blocks and certificates) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Every Boolean function $f$ satisfies

$$ s(f) \le \mathrm{bs}(f) \le C(f) \le s(f) \, \mathrm{bs}(f) . $$ {#eq:dsen-chain}
:::

::: proof
Plan: single coordinates are blocks; a certificate meets every sensitive block; and the union of a largest family of disjoint minimal blocks is a certificate.

*First inequality.* The sensitive coordinates at $x$ give $s(f, x)$ disjoint sensitive blocks with one element each. So $s(f, x) \le \mathrm{bs}(f, x)$.

*Second inequality.* Let $S$ be a certificate at $x$ and let $B$ be a sensitive block at $x$. If $S \cap B = \emptyset$, then $x^{\oplus B}$ agrees with $x$ on $S$, so $f(x^{\oplus B}) = f(x)$, which is false. So $S$ meets each sensitive block. Disjoint blocks meet $S$ in disjoint sets, so $|S| \ge \mathrm{bs}(f, x)$. Hence $\mathrm{bs}(f, x) \le C(f, x)$.

*Minimal blocks.* Call a sensitive block $B$ at $x$ *minimal* if no proper nonempty subset of $B$ is a sensitive block at $x$. We claim that a minimal block has $|B| \le s(f)$. Let $i \in B$. The point $x^{\oplus B}$ with the coordinate $i$ changed is $x^{\oplus (B \setminus \{i\})}$. Its value is $f(x)$: for $B = \{i\}$ it is the point $x$, and otherwise $B \setminus \{i\}$ is not sensitive. But $f(x^{\oplus B}) \ne f(x)$. So every $i \in B$ is sensitive at $x^{\oplus B}$, and $|B| \le s(f, x^{\oplus B}) \le s(f)$.

*Third inequality.* Fix $x$ and take $k = \mathrm{bs}(f, x)$ disjoint sensitive blocks at $x$. Each block contains a minimal sensitive block, so we may assume that $B_1, \dots, B_k$ are minimal. Let $S = B_1 \cup \dots \cup B_k$. Suppose $y$ agrees with $x$ on $S$ and $f(y) \ne f(x)$. Then the set $B$ of the coordinates where $y$ and $x$ differ is a sensitive block, since $y = x^{\oplus B}$, and $B$ is disjoint from $S$. So $B_1, \dots, B_k, B$ are $k + 1$ disjoint sensitive blocks, which is impossible. Hence $S$ is a certificate, and $C(f, x) \le |S| \le k \, s(f) \le \mathrm{bs}(f) \, s(f)$.
:::

With @prop:dsen-certificates the chain grows to $s(f) \le \mathrm{bs}(f) \le C(f) \le D(f)$. The last inequality of @eq:dsen-chain gives $C \le \mathrm{bs}^2$, and @prop:dsen-certificates then gives $D \le C^0 C^1 \le C^2 \le \mathrm{bs}^4$. So $\mathrm{bs}$, $C$ and $D$ are bounded by powers of each other. The question of the chapter is whether $s$ belongs to this group.

## The mean of the sensitivity

The sensitivity is a largest value. Its mean over the cube is a quantity of Chapter 2. By @def:infl-influence, $\operatorname{Inf}_i[f]$ is the probability that the coordinate $i$ is sensitive at a uniform random point, and $\mathbf{I}[f]$ is the sum of the influences. The number of sensitive coordinates at $x$ is a sum of indicators, one for each coordinate, so by the linearity of expectation

$$ \mathbb{E}_x\big[ s(f, x) \big] = \sum_{i=1}^n \Pr_x\big[ f(x^{\oplus i}) \ne f(x) \big] = \mathbf{I}[f] . $$ {#eq:dsen-mean-sensitivity}

A mean is at most the largest value, so $\mathbf{I}[f] \le s(f)$. With @prop:infl-fourier this reads $\sum_S |S| \hat{f}(S)^2 \le s(f)$. A large sensitivity at one point does not make $\mathbf{I}[f]$ large: $\mathrm{OR}_n$ has $s = n$ but $\mathbf{I}[\mathrm{OR}_n] = n 2^{1-n}$, since the coordinate $i$ is sensitive only at $(1, \dots, 1)$ and at the point whose only coordinate $-1$ is $x_i$.

::: example ex:dsen-two-functions (All measures of two functions on three bits)
The selector $f$ of @fig:dsen-tree and $\mathrm{Maj}_3$ have these values, from @sec:dsen-trees, from the definitions and from our program.

| function | $s$ | $\mathrm{bs}$ | $C^0$ | $C^1$ | $C$ | $D$ | $\deg$ | $\mathbf{I}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| selector | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ | $2$ | $3/2$ |
| $\mathrm{Maj}_3$ | $2$ | $2$ | $2$ | $2$ | $2$ | $3$ | $3$ | $3/2$ |

For the selector at $x = (1, 1, -1)$, the coordinates $x_1$ and $x_2$ are sensitive and $x_3$ is not. At every point exactly one of $x_2$ and $x_3$ is sensitive, the one that is read. The coordinate $x_1$ is sensitive where $x_2 \ne x_3$, at half of the points. So the mean of $s(f, x)$ is $1 + \frac{1}{2} = \frac{3}{2}$. Since $s = 2$ and $C = 2$, @eq:dsen-chain gives $\mathrm{bs} = 2$. For $\mathrm{Maj}_3$, a point with a $2$ to $1$ vote has two sensitive coordinates, and a point with three equal votes has none. So the mean is $\frac{6}{8} \cdot 2 = \frac{3}{2}$, and again $s = C = 2$ forces $\mathrm{bs} = 2$.
:::

Two pitfalls. First, a sensitive block need not be minimal: for $\mathrm{Maj}_3$ at $(1, 1, 1)$ the block $[3]$ is sensitive and has three elements, more than $s = 2$. The bound $|B| \le s(f)$ is proved for minimal blocks, and it can fail for others. Second, $\mathrm{bs}(f, x)$ is not the number of minimal blocks at $x$, which can be larger: $\mathrm{Maj}_3$ at $(1, 1, 1)$ has the three minimal blocks $\{1, 2\}$, $\{1, 3\}$ and $\{2, 3\}$, but no two of them are disjoint.

Our program finds $\mathrm{bs}(f, x)$ as the largest number of disjoint minimal blocks at $x$, which is enough by the proof above.

::: check chk:dsen-sensitivity

1. Find $s(\mathrm{AND}_3, x)$ at each point $x$, and the mean of these numbers.
2. Find two disjoint sensitive blocks of the selector at $(1, 1, -1)$.
3. A function has $s(f) = 2$ and $\mathrm{bs}(f) = 3$. What does @eq:dsen-chain say about $C(f)$?
:::
