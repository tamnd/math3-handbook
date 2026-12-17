---
title: How to measure cost
---

An algorithm is a finite list of instructions that turns an input into an output. Chapters 10 to 13 gave several: breadth-first search, Kruskal's algorithm, the greedy coloring. To compare two algorithms for one task, we need a measure of their cost that does not depend on the computer or on the programming language. This section sets up such a measure.

## Steps

We count steps on a simple model of a computer. The machine has a memory of numbered cells, and each cell holds one integer of moderate size. One *step* is an arithmetic operation (addition, subtraction, multiplication or division) on two integers in cells, a comparison of two such integers, the reading or writing of one cell, or a jump to another instruction. A real computer does each of these operations in at most a fixed time, a few nanoseconds today. So the time of a program is at most a constant times its number of steps, and the constant depends on the machine but not on the input.

We also do not count the steps exactly. A line of a program such as `a[j] = a[j-1]` takes a few steps, and the exact number depends on the translation into machine instructions. We count one unit for each pass through such a line, or we count only one kind of operation, such as the comparisons between elements of the input. Section 2 makes precise why such counts lose only a constant factor.

The cost depends on the input. Larger inputs cost more, so we measure the cost as a function of a size $n$ of the input: the length of a list, or the numbers of vertices and edges of a graph. Inputs of one size can still cost different amounts, and we take the worst one.

::: definition def:running-time (Running time)
Let $A$ be an algorithm, and let each input of $A$ have a size, a natural number. The **running time** of $A$ is the function $T_A$ with
$$ T_A(n) = \max \{ \text{number of steps of } A \text{ on } x : x \text{ an input of size } n \} . $$
:::

This is the running time in the worst case. The worst case is a guarantee: no input of size $n$ costs more. The cost in the best case uses the minimum instead, and it is rarely useful. The cost on average needs a probability on the inputs of size $n$, and it is the expectation of the number of steps, as in Chapter 15. Section 4 computes such an average for insertion sort.

::: example ex:asy-linear-search (Linear search)
To find a number $x$ in a list $a_0, a_1, \dots, a_{n-1}$, compare $x$ with $a_0$, then with $a_1$, and so on, until you find $x$ or reach the end. If $x$ is not in the list, this takes $n$ comparisons, so the worst case is $n$ comparisons. If $x$ is in the list at a position $i$ chosen uniformly at random, the number of comparisons is $i + 1$, with the expectation
$$ \frac{1}{n} \sum_{i=0}^{n-1} (i + 1) = \frac{n + 1}{2} . $$
:::

::: example ex:asy-bfs-cost (Breadth-first search)
Breadth-first search (@alg:bfs) on a graph with $n$ vertices and $m$ edges, stored as adjacency lists, puts each vertex in the queue at most once and takes it out at most once. When it takes out a vertex $u$, it reads the list of the neighbours of $u$, which has $\deg(u)$ entries. So the number of passes through the inner loop is at most $\sum_u \deg(u) = 2m$, by the handshake lemma (@thm:handshake). Each pass and each vertex take a bounded number of steps, so the running time is at most $c (n + m)$ for a constant $c$.
:::

## Binary search

If the list is sorted, we can do much better than linear search. Compare $x$ with the middle element. If $x$ is larger, then $x$ can only lie in the right half, and otherwise only in the left half. One comparison halves the part of the list that is left to search.

::: algorithm alg:binary-search (Binary search)
Input: numbers $a_0 \le a_1 \le \dots \le a_{n-1}$ and a number $x$.

1. set $\mathit{lo} = 0$ and $\mathit{hi} = n$
2. while $\mathit{lo} < \mathit{hi}$:
3. $\quad$ set $\mathit{mid} = \mathit{lo} + \lfloor (\mathit{hi} - \mathit{lo})/2 \rfloor$
4. $\quad$ if $a_{\mathit{mid}} = x$: return $\mathit{mid}$
5. $\quad$ if $a_{\mathit{mid}} < x$: set $\mathit{lo} = \mathit{mid} + 1$; else set $\mathit{hi} = \mathit{mid}$
6. return "not found"
:::

The positions $i$ with $\mathit{lo} \le i < \mathit{hi}$ form the interval that is left to search. @fig:binary-search shows a search in a list of 16 numbers. The function `Search` of `examples/D1/binsearch` does the same steps and counts the rounds:

```go file=examples/D1/binsearch/binsearch.go region=search
lo, hi := 0, len(a) // invariant: if x is in a, then x is in a[lo:hi]
for lo < hi {
    rounds++
    mid := lo + (hi-lo)/2
    switch {
    case a[mid] == x:
        return mid, rounds
    case a[mid] < x:
        lo = mid + 1 // x is not in a[lo:mid+1]
    default:
        hi = mid // x is not in a[mid:hi]
    }
}
```

