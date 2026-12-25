---
title: Solutions
---

## Answers to the checks

::: answer chk:esc-opening
1. There $r g' = -1$ does not go to $0$. The Laplacian is $-\frac{4xy}{r^2}$. It is bounded but has no limit at $0$.
2. $u(x_1, x_2, x_3) = x_1 x_2 \sqrt{-\log r}$ with $r^2 = x_1^2 + x_2^2$, near the $x_3$ axis.
3. No. On the diagonal $\eta$ is about $\frac{1}{2s} = \frac{1}{2 |\log r|}$, and this is not at most $C r^\gamma$ for any $\gamma > 0$.
4. $\partial_{11}(xy \, g) = 3xy \, \frac{g'}{r} + \frac{x^3 y}{r} \big( \frac{g'}{r} \big)'$. On the axis it is $0$. On the diagonal, and everywhere, it is at most $C s^{-1/2}$. So it is bounded and goes to $0$. Only the mixed derivative is unbounded.
:::

::: answer chk:esc-spaces
1. For $m = 0$ and $m = 1$ for all $\gamma \le 1$, and for $m = 2$ for $\gamma \le \frac12$. The derivatives of order $m$ are homogeneous of degree $\frac52 - m$.
2. A constant. All its derivatives exist and are $0$.
3. Let $v(x) = u(\lambda x)$ on $G_{r/\lambda}$ with $\delta / \lambda$ in place of $\delta$. All terms of the first inequality get the factor $\lambda$, and all terms of the second get $\lambda^2$.
4. The last step. For $\beta = \gamma$ the exponent $1 - \frac\beta\gamma$ of the supremum is $0$, so the bound does not become small.
:::

::: answer chk:esc-campanato
1. The mean is $0$, and $J = \frac{|p|^2}{n} \int_{B_r} |x|^2 \, dx = \frac{\omega_n}{n+2} |p|^2 r^{n+2}$. The exponent is $\gamma = 1$.
2. If $r < \frac12 |y|$, the gradient of $\log |x|$ is at most $\frac{2}{|y|}$ on the ball, so $\big| \log|x| - \log|y| \big| \le 1$ and $J \le \omega_n r^n$. If $r \ge \frac12 |y|$, then $B_r(y) \subset B_{3r}(0)$, and $J \le (3r)^n J(\log|x|, B_1)$.
3. A constant. For $r \le R_0$ the condition gives $J \le M^2 R_0^{2(\gamma - 1)} r^{n+2}$. By the theorem with the exponent $1$, $u$ is Lipschitz with the constant $C M R_0^{\gamma - 1}$ on small balls, and $R_0 \to 0$.
4. At a cusp $U_r(x)$ has too little measure, so $J$ is small for a bad function. In $\{ 0 < x_1 < 1, \ 0 < x_2 < x_1^m \}$ the function $x_1^{-\epsilon}$ has $J \le C r^{m + 1 - 2\epsilon}$ at $0$. For $m \ge 1 + 2\gamma + 2\epsilon$ this is at most $C r^{2 + 2\gamma}$, but the function is not bounded.
:::

::: answer chk:esc-decay
1. $\frac\pi4 r^4$ and $\frac\pi6 r^6$. The first one shows it, since $n + 2 = 4$.
2. For $\varphi \in H_0^1(B_R)$ the integral of a constant field times $\nabla \varphi$ is $0$. So $F$ and $F$ minus its mean give the same equation.
3. Yes. Choose $\theta$ with $A \theta^a \le \frac1{10}$. Then $\varphi(\theta R) \le \frac15 \varphi(R)$, and $\varphi(\theta^k R) \le 5^{-k} \varphi(R)$. But the power of $r$ can be smaller than $b$.
4. Yes. The skew part of a constant matrix drops out of the weak form, so we can replace $A_0$ by its symmetric part.
:::

::: answer chk:esc-interior
1. @lem:esc-iteration needs $b < a$, and here $a = n$ and $b = n - 2\delta$.
2. In the equation for $w$: the derivative $\partial_k$ is moved past $a_{ij}(x_0)$.
3. $[D^2 u]_\gamma \le C [f]_\gamma$ on $\mathbb{R}^n$. The operator has no lower order terms, so the estimate holds for all $R$. Divide by $R^{2+\gamma}$.
4. $u = 1$, or $u = x_1$, for $L = -\Delta$.
:::

