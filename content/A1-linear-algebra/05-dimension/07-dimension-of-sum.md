---
title: The dimension of a sum
---

@sec:subspace-sums built the sum $U + W$ and the intersection $U \cap W$ of two subspaces. In $\mathbb{R}^3$ two different planes through $\mathbf{0}$ always meet in a line, as in @fig:intersection-planes, and their sum is all of $\mathbb{R}^3$. Two lines through $\mathbf{0}$ need not meet outside $\mathbf{0}$. Dimension explains the difference: a count of dimensions forces the planes to meet.

::: theorem thm:dimension-of-sum (Dimension of a sum)
Let $U$ and $W$ be subspaces of a finite-dimensional vector space $V$. Then
$$ \dim (U + W) + \dim (U \cap W) = \dim U + \dim W . $$
:::

::: proof
The subspace $U \cap W$ has a basis $\mathbf{z}_1, \dots, \mathbf{z}_k$, by @prop:subspace-dimension and @thm:basis-exists. It is independent in $U$, so it extends to a basis $\mathbf{z}_1, \dots, \mathbf{z}_k, \mathbf{u}_1, \dots, \mathbf{u}_p$ of $U$. In the same way it extends to a basis $\mathbf{z}_1, \dots, \mathbf{z}_k, \mathbf{w}_1, \dots, \mathbf{w}_q$ of $W$. So $\dim (U \cap W) = k$, $\dim U = k + p$ and $\dim W = k + q$. We show that the list
$$ \mathbf{z}_1, \dots, \mathbf{z}_k, \ \mathbf{u}_1, \dots, \mathbf{u}_p, \ \mathbf{w}_1, \dots, \mathbf{w}_q $$
is a basis of $U + W$. Then $\dim (U + W) = k + p + q$, and the formula follows: $(k + p + q) + k = (k + p) + (k + q)$.

The list spans $U + W$. Each vector of $U + W$ is $\mathbf{u} + \mathbf{w}$ with $\mathbf{u}$ a combination of the $\mathbf{z}_i$ and the $\mathbf{u}_i$, and $\mathbf{w}$ a combination of the $\mathbf{z}_i$ and the $\mathbf{w}_i$.

The list is independent. Let
$$ a_1\mathbf{z}_1 + \dots + a_k\mathbf{z}_k + b_1\mathbf{u}_1 + \dots + b_p\mathbf{u}_p + c_1\mathbf{w}_1 + \dots + c_q\mathbf{w}_q = \mathbf{0} . $$
The vector $\mathbf{y} = c_1\mathbf{w}_1 + \dots + c_q\mathbf{w}_q$ is in $W$. By the equation it is also $-\sum a_i\mathbf{z}_i - \sum b_i\mathbf{u}_i$, which is in $U$. So $\mathbf{y}$ is in $U \cap W$, and $\mathbf{y} = d_1\mathbf{z}_1 + \dots + d_k\mathbf{z}_k$ for some weights $d_i$. Then $\sum c_i\mathbf{w}_i - \sum d_i\mathbf{z}_i = \mathbf{0}$ is a combination of the basis of $W$, so all the $c_i$ and $d_i$ are 0. Now the equation reads $\sum a_i\mathbf{z}_i + \sum b_i\mathbf{u}_i = \mathbf{0}$, a combination of the basis of $U$, so all the $a_i$ and $b_i$ are 0.
:::

The formula looks like the count of the elements of a union of two finite sets, $|S \cup T| + |S \cap T| = |S| + |T|$. The proof is the same count, made on bases. The analogy stops at three subspaces: the formula for three finite sets has no version for dimensions (@exr:three-lines).