::: figure fig:binary-search {fig=d1-binary-search width=1.0}
Binary search for $x = 37$ in a sorted list of 16 numbers. Each row shows the interval from $\mathit{lo}$ to $\mathit{hi} - 1$ that is left to search, and the ring marks the middle element. The search compares $x$ with 29, 50, 41 and 37, and finds $x$ in the fourth round. Each round at least halves the interval.
:::

Why is binary search correct? The comments in the code state a property that the loop keeps. Such a property is the main tool to prove that a loop does what it should.

::: definition def:loop-invariant (Loop invariant)
A **loop invariant** of a loop is a statement about the variables of the algorithm with two properties. It holds when the loop starts. If it holds before a pass through the loop, then it holds after the pass.
:::

By induction on the number of passes, a loop invariant holds after every pass, and so it holds when the loop stops. To prove a loop correct, we choose an invariant that, together with the condition that stops the loop, gives the result we want.

::: proposition prop:asy-binary-search (Binary search is correct and fast)
On a sorted list of length $n \ge 1$, binary search returns a position of $x$ if $x$ is in the list, and "not found" otherwise. It makes at most $\lfloor \log_2 n \rfloor + 1$ rounds.
:::

::: proof
The invariant is: if $x$ is in the list, then $x = a_i$ for some $i$ with $\mathit{lo} \le i < \mathit{hi}$. It holds at the start, with $\mathit{lo} = 0$ and $\mathit{hi} = n$. Suppose it holds before a round that does not return. If $a_{\mathit{mid}} < x$, then $a_i \le a_{\mathit{mid}} < x$ for all $i \le \mathit{mid}$, since the list is sorted. So $x$ is not at a position up to $\mathit{mid}$, and the new interval from $\mathit{mid} + 1$ to $\mathit{hi}$ still contains every position of $x$. If $a_{\mathit{mid}} > x$, then in the same way $x$ is not at any position from $\mathit{mid}$ on, and setting $\mathit{hi} = \mathit{mid}$ keeps the invariant.

The algorithm returns $\mathit{mid}$ only when $a_{\mathit{mid}} = x$, so a returned position is correct. If the loop stops, then $\mathit{lo} \ge \mathit{hi}$, no position $i$ satisfies $\mathit{lo} \le i < \mathit{hi}$, and the invariant says that $x$ is not in the list.

Now we count rounds. Let $L = \mathit{hi} - \mathit{lo}$ be the length of the interval before a round, and let $h = \lfloor L/2 \rfloor$, so that $\mathit{mid} = \mathit{lo} + h$. The left part has the length $h$, and the right part has the length $L - h - 1 \le h$. So after the round the length is at most $\lfloor L/2 \rfloor$. After $k$ rounds the length is at most $\lfloor n / 2^k \rfloor$, since $\lfloor \lfloor m/2 \rfloor / 2 \rfloor = \lfloor m/4 \rfloor$ and so on. Let $k = \lfloor \log_2 n \rfloor + 1$. Then $2^k > n$, so after $k$ rounds the length is 0, and the loop stops if it has not returned before.
:::

::: lean prop:asy-binary-search
:::

For a sorted list of a million names, binary search needs at most $\lfloor \log_2 10^6 \rfloor + 1 = 20$ comparisons, and linear search may need a million. In @exr:asy-binary-cost you show that some searches need all $\lfloor \log_2 n \rfloor + 1$ rounds.

::: pitfall pit:asy-mid-overflow (Computing the middle)
Line 3 computes $\mathit{lo} + \lfloor (\mathit{hi} - \mathit{lo})/2 \rfloor$ and not $\lfloor (\mathit{lo} + \mathit{hi})/2 \rfloor$. In mathematics the two are equal. In a program with integers of a fixed size, the sum $\mathit{lo} + \mathit{hi}$ can exceed the largest integer for long lists, while $\mathit{hi} - \mathit{lo}$ cannot. This error stayed in widely used libraries for many years.
:::

## Steps and seconds

A count of steps predicts how the time grows, but not the time itself. The constant factor between steps and seconds depends on the machine, on the compiler and on the memory. Section 4 measures the running times of two Go programs and compares the measurements with the counts. For large inputs the growth of the count decides which algorithm is faster, and Sections 2 and 3 give the tools to compare growth.

::: check chk:asy-cost
1. How many comparisons does linear search make in the best case? In the worst case when $x$ is in the list?
2. Run binary search for $x = 40$ on the list of @fig:binary-search. Which elements does it compare with $x$, and what does it return?
3. In the proof of @prop:asy-binary-search, why is the right part of the interval never longer than the left part?
:::
