---
title: Finding the blocks
---

A computer has a transitive group through a few generators, such as the two perfect shuffles of twelve cards. It must decide if the group is primitive. The list of all subgroups above a stabilizer is out of reach for a large group. But a division of the points is easy to test, since it is enough to look at the generators. The idea of the algorithm is to start with two points that must lie together and to collect the consequences.

## Two points in one block

Let $x$ and $y$ be two different points. The intersection of two blocks that contain $x$ is a block. (By @thm:prim-blocks it belongs to the intersection of the two subgroups. You can also check it from the definition.) So there is a smallest block that contains $x$ and $y$, the intersection of all blocks that contain both.

If $u$ and $v$ lie in one block, then so do $gu$ and $gv$ for every $g \in G$. This is the only rule that we need. Start with the pair $\{x, y\}$, apply the generators to every pair that you know, and join the classes of the two points whenever they are different.

::: algorithm alg:prim-minimal-block (The smallest block with two points) {lean="none: checked by the Go tests"}
Input: generators $s_1, \dots, s_k$ of a transitive group $G$ on the points $X$, and two points $x \ne y$. Output: the block system that contains the smallest block with $x$ and $y$.

1. Put each point into a class of its own. Join the classes of $x$ and $y$, and put the pair $(x, y)$ into an empty queue.
2. If the queue is empty, stop. The classes are the answer. Otherwise take the first pair $(u, v)$ out of the queue.
3. For each generator $s_i$, find the classes of $s_iu$ and $s_iv$. If they are different, join them and put the pair $(s_iu, s_iv)$ at the end of the queue.
4. Go back to step 2.
:::

::: theorem thm:prim-minimal-block (The algorithm is correct) {lean="none: checked by the Go tests"}
@alg:prim-minimal-block stops with the block system of the smallest block that contains $x$ and $y$. If $|X| = n$ and there are $k$ generators, then at most $n - 1$ pairs enter the queue, and the algorithm compares two classes at most $k(n - 1)$ times.
:::

::: proof
A pair enters the queue only when two classes are joined. There are $n$ classes at the start, so this happens at most $n - 1$ times. Each pair leaves the queue once and leads to $k$ comparisons. So the algorithm stops within the bound.

Write $u \sim v$ if $u$ and $v$ are in the same class at the end. We show that every generator $s$ respects this relation. Let $u \sim v$. The classes grew by joining the two points of pairs in the queue, so there is a chain $u = w_0, w_1, \dots, w_m = v$ in which each $(w_{j-1}, w_j)$ or $(w_j, w_{j-1})$ is a pair that was once in the queue. When this pair left the queue, step 3 made sure that $sw_{j-1}$ and $sw_j$ are in one class, and classes never split. So $su \sim sv$. Thus $s$ sends each class into a class. A product of generators does the same. Since $G$ is finite, $s^{-1}$ is a power of $s$, and it also sends each class into a class. So $G$ permutes the classes, and the classes form a block system. The class of $x$ is a block that contains $x$ and $y$.

It remains to compare with the smallest block $B$ that contains $x$ and $y$. The class of $x$ contains $B$, since it is a block with both points. In the other direction, look at the block system of $B$. The points of the first pair lie in one of its blocks. If the points $u$ and $v$ lie in one of its blocks, then so do $s_iu$ and $s_iv$. So every pair in the queue lies in a block of this system, and each class lies in one. Hence the class of $x$ lies in $B$, and the two are equal.
:::

The proof uses that $G$ is finite when it treats $s^{-1}$. For an infinite group you must put the inverses into the list of generators.

::: example ex:prim-shuffle-blocks (The perfect shuffles again)
Take the two perfect shuffles $o$ and $i$ of @eq:prim-perfect-shuffles and the points 0 and 11. The queue starts with $(0, 11)$. The shuffle $o$ fixes both points, so nothing happens. The shuffle $i$ sends them to 1 and 10, and these two classes are joined. From $(1, 10)$ we get $(2, 9)$ by $o$ and $(3, 8)$ by $i$. From $(2, 9)$ we get $(4, 7)$ and $(5, 6)$. All other comparisons find two points of the same class. The run has 6 pairs and 12 comparisons, and it ends with the six blocks $\{t, 11 - t\}$. @fig:prim-minimal-block shows it.

Start with 0 and 1 instead. Then the pairs $(0, 2)$, $(1, 3)$, $(0, 4)$ and so on follow, and after 11 joins all points are in one class. The program finds the same for 0 and every $y$ from 1 to 10. So the blocks $\{t, 11 - t\}$ are the only nontrivial ones of this group, by the next remark.
:::

::: figure fig:prim-minimal-block {fig=a15-prim-minimal-block width=0.95}
@alg:prim-minimal-block for the two perfect shuffles on twelve points, with the first pair 0 and 11. Each row shows the classes after one or two joins. An arc joins the two points of each pair that is in the queue so far, and the new pairs are thick. The first row has one pair, the second row two, the third row four, and the last row all six pairs.
:::

