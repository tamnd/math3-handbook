---
title: Plane trees
---

The coefficient $t_3 = \phi_0 \phi_1^2 + \phi_0^2 \phi_2$ of @sec:lgi-equations has one product for each plane tree with three nodes. This section proves that this holds for all $n$, and counts the plane trees with given numbers of children with the cycle lemma of Chapter 1. Lagrange's formula then follows from the multinomial theorem. This is Raney's proof, and it explains the factor $1/n$: of the $n$ rotations of a word, exactly one is a tree.

## Łukasiewicz words

A plane tree has an order on the children of each node. Its [preorder]{.idx} lists the root first, and then the subtrees of the children from left to right, each in preorder.

::: definition def:lgi-lukasiewicz-word (Łukasiewicz word)
The **Łukasiewicz word** of a plane tree is the sequence of the numbers of children of its nodes, in preorder. The word of a sequence of plane trees, a [plane forest]{.idx}, is the concatenation of the words of its trees.
:::

::: lean def:lgi-lukasiewicz-word
:::

A tree with $n$ nodes has $n - 1$ edges, and each edge joins a node to its parent. So the letters of its word have the sum $n - 1$. @fig:lgi-lukasiewicz shows a tree with nine nodes and the word $3\,0\,2\,0\,1\,0\,1\,1\,0$. Read the word from the left, and keep the number $p_j$ of subtrees that are still to be read after $j$ letters. At the start $p_0 = 1$, the whole tree. A letter $c$ reads one node and opens its $c$ subtrees, so $p_j = p_{j-1} + c_j - 1$.

::: figure fig:lgi-lukasiewicz {fig=d2-lgi-lukasiewicz width=1.0}
A plane tree with nine nodes, numbered in preorder, and its Łukasiewicz word $3\,0\,2\,0\,1\,0\,1\,1\,0$. On the right is the path of the numbers $p_j$ of subtrees still to be read, from $p_0 = 1$ to $p_9 = 0$. The colour of a node and of its step shows its number of children, and the path stays at height 1 or more until the last step.
:::

::: proposition prop:lgi-lukasiewicz (Words of forests) {lean="none: part 2 is the cycle lemma, long"}
Let $c_1, \dots, c_N$ be integers $c_i \ge 0$, let $k \ge 1$, and let $p_j = k + (c_1 - 1) + \dots + (c_j - 1)$.

1. The word $c_1 \cdots c_N$ is the Łukasiewicz word of a sequence of $k$ plane trees exactly when $p_j > 0$ for $j < N$ and $p_N = 0$. The sequence of trees is then unique.
2. If $(c_1 - 1) + \dots + (c_N - 1) = -k$, then exactly $k$ of the $N$ rotations of $c_1 \cdots c_N$ are words of sequences of $k$ plane trees.
:::

::: proof
1. Read the forest in preorder, and keep a list of the open places for trees, starting with $k$ places for the $k$ roots. A node with $c_i$ children fills the first open place and puts $c_i$ new places for its children at the front of the list. So $p_j$ is the length of the list after $j$ nodes. It is positive while nodes remain, and 0 at the end. Conversely, given a word with the property, run the same steps: there is always an open place to fill, since $p_j > 0$ for $j < N$, and no open place remains at the end. Each step is forced, so exactly one forest has the word.

2. Apply the cycle lemma, @thm:invol-cycle-lemma, to the reversed word with the steps $x_j = 1 - c_{N + 1 - j}$. Each step is at most 1, and the steps have the sum $k$. The partial sum $s_j = x_1 + \dots + x_j$ is the sum of the last $j$ values $1 - c_i$, which is $p_{N - j}$. So the reversed word is good exactly when $p_0, \dots, p_{N-1}$ are positive, that is, when $c_1 \cdots c_N$ is a forest word. A rotation of $c_1 \cdots c_N$ reverses to a rotation of $x$, and the cycle lemma gives exactly $k$ good rotations of $x$.
:::

@fig:lgi-cycle-lemma-proof shows part 2 for a word with seven letters and $k = 1$.

::: figure fig:lgi-cycle-lemma-proof {fig=d2-lgi-cycle-lemma-proof width=1.0}
The seven rotations of the word $0\,0\,2\,0\,1\,3\,0$, whose letters have the sum 6. Each rotation is drawn as its path $p_0, \dots, p_7$, from height 1 to height 0. Only the coloured rotation $2\,0\,1\,3\,0\,0\,0$ stays above 0 before the last step, and its tree is drawn beside it.
:::

## Trees with given numbers of children