::: answer chk:esc-boundary
1. $\partial_n u$ is not $0$ on the flat side, and we do not know its values there. So the reflection is not possible for it. The equation gives $\partial_{nn} u$ from the others.
2. Those with $i, j < n$.
3. The $\tilde b_k$. They contain $\partial_{ij} \Psi_k$, which is only bounded.
4. $\lVert u \rVert_{C^{2,\gamma}} \le C ( \lVert f \rVert_{C^{0,\gamma}} + \lVert G \rVert_{C^{2,\gamma}} )$ on an interval of length $\ell$. For $v = u - G$ we have $-v'' = h$ with $h = f + G''$. By Rolle's theorem $v'$ has a zero, so $|v'| \le \ell \sup |h|$ and $|v| \le \ell^2 \sup |h|$.
:::

::: answer chk:esc-continuity
1. In the Neumann series, whose partial sums form a Cauchy sequence in $X$.
2. No, it follows. $L_0$ is a bounded bijection with $\lVert x \rVert \le K \lVert L_0 x \rVert$. So a Cauchy sequence in $Y$ comes from a Cauchy sequence in $X$, and it converges.
3. Yes. Take complex functions and $L_\tau u = -u'' - 20 \tau u$, and let $\tau$ go from $0$ to $1$ in the complex plane around the point $\frac{\pi^2}{20}$. On this path all $L_\tau$ have an inverse, and its norm is a continuous function on a compact set.
4. The last coefficient of $L_t$ is $(1 - t) \cdot 0 + tc$.
:::

::: answer chk:esc-bootstrap
1. $\Delta \log |x| = \frac{n-2}{|x|^2}$ and $e^u = |x|^{-2}$. The square of $|\nabla u| = \frac{2}{|x|}$ is integrable exactly for $n \ge 3$. In the integration by parts outside $B_\varepsilon$ the sphere contributes at most $C \varepsilon^{n-1} \cdot \frac1\varepsilon \to 0$.
2. Where $u \ne 0$ the function $f$ is smooth, so $u$ is smooth. Near a zero of $u$ we know $u \in C^{1,\gamma}$, so $f(u)$ is in $C^{0,1/2}$, and $u \in H^2$ is of class $C^{2,1/2}$ by @exr:esc-strong. There the ladder ends.
3. The shift in the direction $e_n$ leaves the half-ball, and $D_n^h w$ is not $0$ on the flat side.
4. Six: $C^{1,\gamma}$, $C^{3,\gamma}$, $C^{5,\gamma}$, $C^{7,\gamma}$, $C^{9,\gamma}$, $C^{11,\gamma}$.
:::

::: answer chk:esc-computing
1. $1$ and $\frac12$. A constant does not change the oscillation.
2. The oscillation goes to a positive number as $r \to 0$. So the quotient goes to $1$, and its logarithm to $0$.
3. $L_{t+d} = L_t - d (L_0 - L_1) = (I - dE) L_t$. Take the inverse, and use the Neumann series for $(I - dE)^{-1}$.
4. Each step but the last has at least the length $\frac{1}{2M}$. So at most $2M + 1$ steps.
:::

## Solutions to the exercises

::: solution exr:esc-root
For $0 \le s \le t$ we have $t^\gamma - s^\gamma \le (t - s)^\gamma$: with $\lambda = \frac st$ this is $1 \le \lambda^\gamma + (1 - \lambda)^\gamma$, which holds because $\lambda^\gamma \ge \lambda$. So $\big| |x|^\gamma - |y|^\gamma \big| \le \big| |x| - |y| \big|^\gamma \le |x - y|^\gamma$. Equality in the first step needs $\lambda = 0$ or $\lambda = 1$. So for $x \ne y$ the quotient is $1$ exactly if one of the points is $0$.
:::

::: solution exr:esc-log
$u' = \log |x| + 1$ is in $L^p(-1, 1)$ for all $p < \infty$. By Hölder's inequality $|u(x) - u(y)| \le \int_y^x |u'| \, dt \le |x - y|^{1 - 1/p} \lVert u' \rVert_{L^p}$. Take $p = \frac{1}{1 - \gamma}$. But $\frac{u(x) - u(0)}{x} = \log |x|$ is not bounded, so $u$ is not Lipschitz.
:::

