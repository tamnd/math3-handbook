---
title: Exercises
---

::: exercise exr:fred-degenerate-rank {level=1}
Let $a_1, \dots, a_m, b_1, \dots, b_m$ be continuous on $[0, 1]$, and let $T$ be the integral operator on $L^2[0, 1]$ with the kernel $\sum_{i=1}^m a_i(x) b_i(y)$.

1. Show that the range of $T$ lies in the span of $a_1, \dots, a_m$, with equality if $b_1, \dots, b_m$ are linearly independent.
2. Find the rank of the integral operator with the kernel $(x + y)^2$.
3. Show that the range of $K$ has infinite dimension.
:::

::: exercise exr:fred-diagonal {level=1}
Let $d = (d_n)$ be a bounded sequence, and let $T_d x = (d_1 x_1, d_2 x_2, \ldots)$ on $\ell^p$ with $1 \le p < \infty$, or on $c_0$. Show that $T_d$ is compact if and only if $d_n \to 0$.
:::

::: exercise exr:fred-distance-compact {level=1}
1. Show that $\lVert S - T \rVert \ge 1$ for each compact $T \in B(\ell^2)$. Use @prop:fred-weak-to-norm.
2. Let $u_n = \sqrt{n} \, \mathbf{1}_{[1 - 1/n, 1]}$ in $L^2[0, 1]$. Show that $u_n \rightharpoonup 0$ and $\lVert M u_n \rVert \to 1$. Deduce that $\lVert M - T \rVert \ge 1$ for each compact $T$ on $L^2[0, 1]$.
:::

::: exercise exr:fred-sum-kernel {level=2}
Take real scalars, and let $T$ be the integral operator on $C[0, 1]$ with the kernel $x + y$.

1. Solve $f - \lambda T f = 1$. For which $\lambda$ is there no solution or more than one?
2. Let $\lambda_0 = 4 \sqrt3 - 6$. Find the kernel of $I - \lambda_0 T$. For which $a, b \in \mathbb{R}$ is $f - \lambda_0 T f = a + b x$ solvable?
:::

::: exercise exr:fred-shift-powers {level=2}
On $\ell^2$:

1. Show that $\operatorname{ind} S^k = -k$ and $\operatorname{ind} (S^*)^k = k$.
2. Show that $S^j (S^*)^k$ is a Fredholm operator for $j, k \ge 0$, and find its index. Find its kernel when $j = k$.
3. Show that $S^k + T$ is not invertible for $k \ge 1$ and each compact $T$.
:::

::: exercise exr:fred-ideal-hilbert {level=2}
Let $H$ be a Hilbert space, with the adjoint $T^*$ of @def:sptr-hilbert-adjoint.

1. Show that $T \in B(H)$ is compact if and only if $T^* T$ is compact. Use $\lVert T x \rVert^2 = \langle x, T^* T x \rangle$.
2. Let $\mathcal{J} \ne \{0\}$ be a two-sided ideal of $B(\ell^2)$. Show that $\mathcal{J}$ contains each operator $x \mapsto \langle u, x \rangle v$, and so each operator of finite rank.
3. Deduce that each closed two-sided ideal $\mathcal{J} \ne \{0\}$ of $B(\ell^2)$ contains all compact operators.
:::

::: exercise exr:fred-rank-two-spectrum {level=2}
Take complex scalars. Let $T$ be the integral operator on $L^2[0, 1]$ with the kernel $\sum_{i=1}^m a_i(x) b_i(y)$, with continuous $a_i, b_i$ and linearly independent $a_1, \dots, a_m$. Let $B_{ij} = \int_0^1 b_i a_j$, as in Section 9.1.

1. Show that $z \ne 0$ is an eigenvalue of $T$ if and only if it is an eigenvalue of the matrix $B$, with the same dimension of the eigenspace.
2. Part 1 holds on $[0, 2\pi]$, with the integrals over $[0, 2\pi]$. Find the spectrum of the integral operator with the kernel $\cos(x - y)$ on $L^2[0, 2\pi]$, and the eigenspaces.
:::

::: exercise exr:fred-power-compact {level=3}
Let $X$ be a complex Banach space, and let $T \in B(X)$ with $T^m$ compact for some $m \ge 1$. Let $z \ne 0$.

1. Find an operator $Q$, a polynomial in $T$, with $z^m - T^m = (z - T) Q = Q (z - T)$.
2. Show that $z - T$ is a Fredholm operator with index $0$. Use @prop:fred-open along the path $z - t T$, $0 \le t \le 1$.
3. Deduce that $z - T$ is injective if and only if it is onto, and that $\sigma(T)$ is countable with $0$ as its only possible limit point.
4. On $\ell^2 \times \ell^2$ let $T(x, y) = (y, 0)$. Show that $T$ is not compact, $T^2 = 0$ and $\sigma(T) = \{0\}$.
:::

::: exercise exr:fred-alternative-index {level=3}
This exercise proves @thm:fred-alternative with the index. Let $T \in B(X)$ be compact.

