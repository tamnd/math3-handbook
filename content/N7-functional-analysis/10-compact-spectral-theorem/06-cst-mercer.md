---
title: Mercer's theorem
---

For $K$ the series @eq:cst-kernel-expansion reads
$$ \min(x, y) - x y = \sum_{n=1}^{\infty} \frac{2 \sin(n \pi x) \sin(n \pi y)}{n^2 \pi^2} . $$
On the diagonal $y = x$ the left side is $x (1 - x)$, with the integral $\frac16$, and the right side has the integral $\sum_n 1/(n^2 \pi^2)$. Agreement on the diagonal would give $\sum_n 1/n^2 = \pi^2/6$. But @eq:cst-kernel-expansion holds in $L^2([0, 1]^2)$, and the diagonal has measure $0$. @fig:cst-mercer shows that the partial sums do tend to $x (1 - x)$ there, and Mercer's theorem proves it.

::: figure fig:cst-mercer {fig=n7-cst-mercer width=0.75}
The partial sums $\sum_{n \le N} 2 \sin^2(n \pi x)/(n^2 \pi^2)$ on $[0, 1]$ for $N = 1, 2, 4, 8$ (thin), below the function $x (1 - x)$ (thick). Each added term is $\ge 0$, so the partial sums increase with $N$. For $N = 8$ the gap is at most $0.017$.
:::

## Positive kernels

In this section $[a, b]$ is a compact interval, and a kernel is a continuous function on $[a, b]^2$.

::: definition def:cst-positive-kernel (Mercer kernel)
A continuous function $k$ on $[a, b]^2$ is a **Mercer kernel** if $k(y, x) = \overline{k(x, y)}$ for all $x, y$, and if for all points $x_1, \dots, x_m \in [a, b]$ and numbers $c_1, \dots, c_m \in \mathbb{K}$
$$ \sum_{i, j = 1}^{m} \overline{c_i} \, k(x_i, x_j) \, c_j \ge 0 . $$
:::

So each matrix $(k(x_i, x_j))$ is positive semidefinite, and $k(x, x) \ge 0$. By @thm:cst-hilbert-schmidt-kernel on $[a, b]$, $T_k$ is compact, and the symmetry of $k$ makes it self-adjoint.

The condition makes $T_k$ positive. For continuous $f$, $\langle f, T_k f \rangle$ is the limit of the Riemann sums $h^2 \sum_{i, j} \overline{f(x_i)} k(x_i, x_j) f(x_j) \ge 0$ over the midpoints $x_i$ of $m$ pieces of length $h$. The continuous functions are dense in $L^2[a, b]$, so $\langle f, T_k f \rangle \ge 0$ for each $f$. @exr:cst-mercer-positive proves the converse.

The eigenfunctions are continuous. For $f \in L^2[a, b]$, the Cauchy-Schwarz inequality gives $|T_k f(x) - T_k f(x')| \le \sup_y |k(x, y) - k(x', y)| \, \sqrt{b - a} \, \lVert f \rVert$, so $e_n = T_k e_n / \mu_n$ has a continuous representative, and we always use it.

