---
title: Solutions
---

## Check yourself

::: answer chk:dst-adt
1. A binary heap: $n$ insertions and $n$ calls of ExtractMin cost $O(n \log n)$ steps. Since all insertions come first, a sorted array also works: one sort in $O(n \log n)$ steps, and then each minimum in $O(1)$.
2. Insert writes the pair after the last one. Delete must first find the key, which scans up to $n$ slots. Then it moves the last pair into the hole in $O(1)$ steps.
3. $\{(3, c), (5, b)\}$, then the same set, since there is no key 4, and then $\{(3, c), (4, d), (5, b)\}$.
:::

::: answer chk:dst-priority-queues
1. The key 6 is at place 4, with the parent 5 at place 1 and the grandparent 2 at place 0. Both are larger than 1, so both move down. The array is $1, 2, 3, 9, 5, 4, 8$, after 2 comparisons.
2. $100 = 1100100_2$, so 3 trees: $B_6$, $B_5$ and $B_2$, with $64 + 32 + 4$ keys.
3. At most $n = 1000$ calls of ExtractMin, and at most $2m = 10000$ calls of Insert and DecreaseKey together. At most 1000 of them are calls of Insert.
:::

::: answer chk:dst-bst
1. The root 8 has the children 3 and 10. 3 has 1 and 6, 6 has 4 and 7, 10 has the right child 14, and 14 has the left child 13. The height is 3. The node 7 has no right child, and its lowest ancestor whose left subtree holds 7 is 8. So the successor is 8.
2. The node 3 has two children. Its successor is 4, the leftmost node of the subtree under 6. The key 4 takes the place of 3, and 6 loses its left child.
3. The orders $2, 1, 3$ and $2, 3, 1$. The tree has height 1 exactly when 2 is the root.
:::

::: answer chk:dst-avl
1. The heights of the two subtrees differ by at most 1 at each node. But 9 is the left child of 8 and is larger than 8, so the tree is not a search tree and not an AVL tree.
2. $N(6) = F_9 - 1 = 33$.
3. After 1 is inserted, the node 3 has a left subtree of height 1 and an empty right subtree. Its left child 2 is higher on the left, so one right rotation at 3 gives the root 2 with the children 1 and 3.
:::

::: answer chk:dst-red-black
1. No. The root is black. The path from the root to its own nil leaf meets 1 black node. The path down to the nil leaves of the lowest node meets the two other inner nodes and a nil leaf. So both inner nodes must be red, but they are next to each other, against rule 2.
2. Seven. By the lemma of @thm:dst-red-black-height, it has at least $2^3 - 1 = 7$ inner nodes, and a perfect tree of height 2 with all nodes black has 7.
3. At least $2t^h - 1 = 17$ keys. At most $(2t)^{h+1} - 1 = 215$, when each of the $1 + 6 + 36$ nodes holds 5 keys.
:::

::: answer chk:dst-chaining
1. $3 \cdot 50 + 5 = 155$, $155 \bmod 101 = 54$ and $54 \bmod 8 = 6$. So 50 goes to slot 6, whose chain holds 11, and the search compares 1 key.
2. In two places: $p$ does not divide $a(x - y)$, so $r \ne s$; and $x - y$ has an inverse modulo $p$, so the map $(a, b) \mapsto (r, s)$ can be inverted.
3. $\alpha = 3$. At most 3 keys for an absent key, and at most 4 for a present key, the key itself included.
:::

::: answer chk:dst-open-addressing
1. 5 goes to slot 5 with 1 probe. 16 hashes to 5 and goes to 6 with 2 probes. 27 hashes to 5 and goes to 7 with 3 probes. 6 hashes to 6 and goes to 8 with 3 probes.
2. The search for 27 probes slot 5, passes the marker at slot 6, and finds 27 at slot 7. If slot 6 were empty, the search would stop there and report 27 as absent.
3. $1/(1 - \alpha) \le 4$ gives $\alpha \le 3/4$.
:::

## Exercises

::: solution exr:dst-bst-hand
The tree has the root 41 with the children 20 and 65. 20 has 11 and 29, and 29 has the right child 32. 65 has 50 and 91, and 91 has 72 and 99. The height is 3. The deletion of 20 takes its successor 29, which has the right child 32: the result has 29 with the children 11 and 32. The deletion of 41 takes its successor 50, a leaf. Then the root is 50, with the left subtree $29(11, 32)$ and the right child 65, which has only the right child 91. The height stays 3.
:::

