---
title: Computing with matroids
---

A matroid on 30 elements can have more than a billion independent sets. So no program gets a matroid as a list. What does an algorithm need instead? In this chapter it needed only the answers to one question.

## One question is enough

```go file=examples/C7/matroid/matroid.go region=interface
// Matroid is a matroid on the elements 0, ..., Size()-1.
type Matroid interface {
    Size() int
    Independent(S []int) bool
}
```

A type with these two methods is a matroid for our program. The answers can come from a graph, from colors, from a matrix or from another algorithm. The function `Intersect` never looks inside. It is the same code for the bike lanes, for a bipartite graph and for the union of matroids. We must make sure that the answers belong to a matroid. If they do not, the result can be wrong, and the program does not notice it.

The time is measured by the number of questions. By @thm:mati-algorithm it is $O(r^2 \lvert E \rvert)$, and the rest of the work is small in comparison. We count what happens for random graphs. Each graph has $n$ vertices, and each edge gets one of $n - 1$ colors at random. The numbers in the table are means over 20 graphs, but the longest path is the maximum. We start with the empty set.

| $n$ | $\lvert E \rvert$ | Size of $I$ | Longest path | Questions |
| ---: | ---: | ---: | ---: | ---: |
| 10 | 20 | 8.25 | 5 | 307 |
| 20 | 40 | 17.20 | 9 | 1651 |
| 40 | 80 | 34.95 | 7 | 9755 |
| 20 | 80 | 18.65 | 5 | 2781 |
| 20 | 160 | 19.00 | 3 | 4531 |

For the last row the theorem allows $20 \cdot 21 \cdot 160 = 67200$ questions. The program asked about 4500, because most searches end after a few steps: many starts are ends. With more edges the paths get shorter. The hard searches are the last ones, where few free elements are left.

Faster algorithms use this. Cunningham bounded the total length of all shortest paths and handled paths of the same length together [@cunningham1986]. Later work showed that $O(\lvert E \rvert \, r \log r)$ questions are enough [@chakrabarty2019]. If $r$ is close to $\lvert E \rvert$, this is still more than $\lvert E \rvert^2$, and in 2021 an algorithm went below this border too [@blikstad2021].

## Union by intersection

The program for the matroid union follows the proof of @thm:mati-union. The type `Copies` has the element $in + e$ for the copy $i$ of $e$, where $n$ is the number of elements. It asks each matroid for its own part. All copies of $e$ get the same color, so at most one of them can be taken.

```go file=examples/C7/matroid/union.go region=union
n := m[0].Size()
class := make([]int, len(m)*n) // all copies of an element have the same class
for e := range class {
    class[e] = e % n
}
common, S, _ := Intersect(Copies{m}, Colors(class))
I = make([][]int, len(m))
for _, e := range common {
    I[e/n] = append(I[e/n], e%n)
}
for e := range n { // T has the elements with all copies in S
    all := true
    for i := range m {
        all = all && slices.Contains(S, i*n+e)
    }
    if all {
        T = append(T, e)
    }
}
```

For $K_4$ and two copies the result is two spanning trees. For the Petersen graph the program finds two forests with $9 + 6$ edges, as in @ex:mati-petersen. With $k = 2$ it also shows that two spanning trees are impossible. The set $T$ is then empty, and its classes are the ten single vertices.

## Three matroids are too many

::: proposition prop:mati-three (Three matroids) {lean="none: NP-completeness of concrete problems is not in Mathlib"}
The following problem is NP-complete. Given are the matroid of a graph and two partition matroids on the same set $E$, and a number $k$. Is there a set of $k$ elements that is independent in all three matroids?
:::

::: proof
The problem is in NP, because we can check a given set quickly. We reduce from the problem of a Hamiltonian path in an undirected graph $G$, which is NP-complete (@exr:ckl-ham-path). Let $G$ have $n$ vertices. Let $E$ contain two arcs for each edge $uv$ of $G$: from $u$ to $v$ and from $v$ to $u$. In the first matroid a set of arcs is independent if it has no cycle when we forget the directions. The two arcs of one edge are parallel elements there. In the second matroid at most one arc may leave each vertex. In the third matroid at most one arc may enter each vertex. Let $k = n - 1$.

A Hamiltonian path of $G$, with one of its two directions, gives $n - 1$ arcs that are independent in all three matroids. Conversely let $F$ be a common independent set with $n - 1$ arcs. By the first matroid $F$ is a spanning tree. By the other two each vertex has at most one arc in $F$ that leaves it and at most one that enters it. So each vertex has at most two neighbors in the tree. A tree in which each degree is at most 2 is a path. So $F$ is a Hamiltonian path of $G$.
:::

The new problem is still in the class of @def:gopt-problem, and we can use the bound of any two of the three matroids. A round trip through all vertices, without one of its arcs, is a common independent set of the three matroids in the proof. Take any two of them. If no cost is negative, the cost of a cheapest common independent set of $n - 1$ arcs is a lower bound for the travelling salesman problem. But an exact answer for all three in polynomial time would give P = NP.

The border also shows in the numbers. Let no weight be negative. If we always add a heaviest possible element, we get at least half of the optimum for two matroids (@exr:mati-greedy-half), and in the same way at least one third for three.

## Matroid parity

There is one more problem at the border. In a graph without loops, a matching is a set of edges, and each edge brings its two ends. In an intersection problem each element must be good twice. The [matroid parity problem]{.idx} contains both. Given are a matroid and a partition of its elements into pairs. Find as many pairs as possible such that the union of the pairs is independent.

For two matroids $M_1$ and $M_2$ on $E$, take two copies $e'$ and $e''$ of each element. Let a set be independent if its elements $e'$ are independent in $M_1$ and its elements $e''$ are independent in $M_2$. With the pairs $\{e', e''\}$ this is matroid intersection. For a matching in a graph, take the pairs $\{(e, u), (e, v)\}$ for each edge $e = uv$, and a partition matroid in which each vertex may occur once.

Lovász studied this problem in 1980 [@lovasz1980]. In general no algorithm solves it with polynomially many questions about independence. But if the matroid is given by vectors, he found a formula for the maximum and an algorithm in polynomial time. For the version with weights, again for vectors, Iwata and Kobayashi gave an algorithm in polynomial time much later [@iwatakobayashi2021]. The one question is too weak for many other tasks. Jensen and Korte showed for many properties of matroids that no algorithm decides them with polynomially many questions [@jensenkorte1982].

::: check chk:mati-computing
1. Write the method `Independent` for the uniform matroid $U_{k,n}$ in words. How many steps does one question need?
2. In the table, why can the size of $I$ never be larger than $n - 1$?
3. Why can we not use @alg:mati-intersection for the three matroids of @prop:mati-three by taking two of them and checking the third one at the end?
4. Which matroid and which pairs describe a largest matching in a triangle? What is the answer?
:::
