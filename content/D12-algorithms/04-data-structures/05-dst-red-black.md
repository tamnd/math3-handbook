---
title: Red-black trees and B-trees
---

An AVL tree stores a height at each node. A red-black tree stores one bit, a colour, and allows a looser balance. It is the balanced tree of many program libraries. Its rules make sense when it is read as a tree whose nodes hold up to three keys, and this view leads to the B-trees of databases.

## Colours

In this section the missing children of a binary search tree count as leaves, the nil leaves, and they hold no key. The other nodes are the inner nodes, and $n$ counts them.

::: definition def:dst-red-black (Red-black tree)
A **red-black tree** is a binary search tree in which each inner node is red or black, and the nil leaves are black, such that:

1. the root is black;
2. a red node has no red child;
3. for each node $x$, all paths from $x$ down to a nil leaf meet the same number of black nodes.

This number, with $x$ not counted and the nil leaf counted, is the [black height]{.idx} $\mathrm{bh}(x)$.
:::

::: lean def:dst-red-black
:::

@fig:dst-red-black shows a red-black tree with 10 inner nodes. Each path from the root down to a nil leaf meets 3 black nodes, counting the root and the nil leaf, so $\mathrm{bh}(\text{root}) = 2$. Rule 2 lets red nodes stretch some paths, but by rule 3 a longest path is at most twice as long as a shortest one.

::: theorem thm:dst-red-black-height (Height of a red-black tree)
A red-black tree with $n$ inner nodes has a height of at most $2 \log_2(n + 1)$.
:::

::: proof
The subtree under each node $x$ has at least $2^{\mathrm{bh}(x)} - 1$ inner nodes, by induction on the height of $x$ (@exr:dst-red-black-height). Let the height be $H$, and take a path from the root down through $H$ edges to an inner node and on to one of its nil leaves. Below the root it has $H + 1$ nodes, the last of them black. By rule 2 no two red nodes are next to each other, so at least half of these $H + 1$ nodes are black. So $\mathrm{bh}(\text{root}) \ge H/2$, and $n \ge 2^{H/2} - 1$. Then $H \le 2 \log_2(n + 1)$.
:::

::: lean thm:dst-red-black-height
:::

An insertion adds a red node, which keeps rule 3. If its parent is red, rule 2 fails. The repair recolours nodes on the path up to the root and makes at most two rotations. A deletion makes at most three rotations [@cormen2022, Chapter 13]. Both cost $O(\log n)$ steps by @thm:dst-red-black-height. So a red-black tree changes fewer links per update than an AVL tree, which can rotate at each level on a deletion. Its height bound $2 \log_2(n + 1)$ is weaker than the bound $1.45 \log_2(n + 2)$ of @thm:dst-avl-height, so its searches can be a little longer.

## Red-black trees as 2-3-4 trees

The parent of a red node is black, by rules 1 and 2. Merge each red node into its black parent. Each black node and its zero, one or two red children become one node with 1, 2 or 3 keys and 2, 3 or 4 children. All nil leaves are at the same depth $\mathrm{bh}(\text{root})$, since by rule 3 each path from the root meets the same number of black nodes. A search tree of this kind is a [2-3-4 tree]{.idx}. @fig:dst-red-black shows the 2-3-4 tree of the example. In this view the red-black rules say only that all leaves of the 2-3-4 tree are at the same depth. A recolouring step of the insertion corresponds to a split of a node with 4 keys.

::: figure fig:dst-red-black {fig=d12-dst-red-black width=0.95}
Left, a red-black tree. The black nodes are dark, the red nodes are light, and the nil leaves are not drawn. Right, the 2-3-4 tree that it codes: each black node is merged with its red children. The root holds 10 and 20, and the three leaves hold 3 and 6, 13 and 16, and 24, 27 and 30.
:::

## B-trees

Data on a disk are read in blocks of some thousands of bytes, and a read of a block costs as much as many steps of the processor. So a search tree on a disk should have few levels, and each node should fill a block. Bayer and McCreight generalized the 2-3-4 tree for this purpose [@bayer1972]. Fix a number $t \ge 2$, the minimum degree. A **B-tree** is a search tree in which:

- each node holds between $t - 1$ and $2t - 1$ keys in increasing order, and the root holds between 1 and $2t - 1$ keys;
- an inner node with $j$ keys has $j + 1$ children, and the keys of the $i$-th child lie between the $(i-1)$-th and the $i$-th key of the node;
- all leaves are at the same depth.

A 2-3-4 tree is a B-tree with $t = 2$. Let a B-tree of height $h$ hold $n$ keys. The root has at least 2 children, and each other inner node has at least $t$. So the depth $d \ge 1$ has at least $2t^{d-1}$ nodes, each with at least $t - 1$ keys, and
$$
n \ge 1 + (t - 1) \sum_{d=1}^{h} 2t^{d-1} = 2t^h - 1 , \quad \text{so} \quad h \le \log_t \frac{n + 1}{2} .
$$
With $t = 500$ and $n = 10^9$ keys, this gives $h \le 3$, so a search reads at most 4 blocks. An insertion that meets a full node with $2t - 1$ keys splits it into two nodes of $t - 1$ keys and moves the middle key up to the parent. A split at the root makes the tree one level higher, and this is the only way in which its height grows. So all leaves stay at the same depth [@cormen2022, Chapter 18].

::: check chk:dst-red-black
1. Can a path of three inner nodes be coloured as a red-black tree?
2. A red-black tree has the black height 3 at its root. What is the least number of inner nodes that it can have?
3. A B-tree with $t = 3$ has height 2. What are the least and the largest numbers of keys that it can hold?
:::
