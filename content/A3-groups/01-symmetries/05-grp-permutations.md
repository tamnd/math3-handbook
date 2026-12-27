---
title: Permutations
---

Each symmetry of the square moves the four corners among the four places, so it gives a rearrangement of the numbers 1 to 4. Rearrangements of a set make sense without any figure. They form the symmetric groups. Groups of permutations were the first groups to be studied, in the theory of equations.

## The symmetric group of a set

::: definition def:grp-symmetric-group (Symmetric group)
Let $X$ be a set. The **symmetric group** $S_X$ is the set of all [[bijective|bijections]] $X \to X$, with composition as the operation. Its elements are the [permutations]{.idx} of $X$. For $X = \{1, 2, \dots, n\}$ we write $S_n$.
:::

::: lean def:grp-symmetric-group
:::

This is a group. The composite of two bijections is a bijection (@cor:fun-comp-bijective), and composition is associative (@prop:fun-comp-assoc). The [[identity-function|identity map]] of $X$ is the identity of the group. Each bijection has an [[inverse-function|inverse function]], which is a bijection (@thm:bijective-iff-inverse). As for symmetries, the product $\sigma\tau$ is $\sigma \circ \tau$: first $\tau$, then $\sigma$.

::: proposition prop:grp-symmetric-order (The order of $S_n$)
The group $S_n$ has $n!$ elements.
:::

::: proof
A permutation $\sigma$ of $\{1, \dots, n\}$ is fixed by the list $\sigma(1), \sigma(2), \dots, \sigma(n)$ of distinct numbers. There are $n$ choices for $\sigma(1)$, then $n - 1$ for $\sigma(2)$, since it must differ from $\sigma(1)$, and so on down to $1$ choice for $\sigma(n)$. So there are $n(n - 1) \cdots 1 = n!$ permutations.
:::

::: lean prop:grp-symmetric-order
:::

The orders grow fast: $|S_3| = 6$, $|S_4| = 24$, $|S_5| = 120$, and $|S_{10}| = 3\,628\,800$.

## Two-line notation and products

We write a permutation $\sigma$ of $\{1, \dots, n\}$ with the numbers $1, \dots, n$ in a top row and their images below them:
$$ \sigma = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 3 & 4 & 5 & 2 & 1 \end{pmatrix} $$
sends $1$ to $3$, $2$ to $4$, $3$ to $5$, $4$ to $2$ and $5$ to $1$. This is [two-line notation]{.idx}. The left panel of @fig:grp-permutation-arrows draws $\sigma$ as arrows from the top row to the bottom row. The inverse $\sigma^{-1}$ reverses the arrows: swap the two rows and sort the columns by the new top row.

To multiply, follow each number through the factors from right to left. Let
$$ \tau = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 \\ 2 & 1 & 3 & 5 & 4 \end{pmatrix} . $$
Then $\sigma\tau$ sends $1$ to $\sigma(\tau(1)) = \sigma(2) = 4$, and in the same way $2 \mapsto 3$, $3 \mapsto 5$, $4 \mapsto 1$, $5 \mapsto 2$. The other product $\tau\sigma$ sends $1$ to $\tau(3) = 3$. So $\sigma\tau \neq \tau\sigma$.

## A first look at cycles

Start at a number and follow the arrows of $\sigma$: $1 \mapsto 3 \mapsto 5 \mapsto 1$. The walk returns to its start, since $X$ is finite and $\sigma$ is one to one. The numbers $2$ and $4$ form a second loop, $2 \mapsto 4 \mapsto 2$. We write
$$ \sigma = (1\ 3\ 5)(2\ 4) . $$
The symbol $(a_1\ a_2\ \dots\ a_k)$ with distinct $a_i$ is the [cycle]{.idx} that sends $a_1$ to $a_2$, $a_2$ to $a_3$, and so on, sends $a_k$ back to $a_1$, and fixes every other number. Its length is $k$. A cycle of length 2 is a [transposition]{.idx}. The right panel of @fig:grp-permutation-arrows draws the two cycles of $\sigma$.

::: figure fig:grp-permutation-arrows {fig=a3-grp-permutation-arrows width=0.95}
The permutation $\sigma$ with the bottom row $3\ 4\ 5\ 2\ 1$. Left: an arrow from each number to its image. Right: the same arrows sorted into loops, the cycles $(1\ 3\ 5)$ and $(2\ 4)$.
:::

The same walk works for each permutation of a finite set. Start at the smallest number, follow the arrows until the walk returns, and write down the cycle. Then start again at the smallest number not yet used. The cycles found in this way are [disjoint]{.idx}: no number lies in two of them. Fixed points are cycles of length 1, and we leave them out. So every permutation of a finite set is a product of disjoint cycles. Chapter 6 proves that this product is unique up to the order of the cycles, and that disjoint cycles commute.

A cycle can be written starting at any of its numbers: $(1\ 3\ 5) = (3\ 5\ 1) = (5\ 1\ 3)$. Cycles that are not disjoint can be multiplied as well, from right to left. For example, in $S_3$,
$$ (1\ 2)(2\ 3) = (1\ 2\ 3), \qquad (2\ 3)(1\ 2) = (1\ 3\ 2) . $$
In the first product, $1$ is fixed by $(2\ 3)$ and then sent to $2$ by $(1\ 2)$; $2$ goes to $3$ and then stays; $3$ goes to $2$ and then to $1$. The two products differ, so $S_3$ is not abelian. Neither is $S_n$ for any $n \geq 3$, since the same two transpositions lie in it.

