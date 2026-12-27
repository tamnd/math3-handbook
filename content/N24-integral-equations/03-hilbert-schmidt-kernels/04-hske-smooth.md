---
title: Smooth kernels
---

The operator $V$ of integration has $s_n(V) = \frac{1}{(n - \frac12) \pi}$, so it makes the direction number $n$ smaller by about $\frac{1}{\pi n}$. If a kernel has $r$ derivatives in $x$, then we can write its operator with $r$ factors $V$. So each derivative gives one factor $\frac1n$.

::: theorem thm:hske-smooth (Singular values of smooth kernels) {lean="none: the library has no singular values of integral operators"}
Let $r \ge 0$ be an integer, let $k \in L^2([0, 1] \times I)$, and let $K \colon L^2(I) \to L^2[0, 1]$ have the kernel $k$. For $r \ge 1$ suppose that there is a function $d \in L^2([0, 1] \times I)$ with the following property. For almost every $y$ the function $x \mapsto k(x, y)$ has $r - 1$ continuous derivatives on $[0, 1]$, the last one is absolutely continuous, and its derivative is $d(x, y)$ for almost every $x$. For $r = 0$ let $d = k$. Then
$$ n^{r + 1/2} \, s_n(K) \to 0 \qquad (n \to \infty) , $$ {#eq:hske-smooth-rate}
$$ s_{(r+1)n}(K) \le \Big( \frac{2}{\pi n} \Big)^r \frac{\lVert d \rVert}{\sqrt n} \qquad (n \ge 1) . $$ {#eq:hske-smooth-bound}
:::

We write $\frac{\partial^r k}{\partial x^r}$ for $d$, and we say that this derivative is in $L^2$. The condition holds if $k$ has continuous derivatives up to the order $r$ in $x$. It also permits corners in the derivative of order $r - 1$.

::: proof
We show that $K = P + V^r D$, where $P$ has rank at most $r$ and $D$ has the kernel $d$. Then we use @lem:hske-approximation-numbers.

*Step 1: the factorization.* For $r = 0$ take $P = 0$ and $D = K$. Let $r \ge 1$. By @prop:bop-volterra-powers the operator $V^r D$ has the kernel
$$ h(x, y) = \int_0^x \frac{(x - t)^{r - 1}}{(r - 1)!} \, d(t, y) \, dt , $$
since Fubini's theorem allows us to change the order of the integrals in $V^r D f$. This kernel is in $L^2([0, 1] \times I)$. For almost every $y$, Taylor's formula with the remainder as an integral says that
$$ k(x, y) = \sum_{j=0}^{r-1} \frac{1}{j!} \, \frac{\partial^j k}{\partial x^j}(0, y) \, x^j + h(x, y) \qquad \text{for all } x \in [0, 1] . $$
It follows from $r$ integrations, by the fundamental theorem for absolutely continuous functions (@thm:ldiff-ftc). So for almost every $y$ the function $p(\cdot, y) = k(\cdot, y) - h(\cdot, y)$ is a polynomial of degree less than $r$. We must show that $p$ is a degenerate kernel, with coefficients in $L^2(I)$. Let $\varphi_0, \dots, \varphi_{r-1}$ be polynomials that form an orthonormal basis of the polynomials of degree less than $r$ in $L^2[0, 1]$, and let $a_j(y) = \int_0^1 \overline{\varphi_j(x)} \, p(x, y) \, dx$. Since $p \in L^2([0, 1] \times I)$, Fubini's theorem says that $a_j$ is measurable, and $|a_j(y)| \le \lVert p(\cdot, y) \rVert$ shows that $a_j \in L^2(I)$. For almost every $y$ we have $p(x, y) = \sum_{j < r} a_j(y) \varphi_j(x)$ for all $x$. So the operator $P$ with the kernel $p$ has rank at most $r$, and $K = P + V^r D$.

*Step 2: counting.* The operator $P$ has $s_{r+1}(P) = 0$. So part 2 of @lem:hske-approximation-numbers, with $m = r$, gives $s_{r + j}(K) \le s_j(V^r D)$ for $j \ge 1$. We use part 3 of the lemma $r$ times, each time with $m = n - 1$, and get
$$ s_{(r+1)n}(K) \le s_{(r+1)(n - 1) + 1}(V^r D) \le s_n(V)^r \, s_n(D) \le \Big( \frac{2}{\pi n} \Big)^r s_n(D) . $$ {#eq:hske-count}
Here $(r + 1) n = r + (r + 1)(n - 1) + 1$, and $s_n(V) = \frac{1}{(n - \frac12) \pi} \le \frac{2}{\pi n}$.

*Step 3: the last half power.* We have $\sum s_n(D)^2 = \lVert d \rVert^2 < \infty$ by @prop:hske-kernel-expansion. Since the singular values fall, $n \, s_n(D)^2 \le \sum_{j \le n} s_j(D)^2 \le \lVert d \rVert^2$, and @eq:hske-smooth-bound follows. At least $\frac n2$ integers $j$ satisfy $\frac n2 < j \le n$. So
$$ \frac n2 \, s_n(D)^2 \le \sum_{n/2 < j \le n} s_j(D)^2 \to 0 . $$
This means that $\varepsilon_n = \sqrt n \, s_n(D) \to 0$. For $m \ge r + 1$ take $n$ with $(r + 1) n \le m < (r + 1)(n + 1) \le 2 (r + 1) n$. Then
$$ m^{r + 1/2} s_m(K) \le \big( 2 (r + 1) n \big)^{r + 1/2} \Big( \frac{2}{\pi n} \Big)^r \frac{\varepsilon_n}{\sqrt n} = C_r \, \varepsilon_n $$
with a constant $C_r$ that depends only on $r$. So $m^{r + 1/2} s_m(K) \to 0$.
:::

By part 4 of the lemma $s_n(K) = s_n(K^*)$. So it is enough that the kernel is smooth in one of its two variables, and we can choose the better one. In the other variable it can be rough.

::: example ex:hske-powers (Kernels with a jump in a derivative)
For $r \ge 0$ let $k(x, y) = \frac{(x - y)^r}{r!}$ for $y < x$ and $k(x, y) = 0$ for $y > x$, on $[0, 1]^2$. This is the kernel of $V^{r+1}$. Its derivative of order $r$ in $x$ is the kernel of $V$, which has a jump at $x = y$. The theorem gives $n^{r + 1/2} s_n \to 0$. The computed singular values fall faster.

| $n$ | 1 | 2 | 4 | 8 | 16 |
| --- | --- | --- | --- | --- | --- |
| $r = 0$ | 0.6366 | 0.2122 | 0.09095 | 0.04244 | 0.02054 |
| $r = 1$ | 0.2844 | 0.04538 | 0.00827 | 0.00180 | 0.000422 |
| $r = 2$ | 0.0908 | 0.00903 | 0.000752 | 0.0000764 | 0.00000866 |
| $(\pi n)^2 s_n$ for $r = 1$ | 2.807 | 1.792 | 1.306 | 1.138 | 1.066 |
| $(\pi n)^3 s_n$ for $r = 2$ | 2.816 | 2.239 | 1.493 | 1.214 | 1.100 |

The last two rows go to 1. This is the limit @eq:hske-jump below, with $a = b = 1$. So $s_n \approx (\pi n)^{-r-1}$ for large $n$. @fig:hske-smooth compares the numbers with the rate of the theorem.
:::

::: figure fig:hske-smooth {fig=n24-hske-smooth width=0.8}
The singular values of the kernels of @ex:hske-powers for $r = 0, 1, 2$, with logarithmic scales on both axes. Each dashed line is a multiple of $n^{-r-1/2}$ and starts at $s_1$. The dots fall faster than their line, as the theorem says.
:::

Can the exponent $r + \frac12$ in the theorem be larger? No. For $r \ge 0$ let
$$ c(t) = \sum_{j \ge 1} \frac{e^{2\pi i j t}}{j^{r + 1/2} \log(j + 1)} , \qquad k(x, y) = c(x - y) \quad \text{on } [0, 1]^2 . $$
The numbers $\sum_j j^{2r} \cdot \frac{1}{j^{2r + 1} \log^2(j + 1)}$ have a finite sum, so the series can be differentiated $r$ times in $L^2$, and $k$ satisfies the hypothesis. By part 2 of @prop:hske-kernel-expansion, with $a_j(x) = e^{2 \pi i j x}$ and $b_j(y) = e^{2 \pi i j y}$, the singular values are $s_n = \frac{1}{n^{r + 1/2} \log(n + 1)}$. So $n^{r + 1/2 + \varepsilon} s_n \to \infty$ for each $\varepsilon > 0$.

## The exact rate for a jump on the diagonal

In @ex:hske-powers the half power between $n^{-r-1/2}$ and $n^{-r-1}$ comes from the simple form of the singularity: the derivative of order $r$ is smooth on both sides of the diagonal, and it jumps there. For such kernels the first term is known. We state it without proof.

Let $a$ and $b$ be continuous functions on $[0, 1]$, and let
$$ k(x, y) = a(x) \, \frac{(x - y)_+^r}{r!} \, b(y) + k_1(x, y) , \qquad (x - y)_+^r = \begin{cases} (x - y)^r & \text{for } y < x , \\ 0 & \text{for } y > x , \end{cases} $$
where the derivative of $k_1$ of order $r + 1$ in $x$ is in $L^2$. Then $a(x) b(x)$ is the jump of $\frac{\partial^r k}{\partial x^r}$ at the point $(x, x)$ of the diagonal, if $a$ and $k_1$ are smooth, and
$$ \lim_{n \to \infty} n^{r+1} s_n(K) = \Big( \frac1\pi \int_0^1 |a(x) b(x)|^{\frac{1}{r+1}} \, dx \Big)^{r+1} . $$ {#eq:hske-jump}

This is a case of a theorem of Birman and Solomyak on kernels with a homogeneous singularity [@birmansolomyak1970; @birmansolomyak1977]. We take the form in [@fournaissobolev2026, Theorem 7.7], where $a$ and $b$ are 0 at the ends of the interval. The other data follow with our tools. This is only a sketch. By @thm:hske-smooth, $n^{r+1} s_n(K_1) \to 0$. A strip of width $\varepsilon$ at an end has numbers $s_n = O(\varepsilon^{r+1} n^{-r-1})$ apart from an operator of rank $r + 1$, since the substitution $x = \varepsilon x'$, $y = \varepsilon y'$ multiplies the singular values of $V^{r+1}$ by $\varepsilon^{r+1}$. Part 2 of @lem:hske-approximation-numbers adds these small parts.

For $a = b = 1$ the limit is $\pi^{-r-1}$, as in the table. For $V$ this agrees with the exact formula. The kernel $|x - y|$ on $[-1, 1]^2$ is $2 (x - y)_+ - (x - y)$. So $r = 1$ and $a = 2$, and with the length 2 of the interval the limit of $n^2 s_n$ is $\big( \frac{1}{\pi} \cdot 2 \sqrt2 \big)^2 = \frac{8}{\pi^2} = 0.811$. We can check this. If $K u = \mu u$, then two derivatives give $\mu u'' = 2 u$. The odd eigenfunctions are $\sin \frac{(n - 1) \pi x}{2}$ for $n = 2, 4, 6, \dots$, and $s_n = \frac{8}{(n - 1)^2 \pi^2}$. So $n^2 s_n$ is $1.001$ for $n = 10$, $0.898$ for $n = 20$ and $0.853$ for $n = 40$, and it tends to $\frac{8}{\pi^2}$.

::: check chk:hske-smooth
1. For the kernel $\min(x, y)$, which $r$ can we use in @thm:hske-smooth, and what does it give? Compare with the exact eigenvalues.
2. Let $k(x, y) = b(y) \cos(xy)$ on $[0, 1]^2$ with $b \in L^2[0, 1]$. What does the theorem say about $s_n$?
3. Why does the operator $P$ of the proof change the numbers $s_n$ only by a shift of the index?
:::
