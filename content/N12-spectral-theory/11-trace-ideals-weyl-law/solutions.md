---
title: Solutions
---

## Check yourself

::: answer chk:trid-opening
1. $\frac{\pi}{0.4} - \frac12 \sqrt{10\pi} + \frac14 = 7.853982 - 2.802496 + 0.25 = 5.301486$.
2. The trace is the trace of the square of side $\pi$ at the time $s = t\pi^2/a^2$. Put $s$ into @eq:trid-square-trace: $\frac{a^2}{4\pi t} - \frac{a}{2\sqrt{\pi t}} + \frac14$. The area is $a^2$, the length of the boundary is $4a$, and the constant is $\frac14$ for every $a$.
:::

::: answer chk:trid-schatten
1. $\sum_k k^{-p/2} < \infty$ exactly for $p > 2$.
2. $\lVert A \rVert = s_1(A)$, and $s_1(A)^p \le \sum_n s_n(A)^p$.
:::

::: answer chk:trid-trace
1. $\operatorname{tr} A = 0 + 0 = 0$. But $A^* A$ has the eigenvalues $1$ and $0$, so $\lVert A \rVert_{\mathcal{S}_1} = 1$.
2. $T_k g = \langle \bar e, g \rangle e$ with $e(x) = e^x$, a rank one operator, so $\operatorname{tr} T_k = \int_0^1 e^{2x} \, dx = \frac{e^2 - 1}{2}$.
:::

::: answer chk:trid-kss
1. $\lVert \mathbf{1}_{[0, 1]} \rVert_2 \lVert \mathbf{1}_{[-1, 1]} \rVert_2 = \sqrt 2$. Since $\check g(z) = \int_{-1}^1 e^{2\pi i z\xi} \, d\xi = \frac{\sin 2\pi z}{\pi z}$, the kernel is $\mathbf{1}_{[0, 1]}(x) \frac{\sin 2\pi(x - y)}{\pi(x - y)}$.
2. $(-\Delta + 1)^{-1} = T_g$ with $g(\xi) = (4\pi^2 |\xi|^2 + 1)^{-1}$, which is in $L^p(\mathbb{R}^3)$ for $2p > 3$. So the theorem applies for every $p \ge 2$.
:::

::: answer chk:trid-birman-schwinger
1. With $x = x'/\lambda$ and $y = y'/\lambda$ the integrand gains $\lambda^4 \cdot \lambda^2$ and the measure $\lambda^{-6}$. The number does not change either: the dilation $u \mapsto \lambda^{3/2} u(\lambda x)$ is unitary and carries $-\Delta + V$ to $\lambda^{-2}$ times $-\Delta + \lambda^2 V(\lambda x)$, up to unitary equivalence.
2. @eq:trid-bs-bound gives $N(0, H) \le \lVert V \rVert_R^2 / (16\pi^2) < 1$, so $N(0, H) = 0$.
:::

::: answer chk:trid-heat-trace
1. The terms $e^{-t\pi^2 k^2/L^2}$ decrease in $k$, so their sum over $k \ge 1$ is at most $\int_0^\infty e^{-t\pi^2 x^2/L^2} \, dx = \frac{L}{2\sqrt{\pi t}} = \frac{L}{\sqrt{4\pi t}}$.
2. By Parseval's identity, $p_U(x) = \sum_j |\langle k(x, \cdot), e_j \rangle|^2 = \sum_j |T e_j(x)|^2$, and the proof of @prop:trid-heat-upper bounds every partial sum by $(4\pi t)^{-n/2}$.
:::

::: answer chk:trid-weyl
1. Since $N(\lambda_k) < k \le N(\lambda_k + \varepsilon)$ for every $\varepsilon > 0$, it says $\lambda_k \sim 4\pi^2 \big( k/(\omega_n |U|) \big)^{2/n}$.
2. In the two inequalities $\int P_1(e^{-x}) e^{-x} \, d\nu_t \le \nu_t([0, 1]) \le \int P_2(e^{-x}) e^{-x} \, d\nu_t$, which integrate the pointwise inequalities against $\nu_t$.
:::

::: answer chk:trid-li-yau
1. In $F \le \lVert e_\xi \rVert_{L^2(U)}^2 = |U|$, which is the height $m$ of the bathtub. The eigenbasis exists because $|U| < \infty$ (@prop:trid-heat-upper).
2. The bound is $\frac12 \cdot 4\pi^2 \cdot \frac{1}{\pi} \cdot \frac{1}{\pi^2} = \frac{2}{\pi} \approx 0.64$, well below $2$.
:::

