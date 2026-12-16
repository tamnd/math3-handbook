---
title: Exercises
---

::: exercise exr:dst-bst-hand {level=1}
Insert $41, 20, 65, 11, 29, 50, 91, 32, 72, 99$ in this order into an empty binary search tree. Draw the tree and give its height. Then delete 20 and after it 41 with @alg:dst-bst-delete, and draw the tree after each deletion.
:::

::: exercise exr:dst-rotations {level=1}
Insert $1, 2, 3, 4, 5$ in this order into a plain search tree. Make it a tree of height 2 with as few rotations as possible. Show that a rotation lowers the height of a tree by at most 1, so your number is the least.
:::

::: exercise exr:dst-hash-hand {level=1}
Insert $12, 44, 13, 88, 23, 94, 11, 39, 20$ in this order into a table of $m = 11$ slots with $h(k) = k \bmod 11$, once with chaining and once with linear probing. Draw both tables, and count the probes of each insertion with linear probing.
:::

::: exercise exr:dst-successor {level=2}
Let each node of a search tree store a link to its parent. Write Successor($x$) and prove that it returns the node with the next larger key in $O(h)$ steps. Then show that a walk from the minimum with $n - 1$ calls of Successor costs only $O(n)$ steps in total.
:::

::: exercise exr:dst-catalan {level=2}
Show that the binary search trees on the keys $1, \dots, n$ correspond one to one to the binary trees with $n$ nodes. Deduce from @prop:tree-binary-count that there are $C_n = \frac{1}{n+1}\binom{2n}{n}$ of them. For $n = 3$, list the five trees and count the orders of insertion that give each one.
:::

::: exercise exr:dst-d-ary {level=2}
In a $d$-ary min-heap, the children of the place $i$ are $di + 1, \dots, di + d$.

1. Give the parent of $i$, and show that the height is less than $\log_d((d - 1)n + 1)$.
2. Show that DecreaseKey makes $O(\log_d n)$ comparisons and ExtractMin $O(d \log_d n)$.
3. Show that Dijkstra's algorithm with $d = \max(2, \lceil m/n \rceil)$ runs in $O(m \log_d n)$ steps, which is $O(m)$ when $m \ge n^{1 + \varepsilon}$ for a fixed $\varepsilon > 0$.
:::

::: exercise exr:dst-avl-sorted {level=2}
Insert $1, 2, \dots, 7$ in this order into an empty AVL tree with @alg:dst-avl-insert. Draw the tree after each rotation. Which tree do you get at the end, and how many rotations were made?
:::

::: exercise exr:dst-empty-slots {level=2}
Insert $n$ keys into a table of $m$ slots, each key into a uniform random slot, independently. Show that the expected number of empty slots is $m(1 - 1/m)^n$, which is close to $m e^{-\alpha}$. Find the expected number of slots with exactly one key. In @fig:dst-chaining, how many empty slots does this predict?
:::

::: exercise exr:dst-avl-height {level=3}
Prove @thm:dst-avl-height without Binet's formula, as in @sec:dst-lean. Show $\phi^k \le F_{k+2}$ for $k \ge 0$ by induction, using $\phi^2 = \phi + 1$, and deduce that an AVL tree of $n$ nodes has the height $h \le \log_\phi(n + 1) - 1$. Compare this bound with the bound of the theorem for $n = 10^6$.
:::

::: exercise exr:dst-red-black-height {level=3}
Prove that the subtree under each node $x$ of a red-black tree has at least $2^{\mathrm{bh}(x)} - 1$ inner nodes, by induction on the height of $x$. This completes the proof of @thm:dst-red-black-height. Then show that a red-black tree with black height $b$ at its root has at most $4^b - 1$ inner nodes.
:::

::: exercise exr:dst-ax-mod-p {level=3}
Drop $b$ from the family of @thm:dst-universal: let $h_a(x) = (ax \bmod p) \bmod m$ for $a \in \{1, \dots, p - 1\}$. Show that this family is not always universal: find a prime $p$, a size $m$ and keys $x \ne y$ with $\Pr[h_a(x) = h_a(y)] > 1/m$. Then show that the probability is at most $2/m$ for all $x \ne y$.
:::

