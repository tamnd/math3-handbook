---
title: Priority queues
---

The binary heap of Chapter 2 is a max-heap of keys. For a priority queue we turn the order round and add the operation DecreaseKey. Then the heap gives each operation of @def:dst-priority-queue in $O(\log n)$ steps. Binomial heaps add Union, and Fibonacci heaps make DecreaseKey cheaper still.

## Binary heaps with DecreaseKey

Let the items be the numbers $0, \dots, N - 1$. A min-heap keeps them in an array $h_0, \dots, h_{n-1}$ as in @def:srt-heap, with the order reversed: the key of each item is at most the keys of its children, so $h_0$ has the smallest key. To find an item, the heap keeps a second array: $\mathrm{pos}(v)$ is the place $i$ with $h_i = v$. Each move of an item in the heap updates $\mathrm{pos}$ too.

::: algorithm alg:dst-decrease-key (DecreaseKey in a binary min-heap)
Input: an item $v$ in the heap and a key $k \le \kappa(v)$.

1. set $\kappa(v) = k$ and $i = \mathrm{pos}(v)$
2. while $i > 0$ and $\kappa(h_p) > k$, where $p = \lfloor (i - 1)/2 \rfloor$:
3. $\quad$ set $h_i = h_p$ and $\mathrm{pos}(h_i) = i$, and then $i = p$
4. set $h_i = v$ and $\mathrm{pos}(v) = i$
:::

The loop moves $v$ up past each parent with a larger key. It does not write $v$ at each level. It moves the parent down into the free place and writes $v$ once at the end. Insert($v, k$) puts $v$ at the place $n$ with the key $\infty$ and calls DecreaseKey($v, k$). ExtractMin moves $h_{n-1}$ to the root and calls the sift-down of @alg:srt-sift-down with the order reversed, which updates $\mathrm{pos}$ at each exchange.

```go file=examples/D12/dict/heap.go region=decrease-key
func (q *Heap) DecreaseKey(v, k int) {
    q.key[v] = k
    i := q.pos[v]
    for i > 0 {
        p := (i - 1) / 2
        q.Comparisons++
        if q.key[q.h[p]] <= k {
            break
        }
        q.h[i] = q.h[p] // move the parent down
        q.pos[q.h[i]] = i
        i = p
    }
    q.h[i] = v
    q.pos[v] = i
}
```

::: proposition prop:dst-heap-ops (Costs of a binary min-heap) {lean="none: this library has not stated the operations of a binary heap as programs with a count of their steps"}
A binary min-heap of $n$ items does Min in $O(1)$ steps, Insert and DecreaseKey with at most $\lfloor \log_2 n \rfloor$ comparisons of keys, and ExtractMin with at most $2 \lfloor \log_2 n \rfloor$ comparisons. Each operation keeps the heap order and the array $\mathrm{pos}$ correct.
:::

::: proof
Read the loop of @alg:dst-decrease-key as if $v$ were at the place $i$. The invariant has two parts. Every pair of a parent and a child is in order, except possibly the pair of $i$ and its parent $p$. If $i > 0$, then $\kappa(h_p)$ is at most the keys of the children of $i$. At the start the first part holds, since a lower key at $v$ is still at most the keys of its children. The second part holds, since $h_p$ was at most the old key of $v$, which was at most the keys of its children.

Suppose that line 3 runs, so $\kappa(h_p) > k$. The item $h_p$ moves down to $i$, and it is in order with the children of $i$ by the second part. The key $k$ is now at $p$ and is less than $\kappa(h_p)$. So $p$ is in order with both its children, since the other child of $p$ has a key at least $\kappa(h_p)$. The parent of $p$ was at most the old $h_p$ and at most the other child of $p$, so the second part holds at the new place. When the loop stops, $i = 0$ or the parent of $i$ is at most $k$, and the heap is in order. Each pass moves up one level, and the heap has height $\lfloor \log_2 n \rfloor$, so there are at most $\lfloor \log_2 n \rfloor$ comparisons. Insert does one DecreaseKey. ExtractMin does one sift-down from the root, with at most 2 comparisons on each level, as in @thm:srt-heapsort.
:::

The test of `examples/D12/dict` runs 200000 random operations on a heap and on a Go map side by side. After each operation it checks the heap order, the array `pos` and the bound of @prop:dst-heap-ops.

## Dijkstra's algorithm with a heap

Dijkstra's algorithm (@alg:dijkstra) finds the shortest paths from a vertex $s$ in a graph with $n$ vertices, $m$ edges and weights $w(e) \ge 0$. Line 3 picks the vertex $u$ outside $F$ with the smallest $D(u)$, and line 5 lowers $D(v)$. With a min-heap that holds the vertices $v \notin F$ with $D(v) < \infty$, keyed by $D(v)$, line 3 is one ExtractMin. Line 5 is one Insert, if $D(v)$ was $\infty$, or one DecreaseKey. Each vertex is extracted at most once, and each edge is relaxed at most twice, once from each end. So the algorithm makes at most $n$ calls of ExtractMin and $2m$ calls of the other two operations, each in $O(\log n)$ steps. With lists of the edges at each vertex, Dijkstra's algorithm runs in $O((n + m) \log n)$ steps, and in $O(m \log n)$ steps when every vertex can be reached from $s$. The scan of all vertices in line 3 costs $O(n)$ steps instead, and $O(n^2)$ in total. The heap is faster when $m$ is much less than $n^2 / \log n$. The Go function `Dijkstra` follows this plan, and its test compares the distances with those of the slow method of Bellman and Ford on random graphs.

