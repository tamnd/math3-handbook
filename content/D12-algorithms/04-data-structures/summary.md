---
title: Summary
---

- An abstract data type fixes operations and their effects, and a data structure gives them costs. The dictionary has Search, Insert and Delete (@def:dst-dictionary), and the priority queue has Insert, Min, ExtractMin and DecreaseKey (@def:dst-priority-queue).
- A binary min-heap with an array of positions does DecreaseKey and Insert with at most $\lfloor \log_2 n \rfloor$ comparisons, and ExtractMin with at most $2 \lfloor \log_2 n \rfloor$ (@alg:dst-decrease-key, @prop:dst-heap-ops). Dijkstra's algorithm then runs in $O((n + m) \log n)$ steps, and in $O(m + n \log n)$ with a Fibonacci heap. Binomial heaps merge in $O(\log n)$ steps (@prop:dst-binomial-union).
- A binary search tree does each operation in $O(h)$ steps for the height $h$ (@def:dst-bst, @alg:dst-bst-delete), and its in-order traversal lists the keys in order (@prop:dst-inorder). A random order of insertion gives the mean depth $2(1 + 1/n)H_n - 4 = 2 \ln n + O(1)$ (@prop:dst-random-bst-depth), and sorted keys give a path.
- Rotations keep the in-order sequence (@prop:dst-rotation). An AVL tree of height $h$ has at least $F_{h+3} - 1$ nodes, so $h < 1.45 \log_2(n + 2)$ (@def:dst-avl, @thm:dst-avl-height), and an insertion makes at most two rotations (@alg:dst-avl-insert).
- A red-black tree has height at most $2 \log_2(n + 1)$ (@def:dst-red-black, @thm:dst-red-black-height). It codes a 2-3-4 tree, and B-trees generalize these trees to blocks of memory.
- A hash table with chaining and a function from a universal family has the mean chain length at most $\alpha$ for absent keys and $1 + \alpha$ for present keys (@def:dst-universal-family, @thm:dst-chaining, @alg:dst-chain-table). The family $((ax + b) \bmod p) \bmod m$ is universal (@thm:dst-universal).
- Open addressing keeps the keys in the slots and deletes with markers (@alg:dst-linear-probing). Under uniform hashing an unsuccessful search makes at most $1/(1 - \alpha)$ probes in expectation (@thm:dst-open-addressing), and linear probing makes about $\frac12 (1 + 1/(1 - \alpha)^2)$.
- In Lean, `Std.HashMap` and `Std.TreeMap` are dictionaries with lemmas such as `Std.HashMap.getElem?_insert`. Batteries has binary and binomial heaps, and the Fibonacci bound $N(h) + 1 = F_{h+3}$ of AVL trees is proved with `Nat.fib_add_two`.
