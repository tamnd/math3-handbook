---
title: Solutions
---

## Check yourself

::: answer chk:ewk-opening
1. The resistance is $\frac58 + \frac12 = \frac98$, so $q = \frac89$.
2. $u = 1 - x$. Its flux is $1$ in the first layer and $4$ in the second. So heat would have to appear at the joint out of nothing.
3. $A u'$ is constant, so $u(x) = 1 - q \int_0^x \frac{dt}{A(t)}$ with $q = \big( \int_0^1 \frac{dt}{A(t)} \big)^{-1}$.
:::

::: answer chk:ewk-definition
1. $A\xi \cdot \xi = |\xi|^2$, because the antisymmetric part gives $0$. So $a_0 = 1$. From $|A\xi|^2 = 10 |\xi|^2$ we get $a_1 = \sqrt{10}$.
2. No. There is no $a_0 > 0$ with $|x| \ge a_0$ near $0$.
3. Yes, since $\nabla u = 0$. For bounded $U$ only the constant $0$ is in $H_0^1(U)$ (@exr:esb-one), so no other constant solves the Dirichlet problem.
4. The divergence theorem in $U_i$ gives an integral over all of $\partial U_i$. The part on $\partial U$ is $0$, because $\varphi$ is.
:::

::: answer chk:ewk-dual
1. $v(0) = \int_{-1}^0 v' \, dx$, so $F = \mathbf{1}_{(-1, 0)}$. The solution is $u = \frac{1 - |x|}{2}$.
2. For $a < 1$. Functions in $H_0^1(-1, 1)$ are bounded by $C \lVert v \rVert_{H^1}$, and $|x|^{-a}$ is integrable. For $a \ge 1$ the integral diverges for $v = 1 - |x|$.
3. The functional $-\Delta u$ takes the value $\int_U \nabla u \cdot \nabla u \, dx$ at $u$. Use the definition of its norm.
:::

::: answer chk:ewk-existence
1. $\beta = \frac92$. But $\int_0^1 u' u \, dx = 0$ for $u \in H_0^1(0, 1)$, so $a(u, u) = \lVert u' \rVert^2$, and no shift is needed.
2. Let $u_R(x) = \varphi(\frac xR)$ for a test function $\varphi \ne 0$. Then $\lVert \Delta u_R \rVert_{H^{-1}} \le \lVert \nabla u_R \rVert = \frac1R R^{n/2} \lVert \nabla \varphi \rVert$, but $\lVert u_R \rVert = R^{n/2} \lVert \varphi \rVert$. Let $R \to \infty$.
3. Test the equation of $w = u_1 - u_2$ with $w$: $a_0 \lVert \nabla w \rVert^2 \le \lVert f_1 - f_2 \rVert \lVert w \rVert \le \lVert f_1 - f_2 \rVert \, \frac d\pi \lVert \nabla w \rVert$. So $\lVert \nabla w \rVert \le \frac{d}{\pi a_0} \lVert f_1 - f_2 \rVert$.
:::

::: answer chk:ewk-fredholm
1. The solutions of the equation with the right side $0$ are the multiples of $\sin 2\pi x$. They are orthogonal to $\sin m\pi x$ for $m \ne 2$. So for all $m \ne 2$.
2. Yes, because $\dim N^* = \dim N$.
3. For the compact inclusion of $H_0^1(U)$ in $L^2(U)$.
4. If $u \in N$, then $0 = a(u, u) = \lVert u' \rVert^2$, so $u = 0$. Use the first claim of @thm:ewk-fredholm.
:::

::: answer chk:ewk-conditions
1. $f |B_R| + |\partial B_R| = 0$ gives $f = -\frac nR$. The solutions are $u = \frac{|x|^2}{2R} + t$.
2. $u = \frac{x(1 - x)}{2} + \frac{1}{2\kappa}$. For $\kappa \to \infty$ it tends to the solution of the Dirichlet problem. For $\kappa \to 0$ it grows without bound, since the Neumann problem has no solution for $f = 1$.
3. The integral of $f$ over each of the balls must be $0$.
:::

