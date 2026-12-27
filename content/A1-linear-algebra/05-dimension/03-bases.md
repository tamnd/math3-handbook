---
title: Bases
---

A spanning list reaches every vector of the space. An independent list has no vector to spare. A list with both properties is a basis, and it is the smallest list that describes the whole space.

::: definition def:basis (Basis)
A **basis** of a vector space $V$ is a list $\mathbf{v}_1, \dots, \mathbf{v}_n$ of vectors of $V$ that is linearly independent and spans $V$.
:::

The order of the vectors does not matter for the definition, but we keep a basis as a list, because the coordinates of @sec:coordinate-vectors depend on the order. The zero space $\{\mathbf{0}\}$ has the empty list as its basis: the empty list is independent, and its span is $\{\mathbf{0}\}$.

::: definition def:standard-basis (Standard basis)
The **standard basis** of $\mathbb{R}^n$ is the list $\mathbf{e}_1, \dots, \mathbf{e}_n$, where $\mathbf{e}_i$ has the entry 1 at place $i$ and 0 at the other places.
:::

::: lean def:standard-basis
:::

The vectors $\mathbf{e}_i$ are the columns of the identity matrix $I_n$. The combination $x_1\mathbf{e}_1 + \dots + x_n\mathbf{e}_n$ is the vector $(x_1, \dots, x_n)$, so it is $\mathbf{0}$ only when all the $x_i$ are 0, and each vector of $\mathbb{R}^n$ is such a combination. So the list is a basis. The same holds over any field $\mathbb{F}$, for $\mathbb{F}^n$.

::: example ex:bases (Bases of the spaces of Chapter 4)
1. The monomials $1, x, \dots, x^n$ are a basis of $\mathcal{P}_n$. They span it by the definition of $\mathcal{P}_n$, and @ex:independent-polynomials shows that they are independent.
2. The $mn$ matrices $E_{ij}$, with the entry 1 at place $(i, j)$ and 0 at the other places, are a basis of $\mathbb{R}^{m \times n}$. A combination $\sum c_{ij}E_{ij}$ is the matrix with the entries $c_{ij}$.
3. The plane $x + y + z = 0$ in $\mathbb{R}^3$ is the null space of $\begin{bmatrix} 1 & 1 & 1 \end{bmatrix}$. Its special solutions $(-1, 1, 0)$ and $(-1, 0, 1)$ are a basis of the plane.
4. The columns $(1, 2)$ and $(3, 4)$ of an invertible matrix are a basis of $\mathbb{R}^2$. So are $(1, 0)$ and $(1, 1)$. A space has many bases.
:::

Example 3 is a case of a general fact. The special solutions of $A\mathbf{x} = \mathbf{0}$ span $N(A)$, as @sec:homogeneous showed. They are also independent: the special solution of the free variable $x_j$ has the entry 1 at place $j$ and the entry 0 at the places of the other free variables. So a combination of the special solutions has at the place of $x_j$ the weight of the special solution of $x_j$, and it is $\mathbf{0}$ only when all the weights are 0. So the special solutions are a basis of $N(A)$.

The two halves of the definition say different things about the combinations $c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$. Spanning says that each vector is such a combination. Independence says that the combination is unique.

::: proposition prop:unique-combination (One combination for each vector)
The list $\mathbf{v}_1, \dots, \mathbf{v}_n$ is a basis of $V$ exactly when each vector $\mathbf{x}$ of $V$ is a combination $\mathbf{x} = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$ for exactly one list of weights $c_1, \dots, c_n$.
:::

::: proof
Let the list be a basis. Each $\mathbf{x}$ is a combination, since the list spans $V$. If $\mathbf{x} = \sum c_i\mathbf{v}_i = \sum d_i\mathbf{v}_i$, then subtraction gives $\sum (c_i - d_i)\mathbf{v}_i = \mathbf{0}$, and independence gives $c_i = d_i$ for each $i$. Conversely, if each $\mathbf{x}$ is a combination in exactly one way, then the list spans $V$. For $\mathbf{x} = \mathbf{0}$ the one way is the trivial combination, so the list is independent.
:::

