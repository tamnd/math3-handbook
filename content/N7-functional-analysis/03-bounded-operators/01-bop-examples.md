---
title: Four operators
---

N3 defined a bounded linear map $T \colon X \to Y$ between normed spaces by a bound $\lVert T x \rVert \le C \lVert x \rVert$ (@def:nsp-bounded-operator). We also call it a bounded operator, and we write $B(X, Y)$ for the space of these maps and $B(X)$ for $B(X, X)$. N3 called this space $L(X, Y)$. This section defines the four operators of the book, and computes them on a few functions and sequences.

## Integral operators

Many operators of analysis integrate a function against a function of two variables.

::: definition def:bop-integral-operator (Integral operator)
Let $I$ and $J$ be intervals, and let $k$ be a measurable function on $J \times I$. Suppose that for each $f \in L^2(I)$ the integral
$$ (T_k f)(x) = \int_I k(x, y) \, f(y) \, dy $$
converges absolutely for almost every $x \in J$, and that $T_k$ is a bounded operator from $L^2(I)$ to $L^2(J)$. Then $T_k$ is the **integral operator** with the kernel $k$.
:::

::: lean def:bop-integral-operator
:::

The word kernel has two meanings in this chapter. The kernel of an integral operator is the function $k$, and the kernel of a linear map $T$ is the subspace $\ker T = \{ x : T x = 0 \}$. Section 3.2 shows that each $k \in L^2([0, 1]^2)$ gives an integral operator on $L^2[0, 1]$ (@prop:bop-kernel-bound).

::: definition def:bop-volterra (Volterra operator)
The **Volterra operator** is the operator $V$ on $L^2[0, 1]$ with
$$ (V f)(x) = \int_0^x f(y) \, dy . $$
It is the integral operator with the kernel $k(x, y) = 1$ for $y < x$ and $k(x, y) = 0$ for $y \ge x$.
:::

::: lean def:bop-volterra
:::

By the Cauchy-Schwarz inequality, $|V f(x)| \le \sqrt{x} \, \lVert f \rVert$, so $V f$ is a continuous function with $V f(0) = 0$. Each application of $V$ raises the degree of a power by one:
$$ V 1 = x , \qquad V^2 1 = \frac{x^2}{2} , \qquad V^n 1 = \frac{x^n}{n!} . $$
The functions $V^n 1$ tend to $0$ faster than $\lambda^n$ for each $\lambda > 0$. Section 3.3 shows that this decay holds for $V^n f$ with every $f$, and uses it to invert $I - V$.

The operator of the string is the integral operator $K$ on $L^2[0, 1]$ with the kernel
$$ k(x, y) = \min(x, y) - x y = \begin{cases} y (1 - x), & y \le x, \\ x (1 - y), & y > x . \end{cases} $$
The kernel is $0$ on the edges of the square, it is symmetric, and it is largest at the point $(\frac12, \frac12)$, where it is $\frac14$. @fig:bop-kernel shows its level curves. Each of them is made of two arcs of hyperbolas, $y (1 - x) = c$ below the diagonal and $x (1 - y) = c$ above it.

::: figure fig:bop-kernel {fig=n7-bop-kernel width=0.6}
The level curves $\min(x, y) - x y = c$ of the kernel of $K$ on the unit square, for $c = 0.02, 0.06, \dots, 0.22$. The kernel is largest at $(\frac12, \frac12)$, it is $0$ on the edges, and it has a ridge along the diagonal.
:::

For a continuous $f$ the function $u = K f$ is
$$ u(x) = (1 - x) \int_0^x y \, f(y) \, dy + x \int_x^1 (1 - y) \, f(y) \, dy . $$
Then $u(0) = u(1) = 0$. Differentiate twice. The terms from the moving limits cancel in $u'$, and $u''(x) = -x f(x) - (1 - x) f(x) = -f(x)$. So $u = K f$ solves $-u'' = f$ with $u(0) = u(1) = 0$, the problem of the string. For $f = 1$, $K 1 = x (1 - x)/2$.