::: answer chk:ewk-energy
1. $\ell(u) = a(u, u)$, so $J(u) = -\frac12 a(u, u) \le 0$.
2. The proof gives $a_0 \lVert \nabla (u_k - u) \rVert \le \lVert (A - A_k) \nabla u \rVert = \delta_k \lVert \nabla u \rVert$.
3. By the Cauchy-Schwarz inequality $1 = \big( \int_0^1 A^{1/2} A^{-1/2} \, dy \big)^2 \le \int_0^1 A \, dy \cdot \frac{1}{A_h}$. Equality holds only if $A$ is constant almost everywhere.
:::

::: answer chk:ewk-plate
1. $|D^2 u|^2 = 8$ and $\Delta u = 0$, so the integrals are $8\pi$ and $0$. The function $u$ is not in $H_0^2$ of the disc.
2. $24 u'' = 2 - 12x + 12x^2$ is $0$ for $x = \frac12 \pm \frac{\sqrt3}{6}$, that is at $0.211$ and $0.789$.
3. Yes. For $n = 2$ the functions in $H_0^2(U)$ are continuous with $\sup |v| \le C \lVert v \rVert_{H^2(U)}$ (@thm:esm-embedding). So a plate can carry a load at one point.
:::

::: answer chk:ewk-fem
1. Let $e = u - u_V$. For the basis function $\varphi_i$ we get $0 = \int_0^1 e' \varphi_i' \, dx = \frac{e(p_i) - e(p_{i-1})}{p_i - p_{i-1}} - \frac{e(p_{i+1}) - e(p_i)}{p_{i+1} - p_i}$. So the linear interpolation of $e$ has the same slope on all intervals. It is $0$ at both ends, so it is $0$.
2. $4$ on the diagonal, $-1$ for the four neighbors in the directions of the axes, and $0$ for the two neighbors along the diagonal of the squares.
3. $D(u - u_\mathcal{T}, u_\mathcal{T}) = 0$, so $\lVert \nabla u \rVert^2 = \lVert \nabla u_\mathcal{T} \rVert^2 + \lVert \nabla (u - u_\mathcal{T}) \rVert^2$.
:::

## Exercises

::: solution exr:ewk-form
$a(u, v) = \int_{B_1} \big( \nabla u \cdot \nabla v + (x \cdot \nabla u) v + 2uv \big) \, dx$, and $a(u, v) = \int_{B_1} fv \, dx$ for all $v \in H_0^1(B_1)$. For test functions $\int (x \cdot \nabla u) u \, dx = \frac12 \int x \cdot \nabla (u^2) \, dx = -\frac n2 \int u^2 \, dx$, and by density this holds in $H_0^1(B_1)$. So $a(u, u) = \lVert \nabla u \rVert^2 + (2 - \frac n2) \lVert u \rVert^2$. For $n \le 4$ this is at least $\lVert \nabla u \rVert^2$. Use @eq:ewk-poincare.
:::

::: solution exr:ewk-matrix
The eigenvalues are $3$ for $(1, 1)$ and $1$ for $(1, -1)$. $A$ is symmetric, so $a_0 = 1$ and $a_1 = 3$. The ellipse has the half axes $\frac{1}{\sqrt3}$ along $(1, 1)$ and $1$ along $(1, -1)$. The flux is largest, three times the slope, if $\nabla u$ is parallel to $(1, 1)$.
:::

::: solution exr:ewk-three-layers
The resistances are $0.2$, $5$ and $0.2$, together $5.4$. So $q = \frac{20}{5.4} = 3.70$ W/m². The temperature falls by $0.74$ in each layer of brick. The joints have $19.26$ and $0.74$ degrees. A wall of only brick needs the width $5.4 \cdot 0.5 = 2.7$ m.
:::

::: solution exr:ewk-neumann-line
The condition is $\frac13 + k + 1 = 0$, so $k = -\frac43$. Then $u' = \frac{4x - x^3}{3}$, which is $1$ at $x = 1$, and $u = \frac{2x^2}{3} - \frac{x^4}{12} + t$ with any constant $t$.
:::

