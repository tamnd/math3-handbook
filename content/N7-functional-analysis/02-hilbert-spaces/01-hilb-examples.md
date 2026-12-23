---
title: Best approximation
---

The opening asked for the quadratic closest to $f(x) = |x|$ on $[-1, 1]$. This section gives the two answers, and then collects the Hilbert spaces of the chapter.

## Two best quadratics

@fig:hilb-opening shows $f$ with two quadratics. The first one, $q(x) = x^2 + \frac18$, is best for the sup norm. The second one, $p(x) = \frac{3}{16} + \frac{15}{16} x^2$, is best for the norm of $L^2[-1, 1]$. The right panel shows the errors $f - q$ and $f - p$.

::: example ex:hilb-sup-best (The best quadratic in the sup norm)
Let $e = f - q$. On $[0, 1]$ we have $e(x) = x - x^2 - \frac18$, which rises from $-\frac18$ at $x = 0$ to $\frac18$ at $x = \frac12$, and falls back to $-\frac18$ at $x = 1$. Since $e$ is even, $|e| \le \frac18$ on $[-1, 1]$, and $e$ takes the values $-\frac18, \frac18, -\frac18, \frac18, -\frac18$ at $-1, -\frac12, 0, \frac12, 1$.

Suppose that a polynomial $r$ of degree at most $2$ has $|f - r| < \frac18$ on $[-1, 1]$. Then $r - q = (f - q) - (f - r)$ has the sign of $f - q$ at the five points. So $r - q$ changes sign four times, and it has four zeros. A polynomial of degree at most $2$ with four zeros is $0$, but $r - q$ is not $0$ at the five points. So no such $r$ exists, and $\lVert f - q \rVert_\infty = \frac18$ is the least sup error.
:::

The argument gives no method for other functions. The $L^2$ answer comes from a method. Let $\lVert g \rVert_2 = \big( \int_{-1}^{1} |g|^2 \big)^{1/2}$. Then $\lVert f - p \rVert_2^2$ is a quadratic function of the three coefficients of $p$, and its least value is at the solution of a linear system. @ex:hilb-best-quadratic solves the system, and finds
$$ \lVert f - p \rVert_2 = \frac{1}{\sqrt{96}} \approx 0.1021 , \qquad \lVert f - q \rVert_2 = \sqrt{\frac{7}{480}} \approx 0.1208 . $$
The sup error of $p$ is $\frac{3}{16} = 0.1875$, at $x = 0$. Each quadratic wins in its own norm. The method for $p$ works because the norm of $L^2$ comes from the inner product $\langle g, h \rangle = \int_{-1}^{1} \overline{g} h$, and the best $p$ is the orthogonal projection of $f$ on the quadratics.

## Hilbert spaces

An inner product space is a vector space with an inner product, real as in A1 (@def:inner-product-space) or complex as in A2 (@def:cip-hermitian-inner-product). Its norm is $\lVert x \rVert = \langle x, x \rangle^{1/2}$, and the Cauchy-Schwarz inequality $|\langle x, y \rangle| \le \lVert x \rVert \lVert y \rVert$ holds (@thm:cip-cauchy-schwarz). A [[hilbert-space|Hilbert space]] is an inner product space that is complete for this norm, as in N6, Section 8.7. The examples of this chapter are as follows.

1. $\mathbb{K}^n$ with $\langle x, y \rangle = \sum_{k=1}^{n} \overline{x_k} y_k$. It is complete, since each coordinate of a Cauchy sequence is a Cauchy sequence.
2. $\ell^2$, the sequences $x = (x_1, x_2, \ldots)$ of scalars with $\sum |x_k|^2 < \infty$, with $\langle x, y \rangle = \sum_{k \ge 1} \overline{x_k} y_k$. It is complete by @thm:bsp-ellp-complete, whose proof works for complex scalars too.
3. $L^2(\mu)$ for a measure $\mu$, with $\langle f, g \rangle = \int \overline{f} g \, d\mu$. It is complete by @thm:lsp-riesz-fischer. The space $\ell^2$ is the case of counting measure on $\{1, 2, \ldots\}$.

Not every inner product space is complete. The space $c_{00}$ of finite sequences, with the inner product of $\ell^2$, is dense in $\ell^2$ and not equal to it, so it is not complete. @sec:hilb-riesz shows what goes wrong in such a space.

## A space of functions with a derivative

