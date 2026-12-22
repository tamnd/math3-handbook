---
title: Cayley's formula again
---

D1 proved that there are $n^{n-2}$ trees on $[n]$ with a bijection, the Prüfer code. Chapter 8 found the equation $T = x \, e^T$ for the rooted trees from the set construction, but it took their number from D1. This section counts the trees, the forests with given roots and the trees with given degrees from Lagrange's formula and the cycle lemma, with no bijection to $[n]^{n-2}$.

## Rooted labelled trees and forests

A **rooted labelled tree** on $[n]$ is a tree with the vertex set $[n]$ and one vertex marked as its root. By @thm:lbl-tree-equation, their exponential generating function $T(x) = \sum_n t_n x^n/n!$ satisfies $T = x \, e^T$, so $\phi(w) = e^w$. The proof of the equation in Chapter 8 used only the set construction.

::: theorem thm:lgi-rooted-labelled (Rooted labelled trees) {lean="none: rests on Lagrange inversion"}
For $n \ge 1$ there are $n^{n-1}$ rooted labelled trees on $[n]$.
:::

::: proof
By @thm:lgi-lagrange-inversion with $\phi(w) = e^w$,
$$ \frac{t_n}{n!} = [x^n] \, T = \frac{1}{n} [w^{n-1}] \, e^{nw} = \frac{1}{n} \cdot \frac{n^{n-1}}{(n - 1)!} = \frac{n^{n-1}}{n!} . $$
:::