::: solution exr:esc-composition
$|f(u(x)) - f(u(y))| \le [f]_\beta |u(x) - u(y)|^\beta \le [f]_\beta \, [u]_\gamma^\beta \, |x - y|^{\beta\gamma}$. For $u = |x|^\gamma$ on $[-1, 1]$ and $f(s) = \min(|s|^\beta, 1)$ we get $f(u) = |x|^{\beta\gamma}$, and by @exr:esc-root and its value at $0$ no larger exponent is possible.
:::

::: solution exr:esc-not-dense
Compare the points $x > 0$ and $0$: $[u - v]_\gamma \ge x^{-\gamma} \, |x^\gamma - (v(x) - v(0))| \ge 1 - x^{-\gamma} |v(x) - v(0)|$. Since $|v(x) - v(0)| \le x \sup |v'|$, the right side goes to $1$ as $x \to 0$. So the ball of radius $1$ around $u$ in $C^{0,\gamma}[-1, 1]$ contains no function of class $C^1$, and smooth functions are not dense.
:::

::: solution exr:esc-product-laplacian
$\Delta(Hg) = g \, \Delta H + 2 \nabla H \cdot \nabla g + H \, \Delta g$. Here $\Delta H = 0$. Since $\nabla g = g' \frac xr$ and $x \cdot \nabla H = mH$ by Euler's rule, the second term is $\frac{2m}{r} g' H$. The third is $H \big( g'' + \frac{n-1}{r} g' \big)$. For $H = xy$ in the plane $n = m = 2$, and $n - 1 + 2m = 5$.

For $n \ge 2$ take $H = x_1 x_2$ and $g = (-\log r)^{1/2}$ with $r = |x|$. By the formulas in the proof of @prop:esc-counterexample $|g''| + \frac1r |g'| \le C r^{-2} s^{-1/2}$ with $s = -\log r$. So $\Delta(Hg)$ goes to $0$ at $0$. In $\partial_{12}(Hg)$ the term $g$ is unbounded, and all others contain $g'$ or $g''$ and are at most $C s^{-1/2}$.
:::

::: solution exr:esc-no-solution
Let $v$ be such a function, with $\rho \le \frac14$. Then $\int v \, \Delta \varphi \, dx = -\int f \varphi \, dx$ for all $\varphi \in C_c^\infty(B_\rho)$. By @prop:esc-counterexample the same holds for $u$. So $\int (u - v) \, \Delta \varphi \, dx = 0$, and by Weyl's lemma (@thm:plp-weyl), $u - v$ is harmonic in $B_\rho$. Then $\partial_{12} u = \partial_{12} v + \partial_{12}(u - v)$ is bounded near $0$. This is false.
:::

::: solution exr:esc-interpolation-line
1. Let $x \in I$, and let $[p, p + \delta] \subset \bar I$ contain $x$. By the mean value theorem there is $\xi$ in it with $|u'(\xi)| = \frac1\delta |u(p + \delta) - u(p)| \le \frac2\delta M_0$. Then $|u'(x)| \le |u'(\xi)| + \delta M_2$. In the same way there is $\xi$ with $|u''(\xi)| \le \frac2\delta M_1$, and $|u''(x) - u''(\xi)| \le \delta^\gamma [u'']_\gamma$.
2. Use the first inequality with $\frac\delta4$ in place of $\delta$: $M_1 \le \frac8\delta M_0 + \frac\delta4 M_2$. Then the second gives $M_2 \le \frac{16}{\delta^2} M_0 + \frac12 M_2 + \delta^\gamma [u'']_\gamma$. Move $\frac12 M_2$ to the left.
:::

::: solution exr:esc-liouville
The scaled function $v(y) = u(Ry)$ satisfies the same equation, since $A$ is constant and there are no lower terms. So @thm:esc-interior holds for $v$ with a constant that does not depend on $R$, and this is @eq:esc-interior-scaled with $f = 0$. Use it with an exponent $\gamma \in (\beta, 1)$:
$$ [D^2 u]_{\gamma; B_{R/2}} \le C R^{-2-\gamma} \sup_{B_R} |u| \le C K R^{-2-\gamma} (1 + R)^{2 + \beta} \to 0 \qquad (R \to \infty) . $$
So $[D^2 u]_\gamma = 0$ on $\mathbb{R}^n$. The second derivatives are constant, and $u$ is a polynomial of degree at most $2$.
:::

