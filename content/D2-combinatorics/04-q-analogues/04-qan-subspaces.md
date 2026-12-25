---
title: Subspaces over a finite field
---

The value of $\binom{4}{2}_q$ at $q = 2$ is 35, the number of planes through the origin in $\mathbb{F}_2^4$. This section proves the general fact: at $q = p$, a Gaussian binomial coefficient counts subspaces over the field $\mathbb{F}_p$. We give two proofs. The first counts bases twice. The second sorts the subspaces by their reduced echelon forms, and the free entries of the forms are the cells of the partitions of @sec:qan-partitions-in-box.

## The field with p elements

Let $p$ be a prime. The integers modulo $p$, written $0, 1, \dots, p - 1$, with addition and multiplication modulo $p$, form a [field]{.idx} $\mathbb{F}_p$ in the sense of @def:field. The only rule that needs a prime is the inverse: each $a$ with $1 \le a \le p - 1$ has $\gcd(a, p) = 1$, so it has an inverse modulo $p$ by @prop:inverse-mod-n. A1 worked with $\mathbb{F}_2$, and showed that elimination, rank and bases work over any field with the same proofs.

The space $\mathbb{F}_p^n$ of columns of $n$ entries of $\mathbb{F}_p$ has $p^n$ vectors. A subspace $U$ of dimension $k$ has a basis $\mathbf{u}_1, \dots, \mathbf{u}_k$, and each vector of $U$ is $c_1 \mathbf{u}_1 + \dots + c_k \mathbf{u}_k$ for exactly one choice of the coefficients (@prop:unique-combination). There are $p$ choices for each coefficient, so
$$ |U| = p^{\dim U} . $$ {#eq:qan-subspace-size}
The subspaces of dimension 1 are the lines $\{c \mathbf{v} : c \in \mathbb{F}_p\}$ with $\mathbf{v} \ne \mathbf{0}$. Each line holds $p - 1$ nonzero vectors, and each nonzero vector lies on exactly one line, so $\mathbb{F}_p^n$ has $(p^n - 1)/(p - 1) = [n]_p$ lines.

## Ordered bases

::: theorem thm:qan-gl-order (Ordered bases)
Let $0 \le k \le n$. The number of sequences $(\mathbf{v}_1, \dots, \mathbf{v}_k)$ of linearly independent vectors of $\mathbb{F}_p^n$ is
$$ (p^n - 1)(p^n - p) \cdots (p^n - p^{k-1}) . $$ {#eq:qan-independent}
For $k = n$ these are the ordered bases of $\mathbb{F}_p^n$, and their number is the number of invertible $n \times n$ matrices over $\mathbb{F}_p$:
$$ |\mathrm{GL}_n(\mathbb{F}_p)| = \prod_{i=0}^{n-1} (p^n - p^i) = p^{\binom{n}{2}} (p - 1)^n \, [n]_p! . $$ {#eq:qan-gl-order}
:::

::: proof
Choose the vectors one at a time. The vector $\mathbf{v}_1$ can be any nonzero vector, in $p^n - 1$ ways. Let $\mathbf{v}_1, \dots, \mathbf{v}_i$ be independent. Their span has dimension $i$, so it has $p^i$ vectors by @eq:qan-subspace-size. The sequence stays independent after $\mathbf{v}_{i+1}$ exactly when $\mathbf{v}_{i+1}$ lies outside the span: if it lies outside, use @prop:add-vector, and if it lies inside, it is a combination of the others. So there are $p^n - p^i$ choices for $\mathbf{v}_{i+1}$, whatever the earlier choices were. Multiply the numbers of choices for $i = 0, \dots, k - 1$.

A square matrix is invertible exactly when its columns form a basis, so the invertible matrices match the ordered bases, column by column. For the last form of @eq:qan-gl-order write $p^n - p^i = p^i (p - 1) [n - i]_p$ and multiply over $i$: the powers $p^i$ give $p^{0 + 1 + \dots + (n - 1)}$, and the factors $[n - i]_p$ give $[n]_p!$.
:::

::: lean thm:qan-gl-order
:::

For $n = 2$ the theorem gives $(p^2 - 1)(p^2 - p)$ invertible matrices, which is $6$ for $p = 2$ and $48$ for $p = 3$. The set of invertible $n \times n$ matrices over a field $F$, with the product of matrices, is the [general linear group]{.idx} $\mathrm{GL}_n(F)$ of A3.

## Counting subspaces

::: theorem thm:qan-subspace-count (Subspaces over $\mathbb{F}_p$) {lean="none: needs the count of subspaces by ordered bases with `GL_k`, long"}
For $0 \le k \le n$, the number of subspaces of dimension $k$ of $\mathbb{F}_p^n$ is $\binom{n}{k}_p$, the value of the Gaussian binomial coefficient at $q = p$.
:::

::: proof
Count the pairs $(U, (\mathbf{v}_1, \dots, \mathbf{v}_k))$ of a subspace $U$ of dimension $k$ and an ordered basis of $U$. Each sequence of $k$ independent vectors is an ordered basis of exactly one $U$, its span. So the number of pairs is @eq:qan-independent. On the other hand, each $U$ has the same number of ordered bases as $\mathbb{F}_p^k$, since coordinates in a fixed basis match $U$ with $\mathbb{F}_p^k$. This number is $(p^k - 1)(p^k - p) \cdots (p^k - p^{k-1})$ by @thm:qan-gl-order. Divide:
$$ \prod_{i=0}^{k-1} \frac{p^n - p^i}{p^k - p^i} = \prod_{i=0}^{k-1} \frac{p^{n-i} - 1}{p^{k-i} - 1} = \frac{[n]_p \, [n - 1]_p \cdots [n - k + 1]_p}{[k]_p \, [k - 1]_p \cdots [1]_p} = \binom{n}{k}_p . $$
The last step multiplies the numerator and the denominator by $[n - k]_p!$.
:::

For $p = 2$ and $n = 3$ the theorem gives $\binom{3}{1}_2 = 7$ lines and $\binom{3}{2}_2 = 7$ planes. @fig:qan-fano draws them. Each line $\{\mathbf{0}, \mathbf{v}\}$ is a point, named by $\mathbf{v}$. Each plane holds three nonzero vectors, and it is drawn as a line or a circle through three points. The picture is the [Fano plane]{.idx}. Each two points lie on exactly one line, and each two lines meet in exactly one point.

::: figure fig:qan-fano {fig=d2-qan-fano width=0.7}
The 7 subspaces of dimension 1 of $\mathbb{F}_2^3$ as points, and the 7 subspaces of dimension 2 as six straight lines and one coloured circle. A point lies on a line when the subspace of dimension 1 lies in the subspace of dimension 2. The circle is the plane $x_1 + x_2 + x_3 = 0$.
:::

## Reduced echelon forms and partitions

The first proof divides. The second proof finds the coefficients of $\binom{n}{k}_q$ inside the subspaces, by naming each subspace with a matrix.

Let $U$ be a subspace of dimension $k$ of $\mathbb{F}_p^n$. Write the vectors of a basis of $U$ as the rows of a $k \times n$ matrix $A$. Its row space is $U$ and its rank is $k$. Row reduction over $\mathbb{F}_p$ turns $A$ into a matrix $R$ in reduced echelon form (@thm:rref-exists). Row operations do not change the row space, so $R$ is a $k \times n$ matrix in reduced echelon form with $k$ pivots and the row space $U$.

The matrix $R$ depends only on $U$. Let $R'$ be a second such matrix. Stack $R$ above $R'$ into a matrix $B$ with $2k$ rows. Each row of $R'$ lies in $U$, so it is a combination of the rows of $R$, and row operations clear it to zero. So $B$ has the reduced echelon form $R$ above $k$ zero rows. Exchange the two blocks and clear the rows of $R$: the same $B$ also has the reduced echelon form $R'$ above zero rows. The reduced echelon form is unique (@thm:rref-unique), so $R' = R$. Conversely, each $k \times n$ matrix in reduced echelon form with $k$ pivots is the matrix of its row space. This gives a bijection
$$ \begin{aligned} &\{\text{subspaces of dimension } k \text{ of } \mathbb{F}_p^n\} \\ &\longleftrightarrow \{k \times n \text{ matrices over } \mathbb{F}_p \text{ in reduced echelon form with } k \text{ pivots}\} . \end{aligned} $$ {#eq:qan-rref-bijection}

Now sort these matrices by their pivot columns $c_1 < c_2 < \dots < c_k$. The reduced echelon form fixes most entries. Row $i$ has a 1 in column $c_i$, zeros to the left of it, and zeros in the other pivot columns. The remaining entries of row $i$ lie to the right of $c_i$ in the columns that hold no pivot. These entries are free: each choice of them gives a matrix in reduced echelon form with the same pivots.

::: proposition prop:qan-rref-cells (The free entries form a partition) {lean="none: needs reduced echelon forms, not in Mathlib"}
Let $1 \le c_1 < \dots < c_k \le n$, and let $\lambda_i$ be the number of free entries in row $i$ of a $k \times n$ matrix in reduced echelon form with the pivot columns $c_1, \dots, c_k$. Then
$$ \lambda_i = (n - k) - (c_i - i) , $$ {#eq:qan-free-row}
and $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_k \ge 0$ is a partition that fits in the box $k \times (n - k)$. The map from the sets of pivot columns to these partitions is a bijection.
:::

::: proof
There are $n - k$ columns without a pivot. Of the columns to the left of $c_i$, there are $c_i - 1$, and $i - 1$ of them hold the pivots $c_1, \dots, c_{i-1}$. So $c_i - i$ columns without a pivot lie to the left of $c_i$, and the other $(n - k) - (c_i - i)$ lie to its right. This proves @eq:qan-free-row. Since $c_{i+1} \ge c_i + 1$, the number $c_i - i$ does not decrease with $i$, so $\lambda_i$ does not increase. Each $\lambda_i$ lies between $0$ and $n - k$, so $\lambda$ fits in the box. Conversely, $c_i = (n - k) - \lambda_i + i$ recovers the pivots from $\lambda$, and for each partition in the box these numbers are increasing and lie in $[n]$.
:::

@fig:qan-rref shows the six shapes for $k = 2$ and $n = 4$. The free entries of each shape, moved to the right end of their rows, fill the Ferrers diagram of $\lambda$. The numbers of free entries are $4, 3, 2, 2, 1, 0$, the sizes of the six partitions in the box $2 \times 2$ of @fig:qan-opening.

::: figure fig:qan-rref {fig=d2-qan-rref width=1.0}
The six $2 \times 4$ matrices in reduced echelon form with two pivots, one for each pair of pivot columns. The pivots are 1, the blank entries are 0, and the coloured stars are the free entries. Under each shape is the number of matrices of that shape over $\mathbb{F}_q$.
:::

The proposition gives a second proof of @thm:qan-subspace-count. By @eq:qan-rref-bijection, the number of subspaces is the number of matrices in reduced echelon form with $k$ pivots. A shape with the partition $\lambda$ has $|\lambda|$ free entries, each with $p$ values, so
$$ \#\{\text{subspaces of dimension } k \text{ of } \mathbb{F}_p^n\} = \sum_{\lambda \text{ fits in the box } k \times (n - k)} p^{|\lambda|} = \binom{n}{k}_p , $$
by @thm:qan-partitions-in-box. The second proof says more than the first. The coefficient of $p^m$ is the number of shapes with $m$ free entries. So the subspaces fall into classes, one for each partition $\lambda$ in the box, and the class of $\lambda$ has exactly $p^{|\lambda|}$ members. These classes are the Schubert cells of the space of all $k$-subspaces.

## A check by computer

The count of @thm:qan-subspace-count can be checked without the theory: list all sets of $k$ vectors, row reduce each set, and collect the different reduced echelon forms of rank $k$. By @eq:qan-rref-bijection each subspace appears once in the collection.

::: algorithm alg:qan-rref-enumerate (Counting subspaces by their echelon forms)
1. input: a prime $p$ and integers $0 \le k \le n$
2. $\mathcal{R} \leftarrow \varnothing$, a set of matrices
3. for each set $\{\mathbf{v}_1, \dots, \mathbf{v}_k\}$ of $k$ distinct nonzero vectors of $\mathbb{F}_p^n$:
4. | $A \leftarrow$ the $k \times n$ matrix with the rows $\mathbf{v}_1, \dots, \mathbf{v}_k$
5. | $R \leftarrow$ the reduced echelon form of $A$ over $\mathbb{F}_p$
6. | if $R$ has $k$ pivots: add $R$ to $\mathcal{R}$
7. return $|\mathcal{R}|$
:::

Each subspace of dimension $k$ has a basis of $k$ distinct nonzero vectors, so it is found, and two sets of vectors give the same $R$ exactly when they span the same subspace. The program `CountSubspaces` of `examples/D2/qbinom` runs the algorithm. Its row reduction divides by a pivot with the inverse $a^{p-2}$ modulo $p$, which is the inverse by Fermat's little theorem.

```go file=examples/D2/qbinom/qbinom.go region=rref
for c := 0; c < n && r < len(a); c++ {
    piv := -1
    for i := r; i < len(a); i++ {
        if a[i][c] != 0 {
            piv = i
            break
        }
    }
    if piv < 0 {
        continue // no pivot in column c
    }
    a[r], a[piv] = a[piv], a[r]
    inv := inverse(a[r][c], p)
    for j := range a[r] {
        a[r][j] = a[r][j] * inv % p // the pivot becomes 1
    }
    for i := range a {
        if i != r && a[i][c] != 0 {
            f := a[i][c]
            for j := range a[i] {
                a[i][j] = ((a[i][j]-f*a[r][j])%p + p) % p
            }
        }
    }
    r++
}
```

The tests compare `CountSubspaces` with $\binom{n}{k}_p$ for $p = 2, 3$ and $n \le 4$. For $p = 3$, $n = 4$ and $k = 2$ the algorithm reduces $\binom{80}{2} = 3160$ pairs of vectors and finds 130 subspaces. A second test counts the invertible matrices over $\mathbb{F}_p$ by listing all matrices, and compares the result with @eq:qan-gl-order.

The proofs of this section use only the size $p$ of the field and the rules of a field. A5 shows that a finite field with $q$ elements exists for each prime power $q$, and all the results hold with $p$ replaced by $q$. In this sense the variable $q$ of a $q$-analogue is the size of a finite field.

::: check chk:qan-subspaces
1. How many invertible $3 \times 3$ matrices are there over $\mathbb{F}_2$?
2. Find the reduced echelon form of the plane of $\mathbb{F}_2^3$ spanned by $(1, 1, 0)$ and $(0, 1, 1)$, and its partition.
3. How many subspaces of dimension 2 does $\mathbb{F}_3^4$ have with the pivot columns 1 and 3?
:::
