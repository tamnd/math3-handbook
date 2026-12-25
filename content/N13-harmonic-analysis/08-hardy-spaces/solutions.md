---
title: Solutions
---

## Check your understanding

::: answer chk:hhs-opening
1. The integral is $1 - 4c$, so only for $c = \frac14$.
2. With $s = \frac{\sqrt2}{2}$ we have $(1 + s)(1 - s) = s^2$. This gives $\pi F(1 + s) = \log \frac{1 + s}{1 - s} = 2 \log (1 + \sqrt2)$, so $\lVert Hf_1 \rVert_1 = \frac8\pi \log (1 + \sqrt2) = 2.2444$.
3. The quotient in @eq:hhs-antiderivative is $1 - \frac{N}{(x - 1)(x - N)}$. So the leading term is $- \frac{N}{\pi x^2}$.
:::

::: answer chk:hhs-atoms
1. The function $ca$ is an atom, because the three conditions stay true. The sum is not an atom in general. Let $a_1 = \frac12 \operatorname{sgn}(x) 1_{\{|x| < 1\}}$ and $a_2(x) = a_1(x - 4)$. Then $a_1 + a_2$ has the modulus $\frac12$, but an interval that contains its support has a length of at least $6$.
2. A finite sum of multiples of atoms is bounded with compact support. The limit of such sums can be unbounded, for example $\sum_j 2^{-j} a_j$ with atoms $a_j$ on intervals $[0, 8^{-j}]$ and $|a_j| = 8^j$. So the finite sums are not a complete space.
3. The mean over $Q$ is $0$, and over each smaller dyadic interval it is $1$ or $-1$. So $M_Q f = 1$ on $Q$.
:::

::: answer chk:hhs-singular
1. Only far from the cube, where we subtract $K(x, z)$ in the integral of $K(x, y) a(y)$. Near the cube the bound on $L^2$ is enough.
2. It says $\lVert f \rVert_1 \le C \lVert f \rVert_{H^1}$ with $A = 1$. The kernel is $0$. This is part 1 of @prop:hhs-complete with a larger constant.
3. As $Hf \in L^1$, the integral tends to $0$ by dominated convergence. For an atom on $[-r, r]$ it is of the size $\frac rR$ for $R \ge 2r$. A decomposition of $f$ can have atoms on arbitrarily long intervals, so there is no common $r$.
:::

::: answer chk:hhs-maximal
1. The function $f$ is $2$ times an atom on $[0, 2]$, so $\mathcal{G} f(x) \le \frac{C}{x^2}$ for large $|x|$ by @eq:hhs-atom-grand. The decay is not faster. Let $\varphi \in C_c^\infty$ be $c y$ for $|y| \le 2$, with $c > 0$ such that $\lVert \varphi \rVert_{(L)} \le 1$. For large $|x|$ and $t = |x|$ we get $f * \varphi_t(x) = \frac{c}{t^2} \int f(y) (x - y) \, dy = \frac{c}{x^2}$.
2. For $\Lambda < \infty$ in step 2. Without this we cannot divide by $\Lambda^{1/2}$. In step 1 the series for $\varphi$ converges uniformly, and $f \in L^1$ lets us exchange it with the convolution.
3. The products $b_{k+1,i} \, \eta_{k,j}$ do not have the integral $0$. The numbers $c_{k,j,i}$ make $\int A_{k,j} = 0$, and as $\sum_j c_{k,j,i} = 0$ they do not change the sum over $j$.
:::

::: answer chk:hhs-riesz
1. The maximal operator is bounded on $L^2$, and $|h|^{1/2} \in L^2$. For $|G|$ the last step needs $\lVert M|h| \rVert_1 \le C \lVert h \rVert_1$, which is false. Also $W^{1/2}$ is locally integrable, but $W$ need not be.
2. The function $f$ is not, because $\int f = \pi$. The function $g$ is $- \frac12 f'$, and $Hf = \frac{x}{1 + x^2}$. As $H$ commutes with the derivative, $Hg = - \frac12 \cdot \frac{1 - x^2}{(1 + x^2)^2}$. This is integrable, so $g \in H^1(\mathbb{R})$.
3. $\frac52 - 2 + \frac12 = 1$. We have $\pi P_t(x) = \frac{t}{x^2} - \frac{t^3}{x^4} + \dots$ for $|x| > t$. The two sums are $\frac52 - 4 + \frac32 = 0$ and $\frac52 - 16 + \frac{27}{2} = 0$.
:::

