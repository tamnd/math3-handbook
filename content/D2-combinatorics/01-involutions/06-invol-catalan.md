---
title: Catalan objects and the cycle lemma
---

D1 found the Catalan numbers in four families: binary trees, Dyck paths, bracketings and triangulations of polygons. It proved the formula $C_n = \frac{1}{n+1}\binom{2n}{n}$ twice, once with the generating function and once with the reflection principle. This section adds two families, plane trees and noncrossing partitions, and joins all of them by explicit maps. Then it proves the cycle lemma of Dvoretzky and Motzkin, which gives a third proof of the formula and a second proof of the ballot theorem.

## Three families

::: definition def:invol-dyck-path (Dyck path)
A **Dyck path** of semilength $n$ is a word in the letters $U$ and $D$ with $n$ letters of each kind such that each prefix has at least as many letters $U$ as letters $D$. As a path in the plane it uses the steps $U = (1, 1)$ and $D = (1, -1)$ from $(0, 0)$ to $(2n, 0)$ and never goes below the horizontal axis.
:::

::: lean def:invol-dyck-path
:::

This is the definition of @sec:catalan-numbers. We say "semilength $n$" for the length $2n$, so that the index matches $C_n$. By @prop:gf-dyck-count there are $C_n$ Dyck paths of semilength $n$.

::: definition def:invol-plane-tree (Plane tree)
A **plane tree** is a [[rooted-tree|rooted tree]] in which the children of each vertex are put in an order, from left to right. Equivalently, a plane tree is a root together with a finite list $(T_1, \dots, T_k)$ of plane trees, $k \ge 0$, the subtrees of the children of the root in order.
:::

::: lean def:invol-plane-tree
:::

D1 called these trees ordered trees. A plane tree is not a binary tree. A vertex of a plane tree can have any number of children, and a single child is not a left or a right child. There is one plane tree with no edge, one with one edge, two with two edges (a path, and a root with two children), and five with three edges.

::: definition def:invol-noncrossing-partition (Noncrossing partition)
A partition of $[n]$ into blocks is a **noncrossing partition** if there are no $a < b < c < d$ such that $a$ and $c$ lie in one block and $b$ and $d$ lie in another block.
:::

::: lean def:invol-noncrossing-partition
:::

Put the points $1, \dots, n$ in order on a circle and draw each block as the polygon on its points. Then the partition is noncrossing exactly when no two of these polygons meet. Of the 15 partitions of $[4]$, only $\{1, 3\}, \{2, 4\}$ is crossing, and @fig:invol-noncrossing shows the other 14. The noncrossing partitions were first studied as a family by Kreweras [@kreweras1972].

::: figure fig:invol-noncrossing {fig=d2-invol-noncrossing width=1.0}
The 14 noncrossing partitions of $[4]$, with the points $1, 2, 3, 4$ clockwise from the top. A block of two points is a segment and a larger block is a shaded polygon. The first row has the partitions with one or two blocks, the second row those with three or four. Under each is its Dyck path under the map of @thm:invol-catalan-bijections.
:::

## The bijections

@fig:invol-catalan-family shows one object of each family for $n = 3$, joined by the maps of the next theorem.

::: figure fig:invol-catalan-family {fig=d2-invol-catalan-family width=1.0}
The Dyck path $UUDUDD$ and its partners in four other families. They are the plane tree whose contour it is, the binary tree from its first return, and the triangulation of a pentagon from that binary tree. The fifth is the noncrossing partition $\{1, 3\}, \{2\}$ of $[3]$.
:::

::: theorem thm:invol-catalan-bijections (Bijections between Catalan families) {lean="none: this library has only the bijection of part 2, not the other three"}
Let $n \ge 0$. Each of the following maps is a bijection, and each family has $C_n$ elements.