::: theorem thm:lgi-plane-trees-degrees (Plane trees with given degrees) {lean="none: rests on the cycle lemma"}
Let $n_0, n_1, n_2, \dots$ be integers $n_i \ge 0$, finitely many of them nonzero, with $N = \sum_i n_i$ and $\sum_i (1 - i) \, n_i = k \ge 1$. The number of sequences of $k$ plane trees with $n_i$ nodes with $i$ children, for each $i$, is
$$ \frac{k}{N} \binom{N}{n_0, n_1, n_2, \dots} = \frac{k}{N} \cdot \frac{N!}{n_0! \, n_1! \, n_2! \cdots} . $$ {#eq:lgi-degrees}
For $k = 1$ it counts the plane trees with $N$ nodes and $n_i$ nodes with $i$ children.
:::

::: proof
Let $W$ be the set of words with $n_i$ letters $i$ for each $i$. By D1, $\lvert W \rvert$ is the multinomial coefficient. Count the pairs $(w, r)$ with $w \in W$, $0 \le r < N$, and the rotation of $w$ by $r$ a forest word. By @prop:lgi-lukasiewicz each word has exactly $k$ such $r$, so there are $k \lvert W \rvert$ pairs. Each forest word $g$ is the rotation by $r$ of exactly one word, the rotation of $g$ by $N - r$, for each of the $N$ values of $r$. So there are $k \lvert W \rvert / N$ forest words, and by @prop:lgi-lukasiewicz as many forests.
:::

@fig:lgi-degrees shows the case of the words with the letters $2, 1, 0, 0$. There are $4!/(1! \, 1! \, 2!) = 12$ words in three classes of four rotations, and each class holds one tree.

::: figure fig:lgi-degrees {fig=d2-lgi-degrees width=1.0}
The 12 words with the letters $2, 1, 0, 0$, in three rows of four rotations. In each row the coloured word is the Łukasiewicz word of a tree, drawn at the right. So there are $\frac{1}{4} \cdot 12 = 3$ plane trees with one node with two children, one node with one child and two leaves.
:::

## The proof by trees

::: proof
We prove @thm:lgi-lagrange-powers again. Give a plane tree $t$ the weight $\omega(t) = \prod_v \phi_{c(v)}$, where $v$ runs over the nodes of $t$ and $c(v)$ is the number of children of $v$. There are finitely many plane trees with $n$ nodes, so
$$ S(x) = \sum_t \omega(t) \, x^{\lvert t \rvert} $$
is a formal power series, where $\lvert t \rvert$ is the number of nodes. A tree is a root with $c$ children and a sequence of $c$ trees, and its weight is $\phi_c$ times the weights of the $c$ trees. So $S = x \sum_c \phi_c S^c = x \, \phi(S)$, and $S = T$ by @thm:lgi-unique-solution.

Now $T^k$ is the sum of $\omega(t_1) \cdots \omega(t_k) \, x^{\lvert t_1 \rvert + \dots + \lvert t_k \rvert}$ over the sequences of $k$ plane trees. Group the forests with $n$ nodes by the numbers $n_i$ of nodes with $i$ children. These numbers satisfy $\sum n_i = n$ and $\sum i \, n_i = n - k$, and each forest of the group has the weight $\prod_i \phi_i^{n_i}$. By @thm:lgi-plane-trees-degrees,
$$ [x^n] \, T^k = \sum_{(n_i)} \frac{k}{n} \binom{n}{n_0, n_1, \dots} \prod_i \phi_i^{n_i} . $$
On the other side, $\phi(w)^n$ is a product of $n$ factors. A term of $[w^{n-k}] \, \phi(w)^n$ chooses the term $\phi_i w^i$ in $n_i$ of the factors, with $\sum n_i = n$ and $\sum i \, n_i = n - k$. By the multinomial theorem of D1 (@thm:sel-multinomial-theorem), $[w^{n-k}] \, \phi(w)^n$ is the same sum without the factor $k/n$.
:::

The proof works for any numbers $\phi_i$, and also for indeterminates. So @eq:lgi-powers is an identity of polynomials in $\phi_0, \phi_1, \dots$, and both proofs show that its coefficients are nonnegative integers divided by $n$.

## The Fuss-Catalan numbers

An [m-ary tree]{.idx}, for $m \ge 1$, is a plane tree in which each node has 0 or $m$ children. The nodes with $m$ children are internal, and the others are leaves. The case $m = 2$ gives the trees in which each node has 0 or 2 children, and the case $m = 3$ gives the ternary trees.

::: definition def:lgi-fuss-catalan (Fuss-Catalan numbers)
For $m \ge 1$ and $n \ge 0$, the **Fuss-Catalan number** is
$$ C^{(m)}_n = \frac{1}{(m - 1) n + 1} \binom{mn}{n} . $$
:::

::: lean def:lgi-fuss-catalan
:::

For $m = 2$ these are the Catalan numbers $C_n$, and for $m = 3$ they are $1, 1, 3, 12, 55, 273, \dots$.

::: theorem thm:lgi-fuss-catalan (Counting m-ary trees) {lean="none: rests on the plane tree count"}
The number of $m$-ary trees with $n$ internal nodes is $C^{(m)}_n$.
:::

::: proof
An $m$-ary tree with $n$ internal nodes has $mn$ edges, so it has $mn + 1$ nodes and $(m - 1) n + 1$ leaves. By @thm:lgi-plane-trees-degrees with $n_m = n$ and $n_0 = (m - 1) n + 1$, the number of trees is
$$ \frac{1}{mn + 1} \cdot \frac{(mn + 1)!}{n! \, \bigl((m - 1) n + 1\bigr)!} = \frac{(mn)!}{n! \, \bigl((m - 1) n + 1\bigr)!} = \frac{1}{(m - 1) n + 1} \binom{mn}{n} . $$
:::

Lagrange's formula gives the same count from the series. Count the $m$-ary trees by their internal nodes. A tree is a leaf or an internal node with $m$ subtrees, so its series satisfies $B = 1 + x B^m$. The series $T = B - 1$ satisfies $T = x \, (1 + T)^m$, and @eq:lgi-lagrange gives
$$ [x^n] \, T = \frac{1}{n} [w^{n-1}] \, (1 + w)^{mn} = \frac{1}{n} \binom{mn}{n - 1} = C^{(m)}_n . $$
@fig:lgi-fuss-catalan shows the 12 ternary trees with three internal nodes.

::: figure fig:lgi-fuss-catalan {fig=d2-lgi-fuss-catalan width=1.0}
The $C^{(3)}_3 = 12$ ternary trees with three internal nodes. The internal nodes are filled, and the 7 leaves of each tree are hollow. The trees are grouped by the subtrees of the root that hold the other two internal nodes. In the first three groups both lie in the left, the middle or the right subtree, and in the last group they lie in two different subtrees. Each group has its own colour.
:::

## A uniform random plane tree

@prop:lgi-lukasiewicz also gives a way to draw a plane tree with $n$ nodes at random, with all $C_{n-1}$ trees equally likely. The words $c_1 \cdots c_n$ with $c_i \ge 0$ and the sum $n - 1$ are the arrangements of $n - 1$ stars and $n - 1$ bars. Here $c_1$ is the number of stars before the first bar, $c_i$ the number between the $(i-1)$th and the $i$th bar, and $c_n$ the number after the last bar. There are $\binom{2n-2}{n-1}$ such words, and all their rotations are words of the same kind. Since the sum $n - 1$ and the length $n$ have no common factor, the $n$ rotations of a word are different words. So each class of rotations has $n$ words and exactly one tree, and a uniform word gives a uniform tree.

::: algorithm alg:lgi-random-tree (A uniform random plane tree)
1. input: the number $n \ge 1$ of nodes
2. choose $n - 1$ of the $2n - 2$ places uniformly at random for the stars, and put bars in the others
3. $c_i \leftarrow$ the number of stars between the $(i-1)$th and the $i$th bar, for $i = 1, \dots, n$, where the 0th bar is the start and the $n$th bar is the end
4. $x_j \leftarrow 1 - c_{n + 1 - j}$ for $j = 1, \dots, n$
5. $r \leftarrow$ the good rotation of $x$, by @alg:invol-cycle-lemma
6. rotate $x$ by $r$, reverse it, and return the word with the letters $1 - x_j$
:::

The algorithm uses $O(n)$ random choices and $O(n)$ further steps. The Go function `RandomPlaneTree` follows it with `GoodShifts` from `examples/D2/involution`. Its test draws $200{,}000$ trees with five nodes and checks that each of the 14 trees has a frequency within $0.004$ of $1/14$.

```go file=examples/D2/lagrange/lagrange.go region=random-tree
star := make([]bool, 2*n-2)
for _, p := range r.Perm(2*n - 2)[:n-1] {
    star[p] = true
}
d := make([]int, n)
i := 0
for _, s := range star {
    if s {
        d[i]++
    } else {
        i++
    }
}
x := make([]int, n) // the steps 1 - d, read backwards
for j := range x {
    x[j] = 1 - d[n-1-j]
}
g := involution.GoodShifts(x)[0] // exactly one good rotation, as the sum is 1
w := make([]int, n)
for j := range w { // rotate x by g, then read it backwards again
    w[n-1-j] = 1 - x[(g+j)%n]
}
```

::: check chk:lgi-plane-trees
1. Write the Łukasiewicz word of the plane tree whose root has two children, the first a leaf and the second with three leaves as children.
2. Which rotation of $0\,1\,0\,0\,3$ is a tree word?
3. How many plane trees have 7 nodes, of which one has three children, one has two, one has one, and the rest are leaves?
:::
