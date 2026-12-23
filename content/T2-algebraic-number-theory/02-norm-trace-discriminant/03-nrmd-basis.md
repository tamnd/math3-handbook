---
title: The discriminant of a basis
---

The determinant of @sec:nrmd-opening, taken from the traces of all products of a basis, now gets a name and three properties. It is the square of a determinant of embeddings, it changes by a square under a change of basis, and for a basis of $\mathcal{O}_K$ it does not depend on the basis.

## Definition and the square formula

::: definition def:nrmd-discriminant (Discriminant of a basis)
Let $K$ be a number field of degree $n$, and let $w_1, \dots, w_n$ be a basis of $K$ over $\mathbb{Q}$. The **discriminant of a basis** is the determinant of its traces of products,
$$ \operatorname{disc}(w_1, \dots, w_n) = \det\bigl(\operatorname{Tr}(w_i w_j)\bigr)_{1 \le i, j \le n} . $$ {#eq:nrmd-disc}
:::

::: lean def:nrmd-discriminant
:::

It is a rational number. It is not zero, because the trace form of a separable extension is nondegenerate (A7, @lem:intx-trace-form). If all $w_i$ are integers of $K$, then it is in $\mathbb{Z}$, by @prop:nrmd-embeddings. The order of the $w_i$ has no influence, since a permutation changes rows and columns in the same way.

For $K = \mathbb{Q}(\sqrt 5)$ and the basis $1, \omega$ with $\omega = (1 + \sqrt 5)/2$, @fig:nrmd-trace-form shows the table of traces. Here $\omega^2 = \omega + 1$ has the trace $3$, and the discriminant is $2 \cdot 3 - 1 \cdot 1 = 5$.

::: figure fig:nrmd-trace-form {fig=t2-nrmd-trace-form width=0.62}
The products of the basis $1, \omega$ of $\mathbb{Q}(\sqrt 5)$ on the left, and their traces on the right. The determinant of the table on the right is the discriminant $5$.
:::

::: proposition prop:nrmd-square (The discriminant is a square of a determinant)
Let $\sigma_1, \dots, \sigma_n$ be the embeddings of $K$ into $\mathbb{C}$. Then
$$ \operatorname{disc}(w_1, \dots, w_n) = \det\bigl(\sigma_i(w_j)\bigr)^2 . $$ {#eq:nrmd-square}
:::

::: proof
Let $S$ be the matrix with the entry $\sigma_i(w_j)$ in row $i$ and column $j$. The entry of $S^{\mathsf T}S$ in row $j$ and column $l$ is $\sum_i \sigma_i(w_j)\sigma_i(w_l) = \sum_i \sigma_i(w_j w_l)$. This is $\operatorname{Tr}(w_j w_l)$ by @eq:nrmd-absolute. So the discriminant is $\det(S^{\mathsf T}S) = \det(S)^2$.
:::

::: lean prop:nrmd-square
:::

The number $\det(S)$ can be irrational or not real. For $1, \sqrt 2$ it is $-2\sqrt 2$, and for $1, i$ it is $-2i$. The squares are $8$ and $-4$.

::: example ex:nrmd-area (An area)
Let $d > 0$ be squarefree, $d \ne 1$, and $K = \mathbb{Q}(\sqrt d)$. Put $\alpha$ at the point $(\sigma_1(\alpha), \sigma_2(\alpha))$ of the plane. A basis $w_1, w_2$ gives two vectors, and by @eq:nrmd-square the area of their parallelogram is $\lvert\det(S)\rvert = \sqrt{\operatorname{disc}(w_1, w_2)}$. In @fig:nrmd-area the areas are $\sqrt 5$ for $1, \omega$ and $\sqrt 8$ for $1, \sqrt 2$.

For $d < 0$ we put $\alpha$ at the point $(\operatorname{Re}\alpha, \operatorname{Im}\alpha)$. For $w_1 = a_1 + b_1 i$ and $w_2 = a_2 + b_2 i$ the second embedding is the complex conjugate of the first, and $\det(S) = -2i(a_1 b_2 - a_2 b_1)$. So the discriminant is $-4$ times the square of the area. For $1, i$ the area is $1$ and the discriminant is $-4$.
:::

::: figure fig:nrmd-area {fig=t2-nrmd-area width=0.95}
The integers of $\mathbb{Q}(\sqrt 5)$ and of $\mathbb{Q}(\sqrt 2)$ at the points $(\sigma_1(\alpha), \sigma_2(\alpha))$. The parallelograms of the integral bases $1, \omega$ and $1, \sqrt 2$ have the areas $\sqrt 5$ and $\sqrt 8$. The squares of these areas are the discriminants.
:::

## Change of basis

::: proposition prop:nrmd-change (Change of basis)
Let $w_1, \dots, w_n$ and $v_1, \dots, v_n$ be bases of $K$ over $\mathbb{Q}$ with $v_i = \sum_j p_{ij} w_j$, and let $P = (p_{ij})$. Then
$$ \operatorname{disc}(v_1, \dots, v_n) = \det(P)^2 \operatorname{disc}(w_1, \dots, w_n) . $$ {#eq:nrmd-change}
So all bases of $K$ have discriminants of the same sign. If the two bases span the same subgroup of $K$, the discriminants are equal.
:::

::: proof
The formula is A7, @eq:intx-disc-change. It also follows from @prop:nrmd-square, since the matrix of the $\sigma_i(v_j)$ is $S P^{\mathsf T}$. The number $\det(P)$ is rational and not zero, so its square is positive. If the two bases span the same subgroup, then $P$ and $P^{-1}$ have entries in $\mathbb{Z}$. So $\det(P)$ is $1$ or $-1$, and its square is $1$.
:::

::: lean prop:nrmd-change
:::

For example, $1, 5\sqrt 3$ is $1, \sqrt 3$ with the second element multiplied by $5$. So its discriminant is $25 \cdot 12 = 300$.

::: definition def:nrmd-field-discriminant (Discriminant of a number field)
The **discriminant of a number field** $K$ is the discriminant of an integral basis of $K$. We write it $d_K$.
:::

::: lean def:nrmd-field-discriminant
:::

An integral basis exists by @thm:nfld-integral-basis, and any two integral bases span the same group $\mathcal{O}_K$. So $d_K$ is well defined, and it is a nonzero integer with a sign. For $K = \mathbb{Q}$ the basis is $1$ and $d_{\mathbb{Q}} = 1$. For a squarefree $d \neq 0, 1$, A7, @prop:intx-discriminant gives
$$ d_{\mathbb{Q}(\sqrt d)} = \begin{cases} d & \text{if } d \equiv 1 \pmod 4 , \\ 4d & \text{if } d \equiv 2, 3 \pmod 4 . \end{cases} $$ {#eq:nrmd-quadratic}
So $\mathbb{Q}(\sqrt 5)$, $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(\sqrt 3)$, $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt{-5})$ have the discriminants $5$, $8$, $12$, $-4$ and $-20$. For quadratic fields the discriminant determines the field, since $d_K$ gives back $d$. In higher degree different fields can have the same discriminant.

::: pitfall pit:nrmd-not-a-basis (Only for a basis)
The definition needs exactly $n$ elements that are a basis of $K$. For $n$ elements that are linearly dependent over $\mathbb{Q}$ the determinant @eq:nrmd-disc is $0$, because the rows have the same dependence. A list with more or fewer than $n$ elements has no discriminant.
:::

::: check chk:nrmd-basis
1. Compute $\operatorname{disc}(1, \sqrt{-5})$ from the traces, and again from the embeddings.
2. Let $w_1, w_2, w_3$ have the discriminant $-23$. Find $\operatorname{disc}(w_1, w_2 + 4w_1, 2w_3)$.
3. Find the area of the parallelogram of $1, \sqrt 3$ in the plane of the points $(\sigma_1(\alpha), \sigma_2(\alpha))$.
4. Can a basis of integers of $\mathbb{Q}(\sqrt 5)$ have the discriminant $15$?
:::
