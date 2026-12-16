---
title: Solutions
---

## Check yourself

::: answer chk:ufd-problem
1. $\{1, 2, 3, 4\}$ and $\{5, 6\}$.
2. Five: one each for $\mathrm{Union}(1, 2)$, $\mathrm{Union}(3, 4)$ and $\mathrm{Union}(5, 6)$, and two for $\mathrm{Union}(2, 4)$, which joins two lists of length 2.
3. The test whether the ends of an edge lie in different components is two finds. Taking the edge is a union.
:::

::: answer chk:ufd-rank
1. $\mathrm{Union}(1, 2)$ and $\mathrm{Union}(3, 4)$ give two roots of rank 1, and $\mathrm{Union}(1, 3)$ gives the root 1 of rank 2. $\mathrm{Union}(5, 1)$ hangs 5 below 1. The roots are 1 with rank 2, and 6, 7 and 8 with rank 0.
2. It can have 9 nodes, since $9 \geq 2^3$. It cannot have 7, since $7 < 2^3$.
3. $\lfloor \log_2 1000 \rfloor = 9$, and at most $\lfloor 1000/32 \rfloor = 31$ nodes have rank 5.
:::

::: answer chk:ufd-log-star
1. $\log^{*} 3 = 2$, $\log^{*} 16 = 3$, $\log^{*} 17 = 4$, and $\log^{*} 10^9 = 5$ since $65536 < 10^9 \le 2^{65536}$.
2. The rank 1 is in the block 0, 2 in the block 1, 5 in the block 3, and 20 in the block 4.
3. The parent of the root is the root itself, and its rank never grows. A charge to a node must raise the rank of the parent of that node.
:::

::: answer chk:ufd-ackermann
1. $A_1(3) = 7$, $A_2(2) = 2^3 \cdot 3 - 1 = 23$ and $A_2(3) = 2^4 \cdot 4 - 1 = 63$.
2. $\alpha(5) = 2$, $\alpha(100) = 3$ and $\alpha(10^6) = 4$, since $2047 < 10^6$.
3. No: $A_3(0) = A_2(0) = 1$.
:::

::: answer chk:ufd-alpha
1. $A_0(3) = 4$ and $A_1(3) = 7$ are at most 9, and $A_2(3) = 63$ is not, so the level is 1. $A_1(7) = 15 > 9$, so the iteration is 1. The potential is $(4 - 1) \cdot 3 - 1 = 8$.
2. It gives $\alpha - \mathrm{level}(x) \geq 1$, so $\phi(x) \geq 0$, and it bounds the exceptions of a find by one node for each of the $\alpha$ levels.
3. At least $10 - (3 + 2) = 5$.
:::

::: answer chk:ufd-lower-bounds
1. $p(x_0)$ becomes $x_2$ and $p(x_2)$ becomes $x_4$. The parent of $x_4$ is the root, so it stays.
2. The lists are a structure on a word RAM, and the cell probe model counts the memory accesses of every such structure. Their unions pay for the cheap finds.
3. No. It counts the reads of the cells that hold the ranks, but the comparison itself is free.
:::

::: answer chk:ufd-applications
1. The unions and finds cost $O(m \, \alpha(n))$, and no sort is needed.
2. The visit of 3 ends first, when 1 is not finished. The visit of 1 ends last, when 3 is finished, and the answer is $\mathrm{anc}(\mathrm{Find}(3)) = 1$.
3. A crossing joins some top site to some bottom site. Without the extra sets, the test would compare the roots of all such pairs after each step. With them, it is one comparison of two roots.
:::

## Exercises

::: solution exr:ufd-hand
The first four unions give four trees of rank 1 with the roots 1, 3, 5 and 7. $\mathrm{Union}(2, 4)$ hangs 3 below 1, and the rank of 1 becomes 2. $\mathrm{Union}(6, 8)$ hangs 7 below 5, and the rank of 5 becomes 2. $\mathrm{Union}(4, 8)$ first finds the root of 4, which compresses $p(4) = 1$, and the root of 8, which compresses $p(8) = 5$. Then 5 goes below 1, and the rank of 1 becomes 3. The forest has the root 1 of rank 3 with the children 2, 3, 4 and 5 of ranks 0, 1, 0 and 2. The node 5 has the children 6, 7 and 8 of ranks 0, 1 and 0. $\mathrm{Find}(6)$ climbs $6, 5, 1$ and makes 6 a child of 1.
:::

