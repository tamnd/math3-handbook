---
title: Dimension
---

A space has many bases. The plane $\mathbb{R}^2$ has the basis $\mathbf{e}_1, \mathbf{e}_2$ and the basis $(1, 2), (3, 4)$, and infinitely many others. All of them have two vectors. The exchange lemma shows that this is true in every finite-dimensional space, and so the number of vectors in a basis is a property of the space.

::: theorem thm:dimension-well-defined (All bases have the same length)
Let $\mathbf{u}_1, \dots, \mathbf{u}_m$ and $\mathbf{w}_1, \dots, \mathbf{w}_n$ be two bases of a vector space $V$. Then $m = n$.
:::

::: proof
The $\mathbf{u}_i$ are independent, and they lie in the span of the $\mathbf{w}_j$, which is $V$. So $m \le n$ by @thm:exchange. The same argument with the two bases in the other roles gives $n \le m$.
:::

::: lean thm:dimension-well-defined
:::

::: definition def:dimension (Dimension)
The **dimension** of a finite-dimensional vector space $V$ is the number of vectors in a basis of $V$. We write it $\dim V$.
:::

By @thm:basis-exists each finite-dimensional space has a basis, and by @thm:dimension-well-defined all its bases give the same number. The zero space has the empty basis, so $\dim \{\mathbf{0}\} = 0$.

::: example ex:dimensions (Dimensions of known spaces)
1. $\dim \mathbb{R}^n = n$, by the standard basis. Over any field, $\dim \mathbb{F}^n = n$.
2. $\dim \mathcal{P}_n = n + 1$, by the basis $1, x, \dots, x^n$. The count includes the constant polynomial 1.
3. $\dim \mathbb{R}^{m \times n} = mn$, by the basis $E_{ij}$ of @ex:bases.
4. The plane $x + y + z = 0$ has dimension 2, and each line through $\mathbf{0}$ has dimension 1.
5. The Hamming code of @sec:other-fields is a subspace of $\mathbb{F}_2^7$ of dimension 4. Its 4 special solutions are a basis, and the $2^4 = 16$ combinations of them are the 16 code words.
:::

The last example shows a use of dimension over a finite field. A subspace of $\mathbb{F}_2^n$ of dimension $d$ has exactly $2^d$ vectors, because by @prop:unique-combination each vector is one combination of the $d$ basis vectors, with each weight 0 or 1.

## Dimension and the rank

