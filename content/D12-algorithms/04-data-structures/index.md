---
title: 'Data structures: heaps, balanced search trees and hashing'
---

Insert the keys $1, 2, \dots, 1000$ into a binary search tree, once in increasing order and once in a random order. @fig:dst-tree-heights shows the height of the tree after each insertion. In increasing order each new key becomes the right child of the last one, and the tree is a path of height 999. A search for the key 1000 then visits 1000 nodes. In a random order the height stays small: it is 19 at the end of this run. An AVL tree, which repairs its shape after each insertion, has height 9 even on the sorted keys.

::: figure fig:dst-tree-heights {fig=d12-dst-opening width=0.85}
The height of a search tree after each of 1000 insertions of the keys $1, \dots, 1000$, on a logarithmic scale. Sorted insertions into a plain search tree give a path, of height $i - 1$ after $i$ keys. Random insertions end at height 19, and sorted insertions into an AVL tree give the height $\lfloor \log_2 i \rfloor$, which ends at 9.
:::

A data structure stores a set of keys so that the operations which a program needs are fast. This chapter first fixes the operations: the dictionary searches, inserts and deletes keys, and the priority queue finds and removes the smallest key. Then it gives three families of structures. Heaps make a priority queue with $O(\log n)$ steps for each operation, and they make Dijkstra's algorithm fast. Search trees keep the keys in order. They are fast on random inputs, and balanced search trees, AVL trees and red-black trees, are fast on all inputs. Hash tables give up the order of the keys. In exchange a search costs $O(1)$ steps in expectation, and with a random hash function this holds for every set of keys.

The chapter uses each kind of cost of Chapter 1. The heaps and the balanced trees are analysed in the worst case, the random search tree on average, and hashing in expectation over a random hash function. Tables that grow by doubling have amortized bounds.

## Goals

After this chapter you can:

- tell an abstract data type from a data structure, and give the costs of the dictionary and the priority queue for each structure of the chapter;
- lower a key in a binary heap in $O(\log n)$ steps, run Dijkstra's algorithm in $O(m \log n)$ steps, and merge two binomial heaps;
- search, insert and delete in a binary search tree, and compute the mean depth of a random search tree;
- rotate a search tree, prove that an AVL tree of $n$ nodes has height less than $1.45 \log_2(n + 2)$, and insert into it with at most two rotations;
- check the rules of a red-black tree, prove its height bound, and read it as a 2-3-4 tree;
- build a hash table with chaining or with linear probing, prove that a family of hash functions is universal, and bound the expected cost of a search.

## Prerequisites

From Chapter 1 you need the word RAM (@def:amz-word-ram), worst-case and amortized cost (@def:amz-worst-case, @def:amz-amortized-cost), the dynamic array (@thm:amz-dynamic-array) and expected cost (@sec:amz-expected). From Chapter 2 you need the binary heap (@def:srt-heap, @alg:srt-sift-down) and the expected cost of quicksort (@thm:srt-quicksort-expected). From D1 you need [[rooted-tree|rooted trees]] and binary trees (@prop:tree-binary-count, @prop:tree-binary-height), Dijkstra's algorithm (@alg:dijkstra), the [[fibonacci-number|Fibonacci numbers]] with Binet's formula (@thm:binet), [[indicator-variable|indicator variables]] and the linearity of expectation (@thm:linearity-expectation-finite). The arithmetic modulo a prime $p$ is used in @sec:dst-chaining: each $a \not\equiv 0$ has an inverse modulo $p$.
