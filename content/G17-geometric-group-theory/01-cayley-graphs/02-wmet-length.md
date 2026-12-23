---
title: Word length
---

A distance on a group should respect the group. If you move two elements by the same left multiplication, their distance should stay the same. This section defines such a distance from a set of generators, and it shows how little the choice of the set matters.

## Length and distance

Let $S$ be a set of generators of $G$. A word in $S$ is a finite sequence $w = x_1 x_2 \cdots x_k$ whose letters are elements $s \in S$ or their formal inverses $s^{-1}$ (@def:pres-word). Its length is $\ell(w) = k$. A word names an element of $G$, the product of its letters, and the empty word names $1$.

We fix what a set of generators may contain. The set $S$ may contain $1$, it may contain both $s$ and $s^{-1}$, and it may contain elements of order $2$. None of this is forbidden and none is needed. In each case a word may use both $s$ and $s^{-1}$ for each $s \in S$. We always count group elements, never words. So adding $1$ or an inverse $s^{-1}$ to $S$ changes no length, no distance and no ball.

::: definition def:wmet-word-length (Word length)
Let $S$ be a set of generators of $G$. The **word length** $|g|_S$ of $g \in G$ is the least length of a word in $S$ that names $g$. We write $|g|$ if $S$ is clear.
:::

::: definition def:wmet-word-metric (Word metric)
The **word metric** of $S$ is the function $d_S(g, h) = |g^{-1} h|_S$ on $G \times G$. We write $d$ if $S$ is clear. The ball of radius $n$ about $1$ is $B(n) = \{ g \in G : |g| \le n \}$, and $b(n)$ is the number of its elements.
:::

::: proposition prop:wmet-word-metric (Rules for the length)
For all $g, h, k \in G$ the following hold.

1. $|g| = 0$ exactly if $g = 1$, $|g^{-1}| = |g|$ and $|gh| \le |g| + |h|$.
2. $d$ is a metric on $G$, and $d(kg, kh) = d(g, h)$.
3. If $S$ is finite with $m$ elements, then $b(n) \le (2m + 1)^n$. So each ball is finite.
:::

::: proof
Only the empty word has length $0$. If $x_1 \cdots x_k$ names $g$, then $x_k^{-1} \cdots x_1^{-1}$ names $g^{-1}$, so $|g^{-1}| \le |g|$, and equality follows by symmetry. A word for $g$ followed by a word for $h$ is a word for $gh$. This proves part 1. In part 2, $d(g, h) = 0$ means $g^{-1}h = 1$, and $d(h, g) = |(g^{-1}h)^{-1}| = d(g, h)$. The triangle inequality is part 1 for $g^{-1}k = (g^{-1}h)(h^{-1}k)$. Left multiplication by $k$ cancels in $(kg)^{-1}(kh) = g^{-1}h$. For part 3, each element of $B(n)$ is a product of $n$ factors from the set of the $s$, the $s^{-1}$ and $1$, which has at most $2m + 1$ elements.
:::

A group acts on itself by left multiplication, so part 2 says that $G$ acts on $(G, d)$ by isometries. This metric is *left-invariant*. Right multiplication is different: it moves each element by a bounded amount, $d(g, gk) = |k|$, but it need not keep distances. In $F_2$ we have $d(1, a) = 1$, and after right multiplication by $b$ the distance is $d(b, ab) = |b^{-1} a b| = 3$.

## Changing the generators

::: proposition prop:wmet-change-generators (Two finite sets of generators)
Let $S$ and $T$ be finite sets of generators of $G$. Then there is a constant $C \ge 1$ with
$$ \frac1C \, d_S(g, h) \le d_T(g, h) \le C \, d_S(g, h) \quad \text{for all } g, h \in G . $$ {#eq:wmet-change-generators}
We can take for $C$ the largest of $1$, the numbers $|s|_T$ with $s \in S$, and the numbers $|t|_S$ with $t \in T$.
:::

::: proof
Let $|g|_S = k$ and let $x_1 \cdots x_k$ be a word in $S$ for $g$. Each letter has $|x_i|_T \le C$, so $|g|_T \le |x_1|_T + \dots + |x_k|_T \le Ck$. So $|g|_T \le C |g|_S$, and by symmetry $|g|_S \le C |g|_T$. Apply both to $g^{-1}h$.
:::

::: example ex:wmet-change-z (The integers again)
Let $S = \{1\}$ and $T = \{2, 3\}$ in $\mathbb{Z}$. Then $|1|_T = 2$, $|2|_S = 2$ and $|3|_S = 3$, so $C = 3$. The two halves of the proof give the better bounds $|n|_T \le 2|n|_S$ and $|n|_S \le 3 |n|_T$ of @sec:wmet-opening.
:::

::: pitfall
The ratio of the two metrics is bounded, but the difference is not: in the example $|n|_S - |n|_T$ is about $\frac23 n$. The finiteness of $S$ and $T$ is also needed. With $T = G$ each element other than $1$ has the length $1$, and this metric tells nothing about $G$.
:::

By @eq:wmet-change-generators, the balls satisfy $b_T(n) \le b_S(Cn)$ and $b_S(n) \le b_T(Cn)$. So if $b_S(n)$ is at most a polynomial in $n$, the same is true for $b_T(n)$. In particular no finite set of generators makes the balls of $\mathbb{Z}^2$ grow exponentially.

::: check chk:wmet-length
1. In $\mathbb{Z}$ with $S = \{0, 1, -1\}$, what is $b(3)$?
2. Let $G$ be finite and $S = G$. Describe the word metric.
3. The transpositions $(1\ 2)$ and $(2\ 3)$ generate $S_3$. Find the length of $(1\ 3)$.
:::