A $d$-ary heap gives each node $d$ children, the places $di + 1, \dots, di + d$. Its height is about $\log_d n$. DecreaseKey costs $O(\log_d n)$ steps and ExtractMin $O(d \log_d n)$, since a sift-down compares $d$ children on each level. Dijkstra's algorithm makes many more calls of DecreaseKey than of ExtractMin when $m$ is much larger than $n$, and then a large $d$ pays (@exr:dst-d-ary).

## Binomial heaps

A binary heap cannot merge two heaps faster than by building a new heap of all the keys, in $O(n)$ steps. Binomial heaps, due to Vuillemin [@vuillemin1978], do it in $O(\log n)$ steps. The [binomial tree]{.idx} $B_0$ is one node. For $k \ge 1$, the tree $B_k$ is two copies of $B_{k-1}$, where the root of one copy becomes the leftmost child of the root of the other. By induction on $k$, the tree $B_k$ has $2^k$ nodes and height $k$, and its root has $k$ children, the roots of copies of $B_{k-1}, B_{k-2}, \dots, B_0$.

A **binomial heap** of $n$ keys is a list of binomial trees, at most one $B_k$ for each $k$, with a key at each node. In each tree, each key is at most the keys of its children. The tree $B_k$ appears exactly when the bit of weight $2^k$ of $n$ is 1. So a binomial heap of $n \ge 1$ keys has at most $\lfloor \log_2 n \rfloor + 1$ trees, and its smallest key is one of their roots.

Two heap-ordered copies of $B_k$ are linked into one $B_{k+1}$ with one comparison: the root with the larger key becomes the leftmost child of the other root. The union of two binomial heaps goes through the orders $k = 0, 1, 2, \dots$ as in the addition of two numbers in base 2. At order $k$ there are zero to three trees: one from each heap and a carry from order $k - 1$. If there are two or three trees, two of them are linked into a carry for order $k + 1$, and the remaining tree, if any, stays at order $k$.

::: proposition prop:dst-binomial-union (Union of binomial heaps) {lean="none: this library has no binomial heaps yet"}
The union of two binomial heaps with $n_1$ and $n_2$ keys gives a binomial heap of $n_1 + n_2$ keys in $O(\log(n_1 + n_2))$ steps. So a binomial heap does Insert, Min and ExtractMin in $O(\log n)$ steps.
:::

::: proof
A link keeps the heap order, since the larger root goes below the smaller one, and it makes a $B_{k+1}$ from two copies of $B_k$. At the end there is at most one tree of each order, and the numbers of nodes add to $n_1 + n_2$. Each order costs $O(1)$ steps, and the largest order is at most $\log_2(n_1 + n_2)$. Insert is the union with a heap of one key. Min scans the at most $\lfloor \log_2 n \rfloor + 1$ roots. ExtractMin removes the root with the smallest key from its tree $B_k$. The children of that root are the roots of $B_{k-1}, \dots, B_0$, which form a binomial heap. Their union with the rest of the heap costs $O(\log n)$ steps.
:::

@fig:dst-binomial-heap shows a union. The heap $H_1$ has $7$ keys and the trees $B_2, B_1, B_0$, and $H_2$ has $6$ keys and the trees $B_2, B_1$. At order 0 the tree 41 stays. At order 1 the trees with the roots 28 and 8 are linked into a $B_2$ with the root 8, a carry. At order 2 there are three trees. The carry stays, and the trees with the roots 7 and 3 are linked into a $B_3$ with the root 3. The result has $13 = 1101_2$ keys and the trees $B_3, B_2, B_0$.

::: figure fig:dst-binomial-heap {fig=d12-dst-binomial-heap width=0.9}
The union of two binomial heaps. Above, $H_1$ with the keys 12, 7, 25, 15, 28, 33, 41 and the trees $B_2, B_1, B_0$, and $H_2$ with the keys 18, 3, 37, 10, 8, 29 and the trees $B_2, B_1$. Below, their union with 13 keys and the trees $B_3, B_2, B_0$. The roots are shaded, and the smallest key 3 is at a root.
:::

DecreaseKey in a binomial heap moves the key up its tree, as in @alg:dst-decrease-key, in $O(\log n)$ steps. Fredman and Tarjan made it cheaper with the [Fibonacci heap]{.idx} [@fredman1987]. It does Insert, Min, Union and DecreaseKey in $O(1)$ amortized steps, and ExtractMin in $O(\log n)$ amortized steps. Its analysis uses the potential method of @thm:amz-potential-method, and the Fibonacci numbers bound the sizes of its trees. With a Fibonacci heap, Dijkstra's algorithm makes $n$ calls of ExtractMin and at most $2m$ cheap calls, and so it runs in $O(m + n \log n)$ steps [@fredman1987].

::: check chk:dst-priority-queues
1. A min-heap holds the keys $2, 5, 3, 9, 6, 4, 8$ in this order. Lower the key 6 to 1 with @alg:dst-decrease-key. Give the array and the number of comparisons.
2. How many trees has a binomial heap of 100 keys, and of which orders?
3. Dijkstra's algorithm runs with a binary heap on a graph with $n = 1000$ vertices and $m = 5000$ edges. Bound the number of calls of each heap operation.
:::
