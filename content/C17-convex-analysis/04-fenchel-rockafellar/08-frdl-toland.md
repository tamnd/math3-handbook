---
title: Toland duality
---

Many problems that are not convex minimize a difference $f - g$ of two convex functions. Take $f(x) = \frac14 x^4$ and $g(x) = \frac12 x^2$ on $\mathbb{R}$. The difference has two minimizers $x = \pm 1$, a local maximum at $0$, and the value $-\frac14$. The conjugates are $f^*(y) = \frac34 \lvert y \rvert^{4/3}$ and $g^*(y) = \frac12 y^2$, and $g^* - f^*$ has its minimum $\frac12 - \frac34 = -\frac14$ at $y = \pm 1$. The values agree, with $f$ and $g$ exchanged. No qualification is needed, and $f$ need not be convex.

## The theorem

Differences can take the form $\infty - \infty$. In this section a sum in $[-\infty, \infty]$ is $+\infty$ if a term is $+\infty$, else $-\infty$ if a term is $-\infty$, else the usual sum. So $\infty - \infty = +\infty$. This addition is commutative and associative.

The proof needs one rule. Let $a \in [-\infty, \infty]$ and let $(t_i)_{i \in I}$ be a nonempty family in $[-\infty, \infty]$. Then
$$ a + \inf_{i \in I} t_i = \inf_{i \in I} (a + t_i) . $$ {#eq:frdl-upper-inf}
If $a = +\infty$, both sides are $+\infty$. If $a$ is real, then $t \mapsto a + t$ is an increasing bijection of $[-\infty, \infty]$, so it commutes with the infimum. If $a = -\infty$, then $a + t_i$ is $+\infty$ when $t_i = +\infty$ and $-\infty$ otherwise, so both sides are $+\infty$ when all $t_i$ are, and $-\infty$ otherwise.

::: theorem thm:frdl-toland (Toland duality) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $(X, Y)$ be a dual pair, let $f \colon X \to [-\infty, \infty]$ be any function, and let $g \in \Gamma_0(X)$. Then
$$ \inf_{x \in X} \big( f(x) - g(x) \big) = \inf_{y \in Y} \big( g^*(y) - f^*(y) \big) . $$ {#eq:frdl-toland}
:::

::: proof
By the Fenchel-Moreau theorem (@thm:lcvf-fenchel-moreau), $g = g^{**}$. So for each $x \in X$,
$$ -g(x) = -\sup_{y \in Y} \big( \langle x, y \rangle - g^*(y) \big) = \inf_{y \in Y} \big( g^*(y) - \langle x, y \rangle \big) . $$
By @eq:frdl-upper-inf with $a = f(x)$, and since the addition is commutative and associative, $f(x) - g(x) = \inf_{y \in Y} \big( g^*(y) + f(x) - \langle x, y \rangle \big)$. Take the infimum over $x$, and exchange the two infima. For fixed $y$, @eq:frdl-upper-inf with $a = g^*(y)$ gives
$$ \inf_{x \in X} \big( g^*(y) + f(x) - \langle x, y \rangle \big) = g^*(y) + \inf_{x \in X} \big( f(x) - \langle x, y \rangle \big) = g^*(y) - f^*(y) . $$
Now take the infimum over $y$.
:::

The name **Toland duality** refers to @eq:frdl-toland [@toland1978]. The proof uses no property of $f$, and of $g$ only $g = g^{**}$. So the formula holds for $g \equiv \pm\infty$ too. For $f = g \equiv +\infty$, both $f - g$ and $g^* - f^* = (-\infty) - (-\infty)$ are $+\infty$.

A function $f$ that is not convex is allowed. Let $f = \iota_{\{-1, 1\}}$ and $g(x) = \frac12 x^2$ on $\mathbb{R}$. The left side of @eq:frdl-toland is $-\frac12$. The conjugates are $f^*(y) = \lvert y \rvert$ and $g^*(y) = \frac12 y^2$, and $\frac12 y^2 - \lvert y \rvert$ has the minimum $-\frac12$ at $y = \pm 1$.

## When $g$ is not closed

Convexity of $g$ is not enough. Let $g(0) = 1$, $g = 0$ on $(0, \infty)$ and $g = +\infty$ on $(-\infty, 0)$, convex but not lower semicontinuous at $0$. Let $f = \iota_{\{0\}}$. The left side of @eq:frdl-toland is $f(0) - g(0) = -1$. Now $f^* \equiv 0$, and $g^*(y) = \sup_{x > 0} x y$ is $0$ for $y \le 0$ and $+\infty$ for $y > 0$. So the right side is $0$. The proof fails at $g = g^{**}$: here $g^{**}(0) = 0$.

## Two uses

The largest eigenvalue. Let $M$ be a symmetric positive definite matrix with the largest eigenvalue $\lambda_{\max}$. Let $f(x) = \frac12 x^{\mathsf T} M^{-1} x$ and let $g$ be the Euclidean norm on $\mathbb{R}^n$. Then $f^*(y) = \frac12 y^{\mathsf T} M y$ and $g^* = \iota_B$, with $B$ the closed unit ball. So @eq:frdl-toland gives
$$ \inf_{x \in \mathbb{R}^n} \Big( \frac12 x^{\mathsf T} M^{-1} x - \lVert x \rVert \Big) = -\frac12 \max_{\lVert y \rVert \le 1} y^{\mathsf T} M y = -\frac12 \lambda_{\max} . $$
The substitution $x = M w$ turns the left side into $\inf_w \big( \frac12 w^{\mathsf T} M w - \lVert M w \rVert \big)$. For $M = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ we have $\lambda_{\max} = 3$. At $w = (1, 1)/\sqrt 2$ the left side is $\frac32 - 3 = -\frac32$, the value of both problems.

The maximum of a convex function. Let $B$ be the closed unit ball of a normed space $X$, paired with $X^*$, and $g \in \Gamma_0(X)$. The conjugate of $\iota_B$ is the dual norm $\lVert \cdot \rVert_*$. With $f = \iota_B$, @eq:frdl-toland gives $-\sup_B g = \inf_{y} \big( g^*(y) - \lVert y \rVert_* \big)$, that is,
$$ \sup_{x \in B} g(x) = \sup_{y \in X^*} \big( \lVert y \rVert_* - g^*(y) \big) . $$ {#eq:frdl-convex-max}
Maximizing a convex function over a ball is hard in general; the formula turns it into the maximum of a difference of convex functions over the dual space.

::: check chk:frdl-toland
Let $f(x) = \lvert x \rvert$ and $g(x) = x^2$ on $\mathbb{R}$. (a) Compute both sides of @eq:frdl-toland. (b) Which step of the proof uses that $g$ is lower semicontinuous?
:::