::: solution exr:ewk-classical
For $v \in C_c^\infty(U)$ integration by parts gives $\int_U A \nabla u \cdot \nabla v \, dx = -\int_U \operatorname{div}(A \nabla u) \, v \, dx$. So $\int_U (Lu - f) \, v \, dx = 0$ for all $v$. By @prop:lcvx-function-determined $Lu - f = 0$ almost everywhere. This function is continuous, so it is $0$ everywhere.
:::

::: solution exr:ewk-drift
For $u \in C_c^\infty(U)$ we have $\int_U (b \cdot \nabla u) \, u \, dx = \frac12 \int_U b \cdot \nabla(u^2) \, dx = -\frac12 \int_U (\operatorname{div} b) \, u^2 \, dx$. Both sides are continuous in $H^1(U)$, so this holds for $u \in H_0^1(U)$. Hence
$$ a(u, u) \ge a_0 \lVert \nabla u \rVert^2 + \int_U \big( c - \tfrac12 \operatorname{div} b \big) u^2 \, dx \ge a_0 \lVert \nabla u \rVert^2 . $$
With @eq:ewk-poincare the form is coercive, and @thm:hilb-lax-milgram applies. A flow with $\operatorname{div} b = 0$ keeps volumes. It carries the heat to other places, but it does not change the integral of $u^2$.
:::

::: solution exr:ewk-dual
*Part 1.* For bounded $U$ the inner product $D$ gives a norm on $H_0^1(U)$ that is equivalent to the norm of $H^1(U)$, by @eq:ewk-poincare. So $H_0^1(U)$ with $D$ is a Hilbert space, and $\ell$ is bounded on it. By @thm:hilb-riesz-frechet there is a $w$ with $\ell(v) = D(w, v)$ for all $v$. Take $F = \nabla w$.

*Part 2.* The equation $\ell(v) = D(w, v)$ says that $-\Delta w = \ell$. For any other $F$ we have $\lVert \nabla w \rVert^2 = \ell(w) = \int_U F \cdot \nabla w \, dx \le \lVert F \rVert \, \lVert \nabla w \rVert$. So $\lVert \nabla w \rVert \le \lVert F \rVert$.
:::

::: solution exr:ewk-disc
Both functions are harmonic. On the circle continuity gives $\gamma = 1 + \beta$. The radial derivatives are $\gamma \cos \theta$ inside and $(1 - \beta) \cos \theta$ outside, so $k\gamma = 1 - \beta$. Hence
$$ \gamma = \frac{2}{1 + k} , \qquad \beta = \frac{1 - k}{1 + k} . $$
By @prop:ewk-transmission $u$ is a weak solution in each ball $B_R$ with $R > 1$. The flux in the disc is $k\gamma = \frac{2k}{1 + k}$ times the flux far away. For $k \to \infty$ the factor tends to $2$. The disc then has the constant temperature $0$, and the lines of the flux meet it at right angles.
:::

::: solution exr:ewk-compact-solution
Let $w_k = u_k - u$. Weakly convergent sequences are bounded, so $\lVert w_k \rVert_{H^1(U)} \le C \lVert f_k - f \rVert \le C'$ by the last claim of @thm:ewk-fredholm. Each subsequence has a further subsequence that converges weakly in $H_0^1(U)$ and in the norm of $L^2(U)$ to some $w$. For $v \in H_0^1(U)$ we have $a(w_k, v) = \int_U (f_k - f) v \, dx \to 0$, so $a(w, v) = 0$ and $w = 0$. Hence $w_k \to 0$ in $L^2(U)$ for the whole sequence. By @lem:ewk-energy
$$ \frac{a_0}{2} \lVert \nabla w_k \rVert^2 \le \int_U (f_k - f) \, w_k \, dx + \beta \lVert w_k \rVert^2 \to 0 . $$
:::

