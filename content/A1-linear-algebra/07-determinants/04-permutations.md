---
title: The formula with permutations
---

Elimination computes a determinant, but it depends on choices: which rows to exchange, which pivots to use. To prove that the three rules have a solution at all, we need a formula with no choices. We find it by expanding each row in the standard vectors, as for the $2 \times 2$ case of @eq:det-two. The expansion runs over the ways to put $n$ numbers in order.

## Permutations and their sign

A [permutation]{.idx} $\sigma$ of $\{1, 2, \dots, n\}$ is a list $\sigma(1), \sigma(2), \dots, \sigma(n)$ that contains each of the numbers $1, \dots, n$ exactly once. There are $n!$ permutations: $n$ choices for $\sigma(1)$, then $n - 1$ for $\sigma(2)$, and so on. The list $1, 2, \dots, n$ is the [identity permutation]{.idx}. A permutation is also a function from $\{1, \dots, n\}$ to itself that takes each value once, and the [[permutation-matrix|permutation matrix]] of Chapter 3 with the rows $\mathbf{e}_{\sigma(1)}, \dots, \mathbf{e}_{\sigma(n)}$ belongs to it.

An [inversion]{.idx} of $\sigma$ is a pair of places $i < j$ with $\sigma(i) > \sigma(j)$: a larger number stands before a smaller one. The list $3, 1, 2$ has the two inversions $3 > 1$ and $3 > 2$. The list $3, 2, 1$ has three.

::: definition def:permutation-sign (Sign of a permutation)
Let $N(\sigma)$ be the number of inversions of the permutation $\sigma$. The **sign** of $\sigma$ is
$$ \operatorname{sgn} \sigma = (-1)^{N(\sigma)} . $$
The permutation is [even]{.idx} if its sign is $1$ and [odd]{.idx} if its sign is $-1$.
:::

::: lean def:permutation-sign
:::

The identity has no inversion and is even. Draw the permutation as $n$ strings from the numbers $1, \dots, n$ in a top row to the places $\sigma(1), \dots, \sigma(n)$ in a bottom row. Two strings cross exactly when their pair is an inversion. So the sign tells whether the number of crossings is even or odd, as @fig:permutation-sign shows for $n = 3$.

::: figure fig:permutation-sign {fig=a1-permutation-sign width=1.0}
The six permutations of $1, 2, 3$ as strings. The string from $i$ at the top ends at $\sigma(i)$ at the bottom, and each crossing is an inversion. The three permutations with 0 or 2 crossings are even, with sign $+1$; the three with 1 or 3 crossings are odd, with sign $-1$.
:::

::: lemma lem:sign-exchange (An exchange changes the sign)
If two entries of the list $\sigma(1), \dots, \sigma(n)$ change places, the sign of the permutation changes.
:::

::: proof
First let the two entries stand next to each other, in the places $i$ and $i + 1$. The pair of these two places is an inversion before the exchange exactly when it is not one after. Every other pair of entries keeps its order. So $N(\sigma)$ changes by 1, and the sign changes.

Now let the entries stand in the places $i < j$, and let $k = j - i$. Move the entry from place $i$ to the right, past its neighbours, with $k$ exchanges of neighbours. It lands in place $j$, and the entry from place $j$ is now in place $j - 1$. Move that entry to the left with $k - 1$ exchanges of neighbours, to place $i$. The other entries are back in their places. There were $2k - 1$ exchanges of neighbours, an odd number, so the sign changed an odd number of times.
:::

::: lean lem:sign-exchange
:::

So any way to sort the list $\sigma(1), \dots, \sigma(n)$ into $1, \dots, n$ by exchanges takes an even number of exchanges when $\sigma$ is even, and an odd number when $\sigma$ is odd.

## The formula