::: solution exr:esc-harmonic-decay
1. $\Delta(v^2) = 2 |\nabla v|^2 \ge 0$. The means of a subharmonic function over spheres around $0$ increase with the radius, and so do the means over balls.
2. $s'(r) = \int 2 w \, \partial_r w \, d\theta = 2 r^{1-n} \int_{\partial B_r} w \, \partial_r w \, dS = 2 r^{1-n} \int_{B_r} |\nabla v|^2 \, dx$, because $\operatorname{div}(w \nabla w) = |\nabla v|^2$. Each $\partial_i v$ is harmonic. So by part 1 $q(r) = r^{-n} \int_{B_r} |\nabla v|^2 \, dx$ is increasing, and $s'(r) = 2 r q(r)$. Since $s(0) = 0$, $\frac{s(r)}{r^2} = 2 \int_0^1 \tau \, q(\tau r) \, d\tau$ is increasing.
3. By the mean value property $v(0)$ is the mean of $v$ over $B_r$. So
$$ J(v, B_r) = \int_0^r \rho^{n-1} s(\rho) \, d\rho = r^{n+2} \int_0^1 \tau^{n+1} \, \frac{s(\tau r)}{(\tau r)^2} \, d\tau , $$
and the last integral is increasing in $r$. It is constant only if $q$ is constant. Then all means of $|\nabla v|^2$ over $B_r$ are equal, so $\Delta |\nabla v|^2 = 2 |D^2 v|^2$ is $0$, and $v$ is a polynomial of degree at most $1$.
:::

::: solution exr:esc-uniqueness-needed
1. The functions $t u_1$ have the data $f = 0$ and $G = 0$, but their norms are not bounded.
2. By @eq:esc-global it is enough to show $\sup |u| \le C ( \lVert f \rVert + \lVert G \rVert )$. If this is false, there are $u_j$ with $\sup |u_j| = 1$ and data $f_j$, $G_j$ whose norms go to $0$. By @eq:esc-global $u_j$ is bounded in $C^{2,\gamma}(\bar U)$. By @prop:esc-compact a subsequence converges in $C^2(\bar U)$ to a function $u$ with $Lu = 0$, $u = 0$ on $\partial U$ and $\sup |u| = 1$. By @thm:esc-global $u \in C^{2,\gamma}(\bar U)$. This is a contradiction.
:::

::: solution exr:esc-dini
1. By @thm:edq-interior $u$ is in $H^2$ on compact subsets. The function $w = \partial_k u$ satisfies $-\Delta w = -\operatorname{div}(-f e_k)$ in the weak sense. Since $J(f e_k, B_R) \le \omega_n R^n \omega(R)^2$, @lem:esc-comparison gives the claim after a sum over $k$.
2. Put $r = \theta R$, and divide by $|B_r|$. Then $h_1^2 \le C_1 \theta^2 h_0^2 + C \theta^{-n} \omega(R)^2$. Take $\theta \le \frac12$ with $C_1 \theta^2 \le \frac14$. The same holds for each $k$. Summation gives $\sum_{k \ge m} h_k \le 2 h_m + C \sum_{k \ge m} \omega(\theta^k R)$. The sum on the right is a sum for the integral: $\omega(\theta^k R) \log \frac1\theta \le \int_{\theta^k R}^{\theta^{k-1} R} \frac{\omega(r)}{r} \, dr$. So it converges.
3. Let $K$ be compact in $B_1$, and choose one $R$ for all $x_0 \in K$. Let $m_k(x_0)$ be the mean. As in the proof of @thm:esc-campanato, $|m_{k+1} - m_k| \le \theta^{-n/2} h_k$. The numbers $h_0$ are bounded on $K$. By the recursion $h_m \le 2^{-m} h_0 + C \sum_{j < m} 2^{j - m} \omega(\theta^j R)$, and this goes to $0$ uniformly. So by part 2 the tails $\sum_{k \ge m} h_k$ go to $0$ uniformly on $K$. Each $m_k$ is continuous in $x_0$, so the limit is continuous. By Lebesgue's theorem it is $D^2 u$ almost everywhere. So the weak derivatives of second order of $u$ are continuous. By mollification $u \in C^2$.
:::