::: answer chk:hhs-duality
1. As $b$ is bounded, $\ell_b(f) = \int fb = 1 + 1 = 2$.
2. The last paragraph of part 1 shows $\ell_{b_N}(f) \to \ell_b(f)$ for each $f \in H^1$, and $\ell_{b_N}(f) = \int fb_N$. In the example $b_N$ is even and all $a_j$ are odd. So $\int f b_N = \sum_j 2^{-j} \int a_j b_N = 0$, and $\ell_b(f) = \sum_j 2^{-j} \int a_j b = 0$.
3. In the bound $|\ell(f)| \le C |Q|^{1/2} \lVert f \rVert_2$ on $X_Q$. $H^1$ atoms give only $|\ell(f)| \le \lVert \ell \rVert \, |Q| \, \lVert f \rVert_\infty$, and a bounded functional on a subspace of $L^\infty$ need not come from a function.
:::

::: answer chk:hhs-div-curl
1. In the choice of $s$. For $n = 1$ the condition $\frac1n < \frac1s < 1$ has no solution, and there is no $r$ with $1 < r < n$.
2. The condition is $\frac12 < \frac1s < 1$, so $1 < s < 2$. For $s = \frac43$ we get $\frac1r = \frac32 - \frac34 = \frac34$ and $r = \frac43$.
3. Let $u \in C_c^\infty(\mathbb{R}^2)$ be real and not $0$, and $E = B = (\partial_2 u, - \partial_1 u)$. Then $\operatorname{div} E = 0$ and $E \cdot B = |\nabla u|^2$. Its integral is positive, so it is not in $H^1$.
:::

::: answer chk:hhs-interpolation
1. With $q = 1$ the pieces $b_k$ satisfy only $\frac{1}{|Q_k|} \int |b_k| \le C \beta \alpha$. By @ex:hhs-not-hardy such a function need not be in $H^1$.
2. On the line the condition is $\gamma \le 1$, which gives $2$ moments. On the plane it is $|\gamma| \le 2$, which gives $1 + 2 + 3 = 6$ moments.
3. We have $A_2 = 1$ and $A_1 \le 1$, because $\lVert f \rVert_1 \le \lVert f \rVert_{H^1}$. The bound is $\lVert f \rVert_p \le C \lVert f \rVert_p$.
:::

::: answer chk:hhs-computing
1. We have $K = 2$ and $g_2 = f$. For $k = 1$ only $[0, \frac12)$ is chosen, because of the value $3$ on its first half. Its mean is $1$, so $g_1 = 1, 1, -1, -1$ and the piece is $2, -2$ with $c = \frac12 \cdot 2 = 1$. For $k = 0$ the same interval is chosen, and the piece is $0$. For $k = -1$ all of $Q$ is chosen, and the piece is $1, 1, -1, -1$ with $c = 1$.
2. For small $2^k$ the interval $Q$ is chosen and $g_k = f_Q \ne 0$. So the condition of step 4 is never true. The pieces add up to $f - f_Q$.
3. We have $\sum_j s_j = 0$ and $\sum_j s_j x_j = - \int f$. So $\pi F(x) = (\log |x| + 1) \int f + o(1)$, and $|F|$ tends to $\infty$ like $\log |x|$.
:::

## Exercises

::: solution exr:hhs-which
The functions $f_2$ and $f_4$ are atoms, on $[-1, 1]$ and on $[0, 4)$. For $f_1$ an interval that contains the support has a length of at least $2$, and $|f_1| = 1 > \frac12$ there. For $f_3$ the integral is $\frac12 \ne 0$.
:::

