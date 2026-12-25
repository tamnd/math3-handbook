---
title: Norms of matrices
---

A1 measured a matrix by its spectral norm and its Frobenius norm. This section puts both into one frame, the operator norms, and adds two norms that are cheaper to compute. N2, Chapter 1 treats norms on $\mathbb{R}^n$ in more detail. Here $F$ is $\mathbb{R}$ or $\mathbb{C}$, and the vectors of $F^n$ are columns.

::: definition def:man-norm (Norm)
A norm on a vector space $V$ over $F$ is a function $x \mapsto \lVert x \rVert$ from $V$ to $[0, \infty)$ such that for all $x, y \in V$ and $c \in F$:

1. $\lVert x \rVert = 0$ only for $x = 0$;
2. $\lVert c x \rVert = |c| \, \lVert x \rVert$;
3. $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$.
:::

::: lean def:man-norm
:::

On $F^n$ we use three norms:
$$ \lVert x \rVert_1 = \sum_{i=1}^n |x_i| , \qquad \lVert x \rVert_2 = \Big( \sum_{i=1}^n |x_i|^2 \Big)^{1/2} , \qquad \lVert x \rVert_\infty = \max_i |x_i| . $$ {#eq:man-p-norms}
The 2-norm is the length of A1 and of Chapter 8. The rules hold at once for the 1-norm and the max norm, and for the 2-norm rule 3 is the triangle inequality of Chapter 8. @fig:man-unit-balls shows the unit balls in $\mathbb{R}^2$.

::: figure fig:man-unit-balls {fig=a2-man-unit-balls width=0.5}
The unit balls $\lVert x \rVert \le 1$ of the three norms in $\mathbb{R}^2$: the diamond of the 1-norm, the disc of the 2-norm and the square of the max norm. They are nested because $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1$.
:::

The three norms are close to each other:
$$ \lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1 \le n \lVert x \rVert_\infty . $$ {#eq:man-norm-compare}
The first inequality holds because one term of a sum of squares is at most the sum. The second holds because $(\sum |x_i|)^2$ contains all the $|x_i|^2$, and the third because each $|x_i|$ is at most the largest. More is true. Any two norms on a finite-dimensional space are equivalent: there are constants $c, C > 0$ with $c \lVert x \rVert \le \lVert x \rVert' \le C \lVert x \rVert$ for all $x$. N2, Chapter 1 proves this by compactness, and we use it without proof. Its main consequence is that a sequence of vectors converges in one norm if and only if it converges in every norm, that is, entry by entry. The same holds for matrices, since the $m \times n$ matrices form a space of dimension $mn$.

## Operator norms

::: definition def:man-operator-norm (Operator norm)
Let $\lVert \cdot \rVert$ be a norm on $F^n$. The operator norm of an $n \times n$ matrix $A$ is
$$ \lVert A \rVert = \max_{x \ne 0} \frac{\lVert A x \rVert}{\lVert x \rVert} = \max_{\lVert x \rVert = 1} \lVert A x \rVert . $$ {#eq:man-operator-norm}
We write $\lVert A \rVert_1$, $\lVert A \rVert_2$ and $\lVert A \rVert_\infty$ for the operator norms of the three norms of @eq:man-p-norms.
:::

::: lean def:man-operator-norm
:::

The maximum exists because $x \mapsto \lVert Ax \rVert$ is continuous and the unit sphere is closed and bounded. The operator norm is the largest factor by which $A$ stretches a vector, and @fig:man-operator-norm shows it for the 2-norm and the max norm. For the 2-norm it is the spectral norm of A1.

::: figure fig:man-operator-norm {fig=a2-man-operator-norm width=0.95}
The stretch of $A = \begin{bmatrix} 1.5 & 0.5 \\ 0.3 & 1 \end{bmatrix}$. (a) $A$ maps the unit circle to an ellipse, whose longest radius is $\lVert A \rVert_2 = \sigma_1 = 1.73$. (b) $A$ maps the unit square of the max norm to a parallelogram, which reaches out to the square of half side $\lVert A \rVert_\infty = 2$ at the corner $A(1, 1) = (2, 1.3)$.
:::

::: proposition prop:man-operator-norm-rules (Rules of the operator norm)
An operator norm is a norm on the $n \times n$ matrices, and for all $A$, $B$ and $x$
$$ \lVert A x \rVert \le \lVert A \rVert \, \lVert x \rVert , \qquad \lVert A B \rVert \le \lVert A \rVert \, \lVert B \rVert , \qquad \lVert I \rVert = 1 . $$
:::

::: proof
The three rules of a norm for $\lVert A \rVert$ follow from those for $\lVert A x \rVert$ by taking the maximum. The first inequality is the definition. For the second, $\lVert ABx \rVert \le \lVert A \rVert \, \lVert Bx \rVert \le \lVert A \rVert \, \lVert B \rVert \, \lVert x \rVert$. The last rule holds because $Ix = x$.
:::

::: lean prop:man-operator-norm-rules
:::

A norm on matrices with $\lVert AB \rVert \le \lVert A \rVert \, \lVert B \rVert$ is called submultiplicative. The Frobenius norm is one, but it is not an operator norm, since $\lVert I \rVert_F = \sqrt n$. The three operator norms of @eq:man-p-norms have formulas.

::: proposition prop:man-norm-formulas (Three operator norms)
For an $n \times n$ matrix $A$,
$$ \lVert A \rVert_1 = \max_j \sum_{i=1}^n |a_{ij}| , \qquad \lVert A \rVert_\infty = \max_i \sum_{j=1}^n |a_{ij}| , \qquad \lVert A \rVert_2 = \sigma_1(A) . $$ {#eq:man-norm-formulas}
So $\lVert A \rVert_1$ is the largest column sum of the $|a_{ij}|$, and $\lVert A \rVert_\infty$ is the largest row sum.
:::

::: proof
Let $\lVert x \rVert_\infty = 1$. Then $|(Ax)_i| \le \sum_j |a_{ij}| \, |x_j| \le \sum_j |a_{ij}|$, so $\lVert A \rVert_\infty$ is at most the largest row sum. Let row $i$ have the largest sum, and put $x_j = \overline{a_{ij}} / |a_{ij}|$, or $x_j = 1$ when $a_{ij} = 0$. Then $\lVert x \rVert_\infty = 1$ and $(Ax)_i = \sum_j |a_{ij}|$, so the bound is reached. The formula for $\lVert A \rVert_1$ is @exr:man-one-norm. For the 2-norm, write $A = U \Sigma V^*$ by @cor:spec-svd. Since $U$ and $V$ are unitary, $\lVert A x \rVert_2 = \lVert \Sigma V^* x \rVert_2$ and $\lVert V^* x \rVert_2 = \lVert x \rVert_2$, and the largest stretch of $\Sigma$ is $\sigma_1$, as in @thm:norm-sigma.
:::

::: lean prop:man-norm-formulas
:::

For the matrix of @fig:man-operator-norm the column sums are 1.8 and 1.5, and the row sums are 2 and 1.3. So $\lVert A \rVert_1 = 1.8$ and $\lVert A \rVert_\infty = 2$, while $\lVert A \rVert_2 = 1.73$ needs the largest singular value. The 1-norm and the max norm cost one pass over the entries, and the package `examples/A2/cond` computes them in this way.

::: check chk:man-norms
1. Find $\lVert x \rVert_1$, $\lVert x \rVert_2$ and $\lVert x \rVert_\infty$ for $x = (3, -4, 0)$.
2. Find $\lVert A \rVert_1$, $\lVert A \rVert_\infty$ and $\lVert A \rVert_F$ for $A = \begin{bmatrix} 1 & -2 \\ 3 & 4 \end{bmatrix}$.
3. Let $A^2 = A \ne 0$. Show that $\lVert A \rVert \ge 1$ in every operator norm.
:::