::: solution exr:esc-fredholm
By @thm:esc-solvability $L + \sigma$ is a bijection from $X = \{ u \in C^{2,\gamma}(\bar U) : u = 0 \text{ on } \partial U \}$ to $Y$, and $S \colon Y \to X$ is bounded.

*$S$ is compact on $Y$.* Let $f_j$ be bounded in $Y$. Then $S f_j$ is bounded in $C^{2,\gamma}(\bar U)$, and a subsequence converges in $C^2(\bar U)$. So it converges in $W^{1,p}(U)$ for each $p$. For $1 - \frac np \ge \gamma$ it converges in $C^{0,\gamma}(\bar U)$ by @thm:esm-embedding.

*The equation.* For $u \in X$, $Lu = f$ means $(L + \sigma) u = f + \sigma u$, that is, $u - \sigma S u = S f$. Conversely each $u \in Y$ with this equation is in $X$, because $S$ has values in $X$. So the solutions of the homogeneous problem are the kernel of $I - \sigma S$ on $Y$, and by @thm:fred-alternative its dimension is finite.

*The alternative.* If the kernel is $\{0\}$, then $I - \sigma S$ is onto. So $Lu = f$ has exactly one solution in $X$ for each $f \in Y$. For boundary values $G$ solve $L v = f - LG$ with $v \in X$, and put $u = v + G$. If the kernel is not $\{0\}$, then uniqueness fails for all data. So exactly one of the two cases holds.
:::

::: solution exr:esc-strong
Fix $x_0 \in B_{3/4}$, and let $g = f + \sum_{i,j} (a_{ij} - a_{ij}(x_0)) \, \partial_{ij} u$. As in the proof of @thm:esc-interior, $w = \partial_k u \in H^1(B_1)$ satisfies $-\operatorname{div}(A_0 \nabla w) = -\operatorname{div}(-g e_k)$. The two integrations by parts are allowed for $u \in H^2$, by approximation. On balls around $x_0$
$$ J(g e_k, B_R) \le C R^{n + 2\gamma} [f]_\gamma^2 + C R^{2\gamma} \int_{B_R} |D^2 u|^2 \, dx . $$
This is @eq:esc-frozen-error with $D^2 u$ in place of $\nabla u$. Let $\varphi(r) = \int_{B_r} |D^2 u|^2 \, dx$ and $\psi(r) = J(D^2 u, B_r)$, and let $K = \lVert D^2 u \rVert_{L^2(B_1)} + \lVert f \rVert_{C^{0,\gamma}}$. Sum the two inequalities of @lem:esc-comparison over $k$. Steps 1, 2 and 3 of the proof of @thm:esc-divergence now apply word for word. They give $\varphi(r) \le C K^2 r^{n - 2\delta}$, then that $D^2 u$ is bounded and continuous in $B_{3/4}$, and then $\psi(r) \le C K^2 r^{n + 2\gamma}$ for $x_0 \in B_{1/2}$. So $D^2 u$ is Hölder continuous with the exponent $\gamma$ on $\bar B_{1/2}$.
:::

::: solution exr:esc-neumann
1. For $\varphi \in C_c^\infty(B_R)$ let $\varphi^*(x) = \varphi(x', x_n) + \varphi(x', -x_n)$. It vanishes near the round part, so it is allowed, and $\int_{B_R} \nabla v \cdot \nabla \varphi \, dx = \int_{B_R^+} \nabla v \cdot \nabla \varphi^* \, dx = 0$. The even extension is in $H^1(B_R)$, so it is harmonic by @thm:plp-weyl.
2. Now $\partial_i v$ is even for $i < n$, and $\partial_n v$ is odd. So $J(\partial_i v, B_r^+) = \frac12 J(\partial_i v, B_r)$, and $\int_{B_r^+} |\partial_n v|^2 \, dx = \frac12 J(\partial_n v, B_r)$. Use @lem:esc-decay for $\nabla v$.
3. Let $k < n$ and $w = \partial_k u$. For $\varphi$ that vanishes near the round part, but not on the flat side, integrate by parts in the direction $e_k$, which is parallel to the flat side. This gives $\int \nabla w \cdot \nabla \varphi \, dx = -\int f \, \partial_k \varphi \, dx$, because $\partial_n u = 0$ on the flat side. So $w$ satisfies the weak Neumann condition with the field $F = -f e_k$. In the comparison take $z$ in the space of the functions in $H^1(B_R^+)$ with trace $0$ on the round part. Since $k < n$, a constant multiple of $e_k$ can still be subtracted from $F$. Poincaré's inequality holds in this space: extend $z$ by reflection to a function of $H_0^1(B_R)$. With $J'$ in place of $J_n$ the rest is the same. Balls away from the flat side need no change, and $\partial_{nn} u = -f - \sum_{k<n} \partial_{kk} u$.
:::