::: answer chk:trid-computing
1. On the window the three model functions have the sizes $\frac{1}{4\pi t}$, $\frac{1}{8\sqrt{\pi t}}$ and $1$. The error in the trace comes from the truncation and from the terms of order $\sqrt t$. It is a smaller part of a larger term, so it moves the coefficient of $\frac{1}{4\pi t}$ least and the constant most.
2. By interlacing, $j_{1,2} > j_{0,2}$ and $j_{3,1} > j_{2,1}$, so the zeros below $5.2$ are $j_{0,1} < j_{1,1} < j_{2,1}$. With the multiplicities $1, 2, 2$, $j_{2,1}^2 = 26.37$ is $\lambda_4 = \lambda_5$.
:::

## Exercises

::: solution exr:trid-diagonal
$A^* A e_k = |a_k|^2 e_k$, so $|A| e_k = |a_k| e_k$. The singular values are the nonzero eigenvalues of $|A|$ in decreasing order with multiplicity, that is, the nonzero $|a_k|$ in decreasing order, and the formula for $\lVert A \rVert_{\mathcal{S}_p}$ follows. For $p_0 \le p < q$ let $S = \lVert A \rVert_{\mathcal{S}_p}$. Then $s_n(A)/S \le 1$, so $\sum_n (s_n(A)/S)^q \le \sum_n (s_n(A)/S)^p = 1$, and $\lVert A \rVert_{\mathcal{S}_q} \le S$. Also $s_1^p \le \sum_n s_n^p \le s_1^{p - p_0} \sum_n s_n^{p_0}$, so $s_1 \le \lVert A \rVert_{\mathcal{S}_p} \le s_1^{1 - p_0/p} \lVert A \rVert_{\mathcal{S}_{p_0}}^{p_0/p}$, and the right side tends to $s_1 = \lVert A \rVert$.
:::

::: solution exr:trid-no-schatten
The diagonal operators with the entries $1/\log(k + 1)$ for $k \le N$ have finite rank and converge in norm to $A$, since the entries tend to $0$. So $A$ is compact. By @exr:trid-diagonal, $s_k(A) = 1/\log(k + 1)$. For $p < \infty$, $(\log(k + 1))^p \le k + 1$ for large $k$, so $\sum_k (\log(k + 1))^{-p} \ge \sum_k \frac{1}{k + 1} - C = \infty$.
:::

::: solution exr:trid-projection
Let $f_1, \ldots, f_n$ be an orthonormal basis of the range of $P$. For an orthonormal basis $(e_j)$, $\langle e_j, P e_j \rangle = \lVert P e_j \rVert^2 = \sum_i |\langle f_i, e_j \rangle|^2$, and by Parseval's identity $\sum_j \sum_i |\langle f_i, e_j \rangle|^2 = \sum_i \lVert f_i \rVert^2 = n$. Since $P^* P = P$ has the eigenvalue $1$ with multiplicity $n$ and otherwise $0$, $s_1 = \cdots = s_n = 1$ and $\lVert P \rVert_{\mathcal{S}_p} = n^{1/p}$.
:::

::: solution exr:trid-interval-trace
With $s = \pi t/L^2$, $\sum_{k \ge 1} e^{-t\pi^2 k^2/L^2} = \frac12 (\vartheta(s) - 1)$ for $\vartheta(s) = \sum_{m \in \mathbb{Z}} e^{-\pi m^2 s}$. By @thm:psum-theta, $\vartheta(s) = s^{-1/2} \vartheta(1/s)$, and $s^{-1/2} = L/\sqrt{\pi t}$, $\pi/s = L^2/t$. So the trace is $\frac{L}{2\sqrt{\pi t}} (1 + 2\sum_{j \ge 1} e^{-j^2 L^2/t}) - \frac12$, which is the formula. For $L = \pi$ write the trace as $\frac12 \sqrt{\pi/t} - \frac12 + \varepsilon(t)$ with $0 < \varepsilon(t) \le 2\sqrt{\pi/t} \, e^{-\pi^2/t}$ for $t \le 1$. The square of side $\pi$ has the trace $\big( \frac12 \sqrt{\pi/t} - \frac12 + \varepsilon \big)^2 = \frac{\pi}{4t} - \frac12 \sqrt{\pi/t} + \frac14 + O(t^{-1} e^{-\pi^2/t})$.
:::