::: solution exr:ewk-mixed
*Part 1.* If there is no such $C$, there are $v_j \in V$ with $\lVert v_j \rVert = 1$ and $\lVert \nabla v_j \rVert \to 0$. By @thm:esm-rellich-kondrachov a subsequence converges in $L^2(U)$. Since $\nabla v_j \to 0$, it converges in $H^1(U)$ to a function $v$ with $\nabla v = 0$ and $\lVert v \rVert = 1$. $U$ is connected, so $v$ is a constant $t \ne 0$. The trace is continuous, so $t = Tv = 0$ almost everywhere on $\Gamma_0$. This is a contradiction.

*Part 2.* $V$ is a closed subspace of $H^1(U)$, because $T$ is continuous. The form is coercive on $V$ by part 1, and the right side is a bounded functional by @thm:esb-trace. Use @thm:hilb-lax-milgram. A smooth solution satisfies $u = 0$ on $\Gamma_0$ and $A \nabla u \cdot \nu = h$ on the rest of $\partial U$.
:::

::: solution exr:ewk-robin
*Part 1.* It is enough to show that $\lVert u \rVert^2 \le C \big( \lVert \nabla u \rVert^2 + \int_{\partial U} \kappa u^2 \, dS \big)$ for $u \in H^1(U)$. Otherwise there are $v_j$ with $\lVert v_j \rVert = 1$ for which the bracket tends to $0$. As in @exr:ewk-mixed a subsequence converges in $H^1(U)$ to a constant $t \ne 0$. Then $t^2 \int_{\partial U} \kappa \, dS = 0$, so $\kappa = 0$ almost everywhere, a contradiction.

*Part 2.* Let $a(u, v) = \int_U A \nabla u \cdot \nabla v \, dx$. By part 1 for the constant $1$ there is a $\gamma > 0$ with
$$ a(v, v) + \int_{\partial U} v^2 \, dS \ge \gamma \lVert v \rVert_{H^1(U)}^2 , \qquad v \in H^1(U) . $$
For $\kappa \ge 1$ the test function $u_\kappa$ gives $\gamma \lVert u_\kappa \rVert_{H^1(U)}^2 \le \lVert f \rVert \lVert u_\kappa \rVert$. So the $u_\kappa$ are bounded in $H^1(U)$, and $\kappa \int_{\partial U} u_\kappa^2 \, dS \le C$. Take any sequence $\kappa \to \infty$. A subsequence of $u_\kappa$ converges weakly to some $u$, and the traces converge weakly to $Tu$. But the traces tend to $0$, so $u \in H_0^1(U)$. For $v \in H_0^1(U)$ we have $a(u_\kappa, v) = \int_U fv \, dx$, and in the limit $a(u, v) = \int_U fv \, dx$. So $u$ solves the Dirichlet problem. Let $w = u_\kappa - u$. With $a(u_\kappa, u) = a(u, u) = \int_U fu \, dx$
$$ a(w, w) + \kappa \int_{\partial U} u_\kappa^2 \, dS = \int_U f u_\kappa \, dx - a(u, u_\kappa) \to \int_U fu \, dx - a(u, u) = 0 . $$
Both terms on the left are at least $0$, and $Tw = Tu_\kappa$. So $\gamma \lVert w \rVert_{H^1(U)}^2 \to 0$. The limit is the same for each sequence.
:::

::: solution exr:ewk-weak-coefficients
*Part 1.* The proof of @eq:ewk-average works for each bounded periodic function in place of $B$. For $\sin 2\pi y$ with the mean $0$ it gives $A_k \rightharpoonup 1$. Now use @prop:ewk-harmonic-mean with $\varepsilon = \frac1k$ and $A(y) = 1 + \frac12 \sin 2\pi y$. Here
$$ \frac{1}{A_h} = \int_0^1 \frac{dy}{1 + \frac12 \sin 2\pi y} = \frac{1}{\sqrt{1 - \frac14}} = \frac{2}{\sqrt3} . $$

*Part 2.* Let $u_k' \to u'$ in $L^2(0, 1)$. For each continuous $g$
$$ \int_0^1 A_k u_k' g \, dx = \int_0^1 A_k (u_k' - u') g \, dx + \int_0^1 A_k u' g \, dx \to \int_0^1 u' g \, dx . $$
But $A_k u_k' \to \frac{\sqrt3}{2} u'$ uniformly. So $u' = \frac{\sqrt3}{2} u'$, hence $u' = 0$, $u = 0$ and $f = 0$.
:::

