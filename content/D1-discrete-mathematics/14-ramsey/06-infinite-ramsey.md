---
title: Infinite Ramsey and arithmetic progressions
---

So far each statement was about a finite graph and a number such as $R(s, t)$. The infinite version of Ramsey's theorem has no numbers in it. Its proof is shorter than the finite one, and it uses the infinite pigeonhole principle (@thm:pigeonhole-infinite) in place of counting.

## The infinite theorem

Let $K_{\mathbb{N}}$ be the complete graph on the vertex set $\mathbb{N}$: each two natural numbers are joined by an edge. Color its edges red and blue.

::: proposition prop:ramsey-infinite-pairs (Infinite Ramsey theorem for pairs)
For each coloring of the edges of $K_{\mathbb{N}}$ with two colors, there is an infinite set $H \subseteq \mathbb{N}$ such that all edges between elements of $H$ have the same color.
:::

::: proof
We choose vertices $v_1, v_2, \dots$, colors $c_1, c_2, \dots$ and infinite sets $X_0 \supseteq X_1 \supseteq X_2 \supseteq \cdots$ step by step. Start with $X_0 = \mathbb{N}$.

At step $i \ge 1$, the set $X_{i-1}$ is infinite. Let $v_i$ be its smallest element. Each element of $X_{i-1} \setminus \{v_i\}$ is joined to $v_i$ by a red or a blue edge. This splits the infinite set $X_{i-1} \setminus \{v_i\}$ into two parts, so one of them is infinite by @thm:pigeonhole-infinite. Let $X_i$ be an infinite part and let $c_i$ be its color.

Now take $i < j$. Then $v_j \in X_{j-1} \subseteq X_i$, so the edge $\{v_i, v_j\}$ has the color $c_i$. The color of an edge depends only on its earlier end. The sequence $c_1, c_2, \dots$ takes two values, so one value, say red, occurs for infinitely many $i$, again by @thm:pigeonhole-infinite. Let $H$ be the set of the $v_i$ with $c_i$ red. The $v_i$ are distinct, so $H$ is infinite. Each edge in $H$ has an earlier end $v_i$ with $c_i$ red, so the edge is red.
:::

::: lean prop:ramsey-infinite-pairs
:::

@fig:infinite-ramsey shows the first steps of the proof. Each chosen vertex keeps the side of the split that stays infinite, and it takes the color of that side.

::: figure fig:infinite-ramsey {fig=d1-infinite-ramsey width=0.95}
The first four steps of the proof, for a random coloring of the pairs of $0, \dots, 27$, with the larger part in place of an infinite part. The vertex $v_i$ is the smallest element of $X_{i-1}$, and $X_i$ is the infinite part of $X_{i-1} \setminus \{v_i\}$ joined to $v_i$ by edges of one color $c_i$. The edge from $v_i$ to each later vertex has the color $c_i$, so the vertices with red $c_i$ form a red set.
:::

The proof is the same as the proof of @prop:pig-infinite-monotone, with a general coloring in place of the comparison of two numbers. To see this, color the pair $\{i, j\}$ with $i < j$ red if $a_i < a_j$ and blue if $a_i \ge a_j$. A red infinite set gives a strictly increasing subsequence, and a blue one gives a subsequence that does not increase. So @prop:pig-infinite-monotone is a special case of @prop:ramsey-infinite-pairs (@exr:ram-infinite-monotone).

::: remark rem:ram-infinite-to-finite (From infinite to finite)
The infinite theorem also gives the finite one, but not with a bound. Suppose that for some $s$ there is, for each $n$, a coloring of $K_n$ with no monochromatic $K_s$. A compactness argument combines these colorings into one coloring of $K_{\mathbb{N}}$ with no monochromatic $K_s$, against @prop:ramsey-infinite-pairs. This argument gives no value for $R(s, s)$. The direct proof of @thm:ramsey-upper-bound gives the bound $4^{s-1}$.
:::

The infinite theorem holds with any finite number of colors. It also holds for colorings of the $k$-element subsets of $\mathbb{N}$ in place of the pairs. This is the form that Ramsey proved in 1930 [@ramsey1930].

## Van der Waerden's theorem

Schur's theorem finds $x$, $y$, $x + y$ in one color. Another pattern is the arithmetic progression. A *$k$-term arithmetic progression* is a set $\{a, a + d, \dots, a + (k - 1)d\}$ with $d \ge 1$. In 1927, B. L. van der Waerden proved the following theorem [@waerden1927].

::: theorem thm:van-der-waerden (Van der Waerden's theorem)
For each $r \ge 1$ and $k \ge 1$ there is a number $W(r, k)$ such that each coloring of $\{1, \dots, W(r, k)\}$ with $r$ colors has a monochromatic $k$-term arithmetic progression.
:::

::: lean thm:van-der-waerden
:::

We do not prove the theorem here. Its proof uses an induction on $k$ in which the number of colors grows fast, and the bounds that come out of it are huge [@graham1990]. The smallest case is easy to state.

::: example ex:ram-vdw (Two colors and three terms)
The coloring $R\,R\,B\,B\,R\,R\,B\,B$ of $1, \dots, 8$ has no monochromatic 3-term progression. The red numbers are $1, 2, 5, 6$. The first two terms of a progression fix the third. The pairs of red numbers give $(1, 2) \to 3$, $(1, 5) \to 9$, $(1, 6) \to 11$, $(2, 5) \to 8$, $(2, 6) \to 10$ and $(5, 6) \to 7$, and none of $3, 7, 8, 9, 10, 11$ is red. The blue numbers are the red numbers plus 2, so they have no progression either. Thus $W(2, 3) > 8$. In fact $W(2, 3) = 9$ (@exr:ram-vdw-9).
:::

Ramsey's theorem, Schur's theorem and van der Waerden's theorem have the same form. Each says that a large enough structure, cut into a fixed number of parts, has a part with a given pattern. The pattern is a clique, a solution of $x + y = z$, or a progression. This is the subject of Ramsey theory [@graham1990].

::: check chk:ram-infinite
1. In the proof of @prop:ramsey-infinite-pairs, why must $X_{i-1}$ be infinite and not only nonempty?
2. Color the pair $\{i, j\}$ of natural numbers red if $i + j$ is even and blue if it is odd. Find an infinite red set. Is there an infinite blue set?
3. Check that the coloring $R\,R\,B\,B\,R\,R\,B\,B$ has no blue 3-term progression.
:::