::: solution exr:ufd-log-star-values
The values are 1, 2, 3, 3, 4, 4, 5, 5 and 5. For example, $65537 > t(4)$ gives $\log^{*} 65537 = 5$, and $10^{100}$ and $2^{65536}$ lie between $t(4)$ and $t(5) = 2^{65536}$.
:::

::: solution exr:ufd-forest-ranks
A root of rank 3 comes from a link of two roots of rank 2, so the smallest tree is two smallest trees of rank 2 joined. By induction, the smallest tree of rank $r$ has $2^r$ nodes. For $r = 3$, it has 8 nodes: one of rank 3, one of rank 2, two of rank 1 and four of rank 0. The bounds $8/2^r$ are 8, 4, 2 and 1, so the ranks 1, 2 and 3 meet them exactly.
:::

::: solution exr:ufd-union-by-size
1. Join $\{1, 2\}$, $\{3, 4\}$ and then the two pairs, which gives a root of rank 2 with 4 nodes. Join 5 with each of 6, 7, 8 and 9, which gives a root of rank 1 with 5 nodes. A union of the two sets keeps the root of rank 2 under union by rank, and the root of the 5 nodes under union by size.
2. A node changes its subtree in the forest $F'$ without compression only while it is a root, so $h(x)$ stays fixed when $x$ is not a root. A find with compression makes $x$ a child of an ancestor in $F'$, and heights grow strictly along paths of $F'$, so $h(x) < h(p(x))$, and $h(p(x))$ never decreases. When $x$ stops being a root, its subtree in $F'$ is a tree of height $h(x)$ built by union by size, so it has at least $2^{h(x)}$ nodes by @prop:tree-union-size. Two nodes of equal height are not ancestors of each other in $F'$, so their subtrees are disjoint, and at most $n/2^r$ nodes have the height $r$. The proof of @thm:ufd-log-star uses only these facts, so it holds with $h$ in place of the rank.
:::

::: solution exr:ufd-log-path
Number the elements $0, \dots, n - 1$. In the round $j = 0, 1, \dots, k - 1$, do $\mathrm{Union}(i, i + 2^j)$ for each $i$ that is a multiple of $2^{j+1}$. By induction on $j$, the round $j$ joins two trees of rank $j$ with the roots $i$ and $i + 2^j$, and $i + 2^j$ goes below $i$. The element $i + 2^{j+1} - 1$, the deepest node of the second tree, gets the depth $j + 1$. After $k$ rounds, the node $n - 1$ has the depth $k$, so a find from it visits $k + 1$ nodes. Without compression this does not change, and $m$ such finds cost $m(k + 1) = \Theta(m \log n)$.
:::

::: solution exr:ufd-a2-closed
1. $A_2(0) = A_1(0) = 1$. $A_2(1) = A_1(A_1(1)) = A_1(3) = 7$. $A_2(2)$ applies $A_1$ three times to 2: 5, 11, 23. $A_2(3)$ applies it four times to 3: 7, 15, 31, 63. The closed form gives $1$, $7$, $23$ and $63$.
2. $A_2(x) = 2^{x+1}(x + 1) - 1 \geq 2^{x+1} - 1 \geq 2^x$. Let $g(x) = 2^x$. Since $A_2 \geq g$ and both increase, $A_3(j) = A_2^{(j+1)}(j) \geq g^{(j+1)}(j) \geq g^{(j+1)}(1) = t(j + 1)$ for $j \geq 1$.
:::

::: solution exr:ufd-alpha-small
1. By @prop:ufd-ackermann-values, $A_4(1) > 2^{2048} > 2^{266} > 10^{80}$, so $k = 4$ is in the set of @def:ufd-inverse-ackermann.
2. $A_2(1) = 7 \geq t(1)$. For $k \geq 2$, $A_{k+1}(1) = A_k(A_k(1)) \geq A_2(A_k(1)) \geq 2^{A_k(1)} \geq 2^{t(k-1)} = t(k)$, with @exr:ufd-a2-closed and property 2 of @prop:ufd-ackermann-values. Let $n \geq 2$ and $\ell = \log^{*} n \geq 1$. Then $A_{\ell+1}(1) \geq t(\ell) \geq n$, so $\alpha(n) \le \ell + 1$.
:::

