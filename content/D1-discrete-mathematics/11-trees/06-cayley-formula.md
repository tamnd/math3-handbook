---
title: Cayley's formula
---

How many trees have the vertex set $\{1, 2, \dots, n\}$? Two trees count as different when their edge sets differ, even if they are isomorphic. For $n = 4$ there are 16, shown in @fig:cayley-counts: 4 stars and 12 paths. The answer for every $n$ is $n^{n-2}$, and Prüfer found a short proof: a code that lists each tree as a word of length $n - 2$.

::: figure fig:cayley-counts {fig=d1-cayley-counts width=0.95}
The 16 trees on the vertex set $\{1, 2, 3, 4\}$. The first four are the stars, one for each centre. The other twelve are the paths: there are $4!$ orders of the vertices, and each path has two of them.
:::

## The code

::: definition def:pruefer-code (Prüfer code)
Let $T$ be a tree whose vertex set is a set of $n \ge 2$ numbers. The **Prüfer code** of $T$ is the list $(c_1, \dots, c_{n-2})$ made as follows. For $i = 1, \dots, n - 2$: let $\ell$ be the smallest leaf of the tree that is left, write its neighbour as $c_i$, and remove $\ell$.
:::

::: lean def:pruefer-code
:::

By @prop:tree-two-leaves and @prop:tree-remove-leaf, a leaf exists at each step and the rest is again a tree. After $n - 2$ steps two vertices and one edge are left. For $n = 2$ the code is empty. @fig:pruefer shows the steps for a tree with 8 vertices, with the code $(6, 4, 6, 8, 4, 8)$.

::: figure fig:pruefer {fig=d1-pruefer width=0.95}
The Prüfer code of a tree with 8 vertices. In each frame the smallest leaf is hollow and its edge is coloured. The step removes the leaf and writes its neighbour. Under each frame is the code so far. The edge $78$ is left at the end.
:::

::: proposition prop:tree-code-degree (Degrees in the code) {lean="none: needs an invariant of the Prüfer encoder `treePrueferCode` through each removal of a leaf; the proof is long"}
Each vertex $v$ of $T$ occurs exactly $\deg v - 1$ times in the Prüfer code of $T$. In particular, the leaves of $T$ are exactly the vertices that do not occur in the code.
:::

::: proof
A vertex $v$ is written each time a neighbour of $v$ is removed while $v$ stays. At the end, $v$ has either been removed itself, as a leaf with one neighbour left, or it is one of the last two vertices, again with one neighbour left. So $v$ has lost $\deg v - 1$ of its neighbours, and each loss wrote $v$ once.
:::

## Decoding

The proposition tells us how to go back. The first leaf removed is the smallest vertex that does not occur in the code, and its neighbour is $c_1$. After the removal, the rest of the code is the code of the smaller tree, and the same rule applies again.

::: algorithm alg:pruefer (From a code to a tree)
1. let $V$ be the set of $n$ numbers and $(c_1, \dots, c_{n-2})$ the code
2. for $i = 1, \dots, n - 2$:
3. $\quad$ let $\ell$ be the smallest element of $V$ that does not occur in $(c_i, \dots, c_{n-2})$
4. $\quad$ add the edge $\ell c_i$, and remove $\ell$ from $V$
5. add the edge between the two elements left in $V$
:::

::: lean alg:pruefer
:::

In @fig:pruefer the vertices that do not occur in $(6, 4, 6, 8, 4, 8)$ are 1, 2, 3, 5 and 7, so the first edge is $16$. Then 1 is gone, and the smallest vertex that does not occur in $(4, 6, 8, 4, 8)$ is 2, which gives the edge $24$. The function `Decode` of `examples/D1/pruefer` numbers the vertices from 0. It keeps for each vertex one more than the number of its places in the rest of the code. A vertex with the value 1 is then a leaf of the tree that is left:

