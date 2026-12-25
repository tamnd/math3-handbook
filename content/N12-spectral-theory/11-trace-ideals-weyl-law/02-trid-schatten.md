---
title: Schatten classes
---

Let $\mathcal{H}$ be a separable Hilbert space and $A$ a compact operator on it. We list its singular values $s_1(A) \ge s_2(A) \ge \cdots$ as in @def:cst-singular-values and put $s_n(A) = 0$ when fewer than $n$ exist. By @thm:cst-min-max for $A^* A$, whose Rayleigh quotient is $\lVert Ax \rVert^2 / \lVert x \rVert^2$,
$$ s_n(A) = \max_{\dim E = n} \; \min_{x \in E, \, \lVert x \rVert = 1} \lVert A x \rVert . $$ {#eq:trid-max-min}
If $A^* A$ has fewer than $n$ positive eigenvalues, each $E$ of dimension $n$ meets $\ker A$, and both sides are $0$.

::: definition def:trid-schatten (Schatten class)
Let $1 \le p < \infty$. The **Schatten class** $\mathcal{S}_p$ is the set of the compact operators $A$ with $\sum_n s_n(A)^p < \infty$, and $\lVert A \rVert_{\mathcal{S}_p} = (\sum_n s_n(A)^p)^{1/p}$.
:::

So $\mathcal{S}_1$ is the trace class (@def:cst-trace-class), and $\mathcal{S}_2$ is the Hilbert-Schmidt class with $\lVert A \rVert_{\mathcal{S}_2} = \lVert A \rVert_{HS}$ (@prop:cst-hs-compact). We write $\mathcal{S}_\infty$ for the compact operators with the operator norm, which is $s_1$. For $p < p'$, $s_n^{p'} \le s_1^{p' - p} s_n^p$ and $s_1 \le \lVert A \rVert_{\mathcal{S}_p}$ give $\lVert A \rVert_{\mathcal{S}_{p'}} \le \lVert A \rVert_{\mathcal{S}_p}$, so $\mathcal{S}_p \subset \mathcal{S}_{p'}$. The classes are also called **trace ideals** (@thm:trid-ideal). For matrices, $\lVert A \rVert_{\mathcal{S}_p}$ is the Schatten norm of C3.

::: example ex:trid-volterra (The Volterra operator)
The Volterra operator $J f(x) = \int_0^x f(y) \, dy$ on $L^2[0, 1]$ has the singular values $s_k(J) = \frac{2}{(2k - 1)\pi}$ (@exr:trid-volterra). So $J \in \mathcal{S}_p$ exactly for $p > 1$: it is a Hilbert-Schmidt operator that is not of trace class. Also $\lVert J \rVert_{\mathcal{S}_2}^2 = \frac{4}{\pi^2} \sum_k \frac{1}{(2k - 1)^2} = \frac12$, the integral of the square of its kernel $\mathbf{1}_{y < x}$. @fig:trid-singular-values compares it with a kernel of trace class.
:::

::: figure fig:trid-singular-values {fig=n12-trid-singular-values width=0.95}
The singular values $s_k$ against $k$ on logarithmic scales, exact (lines) and from matrices of size $400$ (dots). (a) The Volterra operator, slope $-1$. (b) The kernel $\min(x, y) - xy$ of N7, with $s_k = 1/(k^2 \pi^2)$ and slope $-2$.
:::

Two rules follow from @eq:trid-max-min. For bounded $B$ and $C$,
$$ s_n(BAC) \le \lVert B \rVert \, s_n(A) \, \lVert C \rVert . $$ {#eq:trid-sn-ideal}
For $B$ it is enough that $\lVert BAx \rVert \le \lVert B \rVert \lVert Ax \rVert$. For $C$, let $E$ have dimension $n$. If $C$ is not injective on $E$, the minimum for $AC$ is $0$. Otherwise $CE$ has dimension $n$, and a unit vector $y = Cx$ in $CE$ with $\lVert Ay \rVert \le s_n(A)$ gives $\lVert ACx \rVert \le s_n(A) \lVert C \rVert \lVert x \rVert$.

::: theorem thm:trid-ky-fan (Ky Fan's inequality)
Let $A$ and $B$ be compact and $k \ge 1$. Then
$$ \sum_{n \le k} s_n(A) = \sup \Big| \sum_{n \le k} \langle y_n, A x_n \rangle \Big| , $$ {#eq:trid-ky-fan-sup}
where $(x_n)$ and $(y_n)$ run over the orthonormal families of $k$ vectors, and
$$ \sum_{n \le k} s_n(A + B) \le \sum_{n \le k} s_n(A) + \sum_{n \le k} s_n(B) . $$ {#eq:trid-ky-fan}
:::

::: proof
Write $Ax = \sum_m s_m \langle e_m, x \rangle \tilde e_m$ by @thm:cst-schmidt. The choice $x_n = e_n$, $y_n = \tilde e_n$ gives the sum $\sum_{n \le k} s_n$ (if $A$ has rank $r < k$, take $x_n \in \ker A$ for $n > r$). Conversely, $\sum_{n \le k} \langle y_n, A x_n \rangle = \sum_m s_m c_m$ with $c_m = \sum_{n \le k} \langle e_m, x_n \rangle \langle y_n, \tilde e_m \rangle$. Let $a_m = \sum_n |\langle e_m, x_n \rangle|^2$ and $b_m = \sum_n |\langle \tilde e_m, y_n \rangle|^2$. By Bessel's inequality (@prop:hilb-bessel) in $m$, $\sum_m a_m \le k$ and $\sum_m b_m \le k$; in $n$, $a_m \le 1$ and $b_m \le 1$. With the Cauchy-Schwarz inequality, $w_m = |c_m| \le \sqrt{a_m b_m} \le \frac12 (a_m + b_m)$. So $0 \le w_m \le 1$ and $\sum_m w_m \le k$, and since the $s_m$ decrease,
$$ \sum_m s_m w_m - \sum_{m \le k} s_m = \sum_{m \le k} s_m (w_m - 1) + \sum_{m > k} s_m w_m \le s_k \Big( \sum_m w_m - k \Big) \le 0 . $$
This proves @eq:trid-ky-fan-sup. The right side of @eq:trid-ky-fan-sup is subadditive in $A$, which is @eq:trid-ky-fan.
:::

This is the **Ky Fan inequality** [@fan1951] for the Ky Fan norms of C3 (@fig:trid-ky-fan). To pass from partial sums to $p$-th powers we use a lemma on sequences.

::: figure fig:trid-ky-fan {fig=n12-trid-ky-fan width=0.95}
Two random real $8 \times 8$ matrices. (a) The singular values of $A$, $B$ and $A + B$. (b) The partial sums of $s_n(A + B)$ (solid) stay below those of $s_n(A) + s_n(B)$ (dashed).
:::

::: lemma lem:trid-majorization (Partial sums and convex functions)
Let $x_1 \ge \cdots \ge x_N$ and $y_1, \ldots, y_N$ be real, with $\sum_{n \le k} x_n \le \sum_{n \le k} y_n$ for $k = 1, \ldots, N$. Let $\varphi$ be convex and nondecreasing on an interval with no largest point that contains all $x_n$ and $y_n$. Then $\sum_{n \le N} \varphi(x_n) \le \sum_{n \le N} \varphi(y_n)$.
:::

::: proof
Let $g_n = \varphi'_+(x_n)$, the right derivative, a slope of a supporting line of $\varphi$ at $x_n$. Then $g_n \ge 0$, and $g_1 \ge \cdots \ge g_N$ since $\varphi'_+$ is nondecreasing and the $x_n$ decrease, and $\varphi(y_n) \ge \varphi(x_n) + g_n (y_n - x_n)$. With $D_k = \sum_{n \le k} (x_n - y_n) \le 0$ and summation by parts,
$$ \sum_{n \le N} \big( \varphi(x_n) - \varphi(y_n) \big) \le \sum_{n \le N} g_n (x_n - y_n) = \sum_{k < N} (g_k - g_{k + 1}) D_k + g_N D_N \le 0 . $$
:::

::: theorem thm:trid-ideal (The Schatten classes are ideals)
Let $1 \le p < \infty$. Then $\mathcal{S}_p$ is a vector space and $\lVert \cdot \rVert_{\mathcal{S}_p}$ is a norm on it. If $A \in \mathcal{S}_p$ and $B, C$ are bounded, then $BAC \in \mathcal{S}_p$ and $\lVert BAC \rVert_{\mathcal{S}_p} \le \lVert B \rVert \lVert A \rVert_{\mathcal{S}_p} \lVert C \rVert$.
:::

::: proof
The second claim is @eq:trid-sn-ideal raised to the power $p$ and summed. By @eq:trid-max-min, $s_n(cA) = |c| s_n(A)$, and $\lVert A \rVert_{\mathcal{S}_p} = 0$ only for $A = 0$. Let $A, B \in \mathcal{S}_p$. By @eq:trid-ky-fan, @lem:trid-majorization applies to $x_n = s_n(A + B)$ and $y_n = s_n(A) + s_n(B)$ with $\varphi(s) = s^p$ on $[0, \infty)$. By Minkowski's inequality (@thm:lsp-minkowski) for sequences,
$$ \Big( \sum_{n \le N} s_n(A + B)^p \Big)^{1/p} \le \Big( \sum_{n \le N} \big( s_n(A) + s_n(B) \big)^p \Big)^{1/p} \le \lVert A \rVert_{\mathcal{S}_p} + \lVert B \rVert_{\mathcal{S}_p} . $$
Let $N \to \infty$. So $A + B \in \mathcal{S}_p$ with the triangle inequality.
:::

::: lemma lem:trid-horn (Horn's inequality)
For compact $A$, $B$ and every $k$, $\prod_{n \le k} s_n(AB) \le \prod_{n \le k} s_n(A) s_n(B)$.
:::

::: proof
First, for compact $C$, $\prod_{n \le k} s_n(C) = \sup |\det M|$ with $M = (\langle y_i, C x_j \rangle)_{i, j \le k}$ over orthonormal families $(x_j)$, $(y_i)$. The Schmidt pairs give a diagonal $M$ with this determinant. For any families, $M = Y^* C X$ with isometries $X, Y \colon \mathbb{C}^k \to \mathcal{H}$, so $s_n(M) \le s_n(C)$ by @eq:trid-sn-ideal, which holds with the same proof for maps between two Hilbert spaces, and $|\det M| = \prod_n s_n(M)$ by the polar decomposition (@thm:spec-polar). Now let $C = AB$. Choose an orthonormal family $(z_l)_{l \le k}$ whose span contains $B x_1, \ldots, B x_k$. Then $\langle y_i, ABx_j \rangle = \sum_l \langle y_i, A z_l \rangle \langle z_l, B x_j \rangle$, a product of two $k \times k$ matrices, and
$$ |\det (\langle y_i, AB x_j \rangle)| = |\det (\langle y_i, A z_l \rangle)| \, |\det (\langle z_l, B x_j \rangle)| \le \prod_{n \le k} s_n(A) \prod_{n \le k} s_n(B) . $$
Take the supremum.
:::

::: theorem thm:trid-holder (Hölder's inequality for Schatten classes)
Let $1 \le p, q, r < \infty$ with $\frac1r = \frac1p + \frac1q$. If $A \in \mathcal{S}_p$ and $B \in \mathcal{S}_q$, then $AB \in \mathcal{S}_r$ and $\lVert AB \rVert_{\mathcal{S}_r} \le \lVert A \rVert_{\mathcal{S}_p} \lVert B \rVert_{\mathcal{S}_q}$.
:::

::: proof
Let $N$ be such that $s_N(AB) > 0$. By @lem:trid-horn all $s_n(A) s_n(B)$ with $n \le N$ are positive, and @lem:trid-majorization applies to $x_n = \log s_n(AB)$, $y_n = \log (s_n(A) s_n(B))$ and $\varphi(x) = e^{rx}$. With Hölder's inequality (@thm:lsp-holder) for the exponents $p/r$ and $q/r$,
$$ \sum_{n \le N} s_n(AB)^r \le \sum_{n \le N} s_n(A)^r s_n(B)^r \le \Big( \sum_n s_n(A)^p \Big)^{r/p} \Big( \sum_n s_n(B)^q \Big)^{r/q} . $$
Let $N$ grow to the rank of $AB$ or to infinity.
:::

For $p = q = 2$: a product of two Hilbert-Schmidt operators is of trace class.

::: check chk:trid-schatten
1. For which $p$ is the diagonal operator with the entries $k^{-1/2}$ in $\mathcal{S}_p$?
2. Show that $\lVert A \rVert \le \lVert A \rVert_{\mathcal{S}_p}$ for every $p$.
:::