With @thm:direct-sum-criterion the theorem gives a test for a direct sum by counting: the sum $U + W$ is direct exactly when $\dim (U + W) = \dim U + \dim W$. And the theorem gives a lower bound for the intersection. Since $U + W$ lies in $V$, $\dim (U + W) \le \dim V$ by @prop:subspace-dimension, and so
$$ \dim (U \cap W) \ge \dim U + \dim W - \dim V . $$ {#eq:intersection-bound}
For two planes in $\mathbb{R}^3$ the bound is $2 + 2 - 3 = 1$, so they meet in a line at least. For two lines in $\mathbb{R}^3$ the bound is $1 + 1 - 3 < 0$, and it says nothing.

## Examples in four dimensions

In $\mathbb{R}^4$ the eye cannot check the answers, and the formula does the work.

::: example ex:sum-r4 (Subspaces of $\mathbb{R}^4$)
1. Two planes in $\mathbb{R}^4$ can meet only at $\mathbf{0}$. The planes $U = \operatorname{span}(\mathbf{e}_1, \mathbf{e}_2)$ and $W = \operatorname{span}(\mathbf{e}_3, \mathbf{e}_4)$ have $U \cap W = \{\mathbf{0}\}$, so $\dim (U + W) = 4$, and $\mathbb{R}^4 = U \oplus W$.
2. Two subspaces of dimension 3 in $\mathbb{R}^4$ meet in a plane at least, by @eq:intersection-bound: $3 + 3 - 4 = 2$. Take $U$ given by $x_1 + x_2 + x_3 + x_4 = 0$ and $W$ given by $x_1 = x_2$. The vector $(1, 1, 0, 0)$ is in $W$ and not in $U$, so $U + W$ is larger than $U$, and by @prop:subspace-dimension it is $\mathbb{R}^4$. So $\dim (U \cap W) = 3 + 3 - 4 = 2$. Directly: the intersection is given by $x_1 = x_2$ and $2x_1 + x_3 + x_4 = 0$, with the two free variables $x_1$ and $x_3$.
3. Let $U$ be spanned by $\mathbf{u}_1 = (1, 0, 1, 0)$ and $\mathbf{u}_2 = (0, 1, 0, 1)$, and $W$ by $\mathbf{w}_1 = (1, 1, 0, 0)$ and $\mathbf{w}_2 = (0, 0, 1, 1)$. Both are planes. The vector $(1, 1, 1, 1)$ is $\mathbf{u}_1 + \mathbf{u}_2$ and also $\mathbf{w}_1 + \mathbf{w}_2$, so it lies in both, and the intersection is a line at least. The next paragraph finds that it is exactly this line.
:::

For subspaces of $\mathbb{R}^m$ given by spanning lists, the theorem becomes a computation. Let the columns of $A$ be a basis of $U$ and the columns of $B$ be a basis of $W$. Then $U + W$ is the column space of the block matrix $[\,A \ B\,]$, so $\dim (U + W) = \operatorname{rank} [\,A \ B\,]$. A vector of $U \cap W$ is $A\mathbf{x} = B\mathbf{y}$, that is, a solution of $[\,A \ B\,]\begin{bmatrix} \mathbf{x} \\ -\mathbf{y} \end{bmatrix} = \mathbf{0}$. In part 3 of the example,
$$ [\,A \ B\,] = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 1 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & -1 \\ 0 & 0 & 0 & 0 \end{bmatrix} . $$
The rank is 3, so $\dim (U + W) = 3$ and $\dim (U \cap W) = 2 + 2 - 3 = 1$. The intersection is the line through $(1, 1, 1, 1)$. The special solution $(-1, -1, 1, 1)$ gives $\mathbf{x} = (-1, -1)$ and $\mathbf{y} = (-1, -1)$, and $A\mathbf{x} = -(1, 1, 1, 1)$ is a point of that line.

This computation is an instance of a general fact. When the columns of $A$ and of $B$ are independent, the map from $N([\,A \ B\,])$ to $U \cap W$ that sends $(\mathbf{x}, -\mathbf{y})$ to $A\mathbf{x}$ is a one-to-one match that respects sums and multiples. So $\dim (U \cap W) = \dim N([\,A \ B\,])$, and @eq:dim-column-null gives the theorem again for this case: $\dim (U + W) + \dim (U \cap W) = \operatorname{rank} [\,A \ B\,] + \dim N([\,A \ B\,])$, which is the number of columns $\dim U + \dim W$.

The Lean library of this book states @thm:dimension-of-sum with Mathlib's `finrank`, where `U ⊔ W` is the sum and `U ⊓ W` is the intersection, and proves it with `Submodule.finrank_sup_add_finrank_inf_eq`. @exr:dimension-of-sum-proof asks for the proof of the text in Lean.

::: lean thm:dimension-of-sum
:::

::: check chk:dimension-of-sum
1. Subspaces $U$ and $W$ of $\mathbb{R}^5$ have dimension 3 each. What can $\dim (U \cap W)$ be?
2. Can two subspaces of dimension 4 in $\mathbb{R}^6$ meet only at $\mathbf{0}$?
3. $U$ and $W$ are subspaces of $\mathbb{R}^4$ with $\dim U = 2$, $\dim W = 3$ and $U \cap W = \{\mathbf{0}\}$. Is this possible?
:::
