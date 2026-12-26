---
title: Linear independence
---

In @ex:three-vectors of Chapter 1 the vector $\mathbf{w}_3$ was a combination of $\mathbf{w}_1$ and $\mathbf{w}_2$, so it added no new direction to their span. There are two ways to say that this does not happen. The first: no vector of the list is a combination of the others. The second looks at all the vectors at once: the only combination that gives $\mathbf{0}$ is the one with all weights 0. The second form is the definition, because it is symmetric in the vectors and leads to a linear system.

::: definition def:linearly-independent (Linear independence)
Let $\mathbf{v}_1, \dots, \mathbf{v}_k$ be vectors of a vector space $V$. They are **linearly independent** when
$$ c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0} \quad\text{only for}\quad c_1 = \dots = c_k = 0 . $$
Otherwise they are linearly dependent: some combination with at least one weight $c_i \neq 0$ gives $\mathbf{0}$.
:::

The combination with all weights 0 always gives $\mathbf{0}$, and we call it the trivial combination. So the vectors are independent when the trivial combination is the only one that gives $\mathbf{0}$. A relation $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0}$ with some $c_i \neq 0$ is a dependence among the vectors. The empty list, with $k = 0$, is independent. One vector $\mathbf{v}$ is independent exactly when $\mathbf{v} \neq \mathbf{0}$, since $c\mathbf{v} = \mathbf{0}$ with $c \neq 0$ gives $\mathbf{v} = \mathbf{0}$ (@prop:scalar-rules). A list that holds $\mathbf{0}$, or holds one vector twice, is dependent: $1 \cdot \mathbf{0} = \mathbf{0}$, and $1\mathbf{v} - 1\mathbf{v} = \mathbf{0}$.

::: proposition prop:independence-criterion (Independence and the other vectors)
The vectors $\mathbf{v}_1, \dots, \mathbf{v}_k$ are linearly dependent exactly when one of them is a linear combination of the others.
:::

::: proof
Suppose $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0}$ with $c_i \neq 0$. Move the other terms to the right side and divide by $c_i$:
$$ \mathbf{v}_i = -\frac{c_1}{c_i}\mathbf{v}_1 - \dots - \frac{c_k}{c_i}\mathbf{v}_k , $$
where the sum leaves out the term with $\mathbf{v}_i$. Conversely, if $\mathbf{v}_i = \sum_{j \neq i} d_j\mathbf{v}_j$, then $\sum_{j \neq i} d_j\mathbf{v}_j - \mathbf{v}_i = \mathbf{0}$ is a dependence, with the weight $-1 \neq 0$ on $\mathbf{v}_i$.
:::

::: lean prop:independence-criterion
:::

The proposition does not say that each vector of a dependent list is a combination of the others. In the list $(1, 0)$, $(2, 0)$, $(0, 1)$ of $\mathbb{R}^2$, the first two vectors are multiples of each other, but $(0, 1)$ is not a combination of $(1, 0)$ and $(2, 0)$. @fig:dependent-planar shows three dependent vectors of the plane where each one is a combination of the other two.

::: figure fig:dependent-planar {fig=a1-dependent-planar width=0.6}
Three dependent vectors of $\mathbb{R}^2$: $\mathbf{w} = 2\mathbf{u} - \mathbf{v}$, so $2\mathbf{u} - \mathbf{v} - \mathbf{w} = \mathbf{0}$. The dashed lines build $\mathbf{w}$ from $2\mathbf{u}$ and $-\mathbf{v}$.
:::

The next fact is the tool for building independent lists one vector at a time.

::: proposition prop:add-vector (Adding a vector outside the span)
Let $\mathbf{v}_1, \dots, \mathbf{v}_k$ be linearly independent, and let $\mathbf{w}$ be a vector that is not in $\operatorname{span}(\mathbf{v}_1, \dots, \mathbf{v}_k)$. Then $\mathbf{v}_1, \dots, \mathbf{v}_k, \mathbf{w}$ are linearly independent.
:::

::: proof
Let $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k + d\mathbf{w} = \mathbf{0}$. If $d \neq 0$, then $\mathbf{w} = -(c_1/d)\mathbf{v}_1 - \dots - (c_k/d)\mathbf{v}_k$ lies in the span, which is false. So $d = 0$. Then $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0}$, and the independence of the $\mathbf{v}_i$ gives $c_1 = \dots = c_k = 0$.
:::

::: lean prop:add-vector
:::

## The test by elimination