1. The [contour]{.idx} map from the plane trees with $n$ edges to the Dyck paths of semilength $n$. Walk around the tree from the root, down the leftmost subtree first, and write $U$ for each step away from the root and $D$ for each step back.
2. The map $U P_1 D P_2 \mapsto (L, R)$ from the Dyck paths of semilength $n$ to the binary trees with $n$ nodes. Here $P_1$ ends at the first return, and $L$ and $R$ are the binary trees of $P_1$ and $P_2$.
3. For $n \ge 1$, the map from the binary trees with $n$ nodes to the triangulations of a convex polygon with the vertices $0, 1, \dots, n + 1$. The root goes to the triangle $0, k, n + 1$ with $k = \lvert L \rvert + 1$, the left subtree $L$ to the triangulation of the polygon $0, \dots, k$, and the right subtree $R$ to that of $k, \dots, n + 1$.
4. The map from the noncrossing partitions of $[n]$ to the Dyck paths of semilength $n$. For $i = 1, 2, \dots, n$ in turn, write $U^b$ if $i$ is the least element of a block with $b$ elements, and then write $D$.
:::

::: proof
Maps 2 and 3 are the decompositions in @prop:gf-dyck-count and @prop:gf-triangulations, read as maps. There D1 showed that the decomposition is unique and that each choice of the parts gives an object, so the maps are bijections.

Map 1. The walk goes down and up each edge once, so the word has $n$ letters of each kind. After a prefix, the walk is at some vertex, and the number of $U$ minus the number of $D$ is the depth of that vertex, which is never negative. So the word is a Dyck path. For the inverse, read a Dyck path letter by letter, starting at a root. For $U$, add a new child to the right of the other children of the current vertex and move to it. For $D$, move to the parent. The prefix condition says that $D$ never asks for the parent of the root. This rebuilds the tree, child by child in the order of the walk, so the two maps are inverse to each other.

Map 4. The elements $1, \dots, i$ lie in blocks whose least element is at most $i$, so the letters $U$ written up to the $i$-th $D$ are at least $i$ in number. So the word is a Dyck path. To invert the map, we need one fact. Call a block open after step $i$ if its least element is at most $i$ and some element is larger than $i$. If $i$ is not the least element of its block $B$, then $B$ is the open block, after step $i - 1$, whose least element is the largest. Indeed, let $B'$ be an open block with $\min B < \min B' < i$, and let $d \in B'$ with $d > i$. Then $\min B < \min B' < i < d$, with $\min B$ and $i$ in $B$, and $\min B'$ and $d$ in $B'$: a crossing.

So the following reading inverts the map. Keep a stack of the open blocks with the room left in each. At the $i$-th letter $D$, let $b$ be the number of letters $U$ right before it. If $b > 0$, then $i$ opens a new block with $b$ elements, which goes on top of the stack if $b > 1$. If $b = 0$, then $i$ joins the block on top of the stack, which leaves the stack when it is full. The prefix condition makes the stack non-empty when it is needed. The reading puts $i$ only into the block on top, so it makes no crossing. Indeed, if $a < a' < i < d$ with $a, i \in B$ and $a', d \in B'$, then $B'$ was above $B$ on the stack when $i$ arrived, since $d$ was still missing. So every Dyck path comes from exactly one noncrossing partition.

All four families now have the size of the Dyck paths, which is $C_n$ by @prop:gf-dyck-count.
:::

@fig:invol-plane-tree-dyck shows map 1 for a tree with five edges. Each edge gives a matched pair: its letter $U$ and the letter $D$ that returns to the same height.

::: figure fig:invol-plane-tree-dyck {fig=d2-invol-plane-tree-dyck width=0.9}
A plane tree with five edges and its contour $UUDUDDUUDD$. Each edge carries the numbers of its two steps, the step down and the step back, and has the colour of these two steps in the path.
:::

The function `DyckToNC` in `examples/D2/involution` is the stack reading of map 4. Its test checks for all $n \le 10$ that the maps between plane trees, Dyck paths and noncrossing partitions are inverse to each other. For $n \le 9$ it also compares the noncrossing partitions with a search through all partitions of $[n]$.

