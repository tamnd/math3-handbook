---
title: Sums and intersections
---

From two subspaces of a vector space we can build new ones. Their intersection is a subspace, and so is the set of the sums of their vectors. The union is in general not a subspace. This section studies the sum and the intersection, and the case in which each vector of the sum splits into its two parts in only one way.

::: definition def:subspace-sum (Sum of two subspaces)
Let $U$ and $W$ be subspaces of a vector space $V$. The **sum of two subspaces** $U$ and $W$ is the set
$$ U + W = \{\, \mathbf{u} + \mathbf{w} : \mathbf{u} \in U, \ \mathbf{w} \in W \,\}. $$
:::

::: lean def:subspace-sum
:::

The intersection $U \cap W$ is the set of the vectors that lie in both $U$ and $W$.

::: proposition prop:sum-intersection (Sum and intersection)
Let $U$ and $W$ be subspaces of a vector space $V$. Then $U + W$ and $U \cap W$ are subspaces of $V$. The sum $U + W$ is the smallest subspace that contains $U$ and $W$, and the intersection $U \cap W$ is the largest subspace that lies inside both.
:::

::: proof
We use @thm:subspace-test. The sum contains $\mathbf{0} = \mathbf{0} + \mathbf{0}$. For two of its vectors,
$$ (\mathbf{u}_1 + \mathbf{w}_1) + (\mathbf{u}_2 + \mathbf{w}_2) = (\mathbf{u}_1 + \mathbf{u}_2) + (\mathbf{w}_1 + \mathbf{w}_2), \qquad c(\mathbf{u}_1 + \mathbf{w}_1) = c\mathbf{u}_1 + c\mathbf{w}_1 , $$
by rules 1, 2 and 7, and $\mathbf{u}_1 + \mathbf{u}_2$ and $c\mathbf{u}_1$ are in $U$, while $\mathbf{w}_1 + \mathbf{w}_2$ and $c\mathbf{w}_1$ are in $W$. So $U + W$ is a subspace. It contains each $\mathbf{u} = \mathbf{u} + \mathbf{0}$ of $U$ and each $\mathbf{w} = \mathbf{0} + \mathbf{w}$ of $W$. A subspace $X$ that contains $U$ and $W$ contains each sum $\mathbf{u} + \mathbf{w}$, by condition 2 of the test, so $U + W \subseteq X$.

The intersection contains $\mathbf{0}$, which lies in both. If $\mathbf{v}_1$ and $\mathbf{v}_2$ lie in $U$ and in $W$, then $\mathbf{v}_1 + \mathbf{v}_2$ and $c\mathbf{v}_1$ lie in $U$, since $U$ is a subspace, and in $W$ for the same reason. So $U \cap W$ is a subspace. A subspace inside both $U$ and $W$ lies inside $U \cap W$ by the definition of the intersection.
:::

::: lean prop:sum-intersection
:::