::: theorem thm:det-formula (The formula with permutations)
The determinant of an $n \times n$ matrix $A$ is
$$ \det A = \sum_{\sigma} \operatorname{sgn} \sigma \; a_{1\sigma(1)} a_{2\sigma(2)} \cdots a_{n\sigma(n)} , $$ {#eq:det-formula}
where the sum runs over the $n!$ permutations $\sigma$ of $\{1, \dots, n\}$. This function satisfies the three rules of @def:determinant.
:::

::: proof
First let $D$ be any determinant function. Row $i$ of $A$ is $a_{i1}\mathbf{e}_1 + \dots + a_{in}\mathbf{e}_n$. Expand $D(A)$ by rule 1 in each row, one row at a time. Each term picks one column $f(i)$ in each row $i$:
$$ D(A) = \sum_{f} a_{1f(1)} \cdots a_{nf(n)}\, D(\mathbf{e}_{f(1)}, \dots, \mathbf{e}_{f(n)}) , $$
where $f$ runs over all $n^n$ lists of column numbers. If two entries of $f$ are equal, the matrix has two equal rows, and its value is 0 by rule 2. So only the permutations $\sigma$ remain. The matrix with the rows $\mathbf{e}_{\sigma(1)}, \dots, \mathbf{e}_{\sigma(n)}$ becomes $I$ by exchanges of rows that sort the list $\sigma$. Each exchange changes the sign of $D$ (@prop:axiom-consequences), and by @lem:sign-exchange the number of exchanges is even exactly when $\sigma$ is even. So $D(\mathbf{e}_{\sigma(1)}, \dots, \mathbf{e}_{\sigma(n)}) = \operatorname{sgn} \sigma \cdot D(I) = \operatorname{sgn} \sigma$. This gives @eq:det-formula for $D$, and it proves again that there is at most one determinant function.

Now we check the three rules for the right side of @eq:det-formula. Rule 1: each term has exactly one factor from row $i$, so each term, and the sum, is linear in row $i$. Rule 3: for $A = I$ a term is nonzero only if $\sigma(i) = i$ for each $i$, and the identity gives $1$. Rule 2: let rows $i$ and $k$ of $A$ be equal, with $i \neq k$. Pair each permutation $\sigma$ with the permutation $\sigma'$ that has $\sigma(i)$ and $\sigma(k)$ exchanged. By @lem:sign-exchange, $\operatorname{sgn} \sigma' = -\operatorname{sgn} \sigma$. The two products are equal, because $a_{i\sigma(k)} a_{k\sigma(i)} = a_{k\sigma(k)} a_{i\sigma(i)}$ when rows $i$ and $k$ agree. So the terms cancel in pairs, and the sum is 0.
:::

::: lean thm:det-formula
:::

Books call @eq:det-formula the [Leibniz formula]{.idx}, and the notes tell its history. Each term takes one entry from each row and one from each column, as rooks on a chessboard that do not attack each other. For $n = 2$ the permutations are $1, 2$ (even) and $2, 1$ (odd), which gives $a_{11}a_{22} - a_{12}a_{21}$. For $n = 3$ the six permutations give six terms:
$$ \det A = a_{11}a_{22}a_{33} + a_{12}a_{23}a_{31} + a_{13}a_{21}a_{32} - a_{11}a_{23}a_{32} - a_{12}a_{21}a_{33} - a_{13}a_{22}a_{31} . $$ {#eq:det-three}
The three terms with a plus sign belong to $1,2,3$ and $2,3,1$ and $3,1,2$; the three with a minus sign belong to $1,3,2$ and $2,1,3$ and $3,2,1$. With the rows $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ this is the six-term formula of @prop:triple-product. So
$$ \det \begin{bmatrix} \mathbf{u} \\ \mathbf{v} \\ \mathbf{w} \end{bmatrix} = \mathbf{u} \cdot (\mathbf{v} \times \mathbf{w}) , $$ {#eq:det-triple}
as Chapter 1 announced.

For $n = 4$ there are 24 terms, and for $n = 10$ there are $3\,628\,800$. The formula is for proofs, not for computation.

## Rows and columns

::: proposition prop:det-transpose (The transpose)
For each square matrix $A$, $\det A^{\mathsf T} = \det A$.
:::

::: proof
The term of $\sigma$ in @eq:det-formula for $A^{\mathsf T}$ is $\operatorname{sgn} \sigma \; a_{\sigma(1)1} \cdots a_{\sigma(n)n}$. Put its factors in the order of their rows. The factor from row $i$ is $a_{i\tau(i)}$, where $\tau$ is the [inverse permutation]{.idx}: $\tau(i) = j$ when $\sigma(j) = i$. So the term is $\operatorname{sgn} \sigma \; a_{1\tau(1)} \cdots a_{n\tau(n)}$. A pair of places $j < l$ is an inversion of $\sigma$ exactly when the pair of values $\sigma(l) < \sigma(j)$ is an inversion of $\tau$. So $\sigma$ and $\tau$ have the same number of inversions and the same sign. As $\sigma$ runs over all permutations, so does $\tau$. The sum for $A^{\mathsf T}$ is the sum for $A$.
:::

::: lean prop:det-transpose
:::

So each statement about rows holds for columns too. The determinant is linear in each column, and it is 0 when two columns are equal or a column is zero. An exchange of two columns changes its sign, and adding a multiple of one column to another changes nothing. The area of @sec:volume does not care whether the edges are the rows or the columns.

::: pitfall pit:sarrus
For $3 \times 3$ matrices there is a picture for @eq:det-three. Copy the first two columns to the right, add the products along the three diagonals that go down to the right, and subtract the three that go up. This picture does not extend. For $n = 4$ it gives 8 products, not the 24 of the formula.
:::

::: check chk:permutations
1. Find the sign of the permutation $2, 4, 1, 3$ by counting its inversions.
2. Which term of @eq:det-formula has the entries $a_{13}$, $a_{21}$ and $a_{32}$, and what is its sign?
3. Use @eq:det-three to compute $\det \begin{bmatrix} 1 & 0 & 2 \\ 3 & 1 & 0 \\ 0 & 2 & 1 \end{bmatrix}$.
:::
