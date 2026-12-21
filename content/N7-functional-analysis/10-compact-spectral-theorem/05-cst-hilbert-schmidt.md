---
title: Hilbert-Schmidt operators
---

Chapter 3 bounded an integral operator by the norm of its kernel: $\lVert T_k \rVert \le \lVert k \rVert_{L^2}$ (@prop:bop-kernel-bound). For $K$ the kernel has
$$ \lVert k \rVert_{L^2}^2 = \int_0^1 \!\! \int_0^1 \big( \min(x, y) - x y \big)^2 \, dy \, dx = 2 \int_0^1 \frac{x^3}{3} (1 - x)^2 \, dx = \frac{1}{90} , $$
since the kernel is $y (1 - x)$ for $y \le x$. So $\lVert K \rVert \le 1/\sqrt{90} = 0.10541$, while $\lVert K \rVert = 1/\pi^2 = 0.10132$. This section shows that the norm of the kernel measures the whole sequence of eigenvalues.

## The Hilbert-Schmidt norm

In this section $H_1$ and $H_2$ are separable Hilbert spaces, so they have countable complete orthonormal systems (@thm:hilb-separable).

::: definition def:cst-hilbert-schmidt (Hilbert-Schmidt operator)
Let $T \in B(H_1, H_2)$, and let $(u_n)$ be a countable complete orthonormal system of $H_1$. Then $T$ is a **Hilbert-Schmidt operator** if
$$ \lVert T \rVert_{\mathrm{HS}}^2 = \sum_n \lVert T u_n \rVert^2 < \infty . $$
The number $\lVert T \rVert_{\mathrm{HS}} \ge 0$ is the Hilbert-Schmidt norm of $T$.
:::

The sum does not depend on the system $(u_n)$. Let $(v_m)$ be a countable complete orthonormal system of $H_2$. By @thm:hilb-parseval, applied twice, and since a double series of terms $\ge 0$ can be summed in either order,
$$ \sum_n \lVert T u_n \rVert^2 = \sum_n \sum_m |\langle v_m, T u_n \rangle|^2 = \sum_m \sum_n |\langle T^* v_m, u_n \rangle|^2 = \sum_m \lVert T^* v_m \rVert^2 . $$
The right side does not depend on $(u_n)$, and $\lVert T^* \rVert_{\mathrm{HS}} = \lVert T \rVert_{\mathrm{HS}}$. The middle sum is the sum of the squared moduli of the matrix entries of $T$, as in the Frobenius norm of A1.

::: proposition prop:cst-hs-compact (Hilbert-Schmidt operators are compact)
Let $T \in B(H_1, H_2)$ be a Hilbert-Schmidt operator. Then:

1. $\lVert T \rVert \le \lVert T \rVert_{\mathrm{HS}}$;
2. $T$ is compact;
3. $\lVert T \rVert_{\mathrm{HS}}^2 = \sum_n s_n(T)^2$, and if $H_1 = H_2$ and $T$ is self-adjoint, then $\lVert T \rVert_{\mathrm{HS}}^2 = \sum_n \mu_n^2$.
:::

::: proof
For part 1, let $x = \sum_n c_n u_n$ with $c_n = \langle u_n, x \rangle$. By continuity, $T x = \sum_n c_n T u_n$, and by the Cauchy-Schwarz inequality for sums, $\lVert T x \rVert \le \sum_n |c_n| \lVert T u_n \rVert \le \lVert x \rVert \, \lVert T \rVert_{\mathrm{HS}}$.

For part 2, let $P_N$ be the orthogonal projection onto the span of $u_1, \dots, u_N$. Then $T P_N$ has finite rank. The operator $T - T P_N$ maps $u_n$ to $0$ for $n \le N$ and to $T u_n$ for $n > N$. By part 1, $\lVert T - T P_N \rVert^2 \le \sum_{n > N} \lVert T u_n \rVert^2 \to 0$. So $T$ is compact by @prop:fred-ideal.

For part 3, $T$ is compact, so take the eigenvectors $e_n$ of $T^* T$ from @thm:cst-schmidt, together with a countable complete orthonormal system of $\ker T$. This is a complete orthonormal system of $H_1$. Then $\lVert T e_n \rVert^2 = s_n^2$, and $T$ is $0$ on $\ker T$. If $T$ is self-adjoint, then $s_n(T) = |\mu_n|$.
:::

So a Hilbert-Schmidt operator has $\sum_n s_n^2 < \infty$. Conversely, a compact $T$ with $\sum_n s_n^2 < \infty$ is a Hilbert-Schmidt operator, by the same basis.

## Integral operators with square integrable kernels

On $L^2[0, 1]$ the Hilbert-Schmidt operators are the integral operators with kernels in $L^2([0, 1]^2)$, and the two norms agree.

::: theorem thm:cst-hilbert-schmidt-kernel (Hilbert-Schmidt operators and kernels)
1. Let $k \in L^2([0, 1]^2)$. Then the integral operator $T_k$ on $L^2[0, 1]$ is a Hilbert-Schmidt operator, and $\lVert T_k \rVert_{\mathrm{HS}} = \lVert k \rVert_{L^2}$.
2. Each Hilbert-Schmidt operator $T$ on $L^2[0, 1]$ is $T_k$ for exactly one $k \in L^2([0, 1]^2)$.
:::

