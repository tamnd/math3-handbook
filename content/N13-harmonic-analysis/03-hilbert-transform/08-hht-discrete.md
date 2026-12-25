---
title: The discrete Hilbert transform
---

What is left of $H$ if we replace the line by the integers? The kernel $\frac{1}{x - y}$ becomes the infinite matrix $\frac{1}{i - j}$, with $0$ on the diagonal.

::: definition def:hht-discrete (Discrete Hilbert transform)
Let $1 \le p < \infty$. The **discrete Hilbert transform** of $a \in \ell^p(\mathbb{Z})$ is the sequence
$$ (H_d a)_n = \sum_{m \ne n} \frac{a_m}{n - m} \qquad (n \in \mathbb{Z}) . $$ {#eq:hht-discrete}
:::

::: lean def:hht-discrete
:::

The series converges absolutely by Hölder's inequality, since $\sum_{k \ge 1} k^{-p'} < \infty$ for $p' > 1$. There is no factor $\frac1\pi$ here, so we expect the norm $\pi$ on $\ell^2$.

::: theorem thm:hht-discrete (The norm on sequences) {lean="none: new; Mathlib has no discrete Hilbert transform"}
$H_d$ is a bounded operator on $\ell^2(\mathbb{Z})$ with the norm $\pi$, and $\lVert H_d a \rVert_2 < \pi \lVert a \rVert_2$ for each $a \ne 0$. So for all $a, b \in \ell^2(\mathbb{Z})$
$$ \Big| \sum_{n} \sum_{m \ne n} \frac{a_m \overline{b_n}}{n - m} \Big| \le \pi \lVert a \rVert_2 \lVert b \rVert_2 , $$ {#eq:hht-hilbert-inequality}
where the inner sum is taken first. The sections $\big( \frac{1}{i - j} \big)_{1 \le i, j \le N}$ have norms less than $\pi$, which do not decrease with $N$ and tend to $\pi$.
:::

::: proof
Let $h$ be the function on $\mathbb{T}$ with $h(x) = i \pi (1 - 2x)$ for $0 < x < 1$. Then $c_0(h) = 0$, and for $k \ne 0$ integration by parts gives
$$ c_k(h) = i \pi \int_0^1 (1 - 2x) e^{-2 \pi i k x} \, dx = i \pi \cdot \frac{2}{2 \pi i k} = \frac1k . $$
For a finite sequence $a$ let $f = \sum_m a_m e_m$. Then $c_n(hf) = \sum_m a_m c_{n - m}(h) = (H_d a)_n$. So Parseval's formula gives
$$ \lVert H_d a \rVert_2^2 = \int_0^1 \pi^2 (1 - 2x)^2 |f(x)|^2 \, dx . $$ {#eq:hht-discrete-symbol}
Both sides of $c_n(hf) = (H_d a)_n$ are continuous in $a \in \ell^2$ for each $n$, so the formula holds for all $a \in \ell^2(\mathbb{Z})$. As $|1 - 2x| < 1$ on $(0, 1)$, the right side is less than $\pi^2 \lVert a \rVert_2^2$ for $a \ne 0$. If $f$ is $\delta^{-1/2}$ on $(0, \delta)$ and $0$ elsewhere, then $\lVert a \rVert_2 = 1$ and $\lVert H_d a \rVert_2 \ge \pi (1 - 2 \delta)$. So the norm is $\pi$. The inequality of Cauchy and Schwarz gives @eq:hht-hilbert-inequality.

The section of size $N$ is $H_d$ on the sequences that vanish outside $\{1, \dots, N\}$, followed by the projection to these sequences. So its norm $s_N$ is attained, $s_N < \pi$, and $s_N \le s_{N+1}$. For $\varepsilon > 0$ there are finite sequences $a$ and $b$ of norm $1$ with $| \langle H_d a, b \rangle | > \pi - \varepsilon$, because finite sequences are dense. We translate both into $\{1, \dots, N\}$ for some $N$. $H_d$ commutes with translations, so $s_N > \pi - \varepsilon$.
:::

::: example ex:hht-sections (Finite sections)
For $N = 2$ the matrix is $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, with the norm $1$. For $N = 4, 10, 40$ the norms are $1.803$, $2.484$ and $2.939$. The limit is $3.1416$, and @fig:hht-discrete shows that the approach is slow. The matrix $\frac{1}{i + j - 1}$, $i, j \ge 1$, of @thm:bop-hilbert-inequality has the same bound $\pi$. Its entries are positive, and the bound follows from their size. Here the signs are necessary. The matrix $\frac{1}{|i - j|}$, $i \ne j$, is not bounded: for $a_i = N^{-1/2}$, $1 \le i \le N$, its form $\sum a_i a_j / |i - j|$ is $2 \sum_{k=1}^{N-1} \frac{N - k}{N k}$, which tends to $\infty$ like $2 \log N$.
:::

::: figure fig:hht-discrete {fig=n13-hht-discrete width=0.75}
The norms of the sections of $\frac{1}{i - j}$ for $N = 2, 4, 8, \dots, 256$. The scale for $N$ is logarithmic. The dashed line is the limit $\pi$.
:::

## Sequences in other spaces

To move the bound of @thm:hht-riesz to sequences we turn a sequence into a step function and compare the two transforms.

::: corollary cor:hht-discrete-lp (Bounds on $\ell^p$) {lean="none: Mathlib has no discrete Hilbert transform"}
Let $1 < p < \infty$ and $a \in \ell^p(\mathbb{Z})$. Then $\lVert H_d a \rVert_p \le \big( \pi N_p + 2 (1 - \gamma) \big) \lVert a \rVert_p$, where $\gamma = 0.5772\ldots$ is Euler's constant.
:::

::: proof
By density we may take a finite sequence $a$. Let $f = a_m$ on $[m, m + 1)$ for each $m \in \mathbb{Z}$, so $\lVert f \rVert_p = \lVert a \rVert_p$. Let $\kappa_n = \pi \int_n^{n+1} Hf \, dx$. By Hölder's inequality $|\kappa_n| \le \pi \big( \int_n^{n+1} |Hf|^p \, dx \big)^{1/p}$, so $\lVert \kappa \rVert_p \le \pi N_p \lVert a \rVert_p$. By the formula for the transform of a block, $\kappa_n = \sum_m a_m k(n - m)$ with
$$ k(n) = \int_n^{n+1} \log \Big| \frac{x}{x - 1} \Big| \, dx = \int_0^1 \int_0^1 \frac{dx \, dy}{n + x - y} \quad (n \ge 1) , \qquad k(0) = 0 , \quad k(-n) = -k(n) . $$
The mean of $n + x - y$ is $n$ and $\frac1t$ is convex, so $k(n) \ge \frac1n$ for $n \ge 1$. With $G(t) = t \log t$ and $G(0) = 0$ we have $k(n) = G(n+1) - 2 G(n) + G(n-1)$. So
$$ \sum_{n=1}^N \Big( k(n) - \frac1n \Big) = G(N+1) - G(N) - \sum_{n=1}^N \frac1n \longrightarrow 1 - \gamma , $$
because $G(N+1) - G(N) - \log N \to 1$. So $d(n) = k(n) - \frac1n$, with $d(0) = 0$ and $d(-n) = -d(n)$, satisfies $\sum_n |d(n)| = 2 (1 - \gamma) = 0.8456$. As $H_d a = \kappa - d * a$, and $\lVert d * a \rVert_p \le \lVert d \rVert_1 \lVert a \rVert_p$, the claim follows.
:::

The second term is not necessary. Bañuelos and Kwaśnicki proved that the norm of $H_d$ on $\ell^p(\mathbb{Z})$ is exactly $\pi N_p$ [@banueloskwasnicki2019].

::: check chk:hht-discrete
1. Let $a_0 = 1$ and $a_n = 0$ for $n \ne 0$. Find $H_d a$ and its norm in $\ell^2$, and compare with @eq:hht-discrete-symbol.
2. Is $H_d^2 = -\pi^2 I$?
3. Is $H_d$ bounded on $\ell^1(\mathbb{Z})$?
:::
