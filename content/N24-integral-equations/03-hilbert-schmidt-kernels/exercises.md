---
title: Exercises
---

::: exercise exr:hske-sum {level=1}
Let $K$ be the operator with the kernel $x + y$ on $[0, 1]^2$.

1. Find all nonzero eigenvalues of $K$. What are its singular values?
2. Check that $\sum s_n^2 = \lVert k \rVert^2$.
:::

::: exercise exr:hske-bridge {level=1}
Let $k(x, y) = \min(x, y) - xy$ on $[0, 1]^2$.

1. Write $k$ as a series in the functions $\sin n \pi x \, \sin n \pi y$. Why does it converge at each point?
2. Put $x = y = \frac12$. Which sum do you get?
:::

::: exercise exr:hske-cosine {level=1}
Let $k(x, y) = \cos(x - y)$.

1. What is the rank of this kernel on an interval of positive length?
2. Find the singular values of $k$ on $[0, 2\pi]^2$.
3. Find infinitely many best approximations of $k$ of rank 1 on $[0, 2\pi]^2$.
:::

::: exercise exr:hske-gram {level=1}
Let $V$ be the operator of integration on $L^2[0, 1]$.

1. Find the kernels of $V^* V$ and of $V V^*$.
2. For both kernels integrate $k(x, x)$ over $[0, 1]$. Why must the two numbers be equal?
:::

::: exercise exr:hske-min-error {level=2}
Let $E_N$ be the error in $L^2([0, 1]^2)$ of the best approximation of $\min(x, y)$ by a sum of $N$ products.

1. Show that $\frac{1}{\sqrt3 \, \pi^2 (N + \frac12)^{3/2}} \le E_N \le \frac{1}{\sqrt3 \, \pi^2 N^{3/2}}$ for $N \ge 1$.
2. Deduce that $E_N \le 10^{-6}$ exactly for $N \ge 1507$.
:::

::: exercise exr:hske-circle {level=2}
Let $c \in L^2[0, 1]$ be continued to a function with the period 1, with the Fourier coefficients $\hat c(n) = \int_0^1 c(t) e^{-2 \pi i n t} \, dt$. Let $k(x, y) = c(x - y)$ on $[0, 1]^2$.

1. Show that the nonzero eigenvalues of $K$ are the numbers $\hat c(n) \ne 0$, $n \in \mathbb{Z}$, and that the singular values are the numbers $|\hat c(n)| > 0$, in decreasing order.
2. When is $K$ self-adjoint?
3. Find the singular values for $c(t) = t - \frac12$, $0 \le t < 1$. Compare the limit of $n s_n$ with @eq:hske-jump.
:::

::: exercise exr:hske-abs {level=2}
Let $K$ have the kernel $|x - y|$ on $[-1, 1]^2$.

1. Show with @thm:hske-smooth that $n^{3/2} s_n(K) \to 0$.
2. Use $|x - y| = 2 (x - y)_+ - (x - y)$ and the operator $W f(x) = \int_{-1}^x f(y) \, dy$ to show that $s_{2n+1}(K) \le \frac{8}{(n - \frac12)^2 \pi^2}$ for $n \ge 1$.
:::

::: exercise exr:hske-equality {level=2}
1. Let $A$ be a normal matrix with complex entries. Show that $|\mu_1 \cdots \mu_n| = s_1 \cdots s_n$ for all $n$.
2. For $0 < c < 1$ let
$$ A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & c \end{pmatrix} . $$
For which $c$ is there equality in @eq:hske-weyl for $n = 2$? Is $A$ normal?
:::

::: exercise exr:hske-picard-volterra {level=2}
Consider $V f = g$ on $[0, 1]$, with $(V f)(x) = \int_0^x f(y) \, dy$ and $g \in L^2[0, 1]$.

1. Show that $N(V^*) = \{0\}$. Show that $\sum_n \omega_n^2 |\langle \tilde e_n, g \rangle|^2 < \infty$ holds exactly when $g$ is equal almost everywhere to an absolutely continuous function with $g(0) = 0$ and $g' \in L^2[0, 1]$. What is the value of the sum?
2. Compute the terms of the sum for $g = 1$ and for $g = x$.
:::