For vectors of $\mathbb{R}^m$ the definition is a question about a homogeneous system. Put $\mathbf{v}_1, \dots, \mathbf{v}_k$ as the columns of an $m \times k$ matrix $A$. Then $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = A\mathbf{c}$, so a dependence is a nonzero solution of $A\mathbf{c} = \mathbf{0}$.

::: proposition prop:independence-test (The test by elimination)
The columns of an $m \times k$ matrix $A$ are linearly independent exactly when $N(A) = \{\mathbf{0}\}$, that is, when $\operatorname{rank} A = k$ and each column of $A$ is a pivot column.
:::

::: proof
The first part is the remark before the proposition. By @thm:rank-nullity, $A\mathbf{c} = \mathbf{0}$ has $k - \operatorname{rank} A$ special solutions, and each solution is a combination of them. So $N(A) = \{\mathbf{0}\}$ exactly when there is no special solution, that is, when $\operatorname{rank} A = k$.
:::

::: lean prop:independence-test
:::

Two consequences follow at once. More than $m$ vectors of $\mathbb{R}^m$ are always dependent, since then $A$ has more columns than rows, and @cor:more-unknowns gives a nonzero solution. And $n$ vectors of $\mathbb{R}^n$ are independent exactly when the square matrix $A$ is invertible, by @thm:invertible-elementary.

::: example ex:four-columns-independence (The matrix of Chapter 2)
The columns $\mathbf{a}_1 = (1, 2, 1)$, $\mathbf{a}_2 = (3, 6, 3)$, $\mathbf{a}_3 = (0, 1, 2)$, $\mathbf{a}_4 = (2, 7, 8)$ of @eq:free-example are dependent: there are four vectors in $\mathbb{R}^3$. The special solutions give two dependences, $-3\mathbf{a}_1 + \mathbf{a}_2 = \mathbf{0}$ and $-2\mathbf{a}_1 - 3\mathbf{a}_3 + \mathbf{a}_4 = \mathbf{0}$. The pivot columns $\mathbf{a}_1$ and $\mathbf{a}_3$ are independent: the matrix with these two columns reduces to two pivots, because its rows $(1, 0)$ and $(2, 1)$ already have them.
:::

The test works in other spaces when we compare coefficients, as @sec:span did for spans.

::: example ex:independent-polynomials (Polynomials and functions)
1. The polynomials $1 + x$, $x + x^2$ and $1 + x^2$ of $\mathcal{P}_2$ are independent. The combination $a(1 + x) + b(x + x^2) + c(1 + x^2)$ has the coefficients $a + c$, $a + b$ and $b + c$. All three are 0 only for $a = b = c = 0$: add the first and the third and subtract the second to get $2c = 0$.
2. The monomials $1, x, \dots, x^n$ are independent in $\mathcal{P}_n$, because a polynomial is the zero polynomial only when all its coefficients are 0.
3. The functions $\sin x$ and $\cos x$ are independent in $\mathcal{F}(\mathbb{R})$. If $a\sin x + b\cos x = 0$ for every $x$, then $x = 0$ gives $b = 0$, and $x = \pi/2$ gives $a = 0$.
4. The functions $1$, $\cos^2 x$ and $\sin^2 x$ are dependent, since $\cos^2 x + \sin^2 x - 1 = 0$ for every $x$.
:::

::: pitfall pit:pairwise
Three vectors can be dependent although no two of them are parallel. The vectors $(1, 0)$, $(0, 1)$ and $(1, 1)$ point in three different directions, and $(1, 0) + (0, 1) - (1, 1) = \mathbf{0}$. Independence is a property of the whole list, not of its pairs.
:::

The Lean library of this book defines independence for a list `v 0, ..., v (n-1)` as the text does, with the combination `∑ i, c i • v i`, and proves that this is Mathlib's `LinearIndependent`. It proves @prop:independence-criterion, @prop:add-vector and @prop:independence-test, the last in the form "the columns of $A$ are independent exactly when $A\mathbf{x} = \mathbf{0}$ forces $\mathbf{x} = \mathbf{0}$".

::: lean def:linearly-independent
:::

::: check chk:independence
1. Are $(1, 2, 3)$, $(2, 3, 4)$ and $(3, 4, 5)$ independent? If not, find a dependence.
2. For which numbers $t$ are $(1, t)$ and $(t, 4)$ independent in $\mathbb{R}^2$?
3. Are $x$, $x^2$ and $x(x - 1)$ independent in $\mathcal{P}_2$?
:::