::: solution exr:dst-rotations
The tree is the path $1, 2, 3, 4, 5$ of height 4, each key the right child of the one before. A left rotation at 1 gives the root 2 with the children 1 and the path $3, 4, 5$, of height 3. A left rotation at 3 gives the root 2 with the children 1 and $4(3, 5)$, of height 2. A rotation at $y$ raises the nodes of $A$ by one level, lowers those of $C$ by one level, and leaves all other depths unchanged. So the largest depth falls by at most 1, and two rotations are needed.
:::

::: solution exr:dst-hash-hand
With chaining, slot 0 holds $44, 88, 11$, slot 1 holds $12, 23$, slot 2 holds 13, slot 6 holds $94, 39$, and slot 9 holds 20. The other slots are empty. With linear probing, the keys go to the slots $1, 0, 2, 3, 4, 6, 5, 7, 9$, in the order of insertion, with $1, 1, 1, 4, 4, 1, 6, 2, 1$ probes. The table is $44, 12, 13, 88, 23, 11, 94, 39, -, 20, -$. The key 11 makes 6 probes, since the cluster from slot 0 to slot 4 lies on its path.
:::

::: solution exr:dst-successor
If $x$ has a right child, return the leftmost node of the right subtree. Else go up from $x$ while the current node is a right child, and return its parent, or "none" at the root. In the first case the result is the smallest key larger than $x$ in its subtree. All other keys larger than $x$ are larger than the subtree of $x$. In the second case, let $y$ be the returned node. Then $x$ is the largest key in the left subtree of $y$, and no key lies between them. Each case walks along one path, in $O(h)$ steps. In a walk through the whole tree, each edge is passed at most twice, once down and once up, so the $n - 1$ calls cost $O(n)$ steps in total.
:::

::: solution exr:dst-catalan
Remove the keys from a search tree to get a binary tree. Conversely, a binary tree with $n$ nodes gets the keys $1, \dots, n$ in in-order, and by @prop:dst-inorder this is the only way to make it a search tree. So the two sets have the same size, $C_n$. For $n = 3$ there are $C_3 = 5$ trees. The tree with the root 2 comes from the orders $2, 1, 3$ and $2, 3, 1$. Each of the four paths comes from one order: $1, 2, 3$, then $1, 3, 2$, then $3, 1, 2$ and $3, 2, 1$. The six orders are all accounted for.
:::

::: solution exr:dst-d-ary
1. The parent of $i \ge 1$ is $\lfloor (i - 1)/d \rfloor$. A heap of height $h$ has full levels $0, \dots, h - 1$, which hold $(d^h - 1)/(d - 1) < n$ items. So $d^h < (d - 1)n + 1$.
2. DecreaseKey makes one comparison on each level as it moves up. ExtractMin finds the least of $d$ children on each level with $d - 1$ comparisons and makes one more comparison with the moving key.
3. With $n$ calls of ExtractMin and $O(m)$ calls of DecreaseKey, the cost is $O(nd \log_d n + m \log_d n)$, and $nd = O(m + n)$. If $m \ge n^{1+\varepsilon}$, then $d \ge n^\varepsilon$ and $\log_d n \le 1/\varepsilon$.
:::

::: solution exr:dst-avl-sorted
The keys 1, 2, 3 give a left rotation at 1, with the root 2. The key 5 makes the node 3 lean right by 2, and a left rotation at 3 gives $2(1, 4(3, 5))$. The key 6 makes the root lean right by 2, and a left rotation at 2 gives $4(2(1, 3), 5(-, 6))$. The key 7 gives a left rotation at 5. The result is the perfect tree $4(2(1, 3), 6(5, 7))$ of height 2, after 4 single rotations.
:::

::: solution exr:dst-empty-slots
A fixed slot stays empty with the probability $(1 - 1/m)^n$, since each key misses it with the probability $1 - 1/m$. By linearity the mean number of empty slots is $m(1 - 1/m)^n$, and $(1 - 1/m)^n \approx e^{-n/m} = e^{-\alpha}$. A fixed slot gets exactly one key with the probability $n \cdot \frac1m (1 - \frac1m)^{n-1}$, so the mean number of such slots is $n(1 - 1/m)^{n-1} \approx n e^{-\alpha}$. For $m = 8$ and $n = 10$, $8 \cdot (7/8)^{10} \approx 2.1$ empty slots are expected. The table of @fig:dst-chaining has one.
:::