::: solution exr:hhs-scaling
If $a$ is an atom on $Q$, then $r^n a(rx - h)$ is an atom on the cube $\frac1r (Q + h)$: it has the integral $0$, and $r^n / |Q|$ is the inverse of the measure of this cube. So a decomposition $f = \sum_j c_j a_j$ gives $g = \sum_j r^{-n} c_j \cdot r^n a_j(rx - h)$, and $\lVert g \rVert_{H^1} \le r^{-n} \lVert f \rVert_{H^1}$. The inverse map $f(x) = g(\frac{x + h}{r})$ gives the other inequality.
:::

::: solution exr:hhs-integral
The integral is a continuous functional on $L^1$, and the series @eq:hhs-decomposition converges in $L^1$. So $\int f = \sum_j c_j \int a_j = 0$. If $f \ge 0$ and $\int f = 0$, then $f = 0$ almost everywhere. For the last question $\int f = 2 - c$, so only $c = 2$ is possible. For $c = 2$ the function is $-1$ on $[0, 1]$ and $1$ on $(1, 2]$. This is $2$ times an atom.
:::

::: solution exr:hhs-constant
If $cf$ is an atom on $Q$, then $|Q| \ge 2$ and $|c| \le \frac12$. If $|c| \le \frac12$, then $cf$ is an atom on $[0, 2)$. Hence $f = 2 \cdot \frac12 f$ gives $\lVert f \rVert_{H^1} \le 2$. The lower bound is $\lVert f \rVert_{H^1} \ge \lVert f \rVert_1 = 2$.
:::

::: solution exr:hhs-bounded
Let $f \ne 0$ and $c = |Q| \, \lVert f \rVert_\infty$. Then $\frac fc$ is an atom on $Q$, so $\lVert f \rVert_{H^1} \le c$. For the two blocks $Q = [0, N + 1)$ gives $N + 1$. The bound of @ex:hhs-telescoping for $N = 2^m - 1$ is $2 \log_2(N + 1)$, which is much smaller for large $N$. One atom must be small everywhere on a large cube, but $f$ is large only on two small intervals.
:::

::: solution exr:hhs-tail
As $\int_e^\infty \frac{dx}{x \log^2 x} = 1$, $f$ is integrable with $\int f = 0$. Let $x = -X$ with $X > e$. As in @eq:hhs-tail
$$ \pi Hf(-X) = - \int \frac{f(y)}{X + y} \, dy = \int_0^1 \frac{dy}{X + y} - \int_e^\infty \frac{1}{X + y} \cdot \frac{dy}{y \log^2 y} . $$
The first integral is at least $\frac{1}{X + 1} \ge \frac1X - \frac{1}{X^2}$. In the second one we write $\frac{1}{X + y} = \frac1X - \frac{y}{X(X + y)}$. It is $\frac1X - \frac1X \int_e^\infty \frac{dy}{(X + y) \log^2 y}$. For $y > X$ we have $X + y \le 2y$, so the last integral is at least $\int_X^\infty \frac{dy}{2y \log^2 y} = \frac{1}{2 \log X}$. Together
$$ \pi Hf(-X) \ge \frac{1}{2 X \log X} - \frac{1}{X^2} . $$
The integral of the right side over $X > e$ is infinite. So $Hf \notin L^1(\mathbb{R})$, and $f \notin H^1(\mathbb{R})$ by @thm:hhs-singular.
:::

::: solution exr:hhs-fourier
The transform of a function in $L^1$ is continuous, and $\hat f(0) = \int f = 0$. Let $a \ne 0$ be an atom. Then $\hat a \ne 0$ by Fourier inversion, so $\hat a(\xi_1) \ne 0$ for some $\xi_1$, and $\xi_1 \ne 0$. Choose an invertible matrix $S$ with $S \xi_0 = \xi_1$, and let $f(x) = a(S^{-T} x)$, where $S^{-T}$ is the inverse of the transposed matrix. The substitution $x = S^T y$ gives $\hat f(\xi) = |\det S| \, \hat a(S \xi)$, so $\hat f(\xi_0) \ne 0$. The function $f$ is bounded with compact support, and $\int f = 0$. By @exr:hhs-bounded $f \in H^1$.
:::