1. Show that the range of $I - T$ has finite codimension. Use only @thm:fred-schauder, @thm:fred-riesz and the first half of the proof of part 2 of @prop:fred-solvability.
2. Deduce from @prop:fred-open, applied along the path $I - t T$, that $\operatorname{ind} (I - T) = 0$.
3. Deduce part 1 of @thm:fred-alternative.
4. Show that the codimension of the range of $I - T$ is $\dim \ker(I - T')$, and deduce part 2 of @thm:fred-alternative. Check that no step uses the theorem.
:::

::: exercise exr:fred-schauder-weak-star {level=3}
This exercise proves @thm:fred-schauder with the weak-star topology. Let $T \in B(X, Y)$ be compact, and let $(g_n)$ be a bounded sequence in $Y^*$.

1. Show that the closure $Y_0$ of $T(X)$ is separable.
2. Show that a subsequence $(g_{n_k})$ converges at each point of $Y_0$. Use @prop:wtop-sequential.
3. Show that $(g_{n_k})$ converges uniformly on the compact closure of $T(\overline{B}_X)$, and deduce that $(T' g_{n_k})$ converges in $X^*$.
4. Let $S \in B(X, Y)$ with $S'$ compact. Apply parts 1 to 3 to $S'$, and deduce that $S$ is compact.
:::

::: exercise exr:fred-coordinate-projections {level=3}
Let $X$ be $\ell^p$ with $1 \le p < \infty$, or $c_0$, and let $P_n x = (x_1, \dots, x_n, 0, \ldots)$.

1. Show that $P_n y \to y$ uniformly for $y$ in each compact set $L \subseteq X$.
2. Deduce that each compact $T \in B(Z, X)$, with $Z$ a Banach space, is the limit in norm of the operators $P_n T$ of finite rank.
3. On $\ell^1$ let $T x = (\sum_k x_k) e_1$. Show that $\lVert T - T P_n \rVert = 1$ for each $n$.
:::

::: exercise exr:fred-fredholm1903 {level=4 source=fredholm1903}
Fredholm built his theory on a determinant. Let $k$ be continuous on $[0, 1]^2$, with complex values, and put
$$ c_n = \int_0^1 \!\! \cdots \! \int_0^1 \det \big( k(x_i, x_j) \big)_{i, j \le n} \, dx_1 \cdots dx_n , \qquad d(\lambda) = \sum_{n \ge 0} \frac{(-\lambda)^n}{n!} \, c_n , $$
with $c_0 = 1$.

1. For the kernel $\sum_{i=1}^m a_i(x) b_i(y)$ and the matrix $B$ of Section 9.1, show that $c_n$ is $n!$ times the sum of the principal minors of size $n$ of $B$. Deduce that $d(\lambda) = \det(I - \lambda B)$.
2. Compute $d$ for the kernel $1 + x y$ in two ways.
3. Let $|k| \le \beta$. Show with Hadamard's inequality, $|\det(v_1, \dots, v_n)| \le \prod_i |v_i|$, that $|c_n| \le n^{n/2} \beta^n$. Deduce that $d$ is an entire function of $\lambda$ for each continuous kernel.
:::

::: exercise exr:fred-riesz1918 {level=4 source=riesz1918}
Let $X$ be a Banach space and $T \in B(X)$ compact, with the chains $N_k$ and $R_k$ of Section 9.4. Let $p$ and $q$ be the least integers of @prop:fred-chains.

1. Show that $p = q$.
2. Show that $X = N_p \oplus R_p$, and that $T$ maps $N_p$ and $R_p$ into themselves.
3. Show that $I - T$ maps $R_p$ onto itself with a bounded inverse, and that $(I - T)^p = 0$ on $N_p$.
4. Find $p$, $N_p$ and $R_p$ in @ex:fred-chains-example.
:::

::: exercise exr:fred-nystrom-compute {level=2 compute=true}
Use @alg:fred-nystrom with the trapezoid rule for $f - \lambda A f = 1$, with $\lambda = 1$, $2$ and $2.9$ and $n = 10$, $100$ and $1000$ nodes.

1. Tabulate the error at $x = 1$. Show that it behaves like $C h^2$, and find $C$ as a function of $\lambda$.
2. Explain why the error for $\lambda = 2.9$ is much larger than for $\lambda = 1$.
:::

::: exercise exr:fred-lean {level=2 lean=true}
In Lean with Mathlib, let `X` be a complex Banach space, let `T : X →L[ℂ] X` be compact, and let `c ≠ 0`. Prove that `c` is an eigenvalue of `T` or lies in the resolvent set, as in @thm:fred-spectrum. Use `hT.hasEigenvalue_or_mem_resolventSet hc`.
:::

::: lean exr:fred-lean
:::

::: exercise exr:fred-completely-continuous {level=3}
An operator $T \in B(X, Y)$ is completely continuous if $x_n \rightharpoonup x$ gives $T x_n \to T x$ in norm.

1. Let $X$ be reflexive. Show that each completely continuous $T$ is compact. Use @thm:wtop-reflexive-ball.
2. Show that the identity of $\ell^1$ is completely continuous and not compact. Use Schur's theorem of Section 7.2.
:::

::: exercise exr:fred-diagonal-fredholm {level=2}
1. With the notation of @exr:fred-diagonal on $\ell^2$, show that $T_d$ is a Fredholm operator if and only if only finitely many $d_n$ are $0$ and $\liminf |d_n| > 0$. Find the index.
2. Show that $M$ on $L^2[0, 1]$ is not a Fredholm operator.
:::

::: exercise exr:fred-bifurcation {level=2}
Take real scalars and $\lambda \in \mathbb{R}$. Consider $u(x) = \lambda x \int_0^1 y \sin u(y) \, dy$ for $u \in C[0, 1]$.

1. Show that each solution is $u = a x$ with $a = \lambda \varphi(a)$, where $\varphi(a) = \int_0^1 y \sin(a y) \, dy$.
2. Show that $u = 0$ is the only solution for $|\lambda| \le 3$.
3. Show that there is a solution $u \ne 0$ for each $\lambda > 3$.
:::