::: proof
Let $(u_n)$ be a complete orthonormal sequence of $L^2[0, 1]$, for example $\sqrt2 \sin(n \pi x)$. Let $w_{mn}(x, y) = u_m(x) \overline{u_n(y)}$. By Fubini's theorem (@thm:fub-fubini), $\langle w_{mn}, w_{m'n'} \rangle = \langle u_m, u_{m'} \rangle \overline{\langle u_n, u_{n'} \rangle}$, so the $w_{mn}$ are orthonormal in $L^2([0, 1]^2)$.

They are complete. For $f, g \in L^2[0, 1]$ the product $f(x) \overline{g(y)}$ has the norm $\lVert f \rVert \lVert g \rVert$, so expanding $f$ and $g$ in the $u_n$ shows that it lies in the closed span of the $w_{mn}$. So the closed span contains the indicators of rectangles, and thus the step functions, which are dense in $L^2([0, 1]^2)$, as in @ex:fred-l2-kernels.

For part 1, Fubini's theorem gives
$$ \langle u_m, T_k u_n \rangle = \int_0^1 \!\! \int_0^1 \overline{u_m(x)} \, k(x, y) \, u_n(y) \, dy \, dx = \langle w_{mn}, k \rangle . $$
So by @thm:hilb-parseval in $L^2[0, 1]$ and then in $L^2([0, 1]^2)$,
$$ \sum_n \lVert T_k u_n \rVert^2 = \sum_n \sum_m |\langle u_m, T_k u_n \rangle|^2 = \sum_{m, n} |\langle w_{mn}, k \rangle|^2 = \lVert k \rVert_{L^2}^2 . $$

For part 2, let $c_{mn} = \langle u_m, T u_n \rangle$. Then $\sum_{m, n} |c_{mn}|^2 = \lVert T \rVert_{\mathrm{HS}}^2 < \infty$, so $k = \sum_{m, n} c_{mn} w_{mn}$ converges in $L^2([0, 1]^2)$ (@lem:hilb-series). By the identity above, $\langle u_m, T_k u_n \rangle = c_{mn} = \langle u_m, T u_n \rangle$ for all $m$ and $n$. So $T_k u_n = T u_n$ for each $n$, and $T_k = T$ by continuity. If also $T = T_{k'}$, then $\lVert k - k' \rVert_{L^2} = \lVert T_{k - k'} \rVert_{\mathrm{HS}} = 0$.
:::

So the coefficients of $k$ in the basis $w_{mn}$ are the matrix entries of $T_k$ in the basis $u_n$. If $T_k$ is self-adjoint, then in the basis $e_n$ of its eigenvectors, completed in $\ker T_k$, the matrix is diagonal, and
$$ k(x, y) = \sum_n \mu_n \, e_n(x) \, \overline{e_n(y)} \quad \text{in } L^2([0, 1]^2) . $$ {#eq:cst-kernel-expansion}
Section 10.6 shows when this series converges uniformly.

## Two sums

For $K$, @prop:cst-hs-compact and @thm:cst-hilbert-schmidt-kernel give
$$ \sum_{n=1}^{\infty} \frac{1}{n^4 \pi^4} = \lVert K \rVert_{\mathrm{HS}}^2 = \frac{1}{90} , \qquad \text{so} \qquad \sum_{n=1}^{\infty} \frac{1}{n^4} = \frac{\pi^4}{90} . $$
The first term $1/\pi^4$ is $92.4$ percent of $1/90$, so the bound $1/\sqrt{90}$ of Chapter 3 exceeds $1/\pi^2$ by only $4$ percent.

For $V$ the kernel is the indicator of the triangle $y < x$, with $\lVert V \rVert_{\mathrm{HS}}^2 = \frac12$, its area. By @prop:cst-volterra-norm the squared singular values are $1/((n - \frac12)^2 \pi^2) = 4/((2n - 1)^2 \pi^2)$, so
$$ \sum_{n=1}^{\infty} \frac{1}{(2n - 1)^2} = \frac{\pi^2}{8} . $$
The condition $\sum_n s_n^2 < \infty$ is weaker than $\sum_n s_n < \infty$: the diagonal operator on $\ell^2$ with the entries $1/n$ is a Hilbert-Schmidt operator, but the sum of its singular values is infinite.

::: check chk:cst-hilbert-schmidt
1. Is the identity on $\ell^2$ a Hilbert-Schmidt operator? Is it compact?
2. Find $\lVert T \rVert_{\mathrm{HS}}$ for the integral operator on $L^2[0, 1]$ with the kernel $x y$, and compare it with $\lVert T \rVert$.
3. Let $T$ be a Hilbert-Schmidt operator on $H_1$, and let $S \in B(H_1)$. Show that $S T$ is a Hilbert-Schmidt operator with $\lVert S T \rVert_{\mathrm{HS}} \le \lVert S \rVert \, \lVert T \rVert_{\mathrm{HS}}$.
:::