::: solution exr:trid-triangle
Let $S_N = (\sum_{n \le N} s_n^p)^{1/p}$ and $B_N = \sum_{n \le N} c_n \langle y_n, \cdot \rangle x_n$ with $c_n = s_n^{p-1}/S_N^{p-1}$. Then $C B_N = \sum_{n \le N} c_n s_n \langle y_n, \cdot \rangle y_n$, so $\operatorname{tr}(C B_N) = \sum_{n \le N} s_n^p / S_N^{p-1} = S_N$. The singular values of $B_N$ are the $c_n$, and since $(p - 1) q = p$, $\sum_{n \le N} c_n^q = \sum_{n \le N} s_n^p / S_N^p = 1$. So the supremum is at least $S_N$ for every $N$, hence at least $\lVert C \rVert_{\mathcal{S}_p}$, and at most $\lVert C \rVert_{\mathcal{S}_p}$ by @prop:trid-trace-holder. For compact $C$ and $D$ and $B$ of finite rank, $\operatorname{tr}((C + D)B) = \operatorname{tr}(CB) + \operatorname{tr}(DB)$, and taking the supremum gives $\lVert C + D \rVert_{\mathcal{S}_p} \le \lVert C \rVert_{\mathcal{S}_p} + \lVert D \rVert_{\mathcal{S}_p}$.
:::

::: solution exr:trid-trace-holder
Write $s_n = s_n(A)$. *A bound.* For compact $D$ and $M \ge 1$ let $\sigma_k = \sum_{m \le k} \langle x_m, D y_m \rangle$ and $\tau_k = \sum_{m \le k} s_m(D)$, so $|\sigma_k| \le \tau_k$ by @eq:trid-ky-fan-sup. Summation by parts and $s_m - s_{m+1} \ge 0$ give
$$ \Big| \sum_{m \le M} s_m \langle x_m, D y_m \rangle \Big| = \Big| \sum_{m < M} (s_m - s_{m+1}) \sigma_m + s_M \sigma_M \Big| \le \sum_{m < M} (s_m - s_{m+1}) \tau_m + s_M \tau_M = \sum_{m \le M} s_m s_m(D) . $$

*$AB$ is of trace class.* Let $(u_n)$, $(v_n)$ be orthonormal families of $k$ vectors and $C = \sum_{n \le k} \langle v_n, \cdot \rangle u_n$, so $\lVert C \rVert \le 1$ and $s_m(BC) \le s_m(B)$. Then $\sum_{n \le k} \langle v_n, AB u_n \rangle = \sum_m s_m \langle x_m, BC y_m \rangle$, and the bound with $D = BC$ and Hölder's inequality for sequences give $\sum_{n \le k} s_n(AB) \le \sum_m s_m s_m(B) \le \lVert A \rVert_{\mathcal{S}_p} \lVert B \rVert_{\mathcal{S}_q}$ by @eq:trid-ky-fan-sup.

*The formula.* Let $A_N = \sum_{n \le N} s_n \langle x_n, \cdot \rangle y_n$. Then $A_N B = \sum_{n \le N} s_n \langle B^* x_n, \cdot \rangle y_n$ has the trace $\sum_{n \le N} s_n \langle x_n, B y_n \rangle$. The singular values of $A - A_N$ are $s_{N+1}, s_{N+2}, \ldots$, so the previous step gives $\lVert (A - A_N) B \rVert_{\mathcal{S}_1} \le (\sum_{n > N} s_n^p)^{1/p} \lVert B \rVert_{\mathcal{S}_q} \to 0$. With $|\operatorname{tr} T| \le \lVert T \rVert_{\mathcal{S}_1}$, $\operatorname{tr}(AB) = \sum_n s_n \langle x_n, B y_n \rangle$, and the bound with $D = B$ and $M \to \infty$ gives $|\operatorname{tr}(AB)| \le \sum_n s_n s_n(B) \le \lVert A \rVert_{\mathcal{S}_p} \lVert B \rVert_{\mathcal{S}_q}$.
:::

::: solution exr:trid-kss-torus
*Vectors.* $f g(D) e_k = g(k) f e_k$ and $|e_k| = 1$, so $\sum_k \lVert f g(D) e_k \rVert^2 = \sum_k |g(k)|^2 \lVert f \rVert_2^2$.