::: exercise exr:hske-tikhonov-unique {level=2}
Let $C \subset L^2(I)$ be a nonempty closed convex set, for example the set of all $f \ge 0$. Let $\alpha > 0$ and let $\Phi_\alpha$ be as in @eq:hske-tikhonov-functional.

1. Show for all $f, h \in L^2(I)$ that
$$ \frac12 \Phi_\alpha(f) + \frac12 \Phi_\alpha(h) - \Phi_\alpha \Big( \frac{f + h}{2} \Big) = \frac14 \lVert K (f - h) \rVert^2 + \frac\alpha4 \lVert f - h \rVert^2 . $$
2. Deduce that $\Phi_\alpha$ has exactly one minimum point on $C$.
3. Let $k = 1$ on $[0, 1]^2$ and $g = -1$. Find the minimum point on $L^2[0, 1]$ and the one on the set of all $f \ge 0$.
:::

::: exercise exr:hske-landweber {level=2}
Let $\lVert K \rVert < 1$ and $g \in L^2(J)$. Put $f_0 = 0$ and $f_{m+1} = f_m + K^* (g - K f_m)$.

1. Show that $f_m = \sum_n \frac{1 - (1 - s_n^2)^m}{s_n} \langle \tilde e_n, g \rangle \, e_n$.
2. Let $K f = g$ have a solution. Show that $f_m \to f^\dagger$.
3. Now start from $g^\delta$ with $\lVert g^\delta - g \rVert \le \delta$. Show that the result $f_m^\delta$ satisfies $\lVert f_m^\delta - f_m \rVert \le \sqrt m \, \delta$. How can one choose $m$ as a function of $\delta$?
:::

::: exercise exr:hske-one-plus-xy {level=2}
Let $K$ have the kernel $1 + xy$ on $[0, 1]^2$.

1. Find the two nonzero eigenvalues and their eigenfunctions. Which eigenfunction is positive?
2. Compute the bounds of @prop:hske-iteration for $f = 1$ and $n = 0, 1$.
:::

