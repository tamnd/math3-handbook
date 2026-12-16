---
title: Exercises
---

::: exercise exr:dsu-hand {level=1}
Start from the sets $\{1\}, \dots, \{8\}$. Do $\mathrm{Union}(1, 2)$, $\mathrm{Union}(3, 4)$, $\mathrm{Union}(5, 6)$, $\mathrm{Union}(7, 8)$, $\mathrm{Union}(2, 4)$, $\mathrm{Union}(6, 8)$ and $\mathrm{Union}(4, 8)$ by @alg:dsu-union, with the finds of @alg:dsu-find. Draw the forest with its ranks after the last union. Then do $\mathrm{Find}(6)$, and draw the forest again.
:::

::: exercise exr:dsu-log-star-values {level=1}
Compute $\log^{*} x$ for $x = 2, 4, 5, 16, 17, 65536, 65537, 10^{100}$ and $2^{65536}$.
:::

::: exercise exr:dsu-forest-ranks {level=1}
Union by rank without path compression builds a tree whose root has rank 3. Draw such a tree with the fewest nodes, and write the rank in each node. How many nodes of each rank does it have? Compare the counts with @lem:dsu-rank-count for $n = 8$.
:::

::: exercise exr:dsu-union-by-size {level=2}
Union by size makes the root of the smaller set a child of the other root, as in @alg:union-find.

1. Give a sequence of unions after which union by size and union by rank choose different roots.
2. Under union by size with path compression, let $h(x)$ be the height of $x$ in the forest that the same links build without compression. Show that $h$ has the properties 1 and 2 of @prop:dsu-rank-properties and satisfies @lem:dsu-rank-count. Conclude that @thm:dsu-log-star holds for union by size.
:::

::: exercise exr:dsu-log-path {level=2}
Let $n = 2^k$. Give a sequence of $n - 1$ unions by rank without path compression after which a find visits $k + 1$ nodes. Conclude that $n - 1$ unions and $m$ finds can cost $\Theta(m \log n)$ steps without path compression.
:::

::: exercise exr:dsu-a2-closed {level=2}
1. Compute $A_2(j)$ for $j = 0, 1, 2, 3$ by applying $A_1$ to $j$ exactly $j + 1$ times, and check the values against the closed form of @prop:dsu-ackermann-values.
2. Show that $A_2(x) \geq 2^x$ for all $x$, and that $A_3(j) \geq t(j + 1)$ for $j \geq 1$.
:::

::: exercise exr:dsu-alpha-small {level=2}
1. Show that $\alpha(n) \le 4$ for $n \le 10^{80}$ without the bound $10^{616}$, from $10^{80} < 2^{266}$.
2. Show that $A_k(1) \geq t(k - 1)$ for $k \geq 2$, and conclude that $\alpha(n) \le \log^{*} n + 1$ for $n \geq 2$.
:::

::: exercise exr:dsu-rank-count-proof {level=3}
Prove @lem:dsu-rank-count again, without the forest $F'$. For a node $x$ of rank $r$, let $T_x$ be the set of $x$ at the moment when $x$ gets the rank $r$. Show that $|T_x| \geq 2^r$, and that $T_x$ and $T_y$ are disjoint for two different nodes $x$ and $y$ of rank $r$.
:::

::: exercise exr:dsu-compression-only {level=3}
Use path compression, and link the roots in any way, without ranks. Let $\mathrm{size}(x)$ be the number of nodes in the subtree of $x$. Call a step from $x$ to its parent $y$ on a find path light if $\mathrm{size}(y) \geq 2 \, \mathrm{size}(x)$, and heavy otherwise.

1. Show that a find path has at most $\log_2 n$ light steps.
2. Show that $\mathrm{size}(y)$ never grows while $y$ is not a root, and that a heavy step from $x$ to $y$ with $y$ not the root at least halves $\mathrm{size}(y)$.
3. Conclude that $m$ operations cost $O(m \log n)$.
:::

::: exercise exr:dsu-halving-log-star {level=3}
Use union by rank and path halving (@alg:dsu-halving). Show that @prop:dsu-rank-properties and @lem:dsu-rank-count still hold, and that $m$ operations cost $O(m \log^{*} n)$. Charge each visited node to the find or to the node, as in the proof of @thm:dsu-log-star.
:::