## The cycle lemma

The third proof of the Catalan formula counts words by their rotations. Let $x = (x_1, \dots, x_N)$ be a sequence of integers, the steps. Its [partial sums]{.idx} are $s_j = x_1 + \dots + x_j$, with $s_0 = 0$. The [rotation]{.idx} of $x$ by $r$, for $0 \le r < N$, is $(x_{r+1}, \dots, x_N, x_1, \dots, x_r)$. Call a rotation good if all its partial sums $s_1, \dots, s_N$ are positive. The **cycle lemma** counts the good rotations.

::: theorem thm:invol-cycle-lemma (The cycle lemma) {lean="none: a long combinatorial proof on rotations"}
Let $x_1, \dots, x_N$ be integers with $x_i \le 1$ for each $i$ and with the sum $k = x_1 + \dots + x_N \ge 1$. Then exactly $k$ of the $N$ rotations of $x$ are good.
:::

::: proof
Extend $x$ periodically by $x_{j+N} = x_j$ for all integers $j$, and extend the partial sums to all integers $j$ by $s_j - s_{j-1} = x_j$ and $s_0 = 0$. Then $s_{j+N} = s_j + k$. The partial sums of the rotation by $r$ are $s_{r+1} - s_r, \dots, s_{r+N} - s_r$. Since $s_{j+N} > s_j$, the rotation by $r$ is good exactly when
$$ s_j > s_r \qquad \text{for every integer } j > r . $$ {#eq:invol-good-index}
Call any integer $r$ with @eq:invol-good-index a good index. Then $r$ is good exactly when $r + N$ is good.

The sums $s_j$ tend to $+\infty$ as $j \to \infty$ and to $-\infty$ as $j \to -\infty$. So for each integer $v$ the set $\{ j : s_j \le v \}$ is not empty and has a largest element $r(v)$. Then $s_{r(v)} \le v < s_{r(v)+1} \le s_{r(v)} + 1$, because each step is at most 1. So $s_{r(v)} = v$, and $r(v)$ is a good index, since every later sum exceeds $v$. Conversely, a good index $r$ is the largest $j$ with $s_j \le s_r$, so $r = r(s_r)$. Thus $v \mapsto r(v)$ is a bijection from the integers onto the good indices, and it is increasing. Since $s_{j+N} = s_j + k$, we have $r(v + k) = r(v) + N$. So among the $N$ indices $0, 1, \dots, N - 1$ there are exactly $k$ good ones, the values $r(v)$ for $k$ consecutive integers $v$.
:::

The lemma goes back to Dvoretzky and Motzkin [@dvoretzky1947], and Raney proved a form of it in 1960, in a paper on the reversion of power series [@raney1960]. @fig:invol-cycle-lemma shows the case of the steps $\pm 1$ with $N = 7$ and $k = 1$.

::: figure fig:invol-cycle-lemma {fig=d2-invol-cycle-lemma width=1.0}
The seven rotations of $UDDUUDU$, with $U = +1$ and $D = -1$. Each walk starts on the grey axis and ends at height 1. Only the coloured rotation $UUDUUDD$ stays above the axis after the start, as the cycle lemma with $k = 1$ predicts.
:::

The proof gives an algorithm. The index $r$ is good when $s_r$ is less than all the later sums, and for $0 \le r < N$ it suffices to look at the later sums up to $s_{2N}$, by periodicity.

::: algorithm alg:invol-cycle-lemma (The good rotations)
1. input: integers $x_1, \dots, x_N$, each at most 1, with a positive sum
2. compute $s_0, s_1, \dots, s_{2N}$ with $s_0 = 0$ and $s_j = s_{j-1} + x_{((j-1) \bmod N) + 1}$
3. $\mu \leftarrow s_{2N}$
4. for $r = 2N - 1, 2N - 2, \dots, 0$:
5. | if $r < N$ and $s_r < \mu$: record $r$ as good
6. | $\mu \leftarrow \min(\mu, s_r)$
7. return the recorded $r$
:::

The loop runs $2N$ times with constant work, so the algorithm takes $O(N)$ time. The Go function `GoodShifts` follows it, and its test checks the count $k$ on all words with $a \le 9$ letters $+1$ and $b < a$ letters $-1$, and on a word with other steps.

```go file=examples/D2/involution/involution.go region=cycle-lemma
s := make([]int, 2*n+1) // s[j] = x[0] + ... + x[j-1], over two periods
for j := 0; j < 2*n; j++ {
    s[j+1] = s[j] + x[j%n]
}
min := s[2*n] // the least partial sum after the current place
var good []int
for r := 2*n - 1; r >= 0; r-- {
    if r < n && s[r] < min {
        good = append(good, r)
    }
    if s[r] < min {
        min = s[r]
    }
}
```

## Two corollaries

::: corollary cor:invol-catalan-third-proof (A third proof of the Catalan formula)
For $n \ge 0$, the number of Dyck paths of semilength $n$ is
$$ C_n = \frac{1}{2n + 1} \binom{2n + 1}{n} = \frac{1}{n + 1} \binom{2n}{n} . $$
:::

::: proof
Let $W$ be the set of words with $n + 1$ letters $U = +1$ and $n$ letters $D = -1$, so $\lvert W \rvert = \binom{2n+1}{n}$ and each word has the sum 1. Count the pairs $(w, r)$ with $w \in W$, $0 \le r \le 2n$, and the rotation of $w$ by $r$ good. By the cycle lemma with $k = 1$, each $w$ has exactly one such $r$, so there are $\binom{2n+1}{n}$ pairs. On the other hand, a good word $g$ is the rotation by $r$ of exactly one word, the rotation of $g$ by $2n + 1 - r$, for each of the $2n + 1$ values of $r$. So the number of good words is $\binom{2n+1}{n}/(2n + 1)$.

A good word starts with $U$, and the rest stays at height at least 1 and ends at height 1. So the good words are the words $UP$ with $P$ a Dyck path of semilength $n$. Finally, $\frac{1}{2n+1}\binom{2n+1}{n} = \frac{(2n)!}{n!\,(n+1)!} = \frac{1}{n+1}\binom{2n}{n}$.
:::

::: lean cor:invol-catalan-third-proof
:::

The same count with $a$ letters $+1$ and $b$ letters $-1$ gives the [[ballot-problem|ballot theorem]] of D1 again.

::: corollary cor:invol-ballot (The ballot theorem by the cycle lemma) {lean="none: rests on the cycle lemma"}
Let $a > b \ge 0$. Of the $\binom{a+b}{a}$ words with $a$ letters $+1$ and $b$ letters $-1$, exactly $\frac{a - b}{a + b}\binom{a+b}{a}$ have all their partial sums positive.
:::

::: proof
Each word has the sum $k = a - b \ge 1$. Count the pairs $(w, r)$ as in the last proof. Each word $w$ has exactly $a - b$ good rotations, which gives $(a - b)\binom{a+b}{a}$ pairs. Each good word arises from $a + b$ pairs, one for each $r$. Divide.
:::

This is @thm:ballot: a word with all partial sums positive is an order of counting in which candidate $A$ leads after every vote. The proof of D1 used the reflection principle. The cycle lemma replaces the reflection by a rotation, and it applies to steps other than $\pm 1$, as long as each step is at most 1. Chapter 12 uses this freedom to count trees with any numbers of children.

::: check chk:invol-catalan
1. Find the noncrossing partition of $[4]$ whose Dyck path is $UUDUDDUD$, by the stack reading.
2. Find the good rotation of $DUUDUDU$, and the plane tree whose contour is that rotation without its first letter.
:::
