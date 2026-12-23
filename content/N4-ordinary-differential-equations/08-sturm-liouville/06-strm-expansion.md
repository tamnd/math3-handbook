---
title: Eigenfunction expansions
---

A symmetric matrix of size $n$ has an orthonormal basis of eigenvectors, and each vector is the sum of its components along them. For a regular Sturm-Liouville problem the normalized eigenfunctions $\varphi_1, \varphi_2, \dots$ form an infinite orthonormal set for $\langle \cdot , \cdot \rangle_w$. This section proves that they are complete: every continuous function is the sum of its components $\langle f, \varphi_k \rangle_w \varphi_k$, in the mean, and uniformly when $f$ is smooth enough. The tool is the Green's function of Chapter 7, which turns the differential operator into a compact integral operator. All functions in this section are real.

## The Green's operator

We may assume that $0$ is not an eigenvalue, and even that $\lambda_1 > 0$. Indeed, replacing $q$ by $q + c w$ with a constant $c$ changes the equation to $L y + c w y = (\lambda + c) w y$. It keeps the eigenfunctions and shifts each eigenvalue by $c$, and for $c > -\lambda_1$ all shifted eigenvalues are positive. Then the problem $L y = g$ with the conditions @eq:strm-conditions has exactly one solution for each continuous $g$, by @thm:bvp-alternative. By @prop:bvp-green-symmetric, applied to the operator $-L = (p y')' - q y$ in the form @eq:bvp-self-adjoint, it is
$$ y(t) = \int_a^b G(t, s) \, g(s) \, ds $$
with a continuous kernel $G(t, s) = G(s, t)$ on the square $[a, b]^2$.

::: proposition prop:strm-green-compact (The Green's operator)
Let $\lambda_1 > 0$, and for a continuous $f$ on $[a, b]$ let
$$ K f(t) = \int_a^b G(t, s) \, f(s) \, w(s) \, ds . $$ {#eq:strm-green-operator}
Then:

1. $y = K f$ is the solution of $L y = w f$ with the conditions @eq:strm-conditions. So $K \varphi = \mu \varphi$ with $\mu \ne 0$ and $\varphi \ne 0$ holds exactly when $\varphi$ is an eigenfunction with the eigenvalue $1/\mu$, and $K f = 0$ only for $f = 0$.
2. $K$ is symmetric: $\langle K f, g \rangle_w = \langle f, K g \rangle_w$.
3. There is a constant $M$ with $\max |K f| \le M \| f \|_w$, and every sequence $f_n$ with $\| f_n \|_w \le 1$ has a subsequence for which $K f_n$ converges uniformly on $[a, b]$.
:::

::: proof
The first part is the solution formula with $g = w f$. If $K f = 0$, then $w f = L(K f) = 0$, and $f = 0$ since $w > 0$. The second part follows from Fubini's theorem and $G(t, s) = G(s, t)$: both sides equal $\int\!\!\int G(t, s) f(s) g(t) w(s) w(t) \, ds \, dt$.

For the third part, apply @thm:cip-cauchy-schwarz to the weighted inner product of $G(t, \cdot)$ and $f$:
$$ \begin{gathered} |K f(t)| \le \Big( \int_a^b G(t, s)^2 \, w(s) \, ds \Big)^{1/2} \| f \|_w , \\[6pt] |K f(t) - K f(t')| \le \Big( \int_a^b \big( G(t, s) - G(t', s) \big)^2 w(s) \, ds \Big)^{1/2} \| f \|_w . \end{gathered} $$
The first bound gives $M$. Since $G$ is uniformly continuous on the square, the second integral is small when $|t - t'|$ is small, uniformly in $s$. So the functions $K f_n$ are bounded and equicontinuous, and @thm:asc-arzela-ascoli gives the subsequence.
:::

The third part is a stronger form of @thm:asc-integral-operator. There the operator acts on $C[a, b]$ with the sup norm. Here the weaker norm $\| \cdot \|_w$ suffices on the side of $f$. This matters, since the eigenfunction expansion converges in $\| \cdot \|_w$, not in the sup norm, for a general continuous $f$.

## Completeness

The finite symmetric case finds eigenvectors as maximizers of $\langle K f, f \rangle$ on the unit sphere. The same works for $K$, with compactness in place of the compact sphere.

::: theorem thm:strm-expansion (Expansion in eigenfunctions)
Let $\varphi_1, \varphi_2, \dots$ be the eigenfunctions of a regular Sturm-Liouville problem, normalized by $\| \varphi_k \|_w = 1$, and for a continuous $f$ on $[a, b]$ let $c_k = \langle f, \varphi_k \rangle_w$.

1. If $c_k = 0$ for all $k$, then $f = 0$.
2. The partial sums $S_N f = \sum_{k \le N} c_k \varphi_k$ converge to $f$ in the norm $\| \cdot \|_w$, and $\sum_k c_k^2 = \| f \|_w^2$.
3. If $f$ is of class $C^2$ and meets the conditions @eq:strm-conditions, then $\sum_k c_k \varphi_k$ converges to $f$ absolutely and uniformly on $[a, b]$.
:::

::: proof
Shift $q$ so that $\lambda_1 > 0$. This does not change the $\varphi_k$, and $K \varphi_k = \varphi_k / \lambda_k$ by @prop:strm-green-compact.

Part 1. Let $V$ be the set of continuous functions $f$ with $\langle f, \varphi_k \rangle_w = 0$ for all $k$. For $f \in V$, $\langle K f, \varphi_k \rangle_w = \langle f, K \varphi_k \rangle_w = \langle f, \varphi_k \rangle_w / \lambda_k = 0$, so $K$ maps $V$ into $V$. Let
$$ m = \sup \big\{ |\langle K f, f \rangle_w| : f \in V , \ \| f \|_w = 1 \big\} , $$
which is finite by the bound $M$. For $f, g \in V$ with norm $1$, the symmetry of $K$ gives $4 \langle K f, g \rangle_w = \langle K(f + g), f + g \rangle_w - \langle K(f - g), f - g \rangle_w \le m \big( \| f + g \|_w^2 + \| f - g \|_w^2 \big) = 4 m$. With $g = K f / \| K f \|_w$ this shows $\| K f \|_w \le m \| f \|_w$ on $V$. If $m = 0$, then $K f = 0$ and so $f = 0$ for each $f \in V$, and part 1 holds.

Suppose $m > 0$, and choose $f_n \in V$ with $\| f_n \|_w = 1$ and $\langle K f_n, f_n \rangle_w \to \mu$, where $|\mu| = m$. By @prop:strm-green-compact we may assume that $K f_n \to g$ uniformly. Now
$$ \| K f_n - \mu f_n \|_w^2 = \| K f_n \|_w^2 - 2 \mu \langle K f_n, f_n \rangle_w + \mu^2 \le 2 m^2 - 2 \mu \langle K f_n, f_n \rangle_w \to 0 . $$
So $\mu f_n \to g$ in $\| \cdot \|_w$, and $\| g \|_w = |\mu| = m > 0$. The bound $M$ gives $K(\mu f_n) \to K g$ uniformly, while $K(\mu f_n) = \mu K f_n \to \mu g$. Hence $K g = \mu g$ with $g \ne 0$, and $g$ is an eigenfunction with the eigenvalue $1/\mu$. Also $\langle g, \varphi_k \rangle_w = \lim \mu \langle f_n, \varphi_k \rangle_w = 0$ for all $k$. But by @thm:strm-oscillation and @prop:strm-simple, $g$ is a multiple of some $\varphi_j$, and $\langle g, \varphi_j \rangle_w = 0$ forces $g = 0$. This contradiction shows $m = 0$.

Part 3. Let $h = L f / w$, which is continuous. By part 1 of @prop:strm-green-compact, $f = K h$, and $c_k = \langle K h, \varphi_k \rangle_w = \langle h, \varphi_k \rangle_w / \lambda_k = d_k / \lambda_k$. By @prop:cip-bessel, $\sum_k d_k^2 \le \| h \|_w^2$. For fixed $t$, the coefficients of $G(t, \cdot)$ are $\langle G(t, \cdot), \varphi_k \rangle_w = K \varphi_k(t) = \varphi_k(t) / \lambda_k$, and Bessel's inequality again gives
$$ \sum_k \frac{\varphi_k(t)^2}{\lambda_k^2} \le \int_a^b G(t, s)^2 \, w(s) \, ds \le M^2 . $$
By the Cauchy-Schwarz inequality for sums, $\sum_{k \ge N} |c_k \varphi_k(t)| \le \big( \sum_{k \ge N} d_k^2 \big)^{1/2} M$, which tends to $0$ uniformly in $t$. So the series converges absolutely and uniformly to a continuous function $u$. Term by term integration gives $\langle u, \varphi_k \rangle_w = c_k$, so $u - f$ lies in $V$, and $u = f$ by part 1.

Part 2. The sum $S_N f$ is the orthogonal projection of $f$ on the span of $\varphi_1, \dots, \varphi_N$, so it is the point of this span nearest to $f$ (@thm:best-approximation), and $\| f - S_N f \|_w^2 = \| f \|_w^2 - \sum_{k \le N} c_k^2$. Let $\varepsilon > 0$. There is a function $u$ of class $C^2$ that vanishes near $a$ and near $b$ with $\| f - u \|_w < \varepsilon$: take a polynomial close to $f$ in the sup norm by @thm:sw-weierstrass. Then multiply it by a $C^2$ function with values in $[0, 1]$ that is $0$ near the ends and $1$ outside two short intervals at the ends. Such a $u$ meets every condition @eq:strm-conditions, so $S_N u \to u$ uniformly by part 3. For large $N$,
$$ \| f - S_N f \|_w \le \| f - S_N u \|_w \le \| f - u \|_w + \| u - S_N u \|_w < 2 \varepsilon . $$
So $\| f - S_N f \|_w \to 0$, and the formula above gives $\sum_k c_k^2 = \| f \|_w^2$.
:::

The series $\sum_k c_k \varphi_k$ is the **eigenfunction expansion** of $f$, and part 2 is Parseval's identity for it. For $-y'' = \lambda y$ on $[0, 1]$ with Dirichlet conditions, $\varphi_k = \sqrt2 \sin k\pi t$, and the theorem gives the convergence of the Fourier sine series that Chapter 7 assumed in @ex:bvp-sine-series. With Neumann conditions it gives the cosine series. The periodic conditions are not separated, and their eigenvalues need not be simple, but a similar proof works for them. N8 treats Fourier series on their own terms.

## An expansion for the variable string

For the string of @ex:strm-euler the eigenfunctions $y_k = \sqrt{1 + t} \sin\big( k\pi \ln(1 + t) / \ln 2 \big)$ have $\| y_k \|_w^2 = \frac{\ln 2}{2}$, by the substitution $s = \ln(1 + t)/\ln 2$. @fig:strm-expansion shows the expansion of the tent $f(t) = \min(t, 1 - t)$, with the coefficients $c_k = \langle f, y_k \rangle_w / \| y_k \|_w^2$. The first four are $0.3279$, $-0.0436$, $-0.0266$ and $0.0188$. Unlike the sine series of the tent, the even coefficients are not $0$, since the eigenfunctions are not symmetric about $t = \frac12$. The largest error of the partial sums is $0.113$ for $N = 1$, $0.063$ for $N = 3$ and $0.014$ for $N = 15$, always at the corner. The tent has a corner, so it is not of class $C^2$ and part 3 does not apply. Still the convergence is uniform, as for the sine series of the tent in @exr:bvp-fourier-tent.

::: figure fig:strm-expansion {fig=n4-strm-expansion width=1.0}
The tent $f(t) = \min(t, 1 - t)$ (grey) and the partial sums of its expansion in the eigenfunctions of the string $-y'' = \lambda y / (1 + t)^2$ with $y(0) = y(1) = 0$, for $N = 1$ (dotted), $3$ (dashed) and $15$ (solid). The largest errors are $0.113$, $0.063$ and $0.014$, and the error in the norm $\| \cdot \|_w$ for $N = 15$ is below $0.003$.
:::

## Solving equations by expansion

The expansion diagonalizes $L$, as a basis of eigenvectors diagonalizes a symmetric matrix. Let $\lambda$ not be an eigenvalue and let $g$ be continuous. If $y$ is the solution of $L y - \lambda w y = w g$ with the conditions, then Lagrange's identity gives $\langle y, \varphi_k \rangle_w (\lambda_k - \lambda) = \langle g, \varphi_k \rangle_w$, so
$$ y = \sum_k \frac{\langle g, \varphi_k \rangle_w}{\lambda_k - \lambda} \, \varphi_k . $$ {#eq:strm-resolvent}
In the same way the heat equation $c(t) u_\tau = (k(t) u_t)_t$ of a rod with the end conditions @eq:strm-conditions has the solution $u(t, \tau) = \sum_k a_k e^{-\lambda_k \tau} \varphi_k(t)$, where $a_k$ are the coefficients of the initial temperature for the weight $c$. Each mode decays at its own rate, and for large times the first mode, which has no zeros, dominates the others. This is the method of separation of variables, and N9 builds on it.

::: check chk:strm-expansion
1. Why can one shift $q$ to $q + c w$ without changing the eigenfunctions?
2. Find the coefficients of $f = \sin \pi t + 3 \sin 2\pi t$ in the eigenfunctions $\sqrt2 \sin k\pi t$ of the Dirichlet string.
3. For the problem with $\lambda_1 > 0$, what are the eigenvalues of the operator $K$?
:::
