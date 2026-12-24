---
title: Tables from permutation characters
---

The theorem of @sec:symr-characters names the irreducible characters but does not yet compute them. This section shows that $\xi^\lambda$ is $\chi^\lambda$ plus characters of partitions higher in the dominance order. Then the Gram-Schmidt process finds the table.

::: proposition prop:symr-triangular (The permutation characters are triangular) {lean="none: the proof needs the inner products of the Young permutation characters and the construction of the characters chi^lambda, which is long and left to a later pass"}
Let $\lambda$ be a partition of $n$. Then
$$ \xi^\lambda = \chi^\lambda + \sum_{\mu \triangleright \lambda} m_{\lambda\mu}\chi^\mu $$
with integers $m_{\lambda\mu} \ge 0$.
:::

::: proof
Let $\chi^\mu$ be a constituent of $\xi^\lambda$. It is also a constituent of $\varepsilon\xi^{\mu'}$, so $\langle \xi^\lambda, \varepsilon\xi^{\mu'} \rangle \ge 1$, and $\mu \trianglerighteq \lambda$ by @thm:symr-unique-common. The constituent $\chi^\lambda$ occurs once, by the same theorem.
:::

For $S_4$ the multiplicities give $\xi^{(3, 1)} = \chi^{(4)} + \chi^{(3, 1)}$, $\xi^{(2, 2)} = \chi^{(4)} + \chi^{(3, 1)} + \chi^{(2, 2)}$, and $\xi^{(2, 1, 1)} = \chi^{(4)} + 2\chi^{(3, 1)} + \chi^{(2, 2)} + \chi^{(2, 1, 1)}$. Chapter 9 counts the $m_{\lambda\mu}$ with fillings of the diagram.

## The inner products of the permutation characters

The inner products $\langle \xi^\lambda, \xi^\mu \rangle$ follow from @lem:symr-double-cosets.

::: proposition prop:symr-gram (The inner products of the permutation characters) {lean="none: the proof needs the inner products of the Young permutation characters and the construction of the characters chi^lambda, which is long and left to a later pass"}
Let $\lambda$ and $\mu$ be partitions of $n$. Then $\langle \xi^\lambda, \xi^\mu \rangle$ is the number of matrices of nonnegative integers with the row sums $\lambda_1, \lambda_2, \dots$ and the column sums $\mu_1, \mu_2, \dots$.
:::

::: proof
By @cor:mck-intertwining with $H = S_\lambda$, $K = S_\mu$ and $\psi = \varphi = 1$, the inner product is $\sum_s \langle 1, 1 \rangle_{K_s}$ over $K \backslash S_n / H$. Each term is $1$, so it is the number of double cosets. By @lem:symr-double-cosets, this is the number of matrices.
:::

For example, $\langle \xi^{(3, 2)}, \xi^{(3, 2)} \rangle = 3$, from the matrices with rows $(3, 0), (0, 2)$, rows $(2, 1), (1, 1)$ and rows $(1, 2), (2, 0)$. @fig:symr-gram shows all the inner products for $n = 5$. The last row is $\langle \xi^{(1^5)}, \xi^\mu \rangle = \xi^\mu(1)$, since $\xi^{(1^5)}$ is the regular character.

::: figure fig:symr-gram {fig=a8-symr-gram width=0.95}
The matrix of the inner products $\langle \xi^\lambda, \xi^\mu \rangle$ for the seven partitions of $5$, in the order $(5), (4, 1), \dots, (1^5)$. Each entry counts the matrices of nonnegative integers with the row sums $\lambda$ and the column sums $\mu$. The matrix is symmetric, and its entries grow from $1$ at the top left to $120$ at the bottom right.
:::

## The Gram-Schmidt process