::: solution exr:dst-avl-height
For $k = 0$ and $k = 1$, $\phi^0 = 1 = F_2$ and $\phi < 2 = F_3$. If the claim holds for $k$ and $k + 1$, then $\phi^{k+2} = \phi^{k+1} + \phi^k \le F_{k+3} + F_{k+2} = F_{k+4}$. So $n + 1 \ge N(h) + 1 = F_{h+3} \ge \phi^{h+1}$, and $h \le \log_\phi(n + 1) - 1$. For $n = 10^6$ this gives $h \le 27.71$, and the theorem gives $h < 27.39$. Both say $h \le 27$.
:::

::: solution exr:dst-red-black-height
A nil leaf $x$ has $\mathrm{bh}(x) = 0$ and $0 = 2^0 - 1$ inner nodes. For an inner node $x$, each child $c$ has $\mathrm{bh}(c) = \mathrm{bh}(x)$ if $c$ is red and $\mathrm{bh}(x) - 1$ if $c$ is black. The children are lower than $x$, so by induction the subtree of $x$ has at least $1 + 2(2^{\mathrm{bh}(x) - 1} - 1) = 2^{\mathrm{bh}(x)} - 1$ inner nodes. For the upper bound, take a path from the root to a nil leaf. It has $b$ black nodes below the root, the nil leaf included, and each red node on it is followed by a black node. So it has at most $2b$ nodes below the root, and the height is at most $2b - 1$. A binary tree of height $2b - 1$ has at most $2^{2b} - 1$ nodes (@prop:tree-binary-height).
:::

::: solution exr:dst-ax-mod-p
Take $p = 5$, $m = 3$, $x = 1$ and $y = 4$. For $a = 1$ the values are $1 \bmod 3 = 1$ and $4 \bmod 3 = 1$. For $a = 4$ they are $4 \bmod 3 = 1$ and $(16 \bmod 5) \bmod 3 = 1$. For $a = 2$ and $a = 3$ they differ. So the probability is $2/4 = 1/2 > 1/3$. In general, let $r = ax \bmod p$ and $s = ay \bmod p$, and $d = a(x - y) \bmod p$. As $a$ runs over $1, \dots, p - 1$, so does $d$. Now $r - s$ is $d$ or $d - p$, so a collision needs $d \equiv 0$ or $d \equiv p \pmod m$. Each of these holds for at most $(p - 1)/m$ values of $d$, so the probability is at most $2/m$.
:::

::: solution exr:dst-longest-chain
A slot gets at least $k$ keys only if some $k$ of the keys all land on it, so the probability is at most $\binom nk n^{-k} \le 1/k!$. By the union bound, some slot gets $k$ keys with the probability at most $n/k!$. Choose the least $k$ with $k! \ge n^2$. Since $\ln k! \ge k \ln(k/e)$, this $k$ is $O(\log n / \log \log n)$. Then the longest chain is less than $k$ with a probability of at least $1 - 1/n$. It never exceeds $n$, so its mean is at most $k + n \cdot (1/n) = k + 1$.
:::

::: solution exr:dst-treap
1. The key of the smallest priority must be the root, since every other node has a smaller ancestor. The keys less than the root form the left subtree, which is again a treap, and the same holds on the right. By induction there is one treap. The search tree built in the order of the priorities has the same root and, by induction, the same subtrees.
2. The order of the priorities is a uniform random order. So the proof of @prop:dst-random-bst-depth applies. The key $j \ne i$ is an ancestor of $i$ with the probability $1/(|i - j| + 1)$, and the sum over $j < i$ is $H_i - 1$ and over $j > i$ is $H_{n-i+1} - 1$.
3. Insert the key as a leaf with a new random priority, and rotate it up while its priority is less than the priority of its parent. By @prop:dst-rotation the order of the keys holds, and the heap order holds at the end. By part 1 the result is the unique treap of the keys and the priorities, so its shape is that of a random search tree. Seidel and Aragon show that an insertion makes fewer than 2 rotations in expectation [@seidel1996].
:::