::: solution exr:ewk-critical-potential
*Part 1.* Let $2^* = \frac{2n}{n - 2}$. Then $\frac2n + \frac{1}{2^*} + \frac{1}{2^*} = 1$. Hölder's inequality and @thm:esm-sobolev for the extensions by $0$ give $\int_U |cuv| \, dx \le \lVert c \rVert_{L^{n/2}} \lVert u \rVert_{L^{2^*}} \lVert v \rVert_{L^{2^*}} \le K^2 \lVert c \rVert_{L^{n/2}} \lVert \nabla u \rVert \lVert \nabla v \rVert$.

*Part 2.* Let $c_k = c$ where $|c| > k$, and $0$ elsewhere. By dominated convergence $\lVert c_k \rVert_{L^{n/2}} \to 0$. So
$$ \int_U |c| u^2 \, dx \le \int_U |c_k| u^2 \, dx + k \lVert u \rVert^2 \le K^2 \lVert c_k \rVert_{L^{n/2}} \lVert \nabla u \rVert^2 + k \lVert u \rVert^2 . $$
Choose $k$ such that $K^2 \lVert c_k \rVert_{L^{n/2}} \le \varepsilon$, and $C_\varepsilon = k$. For $\varepsilon = \frac{a_0}{2}$ we get @eq:ewk-energy with $\beta = C_\varepsilon$. The proof of @thm:ewk-fredholm uses only this estimate and the boundedness of the form, so it remains valid.

*Part 3.* $|x|^{-s} \in L^{n/2}(B_1)$ if and only if $\frac{sn}{2} < n$, that is $s < 2$.
:::

::: solution exr:ewk-poisson-ratio
*Part 1.* $V$ is a closed subspace of $H^2(U)$, and the form is bounded. For $u \in V$ and $v \in C_c^\infty(U)$ we have $\int_U \nabla u \cdot \nabla v \, dx = -\int_U v \, \Delta u \, dx$, and by density this holds for $v = u$. So $\lVert \nabla u \rVert^2 \le \lVert u \rVert \lVert \Delta u \rVert \le \frac d\pi \lVert \nabla u \rVert \lVert \Delta u \rVert$. Together with $|\Delta u| \le \sqrt2 \, |D^2 u|$ and @eq:ewk-poincare this bounds $\lVert u \rVert_{H^2(U)}$ by $C \lVert D^2 u \rVert$. The form at $(u, u)$ is at least $(1 - \sigma) \lVert D^2 u \rVert^2$. So it is coercive, and @thm:hilb-lax-milgram applies.

*Part 2.* Let $v \in V$ be smooth on $\bar U$. Integrate by parts twice. On the circle $v = 0$, so $\nabla v = v_r \nu$ there, and
$$ \int_U \big( \sigma \Delta u \Delta v + (1 - \sigma) D^2 u : D^2 v \big) \, dx = \int_U v \, \Delta^2 u \, dx + \int_{\partial U} \big( \sigma \Delta u + (1 - \sigma) u_{rr} \big) v_r \, dS . $$
Test functions give $\Delta^2 u = 1$. Then the integral over the circle is $0$ for all $v$. With $\Delta u = u_{rr} + u_r$ at $r = 1$ the condition is $u_{rr} + \sigma u_r = 0$. The radial solutions of $\Delta^2 u = 1$ that are smooth at $0$ are $\frac{r^4}{64} + \gamma r^2 + \delta$. The condition is $\frac{12}{64} + 2\gamma + \sigma (\frac{4}{64} + 2\gamma) = 0$, so $\gamma = -\frac{3 + \sigma}{32 (1 + \sigma)}$. With $u(1) = 0$
$$ u = \frac{1}{64} \Big( r^4 - \frac{2(3 + \sigma)}{1 + \sigma} \, r^2 + \frac{5 + \sigma}{1 + \sigma} \Big) . $$
So this is the solution, because by assumption the solution is smooth.