List the partitions of $n$ in decreasing lexicographic order. By @sec:symr-dominance, if $\mu \triangleright \lambda$ then $\mu$ comes before $\lambda$. By @prop:symr-triangular, $\xi^\lambda - \chi^\lambda$ is a combination of the $\chi^\mu$ before $\lambda$, and $\chi^\lambda$ is orthogonal to all of them. So
$$ \chi^\lambda = \xi^\lambda - \sum_{\mu \text{ before } \lambda}\langle \xi^\lambda, \chi^\mu \rangle\chi^\mu . $$ {#eq:symr-gram-schmidt}
This is the Gram-Schmidt process applied to the $\xi^\lambda$ in this order, except that no step divides by a norm. Each new vector has norm $1$, by @thm:symr-irreducibles.

::: algorithm alg:symr-gram-schmidt (Characters of $S_n$ by the Gram-Schmidt process)
Input: an integer $n \ge 1$. Output: the characters $\chi^\lambda$ on the classes of $S_n$.

1. List the classes and the partitions of $n$ with @alg:symr-classes.
2. For each partition $\lambda$ in decreasing lexicographic order, compute $\xi^\lambda$ on the classes with @alg:symr-young-character.
3. Subtract from it $\langle \xi^\lambda, \chi^\mu \rangle\chi^\mu$ for each $\chi^\mu$ found so far, with the inner product of @sec:symr-opening. The result is $\chi^\lambda$.
:::

```go file=examples/A8/symmetric/symmetric.go region=gram-schmidt
var chi [][]*big.Rat
for _, lam := range parts {
    v := YoungChar(cl, lam)
    for _, w := range chi {
        a := Inner(cl, v, w)
        for c := range v {
            v[c].Sub(v[c], new(big.Rat).Mul(a, w[c]))
        }
    }
    chi = append(chi, v)
}
```

The package works with exact fractions. Its tests check for $n \le 7$ that the result is orthonormal, has integer values, satisfies $\chi^{\lambda'} = \varepsilon\chi^\lambda$, and has the degrees with squares adding up to $n!$.

## The table of S_5

Take the classes of $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3)(4\ 5)$, $(1\ 2\ 3\ 4)$ and $(1\ 2\ 3\ 4\ 5)$, of sizes $1, 10, 15, 20, 20, 30, 24$. Counting the ways to put cycles into rows gives
$$ \xi^{(4, 1)} = 5, 3, 1, 2, 0, 1, 0, \qquad \xi^{(3, 2)} = 10, 4, 2, 1, 1, 0, 0, \qquad \xi^{(3, 1, 1)} = 20, 6, 0, 2, 0, 0, 0 . $$
First $\chi^{(5)} = \xi^{(5)} = 1$. Next $\langle \xi^{(4, 1)}, 1 \rangle = 1$, so $\chi^{(4, 1)} = 4, 2, 0, 1, -1, 0, -1$. Then $\xi^{(3, 2)}$ has the inner products $1$ and $1$ with $\chi^{(5)}$ and $\chi^{(4, 1)}$, so
$$ \chi^{(3, 2)} = \xi^{(3, 2)} - \xi^{(4, 1)} = 5, 1, 1, -1, 1, -1, 0 . $$
The character $\xi^{(3, 1, 1)}$ has the inner products $1$, $2$ and $1$ with the three characters so far, so
$$ \chi^{(3, 1, 1)} = 6, 0, -2, 0, 0, 0, 1 . $$
The other three rows are $\varepsilon\chi^{(3, 2)}$, $\varepsilon\chi^{(4, 1)}$ and $\varepsilon$, by @prop:symr-conjugate. @fig:symr-s5-table shows the whole table. The degrees are $1, 4, 5, 6, 5, 4, 1$, and $1 + 16 + 25 + 36 + 25 + 16 + 1 = 120$.

::: figure fig:symr-s5-table {fig=a8-symr-s5-table width=0.95}
The character table of $S_5$, with one row for each partition and one column for each class, the class of $1$ first. Positive entries are tinted in one color and negative entries in another, with darker tints for larger values. The rows of $\lambda$ and $\lambda'$ differ by the signs in the three odd columns, and the row of $(3, 1, 1)$ is $0$ there.
:::

The row $\chi^{(3, 1, 1)}$ restricts to $A_5$ as the sum of the two characters of degree $3$ (@cor:mck-index-two), and $\chi^{(3, 1, 1)}$ is the exterior square of $\chi^{(4, 1)}$, by the formula of @prop:chor-sym-alt.

::: corollary cor:symr-rational (The characters of $S_n$ are integers) {lean="none: the proof needs the action of a Galois group on the values of characters, which is long and left to a later pass"}
Every character of $S_n$ takes integer values.
:::

::: proof
By @prop:symr-triangular, the matrix of the multiplicities $\langle \xi^\lambda, \chi^\mu \rangle$, with the partitions in decreasing lexicographic order, is lower triangular with integer entries and $1$s on the diagonal. Its inverse is again of this form. So each $\chi^\lambda$ is a combination of the $\xi^\mu$ with integer coefficients. The $\xi^\mu$ count fixed tabloids, so they take integer values, and so do the $\chi^\lambda$. Every character is a sum of irreducible ones.
:::

::: check chk:symr-tables
1. Find all the matrices of nonnegative integers with the row sums $(2, 2)$ and the column sums $(2, 1, 1)$, and compare with $\langle \xi^{(2, 2)}, \xi^{(2, 1, 1)} \rangle$.
2. Compute $\langle \xi^{(3, 1, 1)}, \chi^{(4, 1)} \rangle$ from the values above.
3. Find $\chi^{(2, 2, 1)}$ at $(1\ 2)$ without the Gram-Schmidt process.
:::