@sec:bases found a basis of the null space and of the column space of a matrix: the special solutions, and the pivot columns. There are $n - r$ special solutions and $r$ pivot columns, where $r = \operatorname{rank} A$. So for an $m \times n$ matrix
$$ \dim C(A) = \operatorname{rank} A , \qquad \dim N(A) = n - \operatorname{rank} A . $$ {#eq:dim-column-null}
@thm:rank-nullity now reads $\dim C(A) + \dim N(A) = n$. This form uses only the spaces $C(A)$ and $N(A)$. Chapter 2 counted pivots, and the count could have depended on the order of the row operations; @thm:rref-unique showed that it does not. The dimension gives a second reason, since $\dim C(A)$ depends only on the columns.

## Subspaces

A subspace cannot be larger than the space that holds it. The next proposition makes this exact.

::: proposition prop:subspace-dimension (Dimension of a subspace)
Let $W$ be a subspace of a finite-dimensional space $V$. Then $W$ is finite-dimensional and $\dim W \le \dim V$. If $\dim W = \dim V$, then $W = V$.
:::

::: proof
@sec:bases showed that $W$ is finite-dimensional. A basis of $W$ is an independent list in $V$, so by @thm:basis-exists it extends to a basis of $V$. So $\dim W \le \dim V$. If $\dim W = \dim V$, the extension adds no vector, so the basis of $W$ spans $V$, and $W = V$.
:::

::: lean prop:subspace-dimension
:::

@rem:subspaces-of-r3 listed the subspaces of $\mathbb{R}^3$ that we knew: $\{\mathbf{0}\}$, the lines and the planes through $\mathbf{0}$, and $\mathbb{R}^3$. Now we know that there are no others. A subspace of $\mathbb{R}^3$ has dimension 0, 1, 2 or 3. A subspace of dimension 1 is the span of one nonzero vector, a line. A subspace of dimension 2 is the span of two independent vectors, a plane. A subspace of dimension 3 is $\mathbb{R}^3$ by @prop:subspace-dimension. @fig:subspace-lattice shows one chain of the four kinds.

::: figure fig:subspace-lattice {fig=a1-subspace-lattice width=0.95}
A chain of subspaces of $\mathbb{R}^3$, one of each dimension. (a) The zero space, dimension 0. (b) A line, dimension 1. (c) A plane that holds the line, dimension 2. (d) The whole space, dimension 3. By @prop:subspace-dimension the dimension grows at each step where the subspace grows.
:::

## Counting is enough

In a space of known dimension $n$, a list of $n$ vectors needs only one of the two properties of a basis. This saves half the work.

::: corollary cor:n-vectors-basis (Testing a basis by counting)
Let $\dim V = n$, and let $\mathbf{v}_1, \dots, \mathbf{v}_n$ be $n$ vectors of $V$.

1. If they are linearly independent, they are a basis of $V$.
2. If they span $V$, they are a basis of $V$.
:::

::: proof
For part 1, extend the list to a basis by @thm:basis-exists. The basis has $n$ vectors by @thm:dimension-well-defined, so the extension adds no vector, and the list is a basis. For part 2, the list contains a basis by @thm:basis-exists. That basis has $n$ vectors, so it is the whole list.
:::

::: lean cor:n-vectors-basis
:::

Together with @thm:exchange this gives three rules for a space of dimension $n$. More than $n$ vectors are dependent. Fewer than $n$ vectors do not span. And exactly $n$ vectors are a basis when they are independent, or when they span. For $\mathbb{R}^n$ the third rule repeats a part of @thm:invertible-elementary: when the $n$ columns of a square matrix $A$ are independent, $A$ is invertible, and so $A\mathbf{x} = \mathbf{b}$ has a solution for each $\mathbf{b}$.

::: example ex:counting (Bases by counting)
1. The vectors $(1, 2, 3)$, $(0, 1, 2)$ and $(0, 0, 1)$ are a basis of $\mathbb{R}^3$. They are independent: in a dependence $a(1, 2, 3) + b(0, 1, 2) + c(0, 0, 1) = \mathbf{0}$ the first entry gives $a = 0$, then the second gives $b = 0$, then the third gives $c = 0$.
2. The polynomials $1$, $1 + x$ and $(1 + x)^2$ are a basis of $\mathcal{P}_2$. They have the degrees 0, 1 and 2, and by the same argument from the top degree down they are independent.
3. The matrices $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, $\begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$ span the space of symmetric $2 \times 2$ matrices, and they are independent. So that space has dimension 3, and any 3 independent symmetric $2 \times 2$ matrices are a basis of it.
:::

The Lean library of this book defines $\dim V$ as Mathlib's `Module.finrank`, the length of a basis. It proves @thm:dimension-well-defined from its own @thm:exchange, and it proves @prop:subspace-dimension and @cor:n-vectors-basis from Mathlib's facts about `finrank`.

::: lean def:dimension
:::

::: check chk:dimension
1. What is the dimension of the space of $3 \times 3$ upper triangular matrices?
2. Do the vectors $(1, 1, 0, 0)$, $(0, 1, 1, 0)$ and $(0, 0, 1, 1)$ span $\mathbb{R}^4$?
3. A subspace $W$ of $\mathcal{P}_3$ holds $1$, $x$, $x^2$ and $x^3 + x$. What is $W$?
:::
