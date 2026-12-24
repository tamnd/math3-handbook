---
title: Heaps and heapsort
---

Selection sort finds the largest key, puts it at the end, and repeats on the rest. Each search for the largest key costs at most $n - 1$ comparisons, so the method makes $\Theta(n^2)$ comparisons. Heapsort repeats the same steps, but it keeps the keys in a tree in which the largest key sits at the root. Then each step costs only $O(\log n)$ comparisons. The tree needs no pointers: it is stored in the array itself.

## The heap

Number the positions of a [[rooted-tree|rooted tree]] in which each node has at most two children, level by level and from left to right, starting with 0 at the root. If the levels are full except the last, and the last level is filled from the left, then the children of position $i$ are the positions $2i + 1$ and $2i + 2$. So an array $a_0, \dots, a_{n-1}$ is such a tree: the parent of $i \ge 1$ is $\lfloor (i - 1)/2 \rfloor$, and $i$ has a child exactly when $2i + 1 < n$.

::: definition def:srt-heap (Binary heap)
A **binary heap** is an array $a_0, \dots, a_{n-1}$ of keys, seen as the tree above, in which every key is at least as large as the keys of its children:
$$
a_{\lfloor (i-1)/2 \rfloor} \ge a_i \quad \text{for } 1 \le i < n .
$$
The [height of a node]{.idx} is the number of edges on the longest path from it down to a leaf, and the height of the heap is the height of its root.
:::

::: lean def:srt-heap
:::

This is a max-heap. A min-heap has the opposite order, and everything below holds for it with the order reversed. @fig:srt-heap shows a heap of ten keys as a tree and as an array. Along each path from the root down, the keys decrease or stay equal, so the root $a_0$ holds the largest key. Apart from this, the order is loose: 90 is in position 2 and 85 in position 6, while 80 is in position 1.

::: figure fig:srt-heap {fig=d12-srt-heap width=0.8}
A binary heap of ten keys. In the tree each key is at least as large as its children, and the small number under a node is its index in the array below. The node of index 1, the key 80, has its children in the positions $2 \cdot 1 + 1 = 3$ and $2 \cdot 1 + 2 = 4$, the keys 40 and 75.
:::

The left child of $i$ is $2i + 1 = 2(i + 1) - 1$, and by induction the leftmost descendant $h$ levels below $i$ is $2^h(i + 1) - 1$. The last level of the tree is filled from the left, so $i$ has a descendant $h$ levels down exactly when $2^h(i + 1) \le n$. So the height of node $i$ is the largest $h$ with $2^h(i + 1) \le n$, and the heap has height $\lfloor \log_2 n \rfloor$.

## Sift-down

Suppose that the two subtrees below a node $i$ are heaps but the key $a_i$ may be too small. Sift-down repairs this: it exchanges $a_i$ with its larger child until the key is at least as large as its children, or it reaches a leaf.

::: algorithm alg:srt-sift-down (Sift-down)
1. given a heap size $m \le n$ and a position $i < m$ whose children are roots of heaps in $a_0, \dots, a_{m-1}$
2. loop
3. | let $b = i$
4. | if $2i + 1 < m$ and $a_{2i+1} > a_b$, let $b = 2i + 1$
5. | if $2i + 2 < m$ and $a_{2i+2} > a_b$, let $b = 2i + 2$
6. | if $b = i$, stop
7. | exchange $a_i$ and $a_b$, and let $i = b$
:::

Call $i_0$ the position where the call starts. The [[loop-invariant|loop invariant]] has two parts. Every node of the subtree of $i_0$ other than the current $i$ is at least as large as its children. If $i \ne i_0$, the parent $p$ of $i$ is at least as large as the children of $i$. At the start the first part holds because the subtrees of the children are heaps, and the second part is empty.