*Kernel.* Let $G(z) = \sum_k g(k) e^{2\pi i k z}$, so $G \in L^2(\mathbb{T})$ with $\lVert G \rVert_2 = \lVert g \rVert_{\ell^2}$ by Parseval's identity. For $h \in L^2(\mathbb{T})$, $g(D) h = \sum_k g(k) \hat h(k) e_k = G * h$, so $f g(D)$ has the kernel $f(x) G(x - y)$. Its square integral is $\int |f(x)|^2 \int |G(x - y)|^2 \, dy \, dx = \lVert f \rVert_2^2 \lVert G \rVert_2^2$, since $\mathbb{T}$ is invariant under translation.
:::

::: solution exr:trid-bathtub-equality
If equality holds, the integral of the function $(|\xi|^2 - R^2)(F - G) \ge 0$ is $0$, so the function vanishes almost everywhere, and $F = G$ almost everywhere off the sphere $|\xi| = R$, a null set. Now $\varphi_k \in L^1$ by the Cauchy-Schwarz inequality, since $|U| < \infty$, so $\hat\varphi_k$ and $F$ are continuous. A continuous function equal almost everywhere to $|U| \mathbf{1}_{|\xi| \le R}$ is $|U|$ on the open ball and $0$ outside the closed ball, which is impossible at a point of the sphere. So the lemma is strict for $F$, and so is @eq:trid-li-yau.
:::

::: solution exr:trid-volterra
$J^* g(x) = \int_x^1 g$, and $J J^*$ has the kernel $\min(x, y)$ as in @ex:trid-mercer. If $J J^* u = \mu u$ with $\mu > 0$, then $u = \mu^{-1} \int_0^1 \min(x, y) u(y) \, dy$ is continuous with $u(0) = 0$, then $u' = \mu^{-1} \int_x^1 u$ with $u'(1) = 0$, and $u'' = -u/\mu$. So $u = \sin(\omega x)$ with $\omega = \mu^{-1/2}$ and $\cos \omega = 0$, that is, $\omega = (k - \frac12)\pi$, and each eigenvalue is simple. Conversely these functions are eigenfunctions. The nonzero eigenvalues of $J^* J$ and $J J^*$ agree with multiplicity, so $s_k(J) = \mu_k^{1/2} = \frac{2}{(2k - 1)\pi}$.
:::

::: solution exr:trid-rectangle
The eigenvalues are $(j\pi/a)^2 + (k\pi/b)^2$, so the trace is $Z_a(t) Z_b(t)$ with the trace $Z_L(t) = \frac{L}{\sqrt{4\pi t}} - \frac12 + \varepsilon_L(t)$ of the interval from @exr:trid-interval-trace, where $0 < \varepsilon_L(t) \le C t^{-1/2} e^{-L^2/t}$ for $t \le 1$. Multiplying out gives $\frac{ab}{4\pi t} - \frac{a + b}{4\sqrt{\pi t}} + \frac14$ plus terms that are at most $C' t^{-1} e^{-m^2/t}$ with $m = \min(a, b)$, which is $O(t^{-1/2} e^{-c/t})$ for every $c < m^2$. The trace determines the coefficients of $t^{-1}$ and $t^{-1/2}$, so $ab$ and $a + b$, and $a$, $b$ are the roots of $x^2 - (a + b)x + ab$.
:::

::: solution exr:trid-images
Shifting $x + r$ by $2r$ changes the sine by the factor $(-1)^k$, and the sine is odd about each of its zeros; this gives the symmetries and the period $4r$. Fix $y \in I$ and call the series $h(x)$; it converges uniformly, so $h$ is continuous, and it vanishes at $\pm r$. Substitute $x \mapsto x - 4rj$ in the terms of the first kind and $x \mapsto 2r - 4rj - x$ in those of the second kind. Since $K_t$ is even, $\varphi_k$ has the period $4r$ and $\varphi_k(2r - x) = -\varphi_k(x)$, the terms become integrals of $K_t(x - y) \varphi_k(x)$ over the intervals $I + 4rj$ and $(r, 3r) + 4rj$, which tile $\mathbb{R}$:
$$ \int_I h(x) \varphi_k(x) \, dx = \int_{\mathbb{R}} K_t(x - y) \varphi_k(x) \, dx = e^{-t\lambda_k} \varphi_k(y) , $$
by the given formula with $a = k\pi/(2r)$. So $h$ and $p_I(t, \cdot, y)$ have the same coefficients in the orthonormal basis $(\varphi_k)$ of $L^2(I)$, and both are continuous, so they agree. At $x = y = 0$ the terms are $K_t(2rm)$ with the sign $(-1)^m$, which is the formula of @lem:trid-interval-kernel.
:::