For spans the sum is easy to describe. A vector of $\operatorname{span}(\mathbf{u}_1, \dots, \mathbf{u}_k) + \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_l)$ is a combination of the $\mathbf{u}_i$ plus a combination of the $\mathbf{w}_j$, which is a combination of the joined list. So
$$ \operatorname{span}(\mathbf{u}_1, \dots, \mathbf{u}_k) + \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_l) = \operatorname{span}(\mathbf{u}_1, \dots, \mathbf{u}_k, \mathbf{w}_1, \dots, \mathbf{w}_l). $$ {#eq:sum-of-spans}
In particular, the sum of the two lines $U = \operatorname{span}(\mathbf{u})$ and $W = \operatorname{span}(\mathbf{w})$ in $\mathbb{R}^3$ is $\operatorname{span}(\mathbf{u}, \mathbf{w})$. When neither vector is a multiple of the other, this is the plane through the origin that holds both lines, as in @fig:sum-of-lines.

::: figure fig:sum-of-lines {fig=a1-sum-of-lines width=0.7}
The sum of two lines $U$ and $W$ through the origin in $\mathbb{R}^3$ is the plane that holds both. Each vector $\mathbf{u} + \mathbf{w}$ of the plane is a vector of $U$ plus a vector of $W$.
:::

Intersections come from equations. If $U$ and $W$ are given by homogeneous linear equations, then $U \cap W$ is given by all the equations together. In terms of matrices, $N(A) \cap N(B) = N\left(\begin{bmatrix} A \\ B \end{bmatrix}\right)$, where the matrix on the right has the rows of $A$ and then the rows of $B$.

::: example ex:two-planes (Two planes meet in a line)
Let $U$ be the plane $x + y + z = 0$ and $W$ the plane $x - y = 0$ in $\mathbb{R}^3$. A vector lies in $U \cap W$ when it solves both equations. The second gives $y = x$, and then the first gives $z = -2x$. So
$$ U \cap W = \{\, (x, x, -2x) : x \in \mathbb{R} \,\} = \operatorname{span}((1, 1, -2)), $$
the line of @fig:intersection-planes. The sum $U + W$ is all of $\mathbb{R}^3$. The vector $(1, -1, 0)$ of $U$ is not in $W$, so $U + W$ is a subspace that is larger than the plane $W$. By @rem:subspaces-of-r3 the only such subspace is $\mathbb{R}^3$.
:::

::: figure fig:intersection-planes {fig=a1-intersection-planes width=0.7}
The planes $x + y + z = 0$ and $x - y = 0$ meet in the line spanned by $(1, 1, -2)$. The marked point is $\tfrac12 (1, 1, -2)$.
:::

The union $U \cup W$ is in general not a subspace. The union of the two axes in panel (c) of @fig:subspace-or-not fails condition 2 of the test. In fact the union of two subspaces is a subspace only when one of them contains the other (@exr:union-of-two). The sum $U + W$ is the subspace that takes the place of the union: it is the smallest subspace that contains it.

## Direct sums

Each vector of $U + W$ is a sum $\mathbf{u} + \mathbf{w}$, but the two parts need not be unique. Take two planes through the origin in $\mathbb{R}^3$ that meet in a line. A vector $\mathbf{v}$ on the line is $\mathbf{v} + \mathbf{0}$ and also $\mathbf{0} + \mathbf{v}$, with the first term in the first plane and the second in the second plane both times. The sums in which the parts are unique deserve a name.

::: definition def:direct-sum-two (Direct sum of two subspaces)
Let $U$ and $W$ be subspaces of a vector space $V$. The sum $U + W$ is direct when each vector of $U + W$ is $\mathbf{u} + \mathbf{w}$ with $\mathbf{u}$ in $U$ and $\mathbf{w}$ in $W$ in only one way. We then write $U \oplus W$ for the sum. If the sum is direct and $U + W = V$, we say that $V$ is the **direct sum** of $U$ and $W$, and we write $V = U \oplus W$.
:::

::: lean def:direct-sum-two
:::

The next theorem turns the uniqueness of every splitting into a test on one subspace.

::: theorem thm:direct-sum-criterion (Direct sum criterion)
Let $U$ and $W$ be subspaces of a vector space $V$. The sum $U + W$ is direct if and only if $U \cap W = \{\mathbf{0}\}$. So $V = U \oplus W$ if and only if $U \cap W = \{\mathbf{0}\}$ and $U + W = V$.
:::

::: proof
Suppose the sum is direct, and let $\mathbf{v}$ be in $U \cap W$. Then $\mathbf{v} = \mathbf{v} + \mathbf{0}$ with $\mathbf{v}$ in $U$ and $\mathbf{0}$ in $W$, and $\mathbf{v} = \mathbf{0} + \mathbf{v}$ with $\mathbf{0}$ in $U$ and $\mathbf{v}$ in $W$. The two splittings must agree, so $\mathbf{v} = \mathbf{0}$.

Suppose now that $U \cap W = \{\mathbf{0}\}$, and let $\mathbf{u}_1 + \mathbf{w}_1 = \mathbf{u}_2 + \mathbf{w}_2$ with $\mathbf{u}_1$, $\mathbf{u}_2$ in $U$ and $\mathbf{w}_1$, $\mathbf{w}_2$ in $W$. Then
$$ \mathbf{u}_1 - \mathbf{u}_2 = \mathbf{w}_2 - \mathbf{w}_1 . $$
The left side is in $U$ and the right side is in $W$, so both lie in $U \cap W$ and are $\mathbf{0}$. Hence $\mathbf{u}_1 = \mathbf{u}_2$ and $\mathbf{w}_1 = \mathbf{w}_2$. The second sentence of the theorem follows from the first and the definition.
:::

::: example ex:direct-sums (Direct sums)
1. Two different lines through the origin in $\mathbb{R}^2$. For $U = \operatorname{span}((1, 0))$ and $W = \operatorname{span}((1, 1))$, a vector $t(1, 0) = s(1, 1)$ in both has $s = 0$ from the second entry, and then $t = 0$. So $U \cap W = \{\mathbf{0}\}$. Each $(x, y)$ is $(x - y)(1, 0) + y(1, 1)$, so $U + W = \mathbb{R}^2$ and $\mathbb{R}^2 = U \oplus W$.
2. In $\mathbb{R}^3$, the $xy$-plane and the $z$-axis: $(x, y, z) = (x, y, 0) + (0, 0, z)$, and only $\mathbf{0}$ lies in both. So $\mathbb{R}^3$ is the direct sum of a plane and a line.
3. Symmetric and skew-symmetric matrices. By @exr:symmetric-split, each square matrix is $A = \tfrac12(A + A^{\mathsf T}) + \tfrac12(A - A^{\mathsf T})$, a symmetric matrix plus a skew-symmetric one. A matrix that is both has $A = A^{\mathsf T} = -A$, so $A = 0$. Hence $\mathbb{R}^{n \times n}$ is the direct sum of the symmetric and the skew-symmetric matrices.
4. Even and odd functions. A function $f$ in $\mathcal{F}(\mathbb{R})$ is even when $f(-x) = f(x)$ for all $x$, and odd when $f(-x) = -f(x)$. Both kinds form subspaces, and
$$ f(x) = \frac{f(x) + f(-x)}{2} + \frac{f(x) - f(-x)}{2} $$
splits $f$ into an even part and an odd part. A function that is both even and odd has $f(x) = f(-x) = -f(x)$, so it is 0. Thus $\mathcal{F}(\mathbb{R})$ is the direct sum of the even and the odd functions. For $f(x) = e^x$ the two parts are $\tfrac12(e^x + e^{-x})$ and $\tfrac12(e^x - e^{-x})$.
:::

Examples 3 and 4 have the same pattern. An operation that, done twice, gives back the start, here the transpose and the change $x \mapsto -x$, splits the space into the vectors that it keeps and the vectors that it negates. @exr:even-odd follows the pattern further.

::: pitfall pit:three-lines
For three or more subspaces, it is not enough that each two of them meet only in $\mathbf{0}$. The lines through $(1, 0)$, $(0, 1)$ and $(1, 1)$ in $\mathbb{R}^2$ meet two at a time only in $\mathbf{0}$. Yet
$$ (1, 0) + (0, 1) + (-1, -1) = \mathbf{0} = \mathbf{0} + \mathbf{0} + \mathbf{0} $$
writes $\mathbf{0}$ in two ways as a sum of vectors from the three lines. The right condition for many subspaces uses the linear independence of Chapter 5.
:::

The Lean library of this book defines $U + W$ as a set of sums, as in the text, and proves that it equals the Mathlib supremum `U ⊔ W`. Mathlib writes `U ⊓ W` for $U \cap W$, `⊥` for $\{\mathbf{0}\}$ and `IsCompl U W` for $V = U \oplus W$. The tied theorem proves both parts of @thm:direct-sum-criterion in these terms.

::: lean thm:direct-sum-criterion
:::

::: check chk:sums
1. In $\mathbb{R}^3$, let $U$ be the $x$-axis and $W$ the plane $z = 0$. What are $U + W$ and $U \cap W$? Is the sum direct?
2. In $\mathcal{P}_2$, let $U$ hold the constant polynomials and $W$ the polynomials with $p(0) = 0$. Show that $\mathcal{P}_2 = U \oplus W$.
3. Split $(3, 1)$ into a vector of $\operatorname{span}((1, 0))$ and a vector of $\operatorname{span}((1, 1))$.
:::
