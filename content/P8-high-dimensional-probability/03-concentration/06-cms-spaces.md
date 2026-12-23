---
title: Other spaces
---

The rotation of two copies works only for the Gaussian law. Two other methods give concentration for more spaces. The first one uses independence, and the second one carries the concentration of Gauss space to its images.

## The cube of signs

On $\{-1, 1\}^n$ the Hamming distance $d_H(x, y)$ is the number of coordinates in which $x$ and $y$ differ. Let $\varepsilon = (\varepsilon_1, \ldots, \varepsilon_n)$ be a vector of independent random signs, a uniform random point of the cube.

::: proposition prop:cms-cube (The cube with the Hamming distance) {lean="none: Mathlib has the Hamming distance, but not this bound"}
Let $f : \{-1, 1\}^n \to \mathbb{R}$ be $1$-Lipschitz for $d_H$. Then for all $s \ge 0$
$$ \mathbb{P}\big( f(\varepsilon) - \mathbb{E} f(\varepsilon) \ge s \big) \le e^{-s^2/(2n)} . $$ {#eq:cms-cube}
If $A \subseteq \{-1, 1\}^n$ has at least half of the points, then
$$ \mathbb{P}\big( d_H(\varepsilon, A) \ge s \big) \le \exp\Big( -\frac{(s - \sqrt{2n\log2})^2}{2n} \Big) \qquad (s \ge \sqrt{2n\log2}) . $$ {#eq:cms-cube-sets}
:::

::: proof
If $x$ and $y$ differ only in the coordinate $k$, then $\lvert f(x) - f(y) \rvert \le 1$. So @eq:cms-cube is part 2 of @prop:mart-azuma with $c_k = 1$ for $s > 0$, and it is trivial for $s = 0$. For the sets take $f(x) = d_H(x, A)$ and $e = \mathbb{E} f(\varepsilon)$, as in @sec:cms-isoperimetry. The lower tail gives $\frac12 \le \mathbb{P}(f(\varepsilon) - e \le -e) \le e^{-e^2/(2n)}$, so $e \le \sqrt{2n\log2}$. The upper tail gives @eq:cms-cube-sets.
:::

The largest distance in the cube is $n$, and the distance of two typical points is near $\frac n2$. But almost all points are within a distance of the order $\sqrt n$ from any set with half of the points. The function $f(x) = \frac12 \sum x_i$ has the standard deviation $\frac12 \sqrt n$, so the order is right. @exr:mart-mcdiarmid improves the exponent to $2s^2/n$.

The Euclidean distance on the cube is $\lvert x - y \rvert = 2 \sqrt{d_H(x, y)}$. A function that is $1$-Lipschitz for it is $2$-Lipschitz for $d_H$, so @eq:cms-cube allows fluctuations of the order $\sqrt n$. In Gauss space such a function has bounded fluctuations. Chapter 4 finds when the same is true on the cube.

## Images of Gauss space

A Lipschitz map cannot destroy concentration. If two points are close, so are their images, and the image of a large set is large.

::: proposition prop:cms-lipschitz-image (Lipschitz images) {lean="none: it uses the concentration function"}
1. Let $(T, d, \mu)$ and $(T', d', \mu')$ be metric spaces with probability measures, let $F : T \to T'$ be $L$-Lipschitz with $L > 0$, and let $\mu'$ be the image of $\mu$ under $F$. Then the concentration functions satisfy $\alpha'(t) \le \alpha(t/L)$.
2. The uniform law on $[0, 1]^n$ is the image of $\gamma^n$ under a $\frac1{\sqrt{2\pi}}$-Lipschitz map. If $U$ has this law and $f : [0, 1]^n \to \mathbb{R}$ is $1$-Lipschitz, then $\mathbb{P}(f(U) - \mathbb{E} f(U) \ge t) \le e^{-4t^2/\pi}$ for $t \ge 0$.
3. The uniform law on the unit ball of $\mathbb{R}^n$ is the image of $\gamma^n$ under a $\sqrt{e/n}$-Lipschitz map. If $U$ has this law and $f$ is $1$-Lipschitz on the ball, then $\mathbb{P}(f(U) - \mathbb{E} f(U) \ge t) \le \exp\big( -\frac{2nt^2}{e\pi^2} \big)$ for $t \ge 0$.
:::

::: proof
1. Let $\mu'(A) \ge \frac12$ and $D = F^{-1}(A)$, so $\mu(D) \ge \frac12$. If $x \in D_{t/L}$, there is a $y \in D$ with $d(x, y) < t/L$. Then $d'(F(x), F(y)) < t$, so $F(x) \in A_t$. So $\mu'(A_t) \ge \mu(D_{t/L}) \ge 1 - \alpha(t/L)$.

2. If $g_i$ has the law $N(0, 1)$, then $\Phi(g_i)$ is uniform on $[0, 1]$, because $\Phi$ is continuous and increasing. The map $F(x) = (\Phi(x_1), \ldots, \Phi(x_n))$ sends $\gamma^n$ to the uniform law. Since $\Phi' \le \frac1{\sqrt{2\pi}}$, we have $\lvert F(x) - F(y) \rvert^2 = \sum (\Phi(x_i) - \Phi(y_i))^2 \le \frac1{2\pi} \lvert x - y \rvert^2$. Now apply @thm:cms-gauss to $f \circ F$ with $L^2 = \frac1{2\pi}$.

3. Let $w(r) = \mathbb{P}(\lvert g \rvert \le r)^{1/n}$ and $F(x) = w(\lvert x \rvert) \frac{x}{\lvert x \rvert}$, with $F(0) = 0$. Then $\mathbb{P}(w(\lvert g \rvert) \le \rho) = \rho^n$ for $0 \le \rho \le 1$, and the direction of $F(g)$ is uniform and independent of the length. So $F(g)$ is uniform in the ball, as in @alg:rvd-sphere. We have to bound the derivative of $F$.

With the volume $\omega_n$ of the unit ball and $a = \omega_n (2\pi)^{-n/2}$, polar coordinates give $w(r)^n = na \int_0^r s^{n-1} e^{-s^2/2} \, ds$, so
$$ a \, r^n e^{-r^2/2} \le w(r)^n \le a \, r^n . $$
The upper bound gives $w(r)/r \le a^{1/n}$. Differentiate $w^n$ and use the lower bound:
$$ w'(r) = \frac{a \, r^{n-1} e^{-r^2/2}}{w(r)^{n-1}} \le a^{1/n} \exp\Big( -\frac{r^2}2 + \frac{(n-1) r^2}{2n} \Big) \le a^{1/n} . $$
At $x \ne 0$ the derivative of $F$ is a symmetric matrix with the eigenvalue $w'(\lvert x \rvert)$ for the direction $x$ and $w(\lvert x \rvert)/\lvert x \rvert$ for the directions orthogonal to $x$. So its operator norm is at most $a^{1/n}$. By the mean value inequality (@thm:mean-value-inequality) $F$ is $a^{1/n}$-Lipschitz along each segment that does not meet $0$. Since $F$ is continuous at $0$, the bound also holds for the other segments.

It remains to bound $a$. For $x > 0$ we have $\Gamma(x + 1) \ge \int_x^\infty s^x e^{-s} \, ds \ge x^x e^{-x}$. By @prop:cvar-sphere-area $\omega_n = \pi^{n/2}/\Gamma(\frac n2 + 1) \le (2\pi e/n)^{n/2}$, so $a^{1/n} \le \sqrt{e/n}$. Apply @thm:cms-gauss with $L^2 = \frac en$.
:::

The cube $[0, 1]^n$ has the diameter $\sqrt n$, and its Lipschitz functions have bounded fluctuations. The ball has the diameter $2$, and there the fluctuations have the order $1/\sqrt n$, as on the sphere. Concentration measures the fluctuations against the diameter, so the two results have the same strength.

::: remark rem:cms-orthogonal (The orthogonal group)
Let $SO(n)$ be the group of the orthogonal $n \times n$ matrices with the determinant $1$, with the distance $\lvert U - V \rvert = \big( \sum_{i,j} (u_{ij} - v_{ij})^2 \big)^{1/2}$. This group is compact, so it has a unique Haar measure with total mass $1$ (@thm:rmk-haar). If $U$ has this law and $f : SO(n) \to \mathbb{R}$ is $1$-Lipschitz, then
$$ \mathbb{P}\big( \lvert f(U) - \mathbb{E} f(U) \rvert \ge t \big) \le 2e^{-cnt^2} \qquad (t \ge 0) . $$ {#eq:cms-orthogonal}
The proof uses the curvature of the group and is in [@ledoux2001, Chapter 2]; see also [@vershynin2018, Section 5.2]. The statement fails for the full group $O(n)$. Two matrices with different determinants have at least the distance $2$, so the determinant is a $1$-Lipschitz function. It takes the values $1$ and $-1$ with the probability $\frac12$ each.
:::

::: check chk:cms-spaces
1. Which bound does @prop:cms-lipschitz-image give for the uniform law on $[0, a]^n$?
2. Find a function that shows that the bound for the cube $[0, 1]^n$ cannot tend to $0$ as $n \to \infty$ for a fixed small $t$.
3. Let $U, V \in O(n)$ have the determinants $1$ and $-1$. Prove $\lvert U - V \rvert \ge 2$.
:::