::: solution exr:trid-bs-ball
For a radial eigenfunction $\psi$ with eigenvalue $-\kappa^2 < 0$, $u = r\psi$ satisfies $u(0) = 0$, $-u'' = (g - \kappa^2) u$ for $r < 1$ and $-u'' = -\kappa^2 u$ for $r > 1$, with $u$ and $u'$ continuous at $1$. Here $\kappa^2 < g$: since $H \ge -g$ we have $\kappa^2 \le g$, and $\kappa^2 = g$ gives $u = r$ inside, so $u'(1) = u(1)$, while outside $u'(1) = -\kappa u(1)$. So $u = \sin(kr)$ inside with $k = \sqrt{g - \kappa^2}$, $u = c e^{-\kappa r}$ outside, and $k \cot k = -\kappa < 0$. If $g \le \pi^2/4$, then $k < \pi/2$ and $k \cot k > 0$, so there is no solution. If $g > \pi^2/4$, the function $k \cot k + \sqrt{g - k^2}$ is positive at $k = \pi/2$ and negative near $\min(\pi, \sqrt g)$, so it has a zero there. The ground state is radial. Since $V$ is radial, each eigenspace of $H$ is spanned by functions $\psi = r^{-1} u(r) Y_{\ell m}$. For such $\psi$ in $H^1$, polar coordinates give $q(\psi) = \int_0^\infty \big( |u'|^2 + \ell(\ell + 1) |u|^2 / r^2 - g \mathbf{1}_{r < 1} |u|^2 \big) \, dr$, as in @prop:schr-radial-reduction. The centrifugal term is nonnegative, so the radial function $\psi_0 = r^{-1} u Y_{00}$ has $q(\psi_0) \le q(\psi)$ and $\lVert \psi_0 \rVert = \lVert \psi \rVert$. So if $q(\psi) = -\kappa^2 \lVert \psi \rVert^2$, then $q(\psi_0) \le -\kappa^2 \lVert \psi_0 \rVert^2$, and by the min-max principle $H$ on the radial functions has an eigenvalue at most $-\kappa^2$.
:::

::: solution exr:trid-karamata-monotone
$1 + \sin \lambda \ge 0$ gives $N \ge 0$, and $N(0) = 0$. Integration by parts gives $\int_0^\infty e^{-t\lambda} \, dN = t \int_0^\infty e^{-t\lambda} N(\lambda) \, d\lambda = \frac1t + t \operatorname{Im} \frac{1}{(t - i)^2} = \frac1t + \frac{2t^2}{(1 + t^2)^2}$. So $t Z(t) = 1 + \frac{2t^3}{(1 + t^2)^2} \to 1$, while $N(\lambda)/\lambda = 1 + \sin \lambda$ oscillates. The hypothesis that fails is that $N$ is nondecreasing: $N'(\lambda) = 1 + \sin \lambda + \lambda \cos \lambda = 1 - (2m + 1)\pi < 0$ at $\lambda = (2m + 1)\pi$.
:::

::: solution exr:trid-thin-domain
$|U| = \int 2 e^{-x^2} \, dx = 2\sqrt\pi$, and @thm:trid-weyl-law gives $N(\lambda) \sim \pi \cdot 2\sqrt\pi \cdot \lambda/(4\pi^2) = \lambda/(2\sqrt\pi)$. The vertical distance to the boundary bounds $d$, so $\{d < \rho\}$ contains the points with $e^{-x^2} - \rho < |y| < e^{-x^2}$. For $|x| \le \sqrt{\log(1/\rho)}$ this set has length $2\rho$ in $y$, so $|\{d < \rho\}| \ge 4\rho \sqrt{\log(1/\rho)}$, and no constant $M$ works.
:::