::: solution exr:esc-potential
1. $\nabla \Phi(x) = -\frac{1}{n \omega_n} |x|^{-n} x$, so $K(x) = -\frac{1}{n \omega_n} |x|^{-n} \big( \delta_{ij} - n \frac{x_i x_j}{|x|^2} \big)$. The mean of $\frac{x_i x_j}{|x|^2}$ over a sphere is $\frac{\delta_{ij}}{n}$.
2. $\partial_{ij} u(x) = \int \partial_i \Phi(x - y) \, \partial_j f(y) \, dy$. Integrate by parts outside $B_\varepsilon(x)$. This gives $\int_{|x - y| > \varepsilon} K(x - y) f(y) \, dy$ and an integral over the sphere. The latter goes to $f(x)$ times $\int_{\partial B_1} \partial_i \Phi \, \nu_j \, dS = -\frac{\delta_{ij}}{n}$. By part 1 we may replace $f(y)$ by $f(y) - f(x)$ in each ball $B_R(x)$ with a large $R$, and then $\varepsilon \to 0$ is allowed because $|K(x - y)| \, |f(y) - f(x)| \le C |x - y|^{1-n}$.
3. Let $\rho = |x - x'|$ and $H = [f]_\gamma$. The last term changes by at most $H \rho^\gamma$. In both integrals the part over $B_{2\rho}(x)$ is at most $C H \int_0^{3\rho} s^{-n + \gamma} s^{n-1} \, ds = C H \rho^\gamma$; here $\gamma > 0$ is needed. In the integral at $x'$ replace $B_R(x')$ by $B_R(x)$. The error goes to $0$ as $R \to \infty$, because $|K| \le C R^{-n}$ on the difference of the balls, whose measure is at most $C \rho R^{n-1}$. The difference of the parts outside $B_{2\rho}(x)$ is
$$ \int_{2\rho < |x - y| < R} \big( K(x - y) - K(x' - y) \big) \big( f(y) - f(x') \big) \, dy + \big( f(x') - f(x) \big) \int_{2\rho < |x - y| < R} K(x - y) \, dy . $$
The last integral is $0$. In the first one the bracket with $K$ is at most $C \rho |x - y|^{-n-1}$, and $|f(y) - f(x')| \le C H |x - y|^\gamma$. So it is at most $C H \rho \int_{2\rho}^\infty s^{\gamma - 2} \, ds = C H \rho^\gamma$; here $\gamma < 1$ is needed.
:::

::: solution exr:esc-kellogg
1. Let $z = |z| e^{i\theta}$. By Poisson's formula $u(z) = \frac{1}{2\pi} \int P(z, t) \, g(\theta + t) \, dt$ with $P = \frac{1 - |z|^2}{|e^{i(\theta + t)} - z|^2}$. The gradient of $P$ in $z$, with $\theta$ fixed, is at most $C (d + |t|)^{-2}$ for $|t| \le \pi$. The integral of $P$ over $t$ does not depend on $z$, so we may subtract $g(\theta)$:
$$ |\nabla u(z)| \le C [g]_\gamma \int_{-\pi}^\pi \frac{|t|^\gamma}{(d + |t|)^2} \, dt \le C [g]_\gamma \, d^{\gamma - 1} . $$
By the Cauchy-Riemann equations $|F'| = |\nabla u|$.
2. Let $\rho = |z - z'|$. If $\rho \ge \frac14$, compare both points with $0$. If $\rho < \frac14$, move both points by $\rho$ toward $0$, or to $0$ if they are closer. On such a path the integral of $|F'|$ is at most $C [g]_\gamma \int_0^\rho t^{\gamma - 1} \, dt = C [g]_\gamma \rho^\gamma$. The new points have the distance $d \ge \rho$ from the circle and at most $3\rho$ from each other. On the segment between them $|F'| \le C [g]_\gamma \rho^{\gamma - 1}$.
3. The function $\partial_\theta^2 u$ is harmonic with the boundary values $g''$. It is the real part of $F_2 = -z (z F')'$, because $\partial_\theta F = i z F'$. By part 2 $F_2$ is Hölder continuous with the exponent $\gamma$ up to the circle. So $(zF')' = -\frac{F_2}{z}$ has this property for $|z| \ge \frac12$. Then $zF'$ is Lipschitz there, and so $F'' = \frac1z \big( (zF')' - F' \big)$ is Hölder continuous. The second derivatives of $u$ are $\pm \operatorname{Re} F''$ and $-\operatorname{Im} F''$.
:::

::: solution exr:esc-gradient-exponent
1. The equation is $\frac1r (r A g')' = \frac{A g}{r^2}$. Let $m_j = 1 + \frac j2$. The coefficients of $r^{j/2 - 1}$ give $m_j ( m_j \alpha_j + m_{j-1} \alpha_{j-1} ) = \alpha_j + \alpha_{j-1}$, so
$$ \alpha_j = \frac{1 - m_j m_{j-1}}{m_j^2 - 1} \, \alpha_{j-1} , \qquad \alpha_1 = -\frac25 , \quad \alpha_2 = \frac{4}{15} . $$
So $\partial_1 u = g' \cos^2 \theta + \frac gr \sin^2 \theta = 1 - \frac25 r^{1/2} \big( 1 + \frac12 \cos^2 \theta \big) + \dots$. The gradient has the exponent $\frac12$ of the coefficient, as in @thm:esc-divergence, and no larger one.
2. With $60$ terms of the series:

| $k$ | $2$ | $4$ | $6$ | $8$ | $10$ | $12$ |
| --- | --- | --- | --- | --- | --- | --- |
| exponent | $0.324$ | $0.398$ | $0.445$ | $0.471$ | $0.485$ | $0.493$ |

The limit is $\frac12$, but the convergence is slow. The next term of the series is smaller only by the factor $r^{1/2}$. So the error at the scale $2^{-k}$ is about $2^{-k/2}$ times a constant, and for $k = 4$ it is $0.1$. From $k$ to $k + 2$ the error is divided by almost $2$. This shows the limit better than one value.
:::

::: solution exr:esc-lean-scales
Let $C = y_0 + \frac{B}{\sigma - \theta}$. Then $\theta C + B \le \sigma C$, and the claim follows by induction.

```lean
import Mathlib

theorem scales_decay {y : ℕ → ℝ} {θ σ B : ℝ} (hθ : 0 ≤ θ) (hσ : θ < σ)
    (hB : 0 ≤ B) (h₀ : 0 ≤ y 0) (h : ∀ k, y (k + 1) ≤ θ * y k + B * σ ^ k) (k : ℕ) :
    y k ≤ (y 0 + B / (σ - θ)) * σ ^ k := by
  have hd : 0 < σ - θ := sub_pos.mpr hσ
  have hs : 0 < σ := hθ.trans_lt hσ
  have hq : 0 ≤ B / (σ - θ) := div_nonneg hB hd.le
  have hC : θ * (y 0 + B / (σ - θ)) + B ≤ (y 0 + B / (σ - θ)) * σ := by
    have e : B / (σ - θ) * (σ - θ) = B := div_mul_cancel₀ B hd.ne'
    nlinarith [mul_nonneg h₀ hd.le]
  induction k with
  | zero => simpa using hq
  | succ k ih =>
    calc y (k + 1) ≤ θ * y k + B * σ ^ k := h k
      _ ≤ θ * ((y 0 + B / (σ - θ)) * σ ^ k) + B * σ ^ k := by gcongr
      _ = (θ * (y 0 + B / (σ - θ)) + B) * σ ^ k := by ring
      _ ≤ (y 0 + B / (σ - θ)) * σ * σ ^ k := by gcongr
      _ = (y 0 + B / (σ - θ)) * σ ^ (k + 1) := by ring
```
:::