A kernel of the form $k(x, y) = \int_0^1 \overline{g_x(t)} g_y(t) \, dt$, where $x \mapsto g_x$ is continuous from $[a, b]$ to $L^2[0, 1]$, is a Mercer kernel, since the sum in the definition is $\lVert \sum_j c_j g_{x_j} \rVert^2$. Both kernels of this section have this form:
$$ \min(x, y) = \int_0^1 \mathbb{1}_{[0, x]} \mathbb{1}_{[0, y]} \, dt , \qquad \min(x, y) - x y = \int_0^1 \big( \mathbb{1}_{[0, x]} - x \big) \big( \mathbb{1}_{[0, y]} - y \big) \, dt . $$ {#eq:cst-gram-kernels}

## Mercer's theorem

::: theorem thm:cst-mercer (Mercer's theorem)
Let $k$ be a Mercer kernel on $[a, b]^2$, and let $\mu_n$ and $e_n$ be the eigenvalues and the continuous eigenfunctions of $T_k$, as in @thm:cst-spectral. Then
$$ k(x, y) = \sum_n \mu_n \, e_n(x) \, \overline{e_n(y)} , $$ {#eq:cst-mercer}
and the series converges absolutely and uniformly on $[a, b]^2$. In particular,
$$ \sum_n \mu_n = \int_a^b k(x, x) \, dx . $$ {#eq:cst-trace}
:::

This is **Mercer's theorem**, and @exr:cst-mercer-proof gives the proof. The kernel left after $N$ terms is again positive, so the series on the diagonal has partial sums at most $k(x, x)$, and Dini's theorem (@prop:nsp-dini) makes its convergence uniform.

For a matrix, the sum of the eigenvalues and the sum of the diagonal entries are both the [[trace]].

::: proposition prop:cst-basel (The sum of $1/n^2$)
$$ \sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} . $$
:::

::: proof
The kernel $\min(x, y) - x y$ of $K$ is a Mercer kernel by @eq:cst-gram-kernels. Its eigenvalues are $1/(n^2 \pi^2)$, and $k(x, x) = x (1 - x)$. By @eq:cst-trace, $\sum_n 1/(n^2 \pi^2) = \int_0^1 x (1 - x) \, dx = \frac16$.
:::

## The kernel $\min(x, y)$

The kernel $\min(x, y)$ is the covariance of Brownian motion. @fig:cst-min-kernel shows it as a function of $x$, with its first eigenfunctions.

::: figure fig:cst-min-kernel {fig=n7-cst-min-kernel width=0.95}
Left: the kernel $\min(x, y)$ as a function of $x \in [0, 1]$ for $y = 0.25, 0.5, 0.75, 1$. It rises with the slope $1$ up to $x = y$ and is constant after. Right: the eigenfunctions $\sqrt2 \sin((n - \frac12) \pi x)$ for $n = 1, 2, 3$. Each is $0$ at $x = 0$ and has the slope $0$ at $x = 1$.
:::

::: proposition prop:cst-min-kernel (The kernel $\min(x, y)$)
The integral operator on $L^2[0, 1]$ with the kernel $\min(x, y)$ is $V V^*$. Its eigenvalues are $1/((n - \frac12)^2 \pi^2)$, $n \ge 1$, with the eigenfunctions $\sqrt2 \sin((n - \frac12) \pi x)$, and
$$ \min(x, y) = \sum_{n=1}^{\infty} \frac{2 \sin((n - \frac12) \pi x) \sin((n - \frac12) \pi y)}{(n - \frac12)^2 \pi^2} $$
uniformly on $[0, 1]^2$. Its trace is $\frac12$.
:::

::: proof
By Fubini's theorem, $V V^* f(x) = \int_0^x \int_t^1 f(y) \, dy \, dt = \int_0^1 \min(x, y) f(y) \, dy$, since for fixed $y$ the variable $t$ runs over $[0, \min(x, y)]$. Apply @thm:cst-schmidt to $V$, with the eigenfunctions $e_n = \sqrt2 \cos((n - \frac12) \pi x)$ of $V^* V$ and $s_n = 1/((n - \frac12) \pi)$ from @prop:cst-volterra-norm. Then $\tilde e_n = V e_n / s_n = \sqrt2 \sin((n - \frac12) \pi x)$. Taking adjoints in @eq:cst-schmidt gives $V^* y = \sum_n s_n \langle \tilde e_n, y \rangle e_n$, so
$$ V V^* y = \sum_n s_n^2 \, \langle \tilde e_n, y \rangle \, \tilde e_n . $$
This is the expansion @eq:cst-expansion of $V V^*$, and the $\tilde e_n$ are its eigenfunctions with the eigenvalues $s_n^2$. The kernel $\min(x, y)$ is a Mercer kernel by @eq:cst-gram-kernels, so @thm:cst-mercer gives the uniform expansion, and @eq:cst-trace gives the trace $\int_0^1 x \, dx = \frac12$.
:::

The trace gives $\sum_n 1/((n - \frac12)^2 \pi^2) = \frac12$, which is the sum $\sum_n 1/(2n - 1)^2 = \pi^2/8$ of Section 10.5 again. The eigenvalues of $V^* V$ and $V V^*$ agree, but their eigenfunctions differ: cosines for $V^* V$, sines for $V V^*$.

## Trace class operators

The operators of Mercer's theorem have $\sum_n s_n < \infty$. This class has a name.

::: definition def:cst-trace-class (Trace class operator)
A compact operator $T \colon H_1 \to H_2$ between Hilbert spaces is a **trace class operator** if $\sum_n s_n(T) < \infty$. If $T \in B(H)$ is positive and of trace class, its trace is $\operatorname{tr} T = \sum_n \mu_n$.
:::

A trace class operator is a Hilbert-Schmidt operator, since $\sum_n s_n^2 \le s_1 \sum_n s_n$. By @thm:cst-mercer each Mercer kernel gives a trace class operator, whose trace is the integral of the diagonal, such as $\operatorname{tr} K = \frac16$. @exr:cst-trace-basis computes the trace of a positive operator in any complete orthonormal system.

::: check chk:cst-mercer
1. Is the kernel $k(x, y) = x - y$ a Mercer kernel on $[0, 1]^2$? Is $k(x, y) = x y$?
2. Use @eq:cst-trace to find the trace of the integral operator with the kernel $e^{x + y}$ on $[0, 1]^2$, and find its only nonzero eigenvalue.
3. Is $V$ a trace class operator?
:::