::: solution exr:hhs-two-blocks
Let $m \ge 1$ be the integer with $2^{m-1} < N + 1 \le 2^m$. Each interval inside $[0, 2^m)$ of a length $\ell \le 2^{m-1}$ lies in an interval of the length $2 \ell$ inside $[0, 2^m)$. So there are intervals $I_0 = [N, N + 1) \subset I_1 \subset \dots \subset I_m = [0, 2^m)$ with $|I_j| = 2^j$. The function $2^{-j} 1_{I_j} - 2^{-j-1} 1_{I_{j+1}}$ is $2^{-j-1}$ on $I_j$ and $-2^{-j-1}$ on the rest of $I_{j+1}$. This is an atom on $I_{j+1}$. The sum over $j < m$ is $1_{I_0} - 2^{-m} 1_{[0, 2^m)}$, so its norm is at most $m$. By @ex:hhs-telescoping the norm of $1_{[0, 1)} - 2^{-m} 1_{[0, 2^m)}$ is at most $m$ too. The difference has a norm of at most $2m \le 2 + 2 \log_2 (N + 1)$.
:::

::: solution exr:hhs-l2-atoms
A change of scale maps $Q$ to $[0, 1)^n$, and then $M_Q a \le M_d a$ with the dyadic maximal function. So $\lVert M_Q a \rVert_{L^q(Q)} \le q' \lVert a \rVert_q$, for $q < \infty$ by @eq:hmx-dyadic-lp, and for $q = \infty$ because no mean is larger than $\lVert a \rVert_\infty$. Hölder's inequality gives
$$ \int_Q M_Q a \, dx \le |Q|^{1/q'} \, q' \, \lVert a \rVert_q \le q' \, |Q|^{1/q'} \, |Q|^{1/q - 1} = q' . $$
Now @lem:hhs-dyadic gives $\lVert a \rVert_{H^1} \le 6 \cdot 2^n q'$. Each $H^1$ atom satisfies the conditions of an $L^q$ atom, because $\lVert a \rVert_q \le |Q|^{1/q} \cdot \frac{1}{|Q|}$. So the norm with $L^q$ atoms is at most $\lVert f \rVert_{H^1}$. In the other direction let $f = \sum_j c_j a_j$ with $L^q$ atoms. The series converges absolutely in the Banach space $H^1$, and $\lVert f \rVert_{H^1} \le 6 \cdot 2^n q' \sum_j |c_j|$.
:::

::: solution exr:hhs-hardy-inequality
Let $a$ be an atom on an interval $I$ of the length $\ell$ with the center $z$. As $\int a = 0$,
$$ |\hat a(\xi)| = \Big| \int a(x) \big( e^{-2\pi i x \xi} - e^{-2 \pi i z \xi} \big) \, dx \Big| \le 2 \pi |\xi| \int_I \frac{|x - z|}{\ell} \, dx = \frac{\pi \ell}{2} \, |\xi| . $$
So $\int_{|\xi| \le 1/\ell} \frac{|\hat a|}{|\xi|} \, d\xi \le \frac{\pi \ell}{2} \cdot \frac2\ell = \pi$. By the Cauchy-Schwarz inequality and Plancherel's theorem
$$ \int_{|\xi| > 1/\ell} \frac{|\hat a|}{|\xi|} \, d\xi \le \lVert a \rVert_2 \Big( \int_{|\xi| > 1/\ell} \frac{d\xi}{\xi^2} \Big)^{1/2} \le \ell^{-1/2} (2 \ell)^{1/2} = \sqrt2 . $$
If $f = \sum_j c_j a_j$, then $|\hat f(\xi)| \le \sum_j |c_j| \, |\hat a_j(\xi)|$ for each $\xi$, because the series converges in $L^1$. Hence the integral for $f$ is at most $(\pi + \sqrt2) \sum_j |c_j|$. Take the infimum.
:::

::: solution exr:hhs-llogl
Let $Q$ be a cube that contains the ball, and let $B$ be a ball that contains $Q$. By @thm:hmx-llogl for $B$ the function $Mf$ is integrable on $B$. If $x \in R \in \mathcal{D}(Q)$, then $R$ lies in the ball $B_r(x)$ with $r = \sqrt n \, \ell(R)$, up to a null set, and $|B_r(x)| = C |R|$. So $M_Q f \le C Mf$ on $Q$, and $\int_Q M_Q f < \infty$. By @lem:hhs-dyadic $f \in H^1$.
:::