::: exercise exr:dst-longest-chain {level=3}
Insert $n$ keys into a table of $n$ slots with chaining, each key into a uniform random slot, independently. Show that a fixed slot gets at least $k$ keys with a probability of at most $1/k!$. Deduce that the longest chain has length $O(\log n / \log \log n)$ with a probability of at least $1 - 1/n$, and that its expected length is $O(\log n / \log \log n)$.
:::

::: exercise exr:dst-treap {level=3}
A [treap]{.idx} gives each key an independent random priority, uniform on $[0, 1]$. It is a binary search tree in its keys and a heap in its priorities: each node has a smaller priority than its children.

1. Show that for distinct priorities there is exactly one treap, the search tree built by inserting the keys in increasing order of priority.
2. Deduce that the key $i$ of $1, \dots, n$ has the expected depth $H_i + H_{n-i+1} - 2$.
3. Show how to insert into a treap with rotations, and why the shape stays random.
:::

::: exercise exr:dst-avl-paper {level=4 source=adelson1962}
Adelson-Velsky and Landis introduced their trees in 1962 [@adelson1962]. Read their paper, and compare their method of insertion with @alg:dst-avl-insert. Then let $T_h$ be the smallest AVL tree of height $h$ built as in @fig:dst-avl-fibonacci, with the taller subtree on the left. Show that the deletion of its largest key makes $\lfloor h/2 \rfloor$ rotations, so a deletion can need $\Theta(\log n)$ rotations.
:::

::: exercise exr:dst-carter-wegman {level=4 source=carter1979}
Carter and Wegman [@carter1979] also hash keys of $b$ bits to $\ell$ bits with a random $\ell \times b$ matrix $M$ over the field of two elements. They put $h_M(x) = Mx$, where $x$ is the vector of bits of the key.

1. Show that this family is universal for $m = 2^\ell$. (For $x \ne y$, the event $h_M(x) = h_M(y)$ is $M(x - y) = 0$.)
2. Show that $h_M(x)$ is the exclusive or of the columns of $M$ at the bits 1 of $x$, and compare its cost with the family of @thm:dst-universal.
3. Read how the paper bounds the expected cost of a sequence of operations with any universal family.
:::

::: exercise exr:dst-b-tree {level=4 source=bayer1972}
Bayer and McCreight [@bayer1972] analysed B-trees for indexes on disks.

1. Insert the keys $1, 2, \dots, 10$ in this order into an empty B-tree with $t = 2$, splitting full nodes on the way down, and draw the tree after each split.
2. Show that a B-tree with $t \ge 2$ and $n$ keys has at least $\log_{2t}(n + 1) - 1$ levels below the root.
3. A block holds 4096 bytes, and a key with its pointer takes 16 bytes. Choose $t$, and bound the number of blocks read by a search among $10^{10}$ keys.
:::

::: exercise exr:dst-splay {level=4 source=sleator1985}
A [splay tree]{.idx} [@sleator1985] moves each node that it finds to the root by rotations in pairs. Let $s(x)$ be the number of nodes in the subtree of $x$, let $r(x) = \log_2 s(x)$, and take the potential $\Phi = \sum_x r(x)$ of @def:amz-potential.

1. Read the three cases of a splay step: zig, zig-zig and zig-zag. Show that the zig-zig step at $x$ with the parent $y$ and the grandparent $z$ has an amortized cost of at most $3(r'(x) - r(x))$, where $r'$ is the rank after the step. (Use $\log_2 a + \log_2 b \le 2 \log_2(a + b) - 2$.)
2. Deduce that a splay at $x$ has an amortized cost of at most $3(r(\text{root}) - r(x)) + 1 = O(\log n)$.
3. Compare with @exr:amz-splay-path, where single rotations fail.
:::

::: exercise exr:dst-random-depth-compute {level=2 compute=true}
Insert random permutations of $1, \dots, n$ into a plain search tree for $n = 10, 10^2, \dots, 10^5$, and compute the mean depth of the nodes, averaged over many permutations. Compare it with $2(1 + 1/n)H_n - 4$ of @prop:dst-random-bst-depth and with $2 \ln n$. Show that the difference from $2 \ln n$ tends to $2\gamma - 4$, where $H_n = \ln n + \gamma + o(1)$.
:::