::: theorem thm:lgi-cayley (Cayley's formula) {lean="none: Mathlib has no Cayley formula; rests on the rooted count"}
For $n \ge 1$ there are $n^{n-2}$ trees on $[n]$.
:::

::: proof
Each tree on $[n]$ has $n$ choices of a root, and each choice gives a different rooted tree. So the number of trees is $n^{n-1}/n = n^{n-2}$.
:::

A rooted forest on $[n]$ is a set of rooted labelled trees whose vertex sets split $[n]$. Its roots are the roots of its trees.

::: theorem thm:lgi-forests (Forests with given roots) {lean="none: rests on Lagrange inversion"}
Let $1 \le k \le n$. The number of rooted forests on $[n]$ with $k$ trees is $\binom{n}{k} \, k \, n^{n-k-1}$. The number of rooted forests on $[n]$ whose roots are $1, 2, \dots, k$ is $k \, n^{n-k-1}$.
:::

::: proof
A forest with $k$ trees is a set of $k$ rooted trees, so the forests have the series $T^k/k!$, by the set construction of Chapter 8 with exactly $k$ terms. By @thm:lgi-lagrange-powers,
$$ n! \, [x^n] \frac{T^k}{k!} = \frac{n!}{k!} \cdot \frac{k}{n} [w^{n-k}] \, e^{nw} = \frac{n!}{k!} \cdot \frac{k}{n} \cdot \frac{n^{n-k}}{(n - k)!} = \binom{n}{k} \, k \, n^{n-k-1} . $$
A permutation of $[n]$ that maps one set of $k$ roots onto another maps the forests with the first set of roots onto the forests with the second. So each of the $\binom{n}{k}$ sets of roots has the same number of forests, $k \, n^{n-k-1}$.
:::

For $k = 1$ the forests with the root 1 are the trees on $[n]$, and the theorem gives Cayley's formula once more. For $k = n$ it gives the one forest of $n$ single vertices. @fig:lgi-forests shows the case $n = 4$ and $k = 2$. The sum over $k$ of the first count is $(n + 1)^{n-1}$, the number of rooted forests of Chapter 8.

::: figure fig:lgi-forests {fig=d2-lgi-forests width=1.0}
The $2 \cdot 4^{1} = 8$ rooted forests on $\{1, 2, 3, 4\}$ with the roots 1 and 2, drawn as squares. In the four forests of the first row, 3 and 4 are both children of roots. In the second row one of them hangs below the other. Each forest gives every non-root vertex a parent, and $3 \cdot 3 - 1 = 8$ choices of parents make no cycle.
:::

## Trees with given degrees

The degree of a vertex in a tree counts all its neighbours. A tree on $[n]$ has $n - 1$ edges, so the degrees $d_1, \dots, d_n$ have the sum $2n - 2$, and each $d_i \ge 1$ for $n \ge 2$.

::: theorem thm:lgi-labelled-degrees (Trees with given degrees) {lean="none: needs Prüfer codes, long"}
Let $n \ge 2$, and let $d_1, \dots, d_n \ge 1$ be integers with the sum $2n - 2$. The number of trees on $[n]$ in which the vertex $i$ has the degree $d_i$ for each $i$ is
$$ \frac{(n - 2)!}{(d_1 - 1)! \, (d_2 - 1)! \cdots (d_n - 1)!} = \binom{n - 2}{d_1 - 1, \dots, d_n - 1} . $$ {#eq:lgi-labelled-degrees}
:::

::: proof
Make $n$ the root, and put $k = d_n$ and $c_i = d_i - 1$ for $i < n$. In the rooted tree, the vertex $i < n$ has $c_i$ children and $n$ has $k$ children. Remove $n$. What is left is a rooted forest on $[n - 1]$ with $k$ trees, in which each $i$ has $c_i$ children. Conversely, such a forest and a new vertex $n$ joined to its $k$ roots give a tree with the degrees $d_i$. So we count these forests.

Put an order on the children of each vertex and on the $k$ trees. Each forest gives $k! \, c_1! \cdots c_{n-1}!$ sequences of $k$ plane trees whose nodes carry the labels $1, \dots, n - 1$. Such a labelled plane forest is fixed by the list $\sigma$ of its labels in preorder, since the word $c_{\sigma_1} \cdots c_{\sigma_{n-1}}$ then gives the shape, by @prop:lgi-lukasiewicz. A list $\sigma$ is the preorder of a forest exactly when this word is a forest word.

The letters $c_i - 1$ have the sum $(n - 1 - k) - (n - 1) = -k$. So by @prop:lgi-lukasiewicz, for each of the $(n - 1)!$ lists $\sigma$, exactly $k$ of its $n - 1$ rotations are preorders of forests. The rotations of a list are different lists, so the counting of pairs in the proof of @thm:lgi-plane-trees-degrees gives $k \, (n - 1)!/(n - 1) = k \, (n - 2)!$ preorders. Divide by $k! \, c_1! \cdots c_{n-1}!$ and use $(k - 1)! = (d_n - 1)!$.
:::

The formula is the multinomial coefficient of D1, so the trees with given degrees are as many as the words with $d_i - 1$ letters $i$. A word of this kind is the Prüfer code of the tree, as @exr:tree-degree-sequence of D1 shows. Summed over all degrees, the multinomial theorem gives
$$ \sum_{T} x_1^{\deg 1} \cdots x_n^{\deg n} = x_1 x_2 \cdots x_n \, (x_1 + \dots + x_n)^{n-2} , $$
where $T$ runs over the trees on $[n]$, and $x_i = 1$ gives $n^{n-2}$ again. The Go function `LabelledDegrees` computes @eq:lgi-labelled-degrees. Its test decodes all $n^{n-2}$ Prüfer codes for $n \le 7$ with `examples/D1/pruefer`, counts the trees of each degree sequence, and compares the counts with the formula.

```go file=examples/D2/lagrange/lagrange.go region=degrees
a := new(big.Int).MulRange(1, int64(n-2)) // (n-2)!
for _, x := range d {
    a.Quo(a, new(big.Int).MulRange(1, int64(x-1)))
}
```

::: check chk:lgi-cayley
1. How many rooted labelled trees on $[5]$ are there, and how many trees?
2. How many rooted forests on $[5]$ have the roots 1 and 2? How many have exactly two trees?
3. How many trees on $[6]$ have the degrees $3, 3, 1, 1, 1, 1$?
:::