Suppose that line 7 exchanges $a_i$ with the larger child $a_b$. The new key at $i$ is the old $a_b$, which is larger than the old $a_i$ and at least as large as the other child, so $i$ is now in order. Its parent $p$ is still in order, since by the second part $a_p$ is at least as large as the old $a_b$. The old $a_i$ moves to $b$, where it may be too small. But its new parent $i$ holds the old $a_b$, which is at least as large as the children of $b$, because the subtree of $b$ was a heap. So both parts hold again with $b$ as the new $i$. When the loop stops at line 6, $a_i$ is at least as large as its children, and the subtree of $i_0$ is a heap. Each pass moves $i$ one level down, so the loop stops, and it makes at most 2 comparisons on each level. A call at a node of height $h$ makes at most $2h$ comparisons.

The Go function `SiftDown` of `examples/D12/sorting` follows the algorithm and returns the number of comparisons:

```go file=examples/D12/sorting/sorting.go region=sift-down
func SiftDown(a []int, i, n int) int {
    c := 0
    for {
        l, r, big := 2*i+1, 2*i+2, i
        if l < n {
            c++
            if a[l] > a[big] {
                big = l
            }
        }
        if r < n {
            c++
            if a[r] > a[big] {
                big = r
            }
        }
        if big == i {
            return c
        }
        a[i], a[big] = a[big], a[i]
        i = big
    }
}
```

## Building a heap

A leaf is a heap by itself, and the positions $\lfloor n/2 \rfloor, \dots, n - 1$ are leaves, since $2i + 1 \ge n$ there. Sift-down at the positions $\lfloor n/2 \rfloor - 1, \dots, 1, 0$, in this order, turns any array into a heap. Before the call at $i$, the subtrees of all positions larger than $i$ are heaps, and these include the children of $i$. After the call at 0 the whole array is a heap. This bottom-up method is due to Floyd [@floyd1964], and it is faster than $n$ insertions into a growing heap.

::: proposition prop:srt-build-heap (Building a heap in linear time) {lean="none: this library has heaps as a property of an array, but not the program that builds a heap with a count of its comparisons"}
The bottom-up construction turns an array of $n$ keys into a binary heap with at most $2(n - 1)$ comparisons.
:::

::: proof
By the bound above, the cost is at most $2 \sum_i h(i)$, where $h(i)$ is the height of node $i$. We count the nodes by height. Node $i$ has height at least $h$ exactly when $2^h(i + 1) \le n$, that is, when $i \le \lfloor n/2^h \rfloor - 1$. So exactly $\lfloor n/2^h \rfloor$ nodes have height at least $h$. A node of height $h$ is counted once for each of $1, \dots, h$, so
$$
\sum_{i=0}^{n-1} h(i) = \sum_{h \ge 1} \left\lfloor \frac{n}{2^h} \right\rfloor < n \left( \frac12 + \frac14 + \frac18 + \cdots \right) = n .
$$
The left side is an integer less than $n$, so it is at most $n - 1$, and the cost is at most $2(n - 1)$.
:::

The proof says that most nodes are low in the tree. About $n/2$ nodes are leaves, about $n/4$ have height 1, and in general about $n/2^{h+1}$ have height $h$. A sift-down from height $h$ costs $O(h)$, so the total is about $\sum_h h \cdot n/2^{h+1} = \frac{n}{2} \sum_h h/2^h = n$, by the sum $\sum_{h \ge 1} h/2^h = 2$. @fig:srt-build-heap shows the count for $n = 20$. Top-down construction by $n$ insertions costs $\Theta(n \log n)$ in the worst case, because most nodes are then far from the root, where each insertion starts.

::: figure fig:srt-build-heap {fig=d12-srt-build-heap width=1.0}
A heap of $n = 20$ nodes, each node marked with its height. Ten nodes are leaves, five have height 1, three height 2, one height 3, and the root has height 4. The heights add up to 18. The table bounds the comparisons of the bottom-up construction by $2h$ for each node, 36 in total, which is at most $2(n - 1) = 38$.
:::