The third example has a norm that measures the derivative. Let $H_0^1$ be the set of the functions $f : [0, 1] \to \mathbb{R}$ that are absolutely continuous (@def:ldiff-absolutely-continuous), with $f' \in L^2[0, 1]$ and $f(0) = f(1) = 0$. On $H_0^1$ put
$$ \langle f, g \rangle = \int_0^1 f'(x) g'(x) \, dx , \qquad \lVert f \rVert = \Big( \int_0^1 f'(x)^2 \, dx \Big)^{1/2} . $$
The integral exists, since $f'$ and $g'$ lie in $L^2[0, 1]$.

::: example ex:hilb-h01-tent (Two functions of $H_0^1$)
Let $f(x) = x (1 - x)$. Then $f'(x) = 1 - 2x$ and $\lVert f \rVert^2 = \int_0^1 (1 - 2x)^2 \, dx = \frac13$. Let $g(x) = \sin \pi x$. Then $g'(x) = \pi \cos \pi x$, so $\lVert g \rVert^2 = \frac{\pi^2}{2}$, and $\langle f, g \rangle = \int_0^1 \pi (1 - 2x) \cos \pi x \, dx = \frac{4}{\pi}$. This is close to $\lVert f \rVert \lVert g \rVert = \frac{\pi}{\sqrt6} \approx 1.283$, so the two functions point in almost the same direction.
:::

The norm of $H_0^1$ controls the values of $f$. For $f = x(1 - x)$ the bound below gives $\frac14 = f(\frac12) \le \frac{1}{2 \sqrt3} \approx 0.289$.

::: proposition prop:hilb-h01 (The space $H_0^1$)
1. The form $\langle f, g \rangle = \int_0^1 f' g'$ is an inner product on $H_0^1$.
2. For each $f \in H_0^1$ and $a \in [0, 1]$, $|f(a)| \le \sqrt{a (1 - a)} \, \lVert f \rVert$, and $\int_0^1 f^2 \le \frac16 \lVert f \rVert^2$.
3. $H_0^1$ is complete, so it is a real Hilbert space.
:::

::: proof
By @thm:ldiff-ftc, each $f \in H_0^1$ satisfies $f(x) = \int_0^x f'$, since $f(0) = 0$.

1. The form is bilinear and symmetric, and $\langle f, f \rangle \ge 0$. If $\langle f, f \rangle = 0$, then $f' = 0$ almost everywhere, so $f(x) = \int_0^x f' = 0$ for all $x$.
2. We have $f(a) = \int_0^a f'$ and $f(a) = -\int_a^1 f'$. Cauchy-Schwarz in $L^2$ gives $f(a)^2 \le a \int_0^a f'^2$ and $f(a)^2 \le (1 - a) \int_a^1 f'^2$. For $0 < a < 1$, divide the first bound by $a$ and the second by $1 - a$, and add:
$$ f(a)^2 \Big( \frac1a + \frac{1}{1 - a} \Big) \le \int_0^1 f'^2 , \qquad \text{so} \qquad f(a)^2 \le a (1 - a) \lVert f \rVert^2 . $$
At $a = 0$ and $a = 1$ both sides are $0$. Integrate the bound over $a \in [0, 1]$, with $\int_0^1 a (1 - a) \, da = \frac16$.
3. Let $(f_n)$ be a Cauchy sequence in $H_0^1$. Then $(f_n')$ is a Cauchy sequence in $L^2[0, 1]$, and it has a limit $g$ by @thm:lsp-riesz-fischer. Since $L^2[0, 1] \subseteq L^1[0, 1]$, we can put $f(x) = \int_0^x g$. Cauchy-Schwarz gives $|f_n(x) - f(x)| \le \int_0^1 |f_n' - g| \le \lVert f_n' - g \rVert_2$, so $f_n \to f$ uniformly, and $f(1) = \lim f_n(1) = 0$. By @thm:ldiff-ftc, $f$ is absolutely continuous with $f' = g$ almost everywhere. So $f \in H_0^1$, and $\lVert f_n - f \rVert = \lVert f_n' - g \rVert_2 \to 0$.
:::

::: lean prop:hilb-h01
:::

The point bound in part 2 is the best one: @sec:hilb-riesz finds, for each $a$, a function with equality.

## From $\mathbb{C}^n$ to infinite dimension

In $\mathbb{C}^n$ each subspace is closed, each linear functional is bounded, and each orthonormal list extends to an orthonormal basis. In infinite dimension, closed subspaces, bounded functionals and complete orthonormal systems take their place, and a vector becomes the sum of a series. A2, Section 14.6 promised this step. Its spectral theorem comes in Chapter 10.

::: check chk:hilb-examples
1. Find $\lVert x \rVert$ in $\ell^2$ for $x = (2^{-k})_{k \ge 1}$, and $\langle x, y \rangle$ for $y = (1, 0, 0, \ldots)$.
2. Find $\lVert f \rVert$ in $H_0^1$ for $f(x) = x$ on $[0, \frac12]$ and $f(x) = 1 - x$ on $[\frac12, 1]$. Check the bound of part 2 of @prop:hilb-h01 at $a = \frac12$.
3. Why does $f(x) = x$ not lie in $H_0^1$?
:::