## Shifts and multiplications

The simplest operators on sequences move the terms.

::: definition def:bop-shift (Shift operator)
Let $1 \le p \le \infty$. The **right shift** $S$ and the **left shift** $S^*$ on $\ell^p$ are
$$ S (x_1, x_2, x_3, \ldots) = (0, x_1, x_2, \ldots) , \qquad S^* (x_1, x_2, x_3, \ldots) = (x_2, x_3, x_4, \ldots) . $$
Each of them is a **shift operator**.
:::

::: lean def:bop-shift
:::

The right shift keeps the norm, $\lVert S x \rVert_p = \lVert x \rVert_p$, and the left shift can only make it smaller. The two maps are not inverse to each other. $S^* S = I$, but $S S^* x = (0, x_2, x_3, \ldots)$ replaces the first term by $0$. In $\ell^2$ the sums $\langle S x, y \rangle = \sum_k x_k y_{k+1} = \langle x, S^* y \rangle$ show that $S^*$ is the adjoint of $S$, as for a matrix in A2 (@def:cip-adjoint). This explains the name.

::: example ex:bop-shift-geometric (A sequence and its shifts)
Let $x = (1, \frac12, \frac14, \ldots)$, with $x_k = 2^{1-k}$. Then $S x = (0, 1, \frac12, \ldots)$ and $S^* x = (\frac12, \frac14, \ldots) = \frac12 x$. So $x$ is an eigenvector of $S^*$ with the eigenvalue $\frac12$. In $\ell^2$, $\lVert x \rVert_2^2 = \sum_{k \ge 0} 4^{-k} = \frac43$. @fig:bop-shift shows $x$, $S x$ and $S^* x$ as bars.
:::

::: figure fig:bop-shift {fig=n7-bop-shift width=0.8}
The sequence $x_k = 2^{1-k}$ as bars at $k = 1, \dots, 8$, with its right shift $S x$ and its left shift $S^* x$. The right shift puts $0$ in front. The left shift drops the first term, and here it halves the sequence.
:::

::: definition def:bop-multiplication (Multiplication operator)
Let $g \in L^\infty[0, 1]$. The **multiplication operator** $M_g$ on $L^2[0, 1]$ is $(M_g f)(x) = g(x) f(x)$. We write $M$ for $M_g$ with $g(x) = x$.
:::

::: lean def:bop-multiplication
:::

Since $|g f| \le \lVert g \rVert_\infty |f|$ almost everywhere (@def:lsp-ess-sup), $\lVert M_g f \rVert \le \lVert g \rVert_\infty \lVert f \rVert$, and $M_g$ is bounded. A multiplication operator is the analogue of a diagonal matrix, with the values $g(x)$ in place of the diagonal entries.

## The questions of this chapter

The four operators raise five questions, and each section answers one of them.

1. What is the norm of each operator? Section 3.2 finds the norms of $S$, $M$, $V$ and $K$, and gives the Schur test for integral operators.
2. When does an equation $T f = g$ have exactly one solution, with $f$ bounded by $g$? Section 3.3 inverts $I - \lambda V$.
3. What does a bounded linear functional look like? Sections 3.4 and 3.5 answer this for $\ell^p$, $c_0$ and $C[0, 1]$.
4. Is the range of an operator closed? Section 3.6 shows that the ranges of $V$ and $M$ are not.
5. When are two normed spaces the same? Section 3.7 shows that $\ell^2$ and $L^2[0, 1]$ are.

::: check chk:bop-examples
1. Find $V x^2$, $M x^2$ and $K x^2$.
2. Find $S^* S x$ and $S S^* x$ for $x = (1, 2, 3, 0, 0, \ldots)$.
3. Show that $V f$ is continuous for each $f \in L^2[0, 1]$, and that $|V f(x) - V f(y)| \le \sqrt{|x - y|} \, \lVert f \rVert$.
:::