```go file=examples/D1/pruefer/pruefer.go region=decode
deg := make([]int, n) // deg[v] = 1 + the number of times v occurs in the rest of the code
for v := range deg {
    deg[v] = 1
}
for _, v := range c {
    deg[v]++
}
var edges [][2]int
for _, v := range c {
    leaf := 0
    for deg[leaf] != 1 { // the smallest vertex that does not occur any more and is not used up
        leaf++
    }
    edges = append(edges, [2]int{leaf, v})
    deg[leaf]-- // the leaf is used up
    deg[v]--
}
u := -1
for w := range deg { // two vertices are left, and they form the last edge
    if deg[w] == 1 {
        if u < 0 {
            u = w
        } else {
            edges = append(edges, [2]int{u, w})
        }
    }
}
```

## The count

::: theorem thm:cayley-formula (Cayley's formula) {lean="none: Mathlib has no Cayley formula; the proof that the Prüfer code is a bijection onto the words of length n - 2 is long"}
For $n \ge 2$ there are exactly $n^{n-2}$ trees with the vertex set $\{1, 2, \dots, n\}$.
:::

::: proof
The code is a map from the trees on a set $V$ of $n$ numbers to the words of length $n - 2$ over $V$. There are $n^{n-2}$ words, so it suffices to show that the map is a bijection. We prove by induction on $n$ that each word is the code of exactly one tree. For $n = 2$ there is one tree and one word, the empty word.

Let $n \ge 3$ and let $c = (c_1, \dots, c_{n-2})$ be a word. Suppose $T$ is a tree with the code $c$. By @prop:tree-code-degree the leaves of $T$ are the elements of $V$ that do not occur in $c$, so the first step removes the smallest such element $\ell$, and $\ell c_1$ is an edge of $T$. The tree $T - \ell$ on $V \setminus \{\ell\}$ has the code $(c_2, \dots, c_{n-2})$. By induction there is exactly one tree with this code, so $T$ is that tree with the edge $\ell c_1$ added. So at most one tree has the code $c$.

Conversely, let $\ell$ be the smallest element of $V$ that does not occur in $c$; it exists, since $c$ has $n - 2$ entries and $V$ has $n$ elements. By induction there is a tree $T'$ on $V \setminus \{\ell\}$ with the code $(c_2, \dots, c_{n-2})$. Add $\ell$ as a leaf at $c_1$. The result $T$ is a tree by @prop:tree-remove-leaf. Its leaves other than $\ell$ are leaves of $T'$ that are not $c_1$, so by @prop:tree-code-degree they occur nowhere in $c$, and they are larger than $\ell$. So the first step of the code of $T$ removes $\ell$ and writes $c_1$, the later steps are those of $T'$, and $T$ has the code $c$.
:::

So $\tau(K_n) = n^{n-2}$: the spanning trees of $K_n$ are exactly the trees on its vertex set. The values are $1, 3, 16, 125, 1296$ for $n = 2, \dots, 6$. The 1296 trees on six vertices fall into the six isomorphism classes of @fig:trees-six, of different sizes: the path has $6!/2 = 360$ labellings and the star only 6.

::: example ex:tree-code-run (A code by hand)
The code $(3, 3, 1)$ with $n = 5$. The numbers not in the code are 2, 4, 5, so the first edge is $23$. In $(3, 1)$ the smallest absent number of $\{1, 3, 4, 5\}$ is 4, so the next edge is $43$. In $(1)$ the smallest absent number of $\{1, 3, 5\}$ is 3, giving $31$. The elements 1 and 5 are left, giving $15$. The tree has the edges $23$, $34$, $13$, $15$, and the degree of 3 is 3, as @prop:tree-code-degree says.
:::

::: pitfall pit:tree-code-labels (The code needs labels)
Cayley's formula counts labelled trees. The number of trees with $n$ vertices up to isomorphism is much smaller, and no closed formula for it is known: it is 6 for $n = 6$, against $6^4 = 1296$ labelled trees. Do not divide $n^{n-2}$ by $n!$: the classes have different sizes.
:::

::: check chk:tree-pruefer
1. Find the Prüfer code of the path $(1, 2, 3, 4, 5)$ and of the star with centre 5 on $\{1, \dots, 5\}$.
2. Which tree on $\{1, \dots, 6\}$ has the code $(5, 5, 5, 5)$? Which has $(2, 3, 4, 5)$?
3. How many trees on $\{1, \dots, n\}$ have the vertex 1 as a leaf?
:::