::: solution exr:dst-avl-paper
The paper inserts and then repairs the lowest node out of balance by one of two kinds of rotation, as in @alg:dst-avl-insert. For the deletion, the right spine of $T_h$ passes through the roots of $T_{h-2}, T_{h-4}, \dots$. The deletion of the largest key lowers the bottom tree of this spine by 1. Its parent on the spine then has a left subtree higher by 2 and is rotated, and the rotated subtree is 1 lower than before. This repeats at each node of the spine, so there are $\lfloor h/2 \rfloor$ rotations. A program check of the trees $T_2, \dots, T_7$ gives 1, 1, 2, 2, 3 and 3 rotations, and no other key of these trees needs more. Since $n = F_{h+3} - 1$, $h = \Theta(\log n)$.
:::

::: solution exr:dst-carter-wegman
1. Let $z = x - y \ne 0$ over the two-element field, and let $z_j = 1$. Then $Mz = 0$ says that the column $j$ of $M$ is the sum of the other columns at the bits 1 of $z$. For each choice of the other columns, exactly one of the $2^\ell$ values of column $j$ does this. So the probability is $2^{-\ell} = 1/m$.
2. $Mx$ is the sum of the columns $M_j$ with $x_j = 1$, and a sum over the two-element field is an exclusive or. The cost is at most $b$ exclusive ors of $\ell$-bit words, with no multiplication and no reduction modulo a prime.
3. Their bound holds for each sequence of operations that is fixed before the function is drawn, as in @thm:dst-chaining.
:::

::: solution exr:dst-b-tree
1. The insertion of 4 splits the root $[1, 2, 3]$ into the root $[2]$ with the leaves $[1]$ and $[3, 4]$. The insertions of 6 and 8 split the full leaves $[3, 4, 5]$ and $[5, 6, 7]$, which gives the root $[2, 4, 6]$ with the leaves $[1], [3], [5], [7, 8]$. The insertion of 10 first splits the full root into $[4]$ with the children $[2]$ and $[6]$, and then the full leaf $[7, 8, 9]$. The final tree has the root $[4]$, the children $[2]$ and $[6, 8]$, and the leaves $[1], [3]$ and $[5], [7], [9, 10]$.
2. A node holds at most $2t - 1$ keys and has at most $2t$ children, so a tree of height $h$ holds at most $(2t)^{h+1} - 1$ keys.
3. A block holds 256 entries, so $2t - 1 \le 255$ and $t = 128$. Then $h \le \log_{128}((10^{10} + 1)/2) < 4.61$, so $h \le 4$ and a search reads at most 5 blocks.
:::

::: solution exr:dst-splay
1. A zig-zig step makes 2 rotations, and only $x$, $y$ and $z$ change their ranks, with $r'(x) = r(z)$. So the amortized cost is $2 + r'(y) + r'(z) - r(x) - r(y) \le 2 + r'(x) + r'(z) - 2r(x)$, by $r'(y) \le r'(x)$ and $r(y) \ge r(x)$. The old subtree of $x$ and the new subtree of $z$ are disjoint parts of the new subtree of $x$. So $s(x) + s'(z) \le s'(x)$, and the hint gives $r(x) + r'(z) \le 2r'(x) - 2$. With this the cost is at most $3(r'(x) - r(x))$.
2. The zig-zag step has the same bound, and the last single rotation costs at most $1 + 3(r'(x) - r(x))$. The sum telescopes to $3(r(\text{root}) - r(x)) + 1 \le 3 \log_2 n + 1$.
3. Single rotations to the root cost $(n - 1)(n + 2)/2$ rotations for $n$ searches in @exr:amz-splay-path, so their amortized cost is $\Theta(n)$. A splay of the same path roughly halves the depths of the nodes on it.
:::

::: solution exr:dst-random-depth-compute
A Python run with random permutations gave these means of the depth:

| $n$ | permutations | mean depth | $2(1 + 1/n)H_n - 4$ | $2 \ln n$ |
| --- | --- | --- | --- | --- |
| 10 | 1000 | 2.427 | 2.444 | 4.605 |
| 100 | 1000 | 6.450 | 6.479 | 9.210 |
| 1000 | 200 | 10.986 | 10.986 | 13.816 |
| 10000 | 100 | 15.481 | 15.577 | 18.421 |
| 100000 | 20 | 20.134 | 20.181 | 23.026 |

The means agree with the formula within the noise of the runs, and the difference from $2 \ln n$ is about $-2.85$ for large $n$. Indeed $2(1 + 1/n)H_n - 4 - 2 \ln n = 2(H_n - \ln n) - 4 + 2H_n/n \to 2\gamma - 4 = -2.8456\ldots$.
:::