::: solution exr:ufd-rank-count-proof
When $x$ gets the rank $r$, it is a root of rank $r$, so its set has at least $2^r$ nodes by @prop:ufd-rank-properties. Let $x \neq y$ have the rank $r$, and let $x$ get it first. Suppose that $z$ lies in $T_x$ and in $T_y$. Sets only grow by unions, so when $y$ gets the rank $r$, the set of $y$ contains the whole set of $x$, and in particular $x$. Then $x$ is a node of the tree of $y$ other than its root, so $\mathrm{rank}(x) < \mathrm{rank}(y) = r$ by property 1. But ranks never decrease, so $\mathrm{rank}(x) \geq r$. This is a contradiction. So the sets $T_x$ are disjoint, and there are at most $n/2^r$ of them.
:::

::: solution exr:ufd-compression-only
1. Along a find path, each light step at least doubles the size, and sizes lie between 1 and $n$. So there are at most $\log_2 n$ light steps.
2. Links attach a root below a root, and compression moves nodes below the root of the path. So a node $y$ that is not a root never gains descendants. In a heavy step from $x$ to $y$, with $y$ not the root, the compression moves $x$ and its subtree below the root. So $y$ loses more than $\mathrm{size}(y)/2$ nodes, and its size at least halves.
3. Charge to each find its root, the child of its root, and its light steps, at most $\log_2 n + 2$ nodes. Charge each other node $x$ of the path to its parent $y$. Each such charge at least halves $\mathrm{size}(y)$, which starts at most at $n$, so $y$ gets at most $\log_2 n$ charges. The total is at most $2m(\log_2 n + 2) + n \log_2 n = O(m \log n)$, with $n \le m$.
:::

::: solution exr:ufd-halving-log-star
Path halving changes the parent of $x$ into its grandparent, an ancestor of the parent. So the proofs of @prop:ufd-rank-properties and @lem:ufd-rank-count hold without change. A find visits the nodes $v_0, v_1, \dots, v_t$, where $v_t$ is the root and $v_{i+1}$ is the new parent of $v_i$. Charge to the find the root, the last node $v_{t-1}$, and each $v_i$ whose block differs from the block of $v_{i+1}$. Ranks grow along the visited nodes, so the find has at most $\log^{*} n + 1$ charges. Each other $v_i$ has a parent that is not the root. Its new parent, the old grandparent, has a larger rank than the old parent, and it lies in the block of $v_i$. So each charge to $v_i$ raises the rank of its parent within its block. As in the proof of @thm:ufd-log-star, the nodes get at most $n \log^{*} n$ charges in all, and $m$ operations cost $O(m \log^{*} n)$.
:::

::: solution exr:ufd-lca-distance
Let $d(u)$ be the length of the path from the root to $u$. The visit computes $d(v) = d(u) + w(uv)$ for each child $v$ of $u$, before Visit($v$). The distance between $u$ and $v$ is $d(u) + d(v) - 2 d(w)$ for the least common ancestor $w$, since the path from $u$ to $v$ goes up to $w$ and down again. So line 8 of @alg:ufd-offline-lca answers $d(u) + d(v) - 2 d(\mathrm{anc}(\mathrm{Find}(v)))$, which is correct by @thm:ufd-lca. The visit costs $O(n + q)$ outside the forest, and the forest costs $O((n + q) \, \alpha(n))$. Store the list of pairs at each node with the index of each pair, and write the answer of the pair with index $i$ into a slot $i$. A pair $\{u, u\}$ is listed twice at $u$, and both times $u$ is finished, so the slot gets the same value twice. A pair $\{u, v\}$ with $u \neq v$ gets its value at the end of the visit of its second node, and not at the first, where the other node is not finished. A pair that is in the list twice has two indices and two slots.
:::

::: solution exr:ufd-tarjan-ackermann
$A(1, 1) = 2$ and $A(1, x) = A(0, A(1, x - 1)) = 2 A(1, x - 1)$, so $A(1, x) = 2^x$. $A(2, 1) = 2 = t(1)$ and $A(2, x) = A(1, A(2, x - 1)) = 2^{A(2, x - 1)}$, so $A(2, x) = t(x)$. Then $A(3, 2) = A(2, A(3, 1)) = A(2, 2) = 4$, $A(3, 3) = A(2, 4) = 65536$ and $A(3, 4) = A(2, 65536) = t(65536)$. Also $A(4, 2) = A(3, A(4, 1)) = A(3, 2) = 4$ and $A(4, 3) = A(3, 4) = t(65536)$.
:::

