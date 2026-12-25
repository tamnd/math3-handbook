---
title: The null space property
---

Two vectors have the same data exactly when their difference lies in the null space of $A$. So the null space decides which method can work. The proof of @thm:sprs-basis-pursuit used one property of it, and now we give this property a name.

::: definition def:cpsr-null-space-property (Null space property)
An $m \times N$ matrix $A$ has the **null space property** of order $k$ if every vector $h \ne 0$ with $Ah = 0$ satisfies
$$ \lVert h_S \rVert_1 < \tfrac12 \lVert h \rVert_1 \quad \text{for every set } S \text{ of at most } k \text{ indices.} $$ {#eq:cpsr-nsp}
:::

::: lean def:cpsr-null-space-property
:::

It is enough to look at the set $S$ of the $k$ largest entries of $h$. So the property says that a nonzero vector of the null space never has half of its 1-norm in $k$ entries. Since $\lVert h \rVert_1 = \lVert h_S \rVert_1 + \lVert h_{S^c} \rVert_1$, an equivalent form is $\lVert h_S \rVert_1 < \lVert h_{S^c} \rVert_1$.

::: theorem thm:cpsr-null-space (Recovery and the null space)
Let $A$ be an $m \times N$ matrix over $\mathbb{K}$. The following are equivalent.

1. $A$ has the null space property of order $k$.
2. Every $k$-sparse vector $x \in \mathbb{K}^N$ is the only solution of basis pursuit for $y = Ax$.
:::

::: proof
From 1 to 2. Let $x$ be $k$-sparse with the support $S$, and let $Az = Ax$ with $z \ne x$. Then $h = z - x$ is a nonzero vector of the null space. The computation in @eq:sprs-bp-step holds for every matrix, and it gives
$$ \lVert z \rVert_1 \ge \lVert x \rVert_1 + \lVert h \rVert_1 - 2 \lVert h_S \rVert_1 > \lVert x \rVert_1 . $$

From 2 to 1. Let $Ah = 0$ with $h \ne 0$, and let $S$ have at most $k$ elements. The vector $h_S$ is $k$-sparse, and $A h_S = A(-h_{S^c})$, because $h_S + h_{S^c} = h$. Also $h_S \ne -h_{S^c}$, since the difference of the two sides is $h$. By 2, $h_S$ is the only solution of basis pursuit for its data. So $\lVert h_S \rVert_1 < \lVert h_{S^c} \rVert_1$.
:::

::: lean thm:cpsr-null-space
:::

So the property is the exact answer, for all $k$-sparse vectors at once. It depends only on the null space. We may change the rows of $A$ to other rows that span the same space, and basis pursuit recovers the same vectors.

::: example ex:cpsr-null-space (Two matrices with two rows)
Let
$$ A = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix} , \qquad B = \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \end{pmatrix} . $$
The null space of $A$ holds the multiples of $h = (1, 1, -1)$. One entry has the size $1$, and half of the 1-norm is $\frac32$. So $A$ has the null space property of order $1$. It does not have it of order $2$, since $2 \ge \frac32$. For example, $(1, 1, 0)$ and $(0, 0, 1)$ have the same data, and the second vector has the smaller 1-norm.

The null space of $B$ holds the multiples of $h = (2, 1, -1)$. The first entry has the size $2$, and half of the 1-norm is also $2$. So the strict inequality fails, and $B$ does not have the property of order $1$. The vector $(2, 0, 0)$ is a solution of basis pursuit for its data, but $(0, -1, 1)$ is another one.
:::

In the plane one can see the property. @fig:cpsr-null-space shows a matrix with one row.

::: figure fig:cpsr-null-space {fig=c6-cpsr-null-space width=0.9}
The matrix $(1 \ \ 2)$ with the null space spanned by $(2, -1)$. Left: the line of the solutions through $x = (0, 1)$ meets the ball $\lVert z \rVert_1 \le 1$ only in $x$. Right: the line through $x = (2, 0)$ enters the ball $\lVert z \rVert_1 \le 2$, so basis pursuit finds another solution, $(0, 1)$.
:::

Basis pursuit recovers $x$ when the line of the solutions touches the ball of $x$ only at $x$. For the matrix $(1 \ \ 2)$ this holds at the corners on the second axis and fails at the corners on the first one.

A certificate as in @prop:sprs-dual-certificate speaks about one vector $x$. The null space property speaks about all $k$-sparse vectors, and for this reason it is hard to check. The definition asks about every direction in a space of dimension $N - m$ and every set of $k$ indices. We need a condition that implies the property and that we can prove for a class of matrices.

::: check chk:cpsr-null-space
1. Why can no $1 \times 2$ matrix have the null space property of order $1$?
2. Show that the null space property of order $k$ implies $\operatorname{spark}(A) > 2k$ for $N > m$.
3. The null space of $A$ is spanned by $(1, 1, 1, 1, 1)$. For which orders does $A$ have the property?
:::