*Part 3.* The clamped plate has $u = \frac{(1 - r^2)^2}{64}$ with the value $\frac{1}{64}$ at the center. For $\sigma = 0.3$ the supported plate has $\frac{5.3}{1.3} \cdot \frac{1}{64}$ there, which is $4.08$ times as much.
:::

::: solution exr:ewk-lax-milgram
*Part 1.* The form is $\int_U uv \, dx + h \, a(u, v)$. By @lem:ewk-energy its value at $(u, u)$ is at least $(1 - h\beta) \lVert u \rVert^2 + \frac{h a_0}{2} \lVert \nabla u \rVert^2$, so it is coercive on $H_0^1(U)$. The solution $u$ satisfies $(1 - h\beta) \lVert u \rVert^2 \le \int_U f u \, dx \le \lVert f \rVert \lVert u \rVert$.

*Part 2.* Use part 1 $m$ times with $h = \frac tm$. The bound tends to $e^{\beta t} \lVert u_0 \rVert$.

*Part 3.* Here $\beta = 0$. From $(1 + hL) w_k = (1 + h\lambda_k) w_k$ we get $(1 + hL)^{-1} w_k = \frac{w_k}{1 + h\lambda_k}$. The operator is bounded, so $u_m = \sum_k (1 + \frac{t\lambda_k}{m})^{-m} (u_0, w_k) \, w_k$. By Parseval's equality it is enough to show for $r = \frac{t\lambda_k}{m} > 0$ that
$$ 0 \le (1 + r)^{-m} - e^{-rm} \le \frac4m . $$
Let $q = \frac{1}{1 + r}$ and $p = e^{-r}$. Then $p \le q$ and $q - p \le q - (1 - r) = \frac{r^2}{1 + r}$. So $q^m - p^m \le m (q - p) q^{m-1} \le m r^2 (1 + r)^{-m}$. For $m \ge 2$ we have $(1 + r)^m \ge \frac{m(m - 1)}{2} r^2$, and the bound is $\frac{2}{m - 1} \le \frac4m$. For $m = 1$ the difference is at most $1$.
:::

::: solution exr:ewk-garding
*Part 1.* With $\hat u(\xi) = \int u(x) e^{-2\pi i x \cdot \xi} \, dx$ Plancherel's theorem gives $\int \partial^\alpha u \, \partial^\gamma u \, dx = (2\pi)^{2m} \int \xi^{\alpha + \gamma} |\hat u|^2 \, d\xi$ for $|\alpha| = |\gamma| = m$. So $a(u, u) \ge (2\pi)^{2m} a_0 \int |\xi|^{2m} |\hat u|^2 \, d\xi$. Now $|\xi|^{2m} = \sum_{|\alpha| = m} \frac{m!}{\alpha!} \xi^{2\alpha} \ge \sum_{|\alpha| = m} \xi^{2\alpha}$, and this gives $a_0 |u|_m^2$.

*Part 2.* Let $K$ be the number of multi-indices of the order $m$. The coefficients are uniformly continuous. So there is an $r$ with $|a_{\alpha\gamma}(x) - a_{\alpha\gamma}(y)| \le \frac{a_0}{2K}$ for $|x - y| \le 2r$. Let $y$ be a point of the support of $u$, and replace the coefficients by their values at $y$. The change of $a(u, u)$ is at most $\frac{a_0}{2K} \big( \sum_\alpha \lVert \partial^\alpha u \rVert \big)^2 \le \frac{a_0}{2} |u|_m^2$. Use part 1.

*Part 3.* By Plancherel's theorem $\lVert u \rVert_{H^{m-1}}^2 = \int P |\hat u|^2 \, d\xi$ and $|u|_m^2 = \int Q |\hat u|^2 \, d\xi$, where $P$ is a polynomial of degree $2m - 2$ and $Q(\xi) \ge \sum_i \xi_i^{2m} \ge n^{1 - m} |\xi|^{2m}$. So $\frac PQ \to 0$ as $|\xi| \to \infty$, and $P \le \varepsilon Q + C_\varepsilon$.

