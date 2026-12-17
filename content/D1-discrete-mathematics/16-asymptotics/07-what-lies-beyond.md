---
title: What lies beyond
---

Merge sort makes $O(n \log n)$ comparisons. Can a cleverer method do better? To answer such a question, we must speak about all algorithms at once, also those that nobody has found yet. For sorting by comparisons this is possible, and the answer is no. For many other problems the question is open, and this section ends with the most famous of these questions.

## Decision trees

An algorithm that sorts by comparisons learns about its input only through the answers to questions "is $a_i \le a_j$?". The next question can depend on the earlier answers. So the algorithm, on inputs of a fixed length $n$, is described by a tree of questions.

::: definition def:asy-decision-tree (Decision tree)
A **decision tree** for sorting $n$ elements is a binary tree in which each vertex with children carries a question "$a_i \le a_j$?", with the left child for the answer yes and the right child for no. Each leaf carries a permutation of the positions $0, \dots, n - 1$, the order that the algorithm outputs.
:::

The run of the algorithm on an input is the path from the root to a leaf that the answers choose. The number of comparisons on this input is the length of the path. So the worst case number of comparisons is the height of the tree. @fig:decision-tree shows the tree of insertion sort for $n = 3$.

::: figure fig:decision-tree {fig=d1-decision-tree width=1.0}
The decision tree of insertion sort on three elements $a, b, c$. Each inner vertex compares two elements; the left branch is the answer yes. Each of the 6 leaves gives one order of the input. The height is 3, and $\lceil \log_2 6 \rceil = 3$, so no method sorts three elements with fewer comparisons in the worst case.
:::

::: theorem thm:comparison-lower-bound (Lower bound for sorting)
Each algorithm that sorts $n$ distinct numbers by comparisons makes at least $\lceil \log_2 n! \rceil$ comparisons on some input. So it needs $\Omega(n \log n)$ comparisons in the worst case.
:::

::: proof
Fix the algorithm and $n$, and look at its decision tree. Take the $n!$ inputs that are the orderings of $1, 2, \dots, n$. Two different orderings need different outputs, since the permutation that sorts one of them does not sort the other. So they end at different leaves, and the tree has at least $n!$ leaves.

A binary tree of height $h$ has at most $2^h$ leaves. This holds for $h = 0$, where the tree is a single leaf. A tree of height $h \ge 1$ has a root with at most two subtrees of height at most $h - 1$, and by induction each of them has at most $2^{h-1}$ leaves. So $2^h \ge n!$, which gives $h \ge \log_2 n!$, and $h \ge \lceil \log_2 n! \rceil$ since $h$ is an integer. By @eq:asy-log-factorial, $\log_2 n! \ge \frac{n}{2} \log_2 \frac{n}{2}$, which is $\Omega(n \log n)$.
:::

::: lean thm:comparison-lower-bound
:::

So merge sort is optimal up to a constant factor. For small $n$ the bound is close to exact. For $n = 4$ it gives $\lceil \log_2 24 \rceil = 5$, and merge sort makes at most 5 comparisons. For $n = 5$ it gives $\lceil \log_2 120 \rceil = 7$, and merge sort can make 8; a cleverer method of L. R. Ford and S. M. Johnson sorts five elements with 7 comparisons.

The bound also holds on average, over a uniformly random ordering of the input: the average depth of the leaves of a binary tree with $N$ leaves is at least $\log_2 N$ (@exr:asy-sorting-average). So quicksort, with its $2 n \ln n \approx 1.39 \, n \log_2 n$ comparisons on average, is within a factor of about 1.4 of the best possible average.

::: pitfall pit:asy-lower-bound-model (A lower bound holds in its model)
The theorem is about algorithms that use only comparisons. An algorithm that looks at the digits of the numbers is not bound by it. For example, to sort $n$ integers from the range $0, \dots, k - 1$, count how often each value occurs, and write each value as often as it occurs. This takes $O(n + k)$ steps, less than $n \log_2 n$ when $k$ is small.
:::

## Easy and hard problems

Most algorithms of this book run in a time that is a power of the size of the input: $O(n + m)$ for breadth-first search, $O(n \log n)$ for sorting, $O((n + m) \log n)$ for Dijkstra's algorithm. The same holds for the test whether a graph is bipartite (@thm:bipartite-odd-cycle), for the test whether a graph has an Eulerian trail (@thm:euler-trail), and for a largest matching of a bipartite graph (@alg:bipartite-matching). Other problems seem to resist such algorithms. Is there a coloring of a given graph with 3 colors? Does a graph have a Hamiltonian cycle (@def:hamiltonian-cycle)? For both problems, all known methods take a time that grows exponentially with the number of vertices in the worst case.

Complexity theory makes this difference precise. A decision problem asks a question with the answer yes or no about an input of size $n$.

- The class [P]{.idx} consists of the decision problems that some algorithm solves in $O(n^k)$ steps, for a fixed $k$.
- The class [NP]{.idx} consists of the decision problems for which each yes has a certificate, a piece of extra information of size $O(n^k)$ that lets an algorithm check the yes in $O(n^k)$ steps.

A coloring with 3 colors is a certificate for "this graph is 3-colorable": to check it, you look at each edge once. A Hamiltonian cycle is a certificate for "this graph has a Hamiltonian cycle". So both problems lie in NP. Every problem in P also lies in NP, since the algorithm can check a yes without any certificate.

In 1971 S. Cook proved that some problems in NP are the hardest ones [@cook1971]: if one of them lies in P, then every problem in NP does. Such problems are called [NP-complete]{.idx}. A year later R. Karp showed that 21 well-known problems are NP-complete [@karp1972], among them the 3-coloring of graphs and the Hamiltonian cycle. Thousands more are known today.

Whether P equals NP is open. Most researchers believe that P is not NP, so that no NP-complete problem has an algorithm that runs in polynomial time. The Clay Mathematics Institute offers a prize of one million dollars for a proof either way. C2 Algorithms treats these classes with precise models of computation, and it proves that problems are NP-complete.

::: check chk:asy-beyond
1. What is $\lceil \log_2 n! \rceil$ for $n = 6$? Does merge sort reach it?
2. Draw the decision tree of merge sort for $n = 3$. What is its height?
3. Is the problem "does this graph have a cycle?" in P? Is it in NP? Give a certificate.
:::