## Heapsort

Once the array is a heap, the largest key is $a_0$. Exchange it with the last key $a_{n-1}$, which is its place in the sorted output. The array $a_0, \dots, a_{n-2}$ is now a heap except at the root, and one sift-down repairs it.

::: algorithm alg:srt-heapsort (Heapsort)
1. for $i = \lfloor n/2 \rfloor - 1$ down to 0, sift down $i$ in the heap of size $n$
2. for $m = n - 1$ down to 1
3. | exchange $a_0$ and $a_m$
4. | sift down 0 in the heap of size $m$
:::

```go file=examples/D12/sorting/sorting.go region=heapsort
func BuildHeap(a []int) int {
    c := 0
    for i := len(a)/2 - 1; i >= 0; i-- {
        c += SiftDown(a, i, len(a))
    }
    return c
}

// Heapsort sorts a in place: it builds a heap, then moves the maximum
// to the end of the heap and shrinks the heap by one, n - 1 times.
func Heapsort(a []int) int {
    c := BuildHeap(a)
    for n := len(a) - 1; n > 0; n-- {
        a[0], a[n] = a[n], a[0]
        c += SiftDown(a, 0, n)
    }
    return c
}
```

::: theorem thm:srt-heapsort (Heapsort) {lean="none: this library has not stated heapsort as a program with a count of its comparisons"}
Heapsort sorts $n$ keys in place with at most $2(n - 1)(\lfloor \log_2 n \rfloor + 1)$ comparisons. So it runs in $O(n \log n)$ steps in the worst case.
:::

::: proof
After line 1 the array is a heap, by @prop:srt-build-heap and the discussion before it. The invariant of the loop of line 2 is: $a_{m+1}, \dots, a_{n-1}$ hold the $n - 1 - m$ largest keys in sorted order, and $a_0, \dots, a_m$ is a heap of the other keys. It holds before the first pass, with $m = n - 1$. In a pass, $a_0$ is the largest of the keys $a_0, \dots, a_m$, so line 3 puts the next largest key in place $m$. The children of the root are still roots of heaps in $a_0, \dots, a_{m-1}$, so line 4 makes $a_0, \dots, a_{m-1}$ a heap. When the loop ends with $m = 0$, the array is sorted.

Line 1 makes at most $2(n - 1)$ comparisons. Each of the $n - 1$ calls of line 4 starts at the root of a heap with $m < n$ keys, whose height is $\lfloor \log_2 m \rfloor \le \lfloor \log_2 n \rfloor$, so it makes at most $2 \lfloor \log_2 n \rfloor$ comparisons. The total is at most $2(n - 1) + 2(n - 1)\lfloor \log_2 n \rfloor$. The method uses the array and a constant number of extra words, so it is in place.
:::

In @fig:srt-opening heapsort makes about $1.7 \, n \log_2 n$ comparisons at $n = 2000$, close to the bound $2 n \log_2 n$. A sift-down from the root usually goes all the way down, because the key that line 3 brings up from the end of the array is small. Heapsort is not stable. Two equal keys $1$ and $1'$ in the order $1, 1'$ form a heap, and line 3 exchanges them, so the output is $1', 1$.

The words **heapsort** and binary heap come from Williams [@williams1964], who used the heap for a second purpose too. A heap supports two operations in $O(\log n)$ steps. To insert a key, add it at the end and move it up while it is larger than its parent. To remove the largest key, use lines 3 and 4. A structure with these operations is a [priority queue]{.idx}. Chapter 4 extends the heap with an operation that lowers a key, which Dijkstra's algorithm needs.

::: check chk:srt-heapsort
1. Is the array $9, 7, 8, 3, 7, 8, 1, 2$ a heap? If not, which positions break the rule?
2. Build a heap from $2, 9, 4, 7, 5, 8$ by the bottom-up method. Count the comparisons.
3. Where can the smallest key of a heap of $n$ distinct keys be?
:::