::: exercise exr:dsu-lca-distance {level=3}
A rooted tree has a positive length on each edge. Show how to compute the distances in the tree between the two nodes of each of $q$ pairs in $O((n + q) \, \alpha(n))$ steps, with one visit of the tree. Prove that each pair gets exactly one answer, also when its two nodes are equal or when it is in the list twice.
:::

::: exercise exr:dsu-tarjan-ackermann {level=4 source=tarjan1975}
Tarjan's paper of 1975 uses a function of two arguments of the following kind [@tarjan1975]: $A(0, x) = 2x$, $A(i, 0) = 0$ and $A(i, 1) = 2$ for $i \geq 1$, and $A(i, x) = A(i - 1, A(i, x - 1))$ for $i \geq 1$ and $x \geq 2$. Show that $A(1, x) = 2^x$ and $A(2, x) = t(x)$ for $x \geq 1$. Compute $A(3, x)$ for $x = 2, 3, 4$, and $A(4, 2)$ and $A(4, 3)$.
:::

::: exercise exr:dsu-splitting {level=4 source=tarjan1984}
Tarjan and van Leeuwen also analysed path splitting [@tarjan1984]. Write the find with path splitting in the style of @alg:dsu-halving. Show that it changes the parent of each node of the path except the root and its child. Prove that union by rank with path splitting costs $O(m \log^{*} n)$ for $m$ operations.
:::

::: exercise exr:dsu-blocks {level=4 source=hopcroft1973b}
The proof of Hopcroft and Ullman [@hopcroft1973b] works with other blocks. Take integers $1 \le b_0 < b_1 < \dots$, let the block 0 be the ranks from 0 to $b_0$, and the block $j \geq 1$ the ranks from $b_{j-1} + 1$ to $b_j$.

1. Let $J$ be the number of blocks that hold a rank at most $\log_2 n$. Show that $m$ operations visit at most $2m(J + 1) + n (b_0 + \sum_{j \geq 1} b_j / 2^{b_{j-1}})$ nodes on their find paths.
2. Show that the tower $b_j = t(j)$ gives @thm:dsu-log-star, and that $b_j = 2^{2^j}$ gives $O(m \log \log \log n)$.
3. Explain why blocks that grow faster than the tower, such as $b_j = 2^{2^{b_{j-1}}}$, do not give a better bound in this proof.
:::

::: exercise exr:dsu-ackermann-phi {level=4 source=ackermann1928}
Ackermann's function of 1928 has three arguments [@ackermann1928]: $\varphi(a, b, 0) = a + b$, $\varphi(a, 0, 1) = 0$, $\varphi(a, 0, 2) = 1$, $\varphi(a, 0, n) = a$ for $n \geq 3$, and $\varphi(a, b, n + 1) = \varphi(a, \varphi(a, b - 1, n + 1), n)$ for $b \geq 1$. Show that $\varphi(a, b, 1) = ab$ and $\varphi(a, b, 2) = a^b$, and that $\varphi(a, b, 3)$ is a tower of $b + 1$ copies of $a$. Compute $\varphi(2, 1, 4)$, and show that $\varphi(2, 2, 4) = t(17)$.
:::

::: exercise exr:dsu-top-down {level=4 source=seidel2005}
Seidel and Sharir split the ranks into a low part and a high part [@seidel2005]. Use union by rank and path compression, let $R = \lfloor \log_2 n \rfloor$ with $n \geq 4$, and split the ranks at $s = \lceil \log_2 R \rceil$.

1. Charge to each find its root, the child of its root, and its last node of rank less than $s$. Show that each other node of rank less than $s$ is charged at most $s$ times in all.
2. Show that the nodes of rank at least $s$ number at most $n / 2^{s-1}$, and that each is charged at most $R$ times.
3. Conclude that $m$ operations cost $O(m \log \log n)$. Seidel and Sharir apply such splits again to the parts, and so reach $O(m \, \alpha(n))$.
:::

::: exercise exr:dsu-percolation-compute {level=2 compute=true}
Use `Threshold` of examples/D12/unionfind to compute the mean and the standard deviation of the fraction at the first crossing over 1,000 runs, for $L = 16$, $32$, $64$ and $128$. Compare the means with $p_c \approx 0.59274621$. How does the deviation change when $L$ doubles?
:::
