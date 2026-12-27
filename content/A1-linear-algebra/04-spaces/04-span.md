---
title: Span
---

Chapter 1 defined the span of vectors in $\mathbb{R}^n$ as the set of their linear combinations (@def:span), and showed that it is closed under sums and multiples (@prop:span-closed). A linear combination needs only sums and multiples, so the same definition works in any vector space.

::: definition def:span-subspace (Span in a vector space)
Let $\mathbf{w}_1, \dots, \mathbf{w}_k$ be vectors of a vector space $V$. A linear combination of them is a vector $c_1\mathbf{w}_1 + \dots + c_k\mathbf{w}_k$ with real numbers $c_1, \dots, c_k$. Their span is the set of all their linear combinations:
$$ \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k) = \{\, c_1\mathbf{w}_1 + \dots + c_k\mathbf{w}_k : c_1, \dots, c_k \in \mathbb{R} \,\}. $$
The span of the empty list, with $k = 0$, is $\{\mathbf{0}\}$.
:::

::: lean def:span-subspace
:::

The convention for the empty list agrees with the rest: a sum with no terms is $\mathbf{0}$. If $\operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k) = S$, we say that the vectors span $S$, or that $S$ is spanned by them.

::: theorem thm:span-smallest (The span is the smallest subspace)
Let $\mathbf{w}_1, \dots, \mathbf{w}_k$ be vectors of a vector space $V$. Then $\operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k)$ is a subspace of $V$ that contains each $\mathbf{w}_i$. Each subspace of $V$ that contains each $\mathbf{w}_i$ contains the whole span.
:::

::: proof
Write $W$ for the span. It contains $\mathbf{0} = 0\mathbf{w}_1 + \dots + 0\mathbf{w}_k$, and it contains $\mathbf{w}_i$, the combination with $c_i = 1$ and all other $c_j = 0$. The sum of two combinations is a combination,
$$ (c_1\mathbf{w}_1 + \dots + c_k\mathbf{w}_k) + (d_1\mathbf{w}_1 + \dots + d_k\mathbf{w}_k) = (c_1 + d_1)\mathbf{w}_1 + \dots + (c_k + d_k)\mathbf{w}_k , $$
by rules 1, 2 and 8, and $a(c_1\mathbf{w}_1 + \dots + c_k\mathbf{w}_k) = (ac_1)\mathbf{w}_1 + \dots + (ac_k)\mathbf{w}_k$ by rules 6 and 7. So $W$ is a subspace by @thm:subspace-test. If a subspace $S$ contains each $\mathbf{w}_i$, then it contains each linear combination of them, as @sec:subspaces showed, so $W \subseteq S$.
:::

So the span of a list is the smallest subspace that contains the list: it is a subspace, and it lies inside every subspace that contains the list. To describe a subspace, it often suffices to name a few vectors that span it.

A list may hold more vectors than its span needs. If $\mathbf{w}$ is a linear combination of $\mathbf{w}_1, \dots, \mathbf{w}_k$, then
$$ \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k, \mathbf{w}) = \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k). $$ {#eq:span-extra}
The span on the right lies inside the span on the left, since we can give $\mathbf{w}$ the weight 0. For the other direction, the span on the right is a subspace that holds each $\mathbf{w}_i$ and also $\mathbf{w}$, so by @thm:span-smallest it holds the span on the left. @fig:span-smallest shows the case of two vectors in $\mathbb{R}^3$ and their sum.

::: figure fig:span-smallest {fig=a1-span-smallest width=0.75}
The span of $\mathbf{v}_1$ and $\mathbf{v}_2$ in $\mathbb{R}^3$ is the plane through the origin that holds both. The sum $\mathbf{w} = \mathbf{v}_1 + \mathbf{v}_2$ lies in the plane, so adding $\mathbf{w}$ to the list does not make the span larger.
:::

Chapter 5 removes the extra vectors from a list in a systematic way, and @eq:span-extra is the reason that it can.

## Spans of polynomials

::: example ex:span-p2 (Two lists that span the quadratics)
The polynomials $1$, $x$ and $x^2$ span $\mathcal{P}_2$, since each $p$ in $\mathcal{P}_2$ is $a_0 \cdot 1 + a_1 x + a_2 x^2$. The polynomials $1$, $1 + x$ and $1 + x + x^2$ span $\mathcal{P}_2$ too. Indeed, $x^2 = (1 + x + x^2) - (1 + x)$ and $x = (1 + x) - 1$ are in their span, and so is $1$. The span is a subspace that holds $1$, $x$ and $x^2$, so by @thm:span-smallest it holds all of $\mathcal{P}_2$. For instance,
$$ 3 - 2x + 5x^2 = 5(1 + x + x^2) - 7(1 + x) + 5 \cdot 1 . $$
:::

To decide whether a polynomial lies in a span, compare coefficients. This turns the question into a linear system, which elimination answers.

::: example ex:span-not (A polynomial outside a span)
Is $1 + x^2$ in the span of $1 + x$ and $x + x^2$? A linear combination is
$$ a(1 + x) + b(x + x^2) = a + (a + b)x + bx^2 . $$
It equals $1 + x^2$ when $a = 1$, $a + b = 0$ and $b = 1$. The first and third equations give $a + b = 2$, and the second asks for $0$. The system has no solution, so $1 + x^2$ is not in the span. The span is the plane of $\mathcal{P}_2$ of the polynomials $a_0 + a_1x + a_2x^2$ with $a_1 = a_0 + a_2$.
:::

No finite list spans all of $\mathcal{P}$. Let $p_1, \dots, p_k$ be polynomials, and let $n$ be the largest of their degrees. Each linear combination of them has degree at most $n$, so $x^{n+1}$ is not in their span. In contrast, $\mathcal{P}_n$ is spanned by the $n + 1$ polynomials $1, x, \dots, x^n$, and $\mathbb{R}^n$ by the $n$ vectors $\mathbf{e}_1, \dots, \mathbf{e}_n$. Chapter 5 sorts vector spaces by this difference.

The Lean library of this book defines the span of a finite list `w` as the set of the combinations `∑ i, c i • w i`, as the text does. It proves that this set is the Mathlib `Submodule.span` of the vectors, and it proves @thm:span-smallest in both parts.

::: lean thm:span-smallest
:::

::: check chk:span
1. Is $(1, 2, 3)$ in the span of $(1, 0, 1)$ and $(0, 1, 1)$ in $\mathbb{R}^3$?
2. Do $1 + x$ and $1 - x$ span $\mathcal{P}_1$? Write $x$ as a combination of them.
3. Which subspace of $\mathbb{R}^{2 \times 2}$ do the matrices $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ and $\begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$ span?
:::