*Part 4.* Cover $\bar U$ by finitely many balls of the radius $r$. A partition of unity, divided by the root of the sum of its squares near $\bar U$, gives the $\eta_j$. By Leibniz' rule $\eta_j \partial^\alpha u = \partial^\alpha (\eta_j u) - R_{j\alpha}$ with $\lVert R_{j\alpha} \rVert \le C \lVert u \rVert_{H^{m-1}}$. Let $S = \sum_j |\eta_j u|_m^2$. For each $\delta > 0$ this gives
$$ |u|_m^2 = \sum_{j, \alpha} \lVert \eta_j \partial^\alpha u \rVert^2 \le (1 + \delta) S + C_\delta \lVert u \rVert_{H^{m-1}}^2 . $$
In the same way, with part 2 for each $\eta_j u$,
$$ a(u, u) = \sum_{j, \alpha, \gamma} \int_U a_{\alpha\gamma} \, \eta_j \partial^\alpha u \; \eta_j \partial^\gamma u \, dx \ge \sum_j a(\eta_j u, \eta_j u) - \delta S - C_\delta \lVert u \rVert_{H^{m-1}}^2 \ge \Big( \frac{a_0}{2} - \delta \Big) S - C_\delta \lVert u \rVert_{H^{m-1}}^2 . $$
For small $\delta$ it follows that $a(u, u) \ge \frac{3 a_0}{8} |u|_m^2 - C \lVert u \rVert_{H^{m-1}}^2$. Now part 3 with a small $\varepsilon$ gives the claim for test functions. Both sides are continuous in $H^m(U)$.
:::

::: solution exr:ewk-fem-order
The function `Corner` in the package `examples/N11/fem` makes the mesh of the L-shaped domain. The quotients of the increments $\frac{E_{2m} - E_m}{E_{4m} - E_{2m}}$ are:

| $m$ | square | L-shaped domain |
| --- | --- | --- |
| $4$ | $3.61$ | $3.39$ |
| $8$ | $3.87$ | $3.35$ |
| $16$ | $3.96$ | $3.21$ |

We have $\lVert \nabla u \rVert^2 - E_m = \lVert \nabla (u - u_\mathcal{T}) \rVert^2$. If this is close to $\gamma h^2$, the quotient is close to $4$. In the square the quotient tends to $4$. In the L-shaped domain it falls. This suggests that the error is larger than of order $h$, and that $u$ is not in $H^2$: near the inner corner $u$ behaves like $r^{2/3}$, as Chapter 4 shows. Such a part has an error with the square of order $h^{4/3}$, so in the end the quotient tends to $2^{4/3} = 2.52$. On these meshes the smooth part still dominates.
:::

::: solution exr:ewk-lean-energy
The first statement is a square divided by a positive number. The second one uses the first with $s = G$, $t = Bm$ and $\varepsilon = a_0$.

```lean
import Mathlib

theorem weighted_mean {s t ε : ℝ} (hε : 0 < ε) :
    s * t ≤ ε / 2 * s ^ 2 + 1 / (2 * ε) * t ^ 2 := by
  have h : ε / 2 * s ^ 2 + 1 / (2 * ε) * t ^ 2 - s * t
      = (ε * s - t) ^ 2 / (2 * ε) := by
    field_simp
    ring
  have : 0 ≤ (ε * s - t) ^ 2 / (2 * ε) := by positivity
  linarith

theorem energy_estimate {a₀ B G m a : ℝ} (h₀ : 0 < a₀)
    (ha : a₀ * G ^ 2 - B * G * m ≤ a) :
    a₀ / 2 * G ^ 2 ≤ a + B ^ 2 / (2 * a₀) * m ^ 2 := by
  have h := weighted_mean (s := G) (t := B * m) h₀
  have e : 1 / (2 * a₀) * (B * m) ^ 2 = B ^ 2 / (2 * a₀) * m ^ 2 := by ring
  nlinarith [h, e, ha]
```
:::
