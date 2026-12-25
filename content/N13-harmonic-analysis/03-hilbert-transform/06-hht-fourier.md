---
title: Fourier integrals and Fourier series
---

The partial integral $S_R f$ of a Fourier integral keeps the frequencies in $(-R, R)$. Its symbol is $1_{(-R, R)}(\xi) = \frac12 ( \operatorname{sgn}(\xi + R) - \operatorname{sgn}(\xi - R) )$. A shift of the symbol by $a$ is a multiplication of the function by $e^{2 \pi i a x}$. So $S_R$ is made of two copies of $H$, and it has the bounds of $H$ for all $R$ at once.

## The periodic conjugate function

Let $\mathbb{T} = \mathbb{R} / \mathbb{Z}$ with Lebesgue measure on $[0, 1)$, let $e_k(x) = e^{2 \pi i k x}$, and let $c_k(f) = \int_0^1 f \overline{e_k} \, dx$. The substitution $\theta = 2 \pi x$ carries over the results of N8.

::: definition def:hht-conjugate (Periodic conjugate function)
The **periodic conjugate function** of $f \in L^2(\mathbb{T})$ is the function $\tilde f \in L^2(\mathbb{T})$ with
$$ c_k(\tilde f) = -i \operatorname{sgn}(k) \, c_k(f) \qquad (k \in \mathbb{Z}) . $$ {#eq:hht-conjugate}
:::

::: lean def:hht-conjugate
:::

So the conjugate of $\cos 2 \pi k x$ is $\sin 2 \pi k x$ for $k \ge 1$, and the conjugate of a constant is $0$. If $f$ is a trigonometric polynomial with $c_0(f) = 0$, continued with period $1$, then $\tilde f$ is $Hf$ in the sense of @exr:hht-sine. @exr:hht-cotangent gives the kernel $\cot \pi x$.

::: proposition prop:hht-conjugate (Bounds of the conjugate function) {lean="none: Mathlib has no conjugate function"}
For $1 < p < \infty$ there is a constant $B_p$ with $\lVert \tilde f \rVert_p \le B_p \lVert f \rVert_p$ for all $f \in L^2(\mathbb{T}) \cap L^p(\mathbb{T})$. So $f \mapsto \tilde f$ extends to a bounded operator on $L^p(\mathbb{T})$.
:::

::: proof
*Polynomials with $c_0 = 0$.* Let $f = f_+ + f_-$ be a trigonometric polynomial, where $f_+$ has only frequencies $k > 0$ and $f_-$ only $k < 0$. Then $\tilde f = -i f_+ + i f_-$. So $f \tilde f = -i f_+^2 + i f_-^2$, its conjugate is $-f_+^2 - f_-^2$, and
$$ \tilde f^{\,2} = -f_+^2 + 2 f_+ f_- - f_-^2 = f^2 + 2 (f \tilde f)^{\sim} . $$ {#eq:hht-square-circle}
The product $f \tilde f$ is again a polynomial with $c_0 = 0$. So @eq:hht-doubling holds, and as in Step 1 of @thm:hht-riesz $\lVert \tilde f \rVert_p \le \cot \frac{\pi}{2p} \lVert f \rVert_p$ for $p = 2, 4, 8, \dots$

*All $f$, for $p = 2^k$.* For a polynomial $f$ we apply this to $f - c_0(f)$, which has a norm of at most $2 \lVert f \rVert_p$ and the same conjugate. For $f \in L^p$ the Fejér means $\sigma_N f$ converge to $f$ in $L^p$ and in $L^2$ (@thm:fejr-fejer). A subsequence of their conjugates converges to $\tilde f$ almost everywhere, and Fatou's lemma gives $B_p = 2 \cot \frac{\pi}{2p}$.

*Other $p$.* For $p > 2$ we use @thm:hip-riesz-thorin between two powers of $2$. By Parseval's formula $\int \tilde f g = - \int f \tilde g$ for $f, g \in L^2$. So @lem:hip-converse gives the case $p < 2$ with $B_p = B_{p'}$, as before.
:::

## Convergence in $L^p$

For $f \in L^p(\mathbb{R})$ with $1 \le p < \infty$ and $R > 0$ let
$$ S_R f(x) = \int_{\mathbb{R}} f(x - y) \, \frac{\sin 2 \pi R y}{\pi y} \, dy . $$ {#eq:hht-partial-integral}
The kernel is in $L^{p'}$. For $f \in L^1 \cap L^2$ this is $\int_{-R}^R \hat f(\xi) e^{2 \pi i x \xi} \, d\xi$. On the circle let $S_N f = \sum_{|k| \le N} c_k(f) e_k$ (@def:fser-partial-sum).

::: theorem thm:hht-partial-sums (Convergence in $L^p$) {lean="none: Mathlib has convergence of Fourier series in L2 only"}
Let $1 < p < \infty$.

1. For $f \in L^p(\mathbb{R})$ and $R > 0$, $\lVert S_R f \rVert_p \le N_p \lVert f \rVert_p$, and $\lVert S_R f - f \rVert_p \to 0$ for $R \to \infty$.
2. For $f \in L^p(\mathbb{T})$ and $N \ge 0$, $\lVert S_N f \rVert_p \le (B_p + 1) \lVert f \rVert_p$, and $\lVert S_N f - f \rVert_p \to 0$ for $N \to \infty$.
3. For $p = 1$ both fail. If $f \in L^1(\mathbb{R})$ and $\hat f(R) \ne 0$, then $S_R f \notin L^1(\mathbb{R})$. There is $f \in L^1(\mathbb{T})$ for which $S_N f$ does not converge in $L^1(\mathbb{T})$.
:::

::: proof
*Part 1.* Let $M_a f(x) = e^{2 \pi i a x} f(x)$. The transform of $M_a f$ is $\hat f(\xi - a)$. So $M_{-R} H M_R$ has the symbol $-i \operatorname{sgn}(\xi + R)$, and
$$ S_R = \frac{i}{2} \big( M_{-R} H M_R - M_R H M_{-R} \big) $$ {#eq:hht-modulation}
on $L^1 \cap L^2$. The factors $M_a$ do not change norms, so $\lVert S_R f \rVert_p \le N_p \lVert f \rVert_p$ for $f \in L^1 \cap L^2 \cap L^p$. For $f \in L^p$ take such $f_n$ with $f_n \to f$ in $L^p$. Then $S_R f_n(x) \to S_R f(x)$ for every $x$ by Hölder's inequality, and Fatou's lemma gives the bound.

For the convergence let $F_\lambda(x) = \lambda \big( \frac{\sin \pi \lambda x}{\pi \lambda x} \big)^2$, the Fejér kernel of the line. Its transform is $\max(0, 1 - \frac{|\xi|}{\lambda})$. For $g \in L^1 \cap L^2 \cap L^p$ the function $g_\lambda = g * F_\lambda$ has no frequencies outside $[-\lambda, \lambda]$, so $S_R g_\lambda = g_\lambda$ for $R > \lambda$. As $\int F_1 = 1$ and $F_\lambda(x) = \lambda F_1(\lambda x)$, @prop:lsp-translation and dominated convergence give $\lVert g_\lambda - g \rVert_p \le \int F_1(y) \lVert g(\cdot - \tfrac{y}{\lambda}) - g \rVert_p \, dy \to 0$ for $\lambda \to \infty$. So the functions $h$ with $S_R h = h$ for all large $R$ are dense, and for such $h$
$$ \limsup_{R \to \infty} \lVert S_R f - f \rVert_p \le \limsup_{R \to \infty} \lVert S_R (f - h) \rVert_p + \lVert h - f \rVert_p \le (N_p + 1) \lVert f - h \rVert_p . $$

*Part 2.* For $N = 0$ we have $S_0 f = c_0(f)$. For $f \in L^2(\mathbb{T})$ and $N \ge 1$, comparison of the coefficients gives
$$ S_N f = \frac{i}{2} \big( e_{-N} \, (e_N f)^{\sim} - e_N \, (e_{-N} f)^{\sim} \big) + \frac12 \big( c_{-N}(f) e_{-N} + c_N(f) e_N \big) . $$ {#eq:hht-modulation-circle}
The first part keeps the frequencies $\pm N$ with the factor $\frac12$, and the second part corrects this. As $|c_k(f)| \le \lVert f \rVert_p$, the bound follows for $f \in L^2 \cap L^p$ and then for all $f \in L^p$. Trigonometric polynomials are dense by @thm:fejr-fejer, and for them $S_N h = h$ for large $N$.

*Part 3.* For $f \in L^1(\mathbb{R})$ the function $S_R f$ is in $L^2$, because the kernel is in $L^2$, and its transform is $1_{(-R, R)} \hat f$. If $S_R f$ were in $L^1$, its transform would be equal to a continuous function almost everywhere. But it has a jump at $R$. The circle is @exr:hht-l1-divergence.
:::

@fig:hht-partial-sums shows partial sums of a function with a singular point.

::: figure fig:hht-partial-sums {fig=n13-hht-partial-sums width=0.95}
Left: the function $|x|^{-1/2}$ on $(-\frac12, \frac12)$, continued with period $1$, and its partial sums for $N = 4$ and $N = 16$. Right: the distance $\lVert S_N f - f \rVert_{3/2}$ for $N = 1, 2, 4, \dots, 64$. The dashed curve is a multiple of $N^{-1/6}$. The function is in $L^p$ for $p < 2$ and not in $L^2$.
:::

::: example ex:hht-cos-log (A function in $L^1$ whose conjugate series is not from $L^1$)
Let $a_k = \frac{1}{\log k}$ for $k \ge 2$. We choose $a_1$ and $a_0$ so that $a_k - 2 a_{k+1} + a_{k+2} \ge 0$ for all $k \ge 0$. This is possible because $\frac{1}{\log x}$ is convex for $x > 1$. Let $F_n$ be the periodic Fejér kernel with the coefficients $\max(0, 1 - \frac{|k|}{n})$. It is positive with the integral $1$. Two summations by parts give
$$ f = \sum_{n \ge 1} n (a_{n-1} - 2 a_n + a_{n+1}) F_n , \qquad \sum_{n \ge 1} n (a_{n-1} - 2 a_n + a_{n+1}) = a_0 , \qquad c_k(f) = a_{|k|} . $$
So $f \in L^1(\mathbb{T})$, and $\sum_{k \ge 2} \frac{\cos 2 \pi k x}{\log k}$ is the Fourier series of $\frac12 (f - a_0) - a_1 \cos 2 \pi x$, a function in $L^1$.

Now suppose that $\sum_{k \ge 2} \frac{\sin 2 \pi k x}{\log k}$ is the Fourier series of $g \in L^1(\mathbb{T})$. Let $G(x) = \int_0^x g \, dy$. As $c_0(g) = 0$, $G$ is continuous on $\mathbb{T}$, and $c_k(G) = \frac{c_k(g)}{2 \pi i k} = - \frac{1}{4 \pi |k| \log |k|}$ for $|k| \ge 2$. The Fejér means of $G$ at $0$ converge, by @thm:fejr-fejer. All these coefficients have the same sign, so $\sum \frac{1}{k \log k}$ would converge. But it diverges, so there is no such $g$.

If the bound of @prop:hht-conjugate held for $p = 1$, the conjugates of the Fejér means of $f$ would be a Cauchy sequence in $L^1(\mathbb{T})$. Their limit would have the coefficients $-i \operatorname{sgn}(k) \, a_{|k|}$. These are the coefficients of $2 g + 2 a_1 \sin 2 \pi x$, and we have seen that no such $g$ exists. So the bound fails at $p = 1$.
:::

## Orthogonal series

What can we say about convergence at a point? We first use only that the functions are orthogonal. Let $\mu$ be a measure and let $u_1, u_2, \dots$ be orthogonal in $L^2(\mu)$. A partial sum $u_1 + \dots + u_j$ depends on $j$, and there are many $j$. But each of them is a sum of a few blocks from a small list.

::: lemma lem:hht-dyadic-max (Maximum of the partial sums) {lean="none: new; Mathlib has no maximal inequality for orthogonal functions"}
Let $u_1, \dots, u_n$ be orthogonal in $L^2(\mu)$ with $n \le 2^m$. Then
$$ \Big\lVert \max_{1 \le j \le n} |u_1 + \dots + u_j| \Big\rVert_2 \le (m + 1) \Big( \sum_{k=1}^n \lVert u_k \rVert_2^2 \Big)^{1/2} . $$ {#eq:hht-dyadic-max}
:::

::: proof
We may add zero functions, so let $n = 2^m$. For $0 \le i \le m$ divide $\{1, \dots, 2^m\}$ into $2^{m-i}$ blocks of length $2^i$, and let $v_{i,1}, v_{i,2}, \dots$ be the sums of the $u_k$ over these blocks (@fig:hht-dyadic-sums). By the binary digits of $j$, the set $\{1, \dots, j\}$ is a disjoint union of blocks with at most one block of each length. So
$$ \max_j |u_1 + \dots + u_j| \le \sum_{i=0}^m \max_l |v_{i,l}| \le \sum_{i=0}^m \Big( \sum_l |v_{i,l}|^2 \Big)^{1/2} . $$
For each $i$ the norm of the last root in $L^2(\mu)$ is $\big( \sum_l \lVert v_{i,l} \rVert_2^2 \big)^{1/2} = \big( \sum_k \lVert u_k \rVert_2^2 \big)^{1/2}$, by orthogonality. There are $m + 1$ values of $i$.
:::

::: figure fig:hht-dyadic-sums {fig=n13-hht-dyadic-sums width=0.85}
The blocks of the indices $1$ to $16$. The set $\{1, \dots, 13\}$ is the union of the three dark blocks, because $13 = 8 + 4 + 1$. Each row contributes at most one block.
:::

::: theorem thm:hht-rademacher-menshov (Rademacher-Menshov) {lean="none: new; Mathlib has no theorem on almost everywhere convergence of orthogonal series"}
Let $\varphi_1, \varphi_2, \dots$ be orthonormal in $L^2(\mu)$, and let $a_k$ be complex numbers with
$$ A^2 = \sum_{k \ge 1} |a_k|^2 (1 + \log_2 k)^2 < \infty . $$
Then $\sum_k a_k \varphi_k$ converges almost everywhere, and $\big\lVert \sup_n \big| \sum_{k \le n} a_k \varphi_k \big| \big\rVert_2 \le 3 A$.
:::

This is the **Rademacher-Menshov theorem**. The logarithm is the price for the number of partial sums.

::: proof
For $m \ge 0$ let $P_m$ be the sum of $a_k \varphi_k$ over $2^m \le k < 2^{m+1}$, and let $Q_m$ be the maximum of the moduli of the partial sums of this block. In the block $1 + \log_2 k \ge m + 1$. So with $A_m^2 = \sum |a_k|^2 (1 + \log_2 k)^2$ over the block, @lem:hht-dyadic-max gives
$$ \lVert P_m \rVert_2 \le \frac{A_m}{m + 1} , \qquad \lVert Q_m \rVert_2 \le (m + 1) \cdot \frac{A_m}{m + 1} = A_m , \qquad \sum_m A_m^2 = A^2 . $$
By the inequality of Cauchy and Schwarz $\sum_m \lVert P_m \rVert_2 \le \big( \sum_m \frac{1}{(m+1)^2} \big)^{1/2} A = \frac{\pi}{\sqrt6} A$. So $\sum_m |P_m|$ is in $L^2$, and it is finite almost everywhere. Hence the partial sums up to $k = 2^m - 1$ converge almost everywhere. Also $\int \sum_m Q_m^2 \, d\mu \le A^2$, so $Q_m \to 0$ almost everywhere. Between $2^m$ and $2^{m+1}$ the partial sums change by at most $Q_m$, so the whole sequence converges. Finally $\sup_n | \cdot | \le \sum_m |P_m| + \big( \sum_m Q_m^2 \big)^{1/2}$, and $\frac{\pi}{\sqrt6} + 1 < 3$.
:::

Menshov showed that for general orthonormal systems the factor $\log^2 k$ cannot be replaced by a smaller one [@menshov1923]. For the exponential functions the theorem is far from the truth.

## Carleson's theorem

For $f \in L^1(\mathbb{T})$ the **Carleson operator** is the maximal partial sum
$$ \mathcal{C} f(x) = \sup_{N \ge 0} |S_N f(x)| . $$ {#eq:hht-carleson-operator}

::: proposition prop:hht-maximal-principle (A maximal bound gives convergence) {lean="none: Mathlib has no general form of this principle"}
Let $1 \le p < \infty$, and let $T_1, T_2, \dots$ be linear operators from $L^p(\mu)$ to the measurable functions with values in $\mathbb{C}$. Suppose that there is $C$ with
$$ \mu\Big\{ \sup_N |T_N f| > \alpha \Big\} \le \frac{C}{\alpha^p} \lVert f \rVert_p^p \qquad (f \in L^p(\mu), \ \alpha > 0) , $$
and that $T_N h \to h$ almost everywhere for each $h$ in a dense subset of $L^p(\mu)$. Then $T_N f \to f$ almost everywhere for each $f \in L^p(\mu)$.
:::

::: proof
Let $\Lambda f = \limsup_N |T_N f - f|$. For $h$ in the dense set $\Lambda f \le \sup_N |T_N(f - h)| + |f - h|$ almost everywhere. So $\mu\{ \Lambda f > 2 \alpha \} \le \frac{C + 1}{\alpha^p} \lVert f - h \rVert_p^p$, and the right side can be made as small as we want. So $\Lambda f = 0$ almost everywhere.
:::

For Fourier series the dense set is the set of trigonometric polynomials. So convergence almost everywhere for all $f \in L^p(\mathbb{T})$ follows from a weak bound for $\mathcal{C}$.

::: remark rem:hht-carleson (Theorems of Carleson and Hunt)
**Carleson's theorem** says that the Fourier series of each $f \in L^2(\mathbb{T})$ converges to $f$ almost everywhere [@carleson1966]. Hunt proved $\lVert \mathcal{C} f \rVert_p \le C_p \lVert f \rVert_p$ for $1 < p < \infty$, so the series converges almost everywhere for each $f \in L^p(\mathbb{T})$ with $p > 1$ [@hunt1968]. For $p = 1$ this is false: Kolmogorov constructed a function in $L^1(\mathbb{T})$ whose Fourier series diverges almost everywhere [@kolmogorov1923]. We state these theorems and do not prove them. By @eq:hht-modulation-circle the bound for $\mathcal{C}$ is a bound for a supremum of modulated conjugate functions over all $N$. @thm:hht-cotlar controls the supremum over truncations, but not this one.
:::

## The proof of Carleson's theorem {#sec:hht-n37-link}

The later volume N37 proves the bound for $\mathcal{C}$ by time-frequency analysis. The proof divides the operator into pieces that live on rectangles in the plane of position and frequency. @lem:hht-dyadic-max is a first example of a gain from a list of blocks.

::: check chk:hht-fourier
1. Which operator on $L^2(\mathbb{T})$ is $f \mapsto \frac12 (f + i \tilde f) + \frac12 c_0(f)$? Is it bounded on $L^p(\mathbb{T})$ for $1 < p < \infty$?
2. Let $f \in L^1(\mathbb{R})$ with $\hat f \ge 0$ and $\hat f(0) = 1$. Is $S_R f$ integrable for each $R > 0$?
3. Does @thm:hht-rademacher-menshov apply to $\sum_{k \ge 2} \frac{1}{\sqrt k \log^2 k} \varphi_k$?
:::