::: solution exr:ufd-splitting
Path splitting runs: while $p(x) \neq x$, set $y = p(x)$, then $p(x) = p(p(x))$, then $x = y$. Each node of the path is visited. For a node whose parent is not the root, $p(p(x)) \neq p(x)$, so its parent changes. The child of the root keeps the root, and the root keeps itself. A new parent is an ancestor of the old one, so the properties of ranks hold. Charge to the find the root, its child, and each node whose parent lies in another block: at most $\log^{*} n + 1$ charges. Each other node $x$ gets the grandparent as its new parent, of larger rank than the old parent, in the block of $x$. As in the proof of @thm:ufd-log-star, this gives at most $n \log^{*} n$ charges to nodes, and $O(m \log^{*} n)$ in all.
:::

::: solution exr:ufd-blocks
1. As in the proof of @thm:ufd-log-star, charge to each find its root, the child of the root, and each node whose parent lies in another block. The ranks on a path are at most $\log_2 n$ and grow, so each find has at most $J + 1$ charges, and the at most $2m$ finds have at most $2m(J + 1)$. A node in the block 0 gets at most $b_0$ charges. A node in the block $j \geq 1$ gets fewer than $b_j$ charges, and the block holds fewer than $\sum_{r > b_{j-1}} n/2^r = n / 2^{b_{j-1}}$ nodes. Add over the blocks.
2. With $b_0 = 1$ and $b_j = 2^{b_{j-1}} = t(j)$, each term $b_j / 2^{b_{j-1}}$ is 1, and $J \le \log^{*} n$. The bound is $O(m \log^{*} n)$. With $b_j = 2^{2^j}$, the terms are $1$, $1$ and then $2^{2^j - 2^{2^{j-1}}} \le 2^{-j}$ for $j \geq 3$, so the sum is at most 5. The blocks up to $\log_2 n$ number at most $\log_2 \log_2 \log_2 n + 2$. The bound is $O(m \log \log \log n)$.
3. The term $b_j / 2^{b_{j-1}}$ is then $2^{2^{b_{j-1}} - b_{j-1}}$, so the charges to the nodes of one block are far more than $n$. The tower is the fastest growth for which the nodes of each block get $O(n)$ charges, and slower growth gives more blocks.
:::

::: solution exr:ufd-ackermann-phi
$\varphi(a, b, 1) = \varphi(a, \varphi(a, b - 1, 1), 0) = a + \varphi(a, b - 1, 1)$ with $\varphi(a, 0, 1) = 0$, so $\varphi(a, b, 1) = ab$. Then $\varphi(a, b, 2) = a \, \varphi(a, b - 1, 2)$ with $\varphi(a, 0, 2) = 1$, so it is $a^b$. And $\varphi(a, b, 3) = a^{\varphi(a, b - 1, 3)}$ with $\varphi(a, 0, 3) = a$, a tower of $b + 1$ copies of $a$. For $a = 2$, $\varphi(2, b, 3) = t(b + 1)$. So $\varphi(2, 1, 4) = \varphi(2, \varphi(2, 0, 4), 3) = \varphi(2, 2, 3) = t(3) = 16$, and $\varphi(2, 2, 4) = \varphi(2, 16, 3) = t(17)$.
:::

::: solution exr:ufd-top-down
1. Let $x$ have the rank less than $s$ and not be charged to the find. Then its parent is not the root and has the rank less than $s$. Compression raises the rank of the parent of $x$, which stays less than $s$ while $x$ is charged. So $x$ gets at most $s$ charges.
2. By @lem:ufd-rank-count, the nodes of rank at least $s$ number at most $\sum_{r \geq s} n/2^r < n/2^{s-1}$. Each charge to such a node raises the rank of its parent, which is at most $R$, so each gets at most $R$ charges.
3. The finds get at most $3 \cdot 2m$ charges, the low nodes at most $ns$, and the high nodes at most $nR/2^{s-1} \le 2n$, since $2^{s-1} \geq R/2$. The total is $6m + n \lceil \log_2 R \rceil + 2n = O(m \log \log n)$.
:::

::: solution exr:ufd-percolation-compute
One run with 1,000 trials for each $L$ gave these values:

| $L$ | mean | standard deviation |
|---:|---:|---:|
| 16 | 0.5885 | 0.0571 |
| 32 | 0.5942 | 0.0350 |
| 64 | 0.5923 | 0.0211 |
| 128 | 0.5930 | 0.0138 |

The means lie within about 0.005 of $p_c \approx 0.5927$. The standard error of a mean of 1,000 trials is the deviation divided by $\sqrt{1000} \approx 31.6$, so the differences for $L \geq 32$ are within two standard errors. The deviation falls by a factor near 0.6 when $L$ doubles, so a larger grid gives a sharper threshold.
:::