::: exercise exr:hske-hoelder {level=3}
Let $k$ and $d = \frac{\partial^r k}{\partial x^r}$ be as in @thm:hske-smooth. Let $0 < \alpha \le 1$ and $L \in L^2(I)$, and suppose that $|d(x, y) - d(x', y)| \le L(y) \, |x - x'|^\alpha$ for all $x, x' \in [0, 1]$ and almost every $y$.

1. Divide $[0, 1]$ into $N$ equal intervals, and replace $d(\cdot, y)$ on each of them by its mean. Deduce that $s_{2N}(D) \le \lVert L \rVert \, N^{-1/2 - \alpha}$.
2. Show that $s_n(K) = O(n^{-r - 1/2 - \alpha})$.
:::

::: exercise exr:hske-tikhonov-order {level=3}
Let $K$ have infinitely many singular values, let $f^\dagger \in N(K)^\perp$, and let $g = K f^\dagger$. Let $\alpha(\delta) > 0$ be any rule for the parameter. Suppose that
$$ \sup \big\{ \lVert f_{\alpha(\delta)}^\delta - f^\dagger \rVert : \lVert g^\delta - g \rVert \le \delta \big\} = o(\delta^{2/3}) \qquad (\delta \to 0) . $$
Show that $f^\dagger = 0$.

1. Take $g^\delta = g$, and show that $\alpha \lVert f^\dagger \rVert \le (\alpha + \lVert K \rVert^2) \lVert f_\alpha - f^\dagger \rVert$. If $f^\dagger \ne 0$, what follows for $\alpha(\delta)$?
2. Take $\delta = s_j^3$ and $g^\delta = g + \delta \tilde e_j$.
:::

::: exercise exr:hske-schur {level=3}
Let $T$ be a Hilbert-Schmidt operator on a complex Hilbert space $H$, with the nonzero eigenvalues $\mu_1, \mu_2, \dots$ repeated by their algebraic multiplicity.

1. Find orthonormal vectors $\varphi_1, \varphi_2, \dots$, one for each $\mu_j$, with $\langle \varphi_j, T \varphi_j \rangle = \mu_j$, such that $\varphi_1, \dots, \varphi_n$ span an invariant subspace for each $n$.
2. Deduce Schur's inequality $\sum_j |\mu_j|^2 \le \lVert T \rVert_{\mathrm{HS}}^2$ without @thm:hske-weyl.
3. Show that there is equality if and only if $T$ is normal, that is $T T^* = T^* T$.
:::

::: exercise exr:hske-heat {level=3}
A rod of length $\pi$ has the temperature $f(x)$ at the time 0, and its ends are kept at the temperature 0. So the temperature $v(x, t)$ satisfies $v_t = v_{xx}$, $v(0, t) = v(\pi, t) = 0$ and $v(\cdot, 0) = f$. We measure $g = v(\cdot, T)$ and want to find $f$. Take the formula $v(x, t) = \sum_n e^{-n^2 t} \langle e_n, f \rangle e_n(x)$ with $e_n(x) = \sqrt{\frac2\pi} \sin nx$ as known.

1. Write this as an equation of the first kind. Find its kernel and its singular values.
2. For which $g \in L^2(0, \pi)$ is there an $f \in L^2(0, \pi)$?
3. Let $T = 0.1$. By which factor does an error in the direction $e_{10}$ grow? The error of the data has the norm $10^{-3}$. How many terms of the series can we take if each single term may give an error of at most $0.1$?
4. What do the two source conditions of @sec:hske-tikhonov say about $f$?
:::

::: exercise exr:hske-power {level=4}
Let $X$ and $\sigma$ be as in @thm:hske-jentzsch, and let $k \ge 0$ be continuous on $X \times X$. Suppose that for some $p \ge 1$ the kernel $k_p$ of $K^p$ is positive everywhere.

1. Show that all statements of @thm:hske-jentzsch hold for $K$.
2. Show that this applies to $k(x, y) = |x - y|$ on $[-1, 1]$. Find the largest eigenvalue and its positive eigenfunction. (Look for an even function $u$ with $\rho u'' = 2u$.)
:::

::: exercise exr:hske-blur {level=2 compute=true}
A picture with one line of points is blurred by a lens. The sharp picture is $f = 1$ on $(0.3, 0.6)$ and $f = 0$ elsewhere on $[0, 1]$. The blurred picture is $g = K f$ with the kernel $\frac{1}{\sigma \sqrt{2\pi}} e^{-(x - y)^2 / (2\sigma^2)}$ and $\sigma = 0.05$. Use the midpoint rule with 100 cells. To each of the 100 values of $g$ add a random number between $-\varepsilon$ and $\varepsilon$, for $\varepsilon = 0.1$, $0.01$ and $0.001$.

1. Print some singular values. How many of them are larger than the relative error of the data?
2. Compute $f_\alpha^\delta$ for $\alpha = \delta$, for $\alpha = \delta^2$ and for $\alpha = 10^{-8}$. Find also the smallest error for $\alpha = 10^{q/4}$, $q = -32, \dots, 0$.
3. Why does the smallest error fall so slowly from one $\varepsilon$ to the next?
:::

::: exercise exr:hske-lean-diagonal {level=2 lean=true}
Let $d_0 \ge d_1 \ge \dots \ge d_{n-1} \ge 0$ be real numbers, let $T x = (d_i x_i)_i$ on $\mathbb{R}^n$, and let $N < n$. Prove in Lean:

1. For each linear map $F \colon \mathbb{R}^n \to \mathbb{R}^n$ whose range has a dimension of at most $N$ there is an $x \ne 0$ with $d_N \lVert x \rVert \le \lVert T x - F x \rVert$.
2. If $F x$ keeps the entries $d_i x_i$ with $i < N$ and puts 0 for the others, then $\lVert T x - F x \rVert \le d_N \lVert x \rVert$ for all $x$.
:::

## Talk about it

1. A camera moves during the exposure, or it is out of focus. Which of the two pictures can be repaired better, and what does the kernel have to do with it?
2. A program solves $K f = g$ with a finer and finer grid, and the result becomes worse. Explain this to a friend without the word "compact".
3. Tikhonov's method always gives an answer. How would you find out if you can trust it?