::: lean prop:unique-combination
:::

## Spaces with a finite basis

Not every vector space has a finite spanning list. The space $\mathcal{P}$ of all polynomials has none: the third part of @ex:exchange-uses showed that no $n$ polynomials span $\mathcal{P}$. The spaces with a finite spanning list have a name.

::: definition def:finite-dimensional (Finite-dimensional space)
A vector space $V$ is **finite-dimensional** when some finite list of vectors spans $V$. Otherwise $V$ is infinite-dimensional.
:::

::: lean def:finite-dimensional
:::

The spaces $\mathbb{R}^n$, $\mathcal{P}_n$ and $\mathbb{R}^{m \times n}$ are finite-dimensional. The spaces $\mathcal{P}$ and $\mathcal{F}(\mathbb{R})$ are infinite-dimensional. For $\mathcal{F}(\mathbb{R})$, suppose that $n$ functions span it. The $n + 1$ monomials $1, x, \dots, x^n$ are independent functions in their span, and this contradicts the exchange lemma. This book works almost always in finite-dimensional spaces. The next theorem gives each of them a basis, in two ways.

::: theorem thm:basis-exists (Bases exist)
Let $V$ be a finite-dimensional vector space.

1. Each finite list that spans $V$ contains a basis of $V$.
2. Each linearly independent list of vectors of $V$ can be extended to a basis of $V$.
:::

::: proof
For part 1, let $\mathbf{w}_1, \dots, \mathbf{w}_n$ span $V$. Go through the list in order. Keep $\mathbf{w}_j$ when it is not in the span of the vectors kept before it, and drop it when it is. At each step the kept vectors are independent, by @prop:add-vector. A dropped vector is a combination of kept vectors, so by @eq:span-extra the kept vectors span the same space as all the vectors seen so far. At the end the kept vectors are independent and span $V$.

For part 2, let $\mathbf{u}_1, \dots, \mathbf{u}_m$ be independent, and let $\mathbf{w}_1, \dots, \mathbf{w}_n$ span $V$. The list $\mathbf{u}_1, \dots, \mathbf{u}_m, \mathbf{w}_1, \dots, \mathbf{w}_n$ spans $V$. Apply the method of part 1 to it. No $\mathbf{u}_j$ is in the span of $\mathbf{u}_1, \dots, \mathbf{u}_{j-1}$, by @prop:independence-criterion, so all the $\mathbf{u}_j$ are kept. The result is a basis that starts with $\mathbf{u}_1, \dots, \mathbf{u}_m$.
:::

::: lean thm:basis-exists
:::

The exchange lemma bounds the independent lists: when $n$ vectors span $V$, each independent list in $V$ has at most $n$ vectors. It follows that each subspace of a finite-dimensional space is finite-dimensional. To see this, extend an independent list in the subspace $W$ by one vector of $W$ outside its span, while there is one. By @prop:add-vector the list stays independent, and by the exchange lemma this stops after at most $n$ steps, with a list that spans $W$.

## Bases by elimination

In $\mathbb{R}^m$ the proof of @thm:basis-exists becomes a computation. Put $\mathbf{w}_1, \dots, \mathbf{w}_n$ as the columns of a matrix $A$. Then the span of the $\mathbf{w}_j$ is the column space $C(A)$, and the question "is $\mathbf{w}_j$ in the span of the columns before it?" has its answer in the echelon form of $A$.

::: algorithm alg:pivot-columns-basis (Basis of a column space)
1. reduce $A$ to its reduced echelon form $R$
2. let $j_1 < \dots < j_r$ be the pivot columns of $R$
3. return the columns $j_1, \dots, j_r$ of $A$
:::

The algorithm returns columns of $A$, not of $R$. Row operations change the column space, but they do not change the null space, by @thm:row-operations-preserve. A vector $\mathbf{c}$ in $N(A) = N(R)$ is a dependence among the columns of $A$ and also among the columns of $R$, with the same weights. So the dependences among the columns of $A$ are the dependences among the columns of $R$. In $R$ the pivot columns are distinct standard vectors, so they are independent, and each other column is a combination of the pivot columns to its left. The same holds for the columns of $A$, so the pivot columns of $A$ are a basis of $C(A)$. This is the method of part 1 of the proof, with all the steps done by one elimination.

