---
title: Abstract data types
---

A program that keeps a set of names must look up a name, add one and remove one. It does not need to know how the set is stored. This section separates the two questions: what the operations do, and how a structure in memory does them at a given cost.

## Interfaces and their costs

::: definition def:dst-dictionary (Abstract data type and dictionary)
An **abstract data type** is a set of states together with a list of operations. Each operation is given by its result and its effect on the state, and not by a method. A **dictionary** has as its states the finite sets $S$ of pairs $(k, v)$ of a key and a value, with at most one pair for each key. Its operations are:

- Search($k$): return $v$ if $(k, v) \in S$, and "absent" if $S$ has no pair with the key $k$;
- Insert($k, v$): remove the pair with the key $k$, if there is one, and add $(k, v)$ to $S$;
- Delete($k$): remove the pair with the key $k$, if there is one.

If the keys come from a totally ordered set, an ordered dictionary has the operations Min, Max, Successor($k$) and Predecessor($k$) too.
:::

::: lean def:dst-dictionary
:::

A data structure implements an abstract data type: it stores the state in the memory of the word RAM (@def:amz-word-ram) and gives a method for each operation. Two structures for the same type can have different costs. We write $n$ for the number of keys stored.

Three simple types come first. A [stack]{.idx} has the operations Push and Pop, and Pop removes the item that was pushed last. A [queue]{.idx} has Enqueue and Dequeue, and Dequeue removes the item that was enqueued first. The dynamic array of @alg:amz-dynamic-array gives a stack with $O(1)$ amortized steps for each operation, and two stacks give a queue (@alg:amz-two-stack-queue). A [linked list]{.idx} stores each item in a block of memory together with the address of the next item. It inserts or removes an item next to a known item in $O(1)$ steps, but it reaches the $i$-th item only after $i$ steps. An array reaches the $i$-th item in one step, but an insertion in the middle moves up to $n$ items.

::: definition def:dst-priority-queue (Priority queue)
A **priority queue** stores a finite set of items, and each item $v$ has a key $\kappa(v)$ from a totally ordered set. Its operations are:

- Insert($v, k$): add the item $v$ with $\kappa(v) = k$;
- Min: return an item with the smallest key;
- ExtractMin: remove an item with the smallest key and return it;
- DecreaseKey($v, k$): for an item $v$ in the queue and $k \le \kappa(v)$, set $\kappa(v) = k$.

A meldable priority queue has the operation Union($Q_1, Q_2$) too, which returns one queue with the items of both.
:::

::: lean def:dst-priority-queue
:::

DecreaseKey names the item $v$, not its key. So the structure must find $v$ without a search by key, through a pointer or an index that it keeps for each item. A dictionary can find the smallest key too, but a priority queue needs less than a dictionary and can be faster.

## The table of costs

The table below gives the worst-case cost of each operation for the structures of this chapter. A sorted array searches by binary search, and a heap is the binary heap of Chapter 2. The hash table has expected costs, over the random choice of its hash function. Its costs for Insert are amortized too, since the table grows by doubling.

| Structure | Search | Insert | Delete | Min | Section |
| --- | --- | --- | --- | --- | --- |
| unsorted array | $O(n)$ | $O(1)$ | $O(n)$ | $O(n)$ | |
| sorted array | $O(\log n)$ | $O(n)$ | $O(n)$ | $O(1)$ | |
| binary heap | $O(n)$ | $O(\log n)$ | $O(\log n)$ | $O(1)$ | @sec:dst-priority-queues |
| search tree of height $h$ | $O(h)$ | $O(h)$ | $O(h)$ | $O(h)$ | @sec:dst-bst |
| AVL or red-black tree | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | @sec:dst-avl, @sec:dst-red-black |
| hash table | $O(1)$ | $O(1)$ | $O(1)$ | $O(n)$ | @sec:dst-chaining, @sec:dst-open-addressing |

No structure is best in every column. A hash table is the fastest dictionary, but it keeps no order, so Min and Successor cost $O(n)$ steps. A balanced tree gives all the operations of the ordered dictionary in $O(\log n)$ steps. A heap finds the minimum in one step and has DecreaseKey in $O(\log n)$ steps, but it cannot search. The operations that a program uses decide which structure to take.

::: pitfall pit:dst-change-key (A stored key must not change)
Each structure in this chapter places a pair by its key: a search tree by the order of the keys, a hash table by the hash value. If a program changes the key of a stored pair in place, the pair is now in a wrong place. A search for the new key fails, and a search for the old key fails too. To change a key, delete the pair and insert it again with the new key. A priority queue is different: DecreaseKey is an operation of its own, and it moves the item.
:::

::: check chk:dst-adt
1. A program inserts $n$ keys and then asks $n$ times for the smallest key that it has not yet removed. Which row of the table is best, and what is the total cost?
2. Why does an unsorted array insert in $O(1)$ steps, while Delete costs $O(n)$?
3. A dictionary holds $\{(3, a), (5, b)\}$. Give the state after Insert($3, c$), Delete($4$) and Insert($4, d$).
:::