::: solution exr:hhs-positive
Let $\delta = R - R'$, and let $h = f$ on $B' = B_{R'}(z)$ and $h = 0$ elsewhere. Choose $\Phi \in C_c^\infty(\mathbb{R}^n)$ with $\Phi \ge 0$, $\int \Phi = 1$, $\Phi = 0$ outside $B_1(0)$ and $\Phi \ge c > 0$ on $B_{1/2}(0)$. Let $x \in B'$.

If $0 < r < \frac\delta2$, the ball $B_{2r}(x)$ lies in $B_R(z)$, where $f \ge 0$. On $B_r(x)$ we have $\Phi_{2r}(x - y) \ge c \, (2r)^{-n}$. So
$$ \frac{1}{|B_r(x)|} \int_{B_r(x)} h \, dy \le C \int \Phi_{2r}(x - y) f(y) \, dy \le C \, M_\Phi f(x) . $$
If $r \ge \frac\delta2$, the mean of $h$ is at most $C \delta^{-n} \lVert f \rVert_1$. Hence $Mh \le C M_\Phi f + C_\delta \lVert f \rVert_1$ on $B'$. The right side is integrable on $B'$ by @thm:hhs-maximal. By the converse part of @thm:hmx-llogl $h \log^+ h$ is integrable.
:::

::: solution exr:hhs-not-reflexive
The $a_j$ are atoms, so $\lVert a_j \rVert_{H^1} \le 1$. Suppose that a subsequence converges weakly to $f \in H^1(\mathbb{R})$. We test with the functionals $\ell_b$.

Let $b \in C_c(\mathbb{R})$. Then $\int a_j b$ is half the difference of the means of $b$ over $(0, \frac1j)$ and $(-\frac1j, 0)$, and it tends to $0$. So $\int fb = \ell_b(f) = 0$ for all $b \in C_c(\mathbb{R})$, and $f = 0$ almost everywhere. Now let $b = \operatorname{sgn} \in \mathrm{BMO}$. Then $\ell_b(a_j) = \int |a_j| = 1$ for all $j$, but $\ell_b(f) = 0$. This is a contradiction.

By part 2 of @thm:wtop-reflexive-ball a bounded sequence in a reflexive space has a weakly convergent subsequence. So $H^1(\mathbb{R})$ is not reflexive. By @thm:hhs-duality BMO is the dual of $H^1$, so the dual of BMO is the bidual of $H^1$. The canonical embedding is not onto.
:::

::: solution exr:hhs-poincare-cubes
Let $F = |\nabla v|$ on $Q$ and $F = 0$ elsewhere. The cube is convex, so the segment from $x$ to $y$ lies in $Q$ for $x, y \in Q$, and $|x - y| \le \sqrt n \, \ell(Q)$. As in the proof of @lem:hhs-poincare
$$ |v(x) - v_Q| \le \frac{1}{|Q|} \int_0^{\sqrt n \, \ell(Q)} \rho^{n-1} \, d\rho \int_{|\theta| = 1} \int_0^\infty F(x + s\theta) \, ds \, d\sigma(\theta) = \frac{n^{n/2}}{n} \int \frac{F(w)}{|x - w|^{n-1}} \, dw . $$
By @thm:hip-hls $\lVert (v - v_Q) 1_Q \rVert_q \le C \lVert F \rVert_r$. We divide by $|Q|^{1/q}$, and $|Q|^{-1/q} = |Q|^{1/n} |Q|^{-1/r} = \ell(Q) \, |Q|^{-1/r}$.
:::

::: solution exr:hhs-riesz-higher
*Part 1.* Let $\lambda_0, \dots, \lambda_n$ be the eigenvalues, with $|\lambda_0|$ the largest modulus. Then $|Ae|^2 \le \lambda_0^2$. As $\lambda_0 = - \sum_{i \ge 1} \lambda_i$, the Cauchy-Schwarz inequality gives $\lambda_0^2 \le n \sum_{i \ge 1} \lambda_i^2 = n (\lVert A \rVert^2 - \lambda_0^2)$. So $\lambda_0^2 \le \frac{n}{n+1} \lVert A \rVert^2$.

*Part 2.* The matrix $A$ of the second derivatives of $h$ is symmetric with the trace $\Delta h = 0$. As the components of $F$ are harmonic, $\Delta |F|^2 = 2 \lVert A \rVert^2$. The gradient of $|F|^2$ is $2AF$. Where $F \ne 0$ the chain rule for $|F|^q = (|F|^2)^{q/2}$ gives
$$ \Delta |F|^q = q \, |F|^{q-2} \, \lVert A \rVert^2 + q (q - 2) \, |F|^{q-4} \, |AF|^2 . $$
For $q \ge 2$ this is not negative. For $q < 2$ part 1 with $e = F / |F|$ shows that it is at least $q |F|^{q-2} \lVert A \rVert^2 \big( 1 - (2 - q) \frac{n}{n+1} \big)$. The last factor is $\ge 0$ exactly for $q \ge \frac{n-1}{n}$.

*Part 3.* For $t > 0$ let
$$ h(x, t) = - \int \frac{\hat f(\xi)}{2\pi |\xi|} \, e^{2\pi i x \cdot \xi - 2\pi t |\xi|} \, d\xi , \qquad F = (\partial_t h, \partial_1 h, \dots, \partial_n h) . $$
The integral converges, because $\hat f$ is bounded and $\frac{1}{|\xi|}$ is integrable near $0$ for $n \ge 2$. We differentiate under the integral. So $h$ is real and harmonic, $\partial_t h = P_t * f$, and $\partial_j h = P_t * R_j f$ by @prop:hcz-riesz-symbol. The derivatives appear in another order in $F$ than in part 2, which does not change $|F|$. Let $F_0 = (f, R_1 f, \dots, R_n f) \in L^1$ and $q = \frac{n-1}{n} \ge \frac12$.

The function $|F|^q$ is continuous, and it is at most its mean over small spheres: at a zero of $F$ this is clear, and elsewhere it follows from $\Delta |F|^q \ge 0$. For $t \ge \varepsilon$ it tends to $0$ at infinity, because $F = P_t * F_0$ and $F_0 \in L^1$. Its boundary values for $t = \varepsilon$ have a Poisson extension that is harmonic for $t > 0$, continuous for $t \ge 0$ and $0$ at infinity, because $P_t(x) \le C (|x|^2 + t^2)^{-n/2}$. So the argument for @eq:hhs-majorant, with spheres in place of circles, gives
$$ |F(x, t + \varepsilon)|^q \le \int P_t(x - y) \, |F(y, \varepsilon)|^q \, dy . $$
For $\varepsilon \to 0$ we have $F(\cdot, \varepsilon) = P_\varepsilon * F_0 \to F_0$ in $L^1$. As $\big| |v|^q - |w|^q \big| \le |v - w|^q$, $|F(\cdot, \varepsilon)|^q \to |F_0|^q$ in $L^{1/q}$. Hence
$$ |P_t * f(x)| \le |F(x, t)| \le \big( M(|F_0|^q)(x) \big)^{1/q} . $$
As $\frac1q > 1$, $M$ is bounded on $L^{1/q}$, and $\lVert \sup_t |P_t * f| \rVert_1 \le C \int |F_0| \, dx$.

It remains to replace $P_1$ by a kernel $\Phi$ with $\lVert \Phi \rVert_{(L)} < \infty$. Let $n + 1 + 2I \ge L$. For $1 \le s \le 2$ and $|x| \ge 4$ the binomial series gives
$$ P_s(x) = c_n \frac{s}{(s^2 + |x|^2)^{(n+1)/2}} = \sum_{i=0}^\infty \beta_i \, s^{2i+1} \, |x|^{-n-1-2i} . $$
The polynomials $1, s, s^3, \dots, s^{2I-1}$ are linearly independent on $[1, 2]$. For $I + 1$ linearly independent functions there are $I + 1$ points at which the matrix of the values is invertible. So there are finitely many $s_i \in [1, 2]$ and numbers $\kappa_i$ with $\sum_i \kappa_i = 1$ and $\sum_i \kappa_i s_i^{2k+1} = 0$ for $0 \le k < I$. Then $\Phi = \sum_i \kappa_i P_{s_i}$ has the integral $1$. In its series the terms with $i < I$ cancel. We may differentiate the series term by term, so $\Phi$ and its derivatives are at most $C |x|^{-L}$ for $|x| \ge 4$. Thus $\lVert \Phi \rVert_{(L)} < \infty$ and $M_\Phi f \le \sum_i |\kappa_i| \sup_t |P_t * f|$. Now @thm:hhs-maximal gives the claim.

For $f \notin L^2$ the paper [@feffermanstein1972] has the proof.
:::

::: solution exr:hhs-latter
We use the proof of $3 \Rightarrow 1$ in Section 8.4 with the same sets, functions and numbers. Now $|O_k| \le 2^{-kp} \lVert \mathcal{G} f \rVert_p^p < \infty$, so $O_k \ne \mathbb{R}^n$ and Whitney cubes exist. The bounds $|g_k| \le C 2^k$ and $|A_{k,j}| \le C 2^k$ hold with the same proof.

*Convergence.* We have $\int |f - g_k| \le \int_{O_k} |f| + C 2^k |O_k|$. As $\mathcal{G} f \le C Mf$, @eq:hmx-cut-bound gives $2^k |O_k| \le C \int_{\{|f| > c 2^k\}} |f|$, which tends to $0$ for $k \to \infty$. Also $|O_k| \to 0$. So $g_k \to f$ in $L^1$ for $k \to \infty$, and $g_k \to 0$ uniformly for $k \to -\infty$. For fixed $k$ the series $\sum_j A_{k,j}$ converges in $L^1$ to $g_{k+1} - g_k$. Hence $f = \sum_k \sum_j A_{k,j}$ in the sense of distributions.

*One series.* For $\psi \in C_c^\infty$ the double series of the numbers $\int A_{k,j} \psi$ converges absolutely, so the order of the pieces does not matter. Indeed, $\int A_{k,j} = 0$ gives
$$ \Big| \int A_{k,j} \, \psi \, dx \Big| \le C \, 2^k |Q_{k,j}| \, \min \big( \lVert \psi \rVert_\infty , \; \ell(Q_{k,j}) \, \lVert \nabla \psi \rVert_\infty \big) . $$
For $k \ge 0$ we use $2^k |O_k| \le C \lVert f \rVert_1$ and $\ell(Q_{k,j}) \le |O_k|^{1/n} \le 2^{-kp/n} \lVert \mathcal{G} f \rVert_p^{p/n}$. For $k < 0$ and $p < 1$ we use $2^k |O_k| \le 2^{k(1 - p)} \lVert \mathcal{G} f \rVert_p^p$. For $p = 1$ the sum of all $2^k |O_k|$ is at most $2 \lVert \mathcal{G} f \rVert_1$.

*Coefficients.* Let $Q = 12 Q_{k,j}$ and $c = C 2^k |Q|^{1/p}$. Then $A_{k,j} = c \, a$ with $|a| \le |Q|^{-1/p}$, $\int a = 0$ and $a = 0$ outside $Q$. The sum is
$$ \sum |c|^p = C \sum_{k \in \mathbb{Z}} 2^{kp} \sum_j |Q_{k,j}| = C \sum_{k \in \mathbb{Z}} 2^{kp} |O_k| \le C \, \lVert \mathcal{G} f \rVert_p^p . $$
In the last step the sum of $2^{kp}$ over all $k$ with $2^k < \mathcal{G} f(x)$ is at most $C \, \mathcal{G} f(x)^p$.

*The converse.* Let $a$ be such a function on $Q$ with the center $z$. As in @eq:hhs-atom-grand, $\mathcal{G} a \le C |Q|^{-1/p}$, and $\mathcal{G} a(x) \le C |Q|^{1 - 1/p} \, \ell(Q) \, |x - z|^{-n-1}$ outside $Q^*$. The integral of the $p$-th power over $\mathbb{R}^n \setminus Q^*$ is finite and has a bound that does not depend on $Q$ exactly for $p(n + 1) > n$. So $p > \frac{n}{n+1}$ is enough. It is also necessary. Let $\int y_1 a(y) \, dy = m \ne 0$, and let $\varphi \in C_c^\infty$ be $c y_1$ for $|y| \le 2$ with $\lVert \varphi \rVert_{(L)} \le 1$. For large $|x|$ and $t = |x|$ we get $a * \varphi_t(x) = - c m \, t^{-n-1}$. So $\mathcal{G} a \ge c |m| \, |x|^{-n-1}$, and this is not in $L^p$ at infinity for $p \le \frac{n}{n+1}$. For these $p$ the atoms of Section 8.8 need more moments, and [@latter1978] proves the decomposition for them.
:::

::: solution exr:hhs-compute
For $|x| > 2N$ the transform does not change its sign, so the part is $|F(-2N)| + |F(2N)|$. The program (see `TestTails`) finds

| $N$ | $1$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
|---|---|---|---|---|---|---|---|
| $\lVert Hf_N \rVert_1$ | $2.2444$ | $5.0886$ | $8.0193$ | $10.9510$ | $13.8828$ | $16.8145$ | $19.7462$ |
| part from $\lvert x \rvert > 2N$ | $0.5494$ | $0.3555$ | $0.3502$ | $0.3498$ | $0.3497$ | $0.3497$ | $0.3497$ |

With $L(t) - L(t - 1) = \log |t| + 1 + o(1)$ for $|t| \to \infty$ we get $\pi F(2N) \to \log 2$ and $\pi |F(-2N)| \to \log \frac32$. So the limit is $\frac1\pi \log 3 = 0.3497$. The growth is in $|x| \le 2N$, where the tails of the two blocks do not cancel yet.
:::

::: solution exr:hhs-lean
The integral of a finite sum is the sum of the integrals. For the norm we use the triangle inequality at each point.

```lean
import Mathlib.MeasureTheory.Integral.Bochner.Basic

open MeasureTheory

theorem sum_atoms {α ι : Type*} [MeasurableSpace α] {μ : Measure α}
    (s : Finset ι) (c : ι → ℂ) (a : ι → α → ℂ)
    (ha : ∀ j ∈ s, Integrable (a j) μ)
    (h0 : ∀ j ∈ s, ∫ x, a j x ∂μ = 0)
    (h1 : ∀ j ∈ s, ∫ x, ‖a j x‖ ∂μ ≤ 1) :
    ∫ x, ∑ j ∈ s, c j * a j x ∂μ = 0 ∧
      ∫ x, ‖∑ j ∈ s, c j * a j x‖ ∂μ ≤ ∑ j ∈ s, ‖c j‖ := by
  have hc : ∀ j ∈ s, Integrable (fun x => c j * a j x) μ :=
    fun j hj => (ha j hj).const_mul _
  constructor
  · rw [integral_finsetSum s hc]
    refine Finset.sum_eq_zero fun j hj => ?_
    rw [integral_const_mul, h0 j hj, mul_zero]
  · calc ∫ x, ‖∑ j ∈ s, c j * a j x‖ ∂μ
        ≤ ∫ x, ∑ j ∈ s, ‖c j * a j x‖ ∂μ :=
          integral_mono (integrable_finsetSum s hc).norm
            (integrable_finsetSum s fun j hj => (hc j hj).norm)
            fun x => norm_sum_le _ _
      _ = ∑ j ∈ s, ‖c j‖ * ∫ x, ‖a j x‖ ∂μ := by
          rw [integral_finsetSum s fun j hj => (hc j hj).norm]
          refine Finset.sum_congr rfl fun j _ => ?_
          simp_rw [norm_mul]
          exact integral_const_mul _ _
      _ ≤ ∑ j ∈ s, ‖c j‖ := Finset.sum_le_sum fun j hj =>
          mul_le_of_le_one_right (norm_nonneg _) (h1 j hj)
```

One cannot leave out the word integrable. Let $a_1 = 1$ on $\mathbb{R}$ and $a_2 = 1_{[0, 1]} - 1$. Neither function is integrable. In Mathlib the integrals of $a_1$, $a_2$, $|a_1|$ and $|a_2|$ are $0$, but $a_1 + a_2 = 1_{[0, 1]}$ has the integral $1$.

The code was checked with Lean 4.36.0 and Mathlib.
:::