For the matrix of @ex:four-columns-independence the pivot columns are 1 and 3. So $(1, 2, 1)$ and $(0, 1, 2)$ are a basis of the column space, a plane in $\mathbb{R}^3$. The Go function `PivotColumns` uses the function `RREF` of @sec:row-reduction to find the pivots and then copies those columns of $A$.

```go file=examples/A1/rref/basis.go region=pivotcols
_, pivots := RREF(a, tol) // only the places of the pivots are needed
basis := make([][]float64, len(pivots))
for k, j := range pivots {
    col := make([]float64, len(a))
    for i := range a {
        col[i] = a[i][j] // column j of a itself, not of rref(a)
    }
    basis[k] = col
}
return pivots, basis
```

Part 2 of the theorem becomes a computation in the same way. Put the independent vectors first and the standard basis after them, and keep the pivot columns.

::: algorithm alg:extend-basis (Extending to a basis)
1. let $A$ be the $m \times (k + m)$ matrix with the columns $\mathbf{u}_1, \dots, \mathbf{u}_k, \mathbf{e}_1, \dots, \mathbf{e}_m$
2. return the pivot columns of $A$, found by @alg:pivot-columns-basis
:::

The columns of $A$ span $\mathbb{R}^m$, because the $\mathbf{e}_i$ do, so the pivot columns are a basis of $\mathbb{R}^m$. The $\mathbf{u}_j$ are independent, so none is a combination of the columns to its left, and each of them is a pivot column.

```go file=examples/A1/rref/basis.go region=extend
k := len(vs)
a := make(Matrix, m) // the columns v_1, ..., v_k, e_1, ..., e_m
for i := 0; i < m; i++ {
    a[i] = make([]float64, k+m)
    for j, v := range vs {
        a[i][j] = v[i]
    }
    a[i][k+i] = 1
}
_, basis := PivotColumns(a, tol)
return basis
```

::: example ex:extend-run (Extending two vectors of $\mathbb{R}^3$)
Extend $\mathbf{u}_1 = (1, 1, 0)$ and $\mathbf{u}_2 = (0, 1, 1)$ to a basis of $\mathbb{R}^3$. Elimination on the matrix with the columns $\mathbf{u}_1, \mathbf{u}_2, \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ gives
$$ \begin{bmatrix} 1 & 0 & 1 & 0 & 0 \\ 1 & 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 & 1 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 0 & 0 & 1 & -1 \\ 0 & 1 & 0 & 0 & 1 \\ 0 & 0 & 1 & -1 & 1 \end{bmatrix} . $$
The pivot columns are 1, 2 and 3, so the basis is $\mathbf{u}_1, \mathbf{u}_2, \mathbf{e}_1$. The exchange of @ex:exchange-run gave $\mathbf{u}_1, \mathbf{u}_2, \mathbf{e}_3$ instead. Both are bases of $\mathbb{R}^3$ that extend $\mathbf{u}_1, \mathbf{u}_2$.
:::

The Lean library of this book defines a basis as the text does, an independent list `v : Fin n → V` that spans, and shows that each such list gives a Mathlib `Basis`. It proves @prop:unique-combination for these lists. It proves @thm:basis-exists for sets of vectors in any vector space, through Mathlib: each spanning set contains an independent spanning set, and each independent set lies in one.

::: lean def:basis
:::

::: check chk:bases
1. Is $(1, 2)$, $(2, 4)$ a basis of $\mathbb{R}^2$? Is $(1, 2)$, $(2, 1)$, $(1, 1)$?
2. Find a basis of the plane $x - 2y + z = 0$ in $\mathbb{R}^3$.
3. Is the space of all sequences $(a_1, a_2, \dots)$ of real numbers finite-dimensional?
:::