::: solution exr:trid-polygon
1. Each right angle gives $\frac{\pi^2 - \pi^2/4}{24\pi \cdot \pi/2} = \frac1{16}$, and four give $\frac14$, the constant of @eq:trid-square-trace.
2. The eigenfunctions $\sin jx \sin ky - \sin kx \sin jy$ with $j > k \ge 1$ give the trace $\frac12 (S(t)^2 - S(2t))$ with $S(t) = \sum_{k \ge 1} e^{-tk^2}$. By @exr:trid-interval-trace, $S(t) = \frac12 \sqrt{\pi/t} - \frac12 + o(1)$, so the trace is
$$ \frac{\pi}{8t} - \frac{(2 + \sqrt 2)\sqrt\pi}{8\sqrt t} + \frac38 + o(1) . $$
The area $\frac{\pi^2}{2}$ gives $\frac{\pi}{8t}$, and the perimeter $(2 + \sqrt 2)\pi$ gives the second term. The angles $\frac\pi2, \frac\pi4, \frac\pi4$ give $\frac1{16} + 2 \cdot \frac{15}{96} = \frac38$.
3. With $\alpha_1 + \alpha_2 + \alpha_3 = \pi$, the constant is $\frac{1}{24\pi} \big( \pi^2 \sum_i \frac{1}{\alpha_i} - \pi \big)$. Since $1/\alpha$ is convex, $\sum_i 1/\alpha_i \ge 9/\pi$ with equality only for equal angles, so the constant is at least $\frac{9\pi - \pi}{24\pi} = \frac13$.
:::

::: solution exr:trid-liyau1983
1. $C_n = 4\pi^2 \omega_n^{-2/n}$, and Weyl's law gives $\lambda_N \sim 4\pi^2 (N/(\omega_n |U|))^{2/n} = C_n (N/|U|)^{2/n}$.
2. The terms $\lambda - \lambda_k$ are positive exactly for $\lambda_k < \lambda$, so $\sum_k (\lambda - \lambda_k)_+ = \max_N (N\lambda - \sum_{k \le N} \lambda_k)$. By @eq:trid-li-yau this is at most the maximum over real $N \ge 0$ of $N\lambda - \frac{n}{n + 2} C_n |U|^{-2/n} N^{1 + 2/n}$. It is attained at $N_* = |U| (\lambda/C_n)^{n/2}$, with the value $\frac{2}{n + 2} N_* \lambda$, and $C_n^{-n/2} = \omega_n/(2\pi)^n$ gives Berezin's bound.
3. For every $\lambda > 0$, $\sum_{k \le N} \lambda_k \ge N\lambda - \sum_k (\lambda - \lambda_k)_+ \ge N\lambda - \frac{2}{n + 2} \omega_n |U| \lambda^{1 + n/2} / (2\pi)^n$. Choose $\lambda = C_n (N/|U|)^{2/n}$, so that $\omega_n |U| \lambda^{n/2}/(2\pi)^n = N$. The right side is $\frac{n}{n + 2} N\lambda$, which is @eq:trid-li-yau.
:::

::: solution exr:trid-compute-disk
On $[0.002, 0.02]$ the fit gives $A = 3.141690$, $L = 6.287627$, $c = 0.170516$, as in @sec:trid-computing. On $[0.0002, 0.002]$ it gives $A = 1.19$, $L = -139$ and $c = -161$. The cause is the truncation: $\lambda_{2000} = 8161$, so at $t = 0.0002$ the missing eigenvalues contribute about $e^{-1.63}/(4t) \approx 240$ to a trace of about $1220$. The window must have $t_0 \lambda_K$ large; for $t_0 = 0.0002$ this needs $\lambda_K$ near $8 \cdot 10^4$, about $2 \cdot 10^4$ eigenvalues.
:::

::: solution exr:trid-lean-trace
```lean
import Mathlib

open LinearMap

theorem trace_nonneg_of_eigenvalues {E : Type*} [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] [FiniteDimensional ℝ E] {n : ℕ}
    (hn : Module.finrank ℝ E = n) {T : E →ₗ[ℝ] E} (hT : T.IsSymmetric)
    (hpos : ∀ i, 0 ≤ hT.eigenvalues hn i) : 0 ≤ T.trace ℝ E := by
  rw [hT.trace_eq_sum_eigenvalues hn]
  simpa using Finset.sum_nonneg fun i (_ : i ∈ Finset.univ) => hpos i
```

After the rewrite the goal is that a sum of eigenvalues, cast to $\mathbb{R}$, is nonnegative, and `simpa` removes the cast. An orthogonal projection $P$ is symmetric with the eigenvalues $0$ and $1$, so the theorem gives $\operatorname{tr} P \ge 0$, and the trace formula gives $\operatorname{tr} P = n$, the number of eigenvalues equal to $1$, as in @exr:trid-projection.

The code was checked with Lean 4.36.0 and Mathlib.
:::
