---
title: A continuous function with no derivative
---

N3 defined the Weierstrass function $W(x) = \sum_{k \ge 0} a^k \cos(b^k \pi x)$, with $0 < a < 1$ and $b > 1$ (@def:baire-weierstrass-function). It proved, following Weierstrass, that $W$ has a derivative at no point when $b$ is an odd integer and $ab > 1 + \frac{3\pi}{2}$ (@prop:baire-weierstrass-function). That proof compares difference quotients at points chosen by hand. N3 also proved, with Baire's theorem, that most continuous functions have no derivative (@thm:baire-nowhere-differentiable), but that proof names no function. This section proves the result for every integer $b \ge 2$ and every $ab > 1$, by reading the Fourier coefficients of $W$ one block at a time. The tool is a kernel whose coefficients equal $1$ on a whole block.

## Delayed means

The Fejér means damp every coefficient except $\hat f(0)$. A delayed mean keeps the low coefficients exactly.

::: definition def:fwrk-vallee-poussin (de la Vallée Poussin kernel)
For $N \ge 0$ the **de la Vallée Poussin kernel** is $T_N = 2 F_{2N+1} - F_N$, where $F_N$ is the Fejér kernel.
:::

By part 2 of @prop:fejr-fejer-formula, the coefficients of $T_N$ are
$$ \hat T_N(n) = \begin{cases} 1 & |n| \le N + 1 , \\ 2 - \frac{|n|}{N + 1} & N + 1 \le |n| \le 2N + 2 , \\ 0 & |n| \ge 2N + 2 . \end{cases} $$ {#eq:fwrk-vallee-poussin}
So $T_N * f = 2 \sigma_{2N+1} f - \sigma_N f$, which is the average of the partial sums $S_k f$ for $N + 1 \le k \le 2N + 1$. This average starts late, hence the name delayed mean. @exr:fejr-vallee-poussin showed that $(T_N)$ is a sequence of good kernels with the bound $A = 3$, although $T_N$ takes negative values. @fig:fwrk-vallee-poussin compares $T_5$ with $F_5$ and with the Dirichlet kernel $D_5$.

::: figure fig:fwrk-vallee-poussin {fig=n8-fwrk-vallee-poussin panels=2 width=1.0}
(a)~The kernels $T_5$ (solid), $F_5$ (dashed) and $D_5$ (dotted) on $[-\pi, \pi]$, with the peaks $T_5(0) = 18$, $F_5(0) = 6$ and $D_5(0) = 11$. (b)~Their coefficients against $n$. Those of $T_5$ equal $1$ for $|n| \le 6$ and fall linearly to $0$ at $|n| = 12$.
:::

The next estimate says that the delayed means see the derivative of $f$ at a point, up to a factor $\log N$.

::: proposition prop:fwrk-vallee-poussin (Delayed means at a point of differentiability)
Let $f$ be continuous on $\mathbb{T}$ and differentiable at $\theta_0$. There is a constant $C$ such that for every $N \ge 0$
$$ |(T_N * f)(\theta_0) - f(\theta_0)| \le C \, \frac{\log(N + 2)}{N + 1} , \qquad |(T_N * f)'(\theta_0)| \le C \log(N + 2) . $$
:::

::: proof
The difference quotients $(f(\theta_0 - t) - f(\theta_0))/t$ have a limit as $t \to 0$, so they are bounded for $0 < |t| \le \delta$, for some $\delta > 0$. For $\delta \le |t| \le \pi$ they are at most $2 \max |f| / \delta$. So there is a $K$ with $|f(\theta_0 - t) - f(\theta_0)| \le K |t|$ for $|t| \le \pi$.

The first bound. By part 1 of @def:fejr-good-kernel for $T_N$,
$$ (T_N * f)(\theta_0) - f(\theta_0) = \frac{1}{2\pi} \int_{-\pi}^{\pi} T_N(t) \big( f(\theta_0 - t) - f(\theta_0) \big) \, dt , $$
so its absolute value is at most $K$ times $\frac{1}{2\pi} \int |t| \, |T_N(t)| \, dt \le 2 m_{2N+1} + m_N$, where $m_M = \frac{1}{2\pi} \int_{-\pi}^{\pi} |t| F_M(t) \, dt$. Split at $|t| = \frac{1}{M + 1}$ and use part 4 of @prop:fejr-fejer-formula, $F_M \le M + 1$ and $F_M(t) \le \pi^2/((M + 1) t^2)$:
$$ m_M \le \frac{1}{\pi} \Big( \int_0^{1/(M+1)} (M + 1) t \, dt + \int_{1/(M+1)}^{\pi} \frac{\pi^2}{(M + 1) t} \, dt \Big) = \frac{1}{\pi (M + 1)} \Big( \frac12 + \pi^2 \log\big( \pi (M + 1) \big) \Big) . $$
With $M = N$ and $M = 2N + 1$ this gives the first bound.

The second bound. The kernel $T_N$ is a trigonometric polynomial, so we may differentiate $(T_N * f)(\theta) = \frac{1}{2\pi} \int T_N(\theta - \varphi) f(\varphi) \, d\varphi$ under the integral. Since $T_N'$ has period $2\pi$, its integral is $0$, and
$$ (T_N * f)'(\theta_0) = \frac{1}{2\pi} \int_{-\pi}^{\pi} T_N'(t) \big( f(\theta_0 - t) - f(\theta_0) \big) \, dt . $$
So $|(T_N * f)'(\theta_0)| \le K (2 p_{2N+1} + p_N)$, where $p_M = \frac{1}{2\pi} \int_{-\pi}^{\pi} |t| \, |F_M'(t)| \, dt$. By part 2 of @prop:fejr-fejer-formula, $|F_M'| \le \sum_{|n| \le M} |n| = M (M + 1)$. Differentiating part 3 of @prop:fejr-fejer-formula, with $s = \sin\frac t2$ and $S = \sin\frac{(M + 1) t}{2}$,
$$ F_M'(t) = \frac{S \cos\frac{(M+1)t}{2}}{s^2} - \frac{S^2 \cos\frac t2}{(M + 1) s^3} , \qquad |F_M'(t)| \le \frac{1}{s^2} + \frac{1}{(M + 1) |s|^3} . $$
For $|t| \le \pi$ we have $|s| \ge |t|/\pi$, and for $|t| \ge \frac{1}{M + 1}$ also $\frac{1}{(M + 1)|t|} \le 1$. So $|F_M'(t)| \le (\pi^2 + \pi^3)/t^2 \le 2\pi^3/t^2$ there. Splitting at $|t| = \frac{1}{M+1}$ as before,
$$ p_M \le \frac{1}{\pi} \Big( \int_0^{1/(M+1)} M (M + 1) t \, dt + \int_{1/(M+1)}^{\pi} \frac{2\pi^3}{t} \, dt \Big) \le \frac{1}{2\pi} + 2\pi^2 \log\big( \pi (M + 1) \big) . $$
With $M = N$ and $M = 2N + 1$ this gives the second bound.
:::

## The theorem

Put $g(\theta) = W(\theta/\pi) = \sum_{k \ge 0} a^k \cos(b^k \theta)$. When $b$ is an integer, $g$ has period $2\pi$, and $W$ has a derivative at $x$ exactly when $g$ has one at $\pi x$.

::: theorem thm:fwrk-nowhere (Nowhere differentiable functions)
Let $0 < a < 1$, let $b \ge 2$ be an integer, and let $ab > 1$. Then the Weierstrass function $W$ has a finite derivative at no point.
:::

::: proof
Suppose that $g$ has a derivative at $\theta_0$. Let $s_n = \sum_{k=0}^{n} a^k \cos(b^k \theta)$ be the partial sums of the series of $g$. For $n \ge 0$ take $N = b^n - 1$. By @eq:fwrk-vallee-poussin, $\hat T_N(m) = 1$ for $|m| \le b^n$ and $\hat T_N(m) = 0$ for $|m| \ge 2b^n$. Since $T_N * e^{im\theta} = \hat T_N(m) e^{im\theta}$ and $\hat T_N$ is even, $T_N * \cos(m \theta) = \hat T_N(m) \cos(m\theta)$. The series of $g$ converges uniformly, so we may convolve term by term. For $k \le n$ the frequency $b^k$ is at most $b^n$, and for $k \ge n + 1$ it is at least $b^{n+1} \ge 2 b^n$. Hence
$$ T_{b^n - 1} * g = s_n . $$
Now @prop:fwrk-vallee-poussin with $N + 1 = b^n$ gives a constant $C$ with
$$ |s_n(\theta_0) - g(\theta_0)| \le C \, \frac{\log(b^n + 1)}{b^n} , \qquad |s_n'(\theta_0)| \le C \log(b^n + 1) . $$
Since $\log(b^n + 1) \le n \log(2b)$ for $n \ge 1$, there is a constant $C_1$ with $|s_n(\theta_0) - g(\theta_0)| \le C_1 n b^{-n}$ and $|s_n'(\theta_0)| \le C_1 n$ for all $n \ge 1$. The difference of two consecutive partial sums is a single term:
$$ a^n \cos(b^n \theta_0) = s_n(\theta_0) - s_{n-1}(\theta_0) , \qquad -(ab)^n \sin(b^n \theta_0) = s_n'(\theta_0) - s_{n-1}'(\theta_0) . $$
For $n \ge 2$ the first gives $a^n |\cos(b^n \theta_0)| \le C_1 (n + b(n - 1)) b^{-n}$, so $|\cos(b^n \theta_0)| \le C_1 (1 + b) n (ab)^{-n}$. The second gives $|\sin(b^n \theta_0)| \le 2 C_1 n (ab)^{-n}$. Since $ab > 1$, both tend to $0$ as $n \to \infty$, which contradicts $\cos^2 + \sin^2 = 1$.
:::

The proof never chooses a difference quotient. It uses only the shape of the coefficients: they live on the sparse frequencies $b^k$, and the kernel $T_{b^n - 1}$ cuts the series between two of them. The Fejér means would not do, since $\hat F_N(m) < 1$ for $m \ne 0$ and so $F_N * g$ is never a partial sum. The method follows Stein and Shakarchi [@steinshakarchi2003a, Chapter 4]. The example $\sum 2^{-k} \cos(3^k \pi x)$ of N3, with $ab = \frac32$, is covered. @fig:fwrk-weierstrass draws it with two zooms.

::: figure fig:fwrk-weierstrass {fig=n8-fwrk-weierstrass panels=3 width=1.0}
The Weierstrass function $W(x) = \sum_{k \ge 0} 2^{-k} \cos(3^k \pi x)$, summed through $k = 14$. (a)~On $[-1, 1]$. (b)~On the box of width $\frac29$ around $x = 0.3$ marked in (a). (c)~On the box of width $\frac{2}{81}$ marked in (b). The heights of the three views are $4.00$, $1.52$ and $0.43$. Each zoom by the factor $9$ shrinks the height by less than $4$, and the graph stays as rough as before.
:::

At $ab = 1$ the bound $n (ab)^{-n} = n$ no longer tends to $0$, and the factor $\log N$ of @prop:fwrk-vallee-poussin costs the theorem. Hardy proved in 1916 that $W$ has no finite derivative at any point for every real $b > 1$ with $ab \ge 1$, by a finer argument [@hardy1916]. We state his theorem without proof.

::: check chk:fwrk-nowhere
1. Compute $\hat T_2(n)$ for all $n$, and check $T_2(0) = 2 F_5(0) - F_2(0)$.
2. In the proof of @thm:fwrk-nowhere, which coefficients does $T_{b^n - 1}$ multiply by a number strictly between $0$ and $1$, and why does it not matter?
3. When $ab < 1$, where does the proof of @thm:fwrk-nowhere fail, and what does N3 say happens then?
:::