::: remark rem:prim-all-blocks (All blocks and the test for primitivity)
A block $B \ne \{x\}$ that contains $x$ also contains the smallest block for $x$ and each other point $y \in B$. So a transitive group is primitive if and only if the algorithm returns the whole set $X$ for a fixed $x$ and every $y \ne x$. This takes $n - 1$ runs. If you know generators of $G_x$, one $y$ from each orbit of $G_x$ is enough. An element of $G_x$ that sends $y$ to $y'$ carries the smallest block of $x$ and $y$ to that of $x$ and $y'$. All blocks can be found in this way, because every block with the point $x$ is generated by the smallest blocks for $x$ and its other points. The library of the chapter has the test as the function `Primitive`.
:::

Here is the loop of the algorithm in Go. The function `find` returns a name for the class of a point, and the classes are trees of points whose roots are the names.

```go file=examples/A15/permgroup/blocks.go region=minimalblock
queue := [][2]int{{x, y}}
class[find(y)] = find(x)
for len(queue) > 0 {
    u, v := queue[0][0], queue[0][1]
    queue = queue[1:]
    for _, s := range gens {
        if a, b := find(s[u]), find(s[v]); a != b {
            class[b] = a // join the classes of s(u) and s(v)
            queue = append(queue, [2]int{s[u], s[v]})
        }
    }
}
```

The test `TestRandomImprimitive` builds random groups with hidden blocks and checks that the algorithm finds them.

## Imprimitive groups are built from smaller ones

Suppose that a group has a nontrivial block system. Then it can be described by two smaller groups: the group that acts inside one block, and the group that permutes the blocks. The wreath product of A3 (@def:sdp-wreath) puts them together. Recall that $K \wr P$ with $P \le S_k$ has the elements $((g_1, \dots, g_k), \sigma)$ with $g_j \in K$ and $\sigma \in P$. If $K$ acts on a set $B$, then $K \wr P$ acts on $k$ copies of $B$, that is, on the pairs $(i, b)$ with $1 \le i \le k$ and $b \in B$. First $\sigma$ moves the copies, and then $g_j$ acts on the copy $j$:

$$
((g_1, \dots, g_k), \sigma) \, (i, b) = (\sigma(i), \, g_{\sigma(i)} b) .
$$ {#eq:prim-wreath-action}

::: theorem thm:prim-imprimitive (Imprimitive groups and wreath products) {lean="none: not in Mathlib in this form"}
Let $G \le \operatorname{Sym}(X)$ be transitive, with a block system $B_1, \dots, B_k$. Let $B = B_1$, let $K \le \operatorname{Sym}(B)$ be the group of permutations that $G_{\{B\}}$ induces on $B$, and let $P \le S_k$ be the group that $G$ induces on the blocks. Then there is a bijection from $\{1, \dots, k\} \times B$ to $X$ that turns $G$ into a subgroup of $K \wr P$ with the action @eq:prim-wreath-action. In particular $|G|$ divides $|K|^k |P|$.
:::

::: proof
We use an element $t_i \in G$ with $t_iB = B_i$ to compare the block $B_i$ with $B$. The map $f(i, b) = t_ib$ is a bijection from $\{1, \dots, k\} \times B$ to $X$, since $t_i$ is a bijection from $B$ to $B_i$ and the blocks form a partition.

Let $g \in G$, and let $\sigma \in P$ be its permutation of the blocks, $gB_i = B_{\sigma(i)}$. Then $t_{\sigma(i)}^{-1} g t_i$ sends $B$ to $B$. So it lies in $G_{\{B\}}$ and induces a permutation of $B$, which belongs to $K$. Name it $g_{\sigma(i)}$. For $b \in B$ this says
$$
g \, f(i, b) = g t_i b = t_{\sigma(i)} (t_{\sigma(i)}^{-1} g t_i) b = t_{\sigma(i)} (g_{\sigma(i)}b) = f(\sigma(i), g_{\sigma(i)}b) .
$$
So after renaming the points by $f$, the permutation $g$ is the one that $((g_1, \dots, g_k), \sigma)$ induces by @eq:prim-wreath-action. The action of $K \wr P$ is faithful: an element that fixes every pair $(i, b)$ has $\sigma = 1$ and every $g_j = 1$. So $K \wr P$ is a group of permutations of the pairs, and it contains the image of $G$. Its order is $|K|^k |P|$, and the last statement is the theorem of Lagrange.
:::

For the perfect shuffles, $k = 6$ and $|B| = 2$, so $K = S_2$. The program computes the group on the six blocks. It has the orbits $6, 5, 4$ along its chain and the order 120. So the order of the shuffle group divides $2^6 \cdot 120 = 7680$. This is the order that the program found, so the group is the whole wreath product $S_2 \wr P$. Section 1.7 identifies $P$. For all deck sizes the groups of the two perfect shuffles are known [@diaconis1983].

The theorem explains the word primitive. An imprimitive group is contained in a wreath product of groups of smaller degree. If one of these is imprimitive again, we can continue. The process ends with primitive groups, so they are the first building blocks. But the embedding is an inclusion and not an equality, and a transitive group is far from determined by its primitive parts.

::: check chk:prim-algorithm
1. Run @alg:prim-minimal-block for the group generated by $t \mapsto t + 1$ on $\mathbb{Z}/12$ with the points 0 and 8. How many pairs enter the queue?
2. What does @thm:prim-imprimitive say about $D_6$ and the three pairs of opposite corners? Compare the orders.
3. A transitive group on 15 points has a block with 3 points. What is the largest order that it can have?
:::