::: pitfall pit:grp-left-to-right
Some books and programs multiply permutations from left to right: for them $\sigma\tau$ means first $\sigma$, then $\tau$. The computer algebra system GAP does this. To translate a product $\sigma_1 \sigma_2 \cdots \sigma_k$ from that order to ours, reverse the factors: it is our $\sigma_k \cdots \sigma_2 \sigma_1$. The cycle notation of a single permutation is the same in both orders. Inverses and the order of an element (@sec:grp-order) do not change either.
:::

## Permutations in a program

The package `examples/A3/perm` stores a permutation of the points $0, 1, \dots, n - 1$ as a slice `p` with `p[i]` the image of `i`. Its methods print and read cycle notation with the points $1, \dots, n$, as in the book. The product follows the right-to-left rule:

```go file=examples/A3/perm/perm.go region=compose
r := make(Perm, len(p))
for i := range q {
    r[i] = p[q[i]] // i goes to q[i], and then to p[q[i]]
}
```

For example, `perm.MustParse("(1 2)(2 3)", 3).String()` returns `(1 2 3)`. The package also has the inverse, the cycles, the order (@alg:grp-order in the next section) and the sign of A1 (@def:permutation-sign).

## Symmetries as permutations

A symmetry $g$ of a regular $n$-gon permutes its corners, and by @thm:grp-dihedral-elements it is fixed by that permutation. So we may regard $D_n$ as a set of $2n$ permutations in $S_n$. In the numbering of @fig:grp-opening, the square gives
$$ r = (1\ 2\ 3\ 4), \qquad s = (2\ 4), \qquad rs = (1\ 2)(3\ 4), \qquad r^2 = (1\ 3)(2\ 4) . $$
For the triangle, all $3! = 6$ permutations of the corners are symmetries, so $D_3$ and $S_3$ are the same group with different names for the elements. For the square, only $8$ of the $24$ permutations of the corners are symmetries. The permutation $(1\ 2)$ is not one: it would swap two neighbours and keep the other two corners, and the corners 1 and 3 would end up as neighbours.

## A group from a few permutations

The two permutations $r = (1\ 2\ 3\ 4)$ and $s = (2\ 4)$ give all eight symmetries of the square as products: $e$, $r$, $r^2$, $r^3$, $s$, $rs$, $r^2 s$, $r^3 s$. A program can find all products of a few given permutations without knowing the answer in advance. It starts from $e$ and multiplies each element that it has found by each given permutation, until no product is new.

::: algorithm alg:grp-closure (All products of some permutations)
1. put $e$ in a list $L$
2. while some element $x$ of $L$ is not yet treated
3. | for each given permutation $g$, compute $gx$, and add it to the end of $L$ if it is not in $L$
4. | mark $x$ as treated
5. return $L$
:::

```go file=examples/A3/cayley/cayley.go region=closure
for next := 0; next < len(g.Elems); next++ {
    x := g.Elems[next]
    for _, s := range gens {
        y := mul(s, x) // first x, then s
        if _, ok := g.Index[key(y)]; !ok {
            g.add(y)
        }
    }
}
```

The list $L$ ends with every product of the given permutations. Each element of $L$ is such a product, by construction. Conversely, a product $g_1 g_2 \cdots g_k$ lies in $L$ by induction on $k$, since $g_2 \cdots g_k$ lies in $L$ and is treated. Inverses come for free: a permutation $g$ has some order $m$ by @prop:grp-finite-order, so $g^{-1} = g^{m-1}$ is a product of copies of $g$. The package `cayley` stores the elements with an index, so it can also write the Cayley table and count the elements of each order. @exr:grp-closure-compute uses it.

## Permutation matrices

For $\sigma$ in $S_n$, let $M_\sigma$ be the $n \times n$ matrix with $M_\sigma \mathbf{e}_j = \mathbf{e}_{\sigma(j)}$ for each standard basis vector $\mathbf{e}_j$. Its columns are the columns of $I_n$ in a new order, so its rows are the rows of $I_n$ in a new order too: it is a permutation matrix of A1 (@def:permutation-matrix). For example, for $\sigma = (1\ 2\ 3)$ in $S_3$,
$$ M_\sigma = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix} . $$
The product follows the product of permutations:
$$ M_\sigma M_\tau \mathbf{e}_j = M_\sigma \mathbf{e}_{\tau(j)} = \mathbf{e}_{\sigma(\tau(j))} = M_{\sigma\tau} \mathbf{e}_j , $$
so $M_\sigma M_\tau = M_{\sigma\tau}$. Distinct permutations give distinct matrices. So the $n!$ permutation matrices form a copy of $S_n$ inside $\mathrm{GL}_n(F)$ for every field $F$. A1 found that $\det M_\sigma$ is the sign of $\sigma$; Chapter 3 reads this as a map between groups.

::: pitfall pit:grp-row-convention
A1 describes a permutation matrix by its rows: row $i$ of the matrix is row $\sigma(i)$ of $I_n$. With our rule, that matrix is $M_{\sigma^{-1}}$, not $M_\sigma$. Both rules give the same set of matrices. Only the rule by columns turns the product of permutations into the product of matrices in the same order.
:::

::: check chk:grp-permutations
1. Compute $(1\ 2\ 3)(3\ 4)$ in $S_4$ and write it as a product of disjoint cycles.
2. Write the inverse of $(1\ 3\ 5)(2\ 4)$ in cycle notation.
3. In a program that multiplies from left to right, the product of $(1\ 2)$ and $(2\ 3)$, in this order, is printed. Which permutation is it?
:::
