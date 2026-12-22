---
title: Solutions
---

## Answers to the checks

::: answer chk:edg-opening
1. $\alpha = \sqrt{a_1 / a_0} \ge 1$. This is no contradiction. The last sentence is about the matrix of the proof, which has its large value in the direction of the rays. The matrix in the question is another one, and its solution is smoother.
2. Meyers' theorem gives some $p > 2$, and this $p$ depends on $a_0$ and $a_1$. Here $|\nabla u|$ lies between two multiples of $r^{\alpha - 1}$, so $\nabla u \in L^p(B_1)$ exactly for $(1 - \alpha) p < 2$. The limit $\frac{2}{1 - \alpha}$ is larger than $2$. For $a_1 = 4a_0$ it is $4$.
3. $G''(p) = (1 + p^2)^{-3/2}$. The right inequality holds with $a_1 = 1$. The left one fails for every $a_0 > 0$, because $G''(p) \to 0$ for $|p| \to \infty$.
:::

::: answer chk:edg-bounded
1. Both sides are multiplied by $3$. For $u(2x)$ both sides stay the same: suprema and means do not change if the balls are scaled too.
2. One step goes from $L^2$ to the power $\frac{2n}{n - 2}$, or to any finite power for $n = 2$. It does not reach the supremum. We must repeat it, and for this we need Caccioppoli's inequality for new functions: $(u - k_j)_+$ here, or powers of $u$ in @sec:edg-harnack.
3. $m_2(u_+, B_R) \le \sqrt\varepsilon$, so $u \le C \sqrt\varepsilon$ in $B_{R/2}$. A small set of large values does not survive in the smaller ball. @lem:edg-oscillation uses this.
4. We need $f \in L^{q/2}$ for some $q > 3$. This means $\frac{sq}{2} < 3$ for some $q > 3$, and so $s < 2$.
:::

::: answer chk:edg-oscillation
1. $|P| = |Q| = 1 - \frac\varepsilon2$, so the left side is $(l - k)(1 - \frac\varepsilon2)^2$. The integral of $|u'|$ over $M$ is $l - k$. The two sides agree in the limit $\varepsilon \to 0$.
2. It is not in $W^{1,2}(B_R)$, so it does not satisfy the level inequalities. A jump has infinite energy.
3. $\omega(4^{-j}) \le 2^{-j} \omega(1)$, and $2^{-j} = (4^{-j})^{1/2}$. The exponent is $\frac12$.
4. In the choice of the sign. If $\{ w \le 0 \}$ is small, we use $-w$, which must be a subsolution too. The bound of $|u - m|$ at the start also uses both signs. A subsolution need not be continuous.
:::

::: answer chk:edg-harnack
1. Parts 2 and 3. In part 1 the factor $s - 1$ is $0$ for $s = p = 1$. The estimate for $p = 1$ is true, but it needs one more step.
2. The mean of $u$ over $B_{R/2}$ is at least $\frac12$. @eq:edg-weak-harnack with $p = 1$ gives $\inf_{B_{R/2}} u \ge \frac{1}{2C}$.
3. $u = 0$ in $B_R$. Use @eq:edg-harnack with $K = \bar B_r$ for each $r < R$.
4. $u$ is linear. The quotient is largest for $u = 1 + x$ and $u = 1 - x$, and there it is $\frac{3/2}{1/2} = 3$.
:::

::: answer chk:edg-boundary
1. Both are convex. Beyond the tangent line, or beyond the line of the side, there is half of each disc $B_r(x)$. So $\theta = \frac\pi2$ works for both, and all $r$.
2. At the center, where $B_r(0) \setminus U$ is one point. By @exr:esb-point-capacity functions in $H_0^1(U)$ do not feel this point. If $g(0) = 1$ and $g = 0$ on the sphere, then the solution is $u = 0$, and it does not take the value $1$ at $0$.
3. In the claim that $\eta w_j$ vanishes outside a compact subset of $U$. Without it $w$ could jump at $\partial U$, and then it would not be in $H^1(B_r)$.
4. The left side stays the same. The function $u(2x)$ solves an equation with $4 V(2x)$, so $\Lambda^{n/4}$ is multiplied by $4^{n/4} = 2^{n/2}$. The norm is multiplied by $2^{-n/2}$. The right side stays the same too.
:::

::: answer chk:edg-hilbert
1. At the start we know only $\nabla u \in L^2$. The function $\partial_k u$ may have no derivatives, and then @eq:edg-linearized has no meaning.
2. In the bound for the Hölder seminorm of $v_h$. It would not be uniform in $h$, and Arzelà and Ascoli would give no limit.
3. No. It is in $H^1(B_1)$, and all solutions are smooth by @thm:edg-smooth. But $|x|$ is not differentiable at $0$.
4. $\nabla u$ is Hölder continuous, $u \in H^2(V)$ for each $V \Subset U$, and $\partial_k u$ solves @eq:edg-linearized with a continuous matrix. The step to $C^{1,\gamma}$ for $\partial_k u$ needs that $D^2 G$ is Hölder continuous.
:::

::: answer chk:edg-green
1. $\sqrt{\det A} = 8$ and $(A^{-1} x \cdot x)^{-1/2} = \frac{2}{|x|}$. So $\Phi_A = \frac14 \Phi$, as one sees directly from $-4 \Delta \Phi_A = -\Delta \Phi$.
2. $G_A(x, y) \to 0$ if $x$ goes to a regular boundary point, and $|x - y|^{2 - n}$ does not go to $0$. The condition keeps $x$ away from the boundary.
3. $(E^{-2/3})' = \frac23 c$, so $E$ behaves as $t^{-3/2}$.
4. Yes. By @eq:edg-capacity the series of Wiener for $\operatorname{cap}_A$ converges if the one for $\operatorname{cap}$ converges, and Wiener's criterion holds for $A$ by [@littman1963].
:::

::: answer chk:edg-homogenization
1. $A(1 + \chi')$ is a constant $c$ for $e = 1$, so $\chi' = \frac cA - 1$. The mean of $\chi'$ is $0$, so $c = \big( \int_0^1 \frac{dy}{A} \big)^{-1}$, and $\bar A = c$.
2. The flux $\sigma_\varepsilon$ and $\nabla w_\varepsilon$, and in the second equation $\tau_\varepsilon$ and $\nabla u_\varepsilon$. The two products are the same function, and the difference of the equations does not contain it.
3. $\bar A = 10 \, I$. The harmonic mean is $\frac{200}{101} = 1.98$, and the arithmetic mean is $50.5$.
4. In general not. If it did, then $A(\frac x\varepsilon) \nabla u_\varepsilon$ would converge weakly to the arithmetic mean of $A$ times $\nabla u$. But the limit is $\bar A \nabla u$.
:::

::: answer chk:edg-computing
1. For small $s$ we have $\arctan s \approx s$, so $\alpha \approx \frac4\pi \sqrt{b/a}$. This is larger than $\sqrt{b/a}$ by the factor $1.27$. Both go to $0$.
2. The heat crosses the two half cells one after the other, and @ex:ewk-wall gives the harmonic mean. For layers it is exact. The arithmetic mean gives too much flux at each interface, and an error of the order $h$.
3. The centers of the cells in a ball do not reach its edge. In a small ball the missing part is larger in proportion. So the measured oscillation falls too fast.
4. The matrix $A = kI$ is symmetric, so $\bar A_{12} = \bar A_{21}$. This is the mean vertical flux for $e = e_1$. Add $k_{ij} (\chi_j - \chi_i)$ over all horizontal faces and multiply by $h$.
:::

## Solutions to the exercises

::: solution exr:edg-hundred
*Part 1.* $\alpha = \sqrt{1/100} = 0.1$. The inequality $|u| \le r^{0.1} \le \frac12$ holds for $r \le 2^{-10} = 0.00098$. So half of the whole difference lies in a disc of one thousandth of the size.

*Part 2.* $\frac4\pi \arctan \frac{1}{10} = 0.1269$.
:::

::: solution exr:edg-threshold
Here $K = C$ and $\beta = 1$, so the threshold is $\frac{1}{Cb}$. Put $y_k = \frac{1}{Cb} \, b^{-k} z_k$. Then $z_{k+1} = z_k^2$. At the threshold $z_0 = 1$ and $y_k = \frac{1}{Cb} \, b^{-k} \to 0$. For the double value $z_k = 2^{2^k}$, and $y_k \to \infty$.
:::

::: solution exr:edg-means
Across the layers the harmonic mean is $\frac{2}{1 + 1/9} = 1.8$, and along the layers the arithmetic mean is $5$. The checkerboard has $\sqrt9 = 3$ by @prop:edg-checkerboard. By @eq:edg-means each pattern has $1.8 \le \bar A e \cdot e \le 5$, and layers reach both ends.
:::

::: solution exr:edg-liouville-bounded
*Part 2.* Part 1 is the case $\beta = 0$. Fix $x$ and $y$, and use @eq:edg-holder with $m = 0$ in $B_R(0)$ for large $R$. The mean is at most $K (1 + R)^\beta$, so $|u(x) - u(y)| \le C K |x - y|^\gamma R^{-\gamma} (1 + R)^\beta \to 0$ for $R \to \infty$.

*Part 3.* Let $\beta \in (0, 1)$. The function $r^\beta \cos \theta$ of @prop:edg-sharp-exponent with $a_0 = \beta^2$ and $a_1 = 1$ is a solution on $\mathbb{R}^n$. It is not constant, and it is at most $|x|^\beta$.
:::

::: solution exr:edg-sequence-proof
The threshold says $K y_0^\beta \le b^{-1/\beta}$. The claim holds for $j = 0$. If it holds for $j$, then
$$ y_{j+1} \le K b^j \, b^{-j(1 + \beta)/\beta} \, y_0^{1+\beta} = b^{-j/\beta} \, K y_0^\beta \, y_0 \le b^{-(j+1)/\beta} y_0 . $$
If the recursion and the threshold hold with $=$, then both inequalities are equalities.
:::

::: solution exr:edg-positive-subsolution
*Part 1.* The function $\eta^2 u \ge 0$ is in $H_0^1(B_R)$. It gives $\int \eta^2 A \nabla u \cdot \nabla u \le -2 \int \eta u \, A \nabla u \cdot \nabla \eta$. So $a_0 \int \eta^2 |\nabla u|^2 \le 2 a_1 \int \eta |\nabla u| \, u |\nabla \eta|$, and the inequality of Cauchy and Schwarz gives the claim.

*Part 2.* Let $\rho^{2-n} = k$. For $\varphi \ge 0$ in $C_c^\infty(B_R)$ integration by parts outside $B_\rho$ gives $\int \nabla u_k \cdot \nabla \varphi = -(n - 2) \rho^{1-n} \int_{\partial B_\rho} \varphi \, dS \le 0$. So $u_k$ is a subsolution. Let $\eta = 1$ on $B_{R/2}$. The right side does not depend on $k$ for large $k$. The left side is at least
$$ \int_{B_{R/2} \setminus B_\rho} |\nabla |x|^{2-n}|^2 \, dx = (n - 2) \, n \omega_n \big( k - (R/2)^{2-n} \big) \to \infty . $$
:::

::: solution exr:edg-positive-part
*Part 1.* By @lem:esb-truncation the test function is in $H_0^1(U)$, and its gradient is $h_\varepsilon(u) \nabla \varphi + \frac{1}{\varepsilon} \varphi \, \mathbf{1}_{\{0 < u < \varepsilon\}} \nabla u$. The second part gives a term $\ge 0$. So $\int h_\varepsilon(u) \, A \nabla u \cdot \nabla \varphi \, dx \le 0$. For $\varepsilon \to 0$ we have $h_\varepsilon(u) \to \mathbf{1}_{\{u > 0\}}$, and dominated convergence gives $\int A \nabla u_+ \cdot \nabla \varphi \, dx \le 0$. If $v \ge 0$ is in $H_0^1(U)$ and $\varphi_j \to v$ with $\varphi_j \in C_c^\infty(U)$, then $(\varphi_j)_+ \to v$ in $H^1(U)$ by @prop:esb-zero-rules. After mollification these are test functions $\ge 0$, so the inequality holds for $v$ too.

*Part 2.* $|u| = u_+ + (-u)_+$, and both parts satisfy the inequality by part 1.

*Part 3.* $\min(u, v) = u - (u - v)_+$, and $u - v$ is a solution. So the minimum is a supersolution.
:::

::: solution exr:edg-harnack-line
The flux $c = a u'$ is constant. Let $c \ge 0$, otherwise reflect. Then $u$ is increasing. We have
$$ u(-\tfrac12) \ge \int_{-1}^{-1/2} \frac{c}{a} \, dx \ge \frac{c}{2 a_1} , \qquad u(\tfrac12) - u(-\tfrac12) = \int_{-1/2}^{1/2} \frac ca \, dx \le \frac{c}{a_0} \le \frac{2 a_1}{a_0} \, u(-\tfrac12) . $$
There is equality for $u(-1) = 0$, $a = a_1$ on $(-1, -\frac12)$ and $a = a_0$ on $(-\frac12, \frac12)$. So here the constant grows like the first power of $\frac{a_1}{a_0}$.
:::

::: solution exr:edg-layers
Let $k_h$ be the harmonic mean. For $e = e_1$ let $\chi$ depend only on $y_1$ with $\chi' = \frac{k_h}{k} - 1$. This has the mean $0$, so $\chi$ is periodic. The flux $k (e_1 + \nabla \chi) = k_h e_1$ is constant, and @eq:edg-cell holds. So $\bar A e_1 = k_h e_1$. For $j \ge 2$ let $\chi = 0$: the integral of $k(y_1) \, \partial_j \varphi$ over $Y$ is $0$, because $\varphi$ is periodic in $y_j$. So $\bar A e_j = \big( \int_0^1 k \, dt \big) e_j$.
:::

::: solution exr:edg-loglog
*Part 1.* With $r = |x|$ we have $u_r = -\frac{1}{rL}$ and
$$ f = -u_{rr} - \frac{n - 1}{r} u_r = \frac{n - 2}{r^2 L} + \frac{1}{r^2 L^2} . $$
Since $L \ge 1$, we have $0 \le f \le \frac{n - 1}{r^2 L}$. For $n \ge 3$ the substitution $s = L$ gives
$$ \int_{B_1} \frac{dx}{r^n L^{n/2}} = n \omega_n \int_1^\infty s^{-n/2} \, ds < \infty . $$
For $n = 2$ we have $f = \frac{1}{r^2 L^2}$, and $\int_{B_1} f \, dx = 2\pi$. For $s > \frac n2$ the integral of $r^{n - 1 - 2s} L^{-2s}$ over $(0, 1)$ is infinite.

*Part 2.* The energy is $n \omega_n \int_0^1 r^{n-3} L^{-2} \, dr < \infty$. The functions $(u - \varepsilon)_+$ vanish near $\partial B_1$ and tend to $u$ in $H^1(B_1)$, so $u \in H_0^1(B_1)$. Let $\varphi \in C_c^\infty(B_1)$. We integrate by parts outside $B_\varepsilon$. The integral over $\partial B_\varepsilon$ is at most $C \varepsilon^{n-1} \cdot \frac{1}{\varepsilon} \to 0$. So $\int \nabla u \cdot \nabla \varphi \, dx = \int f \varphi \, dx$. For $n \ge 3$ we have $\frac n2 \ge \frac{2n}{n+2}$, so $f \in H^{-1}(B_1)$ by @thm:esm-sobolev, and the equation holds for all $\varphi \in H_0^1(B_1)$.

*Part 3.* The condition $q > n$. The function $u$ is unbounded, but $f \in L^{q/2}(B_1)$ for $q = n$. For $q = n$ the exponent $\beta = \frac2n - \frac2q$ is $0$. Then $y_{j+1} \le C b^j y_j$, and this inequality does not force $y_j \to 0$.
:::

::: solution exr:edg-turn
*Part 1.* Let $\psi \in H_{\mathrm{per}}^1$ satisfy $\int_Y \nabla \psi \cdot \nabla \varphi = \int_Y J\sigma \cdot \nabla \varphi$ for all $\varphi \in H_{\mathrm{per}}^1$, and let $\rho = J\sigma - \nabla \psi$. Then $\int_Y \rho \cdot \nabla \varphi = 0$. Also $\int_Y \rho \cdot J \nabla \varphi = 0$: we have $\int_Y J\sigma \cdot J \nabla \varphi = \int_Y \sigma \cdot \nabla \varphi = 0$, and $\int_Y \nabla \psi \cdot J \nabla \varphi = 0$ because second derivatives commute. For smooth $\varphi$ the field $\nabla(\partial_1 \varphi) - J \nabla (\partial_2 \varphi)$ is $\Delta \varphi \, e_1$, so $\int_Y \rho_1 \Delta \varphi = 0$. With $\varphi = e^{2\pi i m \cdot y}$ we see that all Fourier coefficients of $\rho_1$ with $m \ne 0$ vanish. So $\rho_1$ is constant, and $\rho_2$ in the same way. The constant is the mean of $J\sigma$, which is $J \bar A e$.

*Part 2.* By part 1 the field $\frac1k (J \bar A e + \nabla \psi) = \frac1k J\sigma = J(e + \nabla \chi_e)$. Its integral against $\nabla \varphi$ is $0$ as before. So $\psi$ solves the cell problem for $\frac1k$ in the direction $J \bar A e$, and the mean flux is $\bar B J \bar A e = J e$. This holds for all $e$, so $\bar B = J \bar A^{-1} J^{-1}$.

*Part 3.* $\frac1k$ is $\frac{b}{ab}$ on the white and $\frac{a}{ab}$ on the black squares. This is $\frac{1}{ab} k$, shifted by $\frac12 e_1$. A shift does not change the mean flux, and a factor goes through.

*Part 4.* A rotation by $90$ degrees around the center of a square leaves $k$ unchanged. So $J^{-1} \bar A J = \bar A$. The matrices that commute with $J$ are $cI + dJ$. Since $k I$ is symmetric, so is $\bar A$, and $d = 0$. Now parts 2 and 3 say $\frac1c = \frac{c}{ab}$, and $c = \sqrt{ab}$.
:::

::: solution exr:edg-hole-filling
Let $x \in B_{R/2}$ and $r \le \frac R2$. By @exr:edq-hole in $B_{R/2}(x)$ we have $\int_{B_r(x)} |\nabla u|^2 \le C (\frac rR)^{2\alpha} E$ with $E = \int_{B_R} |\nabla u|^2$. By @thm:esm-poincare-wirtinger, scaled to $B_r(x)$,
$$ J(u, B_r(x)) \le C r^2 \int_{B_r(x)} |\nabla u|^2 \, dx \le C E R^{-2\alpha} \, r^{2 + 2\alpha} . $$
For $n = 2$ this is @eq:esc-campanato with $\gamma = \alpha$. So $u$ is Hölder continuous with the exponent $\alpha$ in $B_{R/2}$.

For $n \ge 3$ we would need $r^{2 + 2\alpha} \le C r^{n + 2\gamma}$, and so $\alpha > \frac{n - 2}{2}$. Hole filling gives only some small $\alpha > 0$. This is the reason why the plane was easier, for Morrey too.
:::

::: solution exr:edg-removable
Let $\xi_k$ be the functions of @exr:esb-point-capacity: $0 \le \xi_k \le 1$, $\xi_k = 1$ near $0$, $\nabla \xi_k \to 0$ in $L^2$, and $\xi_k = 0$ outside balls that shrink to $0$.

*Part 1.* Let $\eta \in C_c^\infty(B_1)$ with $\eta = 1$ on $B_{1/2}$, and let $\zeta = \eta (1 - \xi_k)$. We test with $\zeta^2 u$, which is $0$ near $0$. As in @exr:edg-positive-subsolution
$$ \int \zeta^2 |\nabla u|^2 \, dx \le \frac{4 a_1^2}{a_0^2} \int u^2 |\nabla \zeta|^2 \, dx \le C \sup u^2 \Big( \int |\nabla \eta|^2 \, dx + \int |\nabla \xi_k|^2 \, dx \Big) . $$
Let $k \to \infty$. By Fatou's lemma $\nabla u \in L^2(B_{1/2})$. For $\varphi \in C_c^\infty(B_{1/2})$ we have $\int u \, \partial_i ((1 - \xi_k) \varphi) = -\int \partial_i u \, (1 - \xi_k) \varphi$. Since $u$ is bounded and $\nabla \xi_k \to 0$ in $L^2$, the limit shows that $\nabla u$ is the weak gradient in $B_{1/2}$.

*Part 2.* Let $\varphi \in C_c^\infty(B_1)$. The test function $(1 - \xi_k) \varphi$ gives
$$ \int (1 - \xi_k) \, A \nabla u \cdot \nabla \varphi \, dx = \int \varphi \, A \nabla u \cdot \nabla \xi_k \, dx . $$
The right side is at most $C \lVert \nabla u \rVert_{L^2(S)} \lVert \nabla \xi_k \rVert \to 0$, where $S$ is the support of $\varphi$. The left side tends to $\int A \nabla u \cdot \nabla \varphi \, dx$.

*Part 3.* Take $a_0 = 1$, $a_1 = 100$ and the matrix of @prop:edg-sharp-exponent. The function $r^{-1/10} \cos \theta$ solves the equation for $r > 0$, because $a_1 (-\alpha)^2 = a_0$ again. For $\Delta$ an isolated singularity in the plane has the size $\log r$ or at least the size $\frac1r$, and nothing lies between. With a rough matrix a small power like $r^{-1/10}$ is possible too.
:::

::: solution exr:edg-half-space
*Part 1.* Let $w = u$ in $H$ and $w = 0$ elsewhere. For $k > 0$ and $\zeta \in C_c^\infty(B_r)$ the function $\zeta^2 (u - k)_+$ has compact support in $H \cap B_r$, because $u$ is continuous and $u = 0$ on $\partial H$. So it is a test function, and the proof of @lem:edg-caccioppoli gives @eq:edg-levels with $N = 0$. For $k = 0$ let $k \to 0$. This also shows $w_+ \in H^1(B_\rho)$ for each $\rho < r$. If $M(r) > 0$, then $\frac{w}{M(r)}$ is at most $1$ in $B_r$ and $0$ in half of $B_{r/2}$. @lem:edg-oscillation with $\theta = \frac12$ gives the claim.

*Part 2.* If $M(1) = 0$, then $u = 0$ in $H$ by @thm:edg-harnack. Otherwise let $(1 - \eta)^{-1} = 4^\gamma$. For $4^j \le r < 4^{j+1}$ we get $M(r) \ge M(4^j) \ge 4^{j\gamma} M(1) \ge 4^{-\gamma} M(1) \, r^\gamma$. So a positive solution that is $0$ on $\partial H$ cannot be bounded.

*Part 3.* The function $r^\alpha \sin \theta$ with the matrix of @prop:edg-sharp-exponent for $a_0 = \alpha^2$ and $a_1 = 1$.
:::

::: solution exr:edg-degiorgi
*Part 1.* Let $v = u - \eta w$ and $S = \{ \eta > 0, \, u > k \}$. Outside $S$ we have $\nabla v = \nabla u$, and the energies are finite. So $a_0 \int_S |\nabla u|^2 \le a_1 \int_S |\nabla v|^2$. In $S$ we have $\nabla u = \nabla w$ and $\nabla v = (1 - \eta) \nabla w - w \nabla \eta$. Hence
$$ a_0 \int_S |\nabla w|^2 \, dx \le 2 a_1 \int_S (1 - \eta)^2 |\nabla w|^2 \, dx + 2 a_1 \int_S w^2 |\nabla \eta|^2 \, dx . $$
The first integral on the right is $0$ over $B_\rho$. Choose $\eta$ with $|\nabla \eta| \le \frac{C}{r - \rho}$.

*Part 2.* Let $\Phi(\rho) = \int_{B_\rho} |\nabla w|^2$ and $W = \int_{B_r} w^2$. We fill the hole. With $\vartheta = \frac{C}{C + 1} < 1$ we get $\Phi(\rho') \le \vartheta \, \Phi(r') + \frac{C W}{(r' - \rho')^2}$ for all $\rho \le \rho' < r' \le r$. Let $\vartheta < \tau^2 < 1$, $\rho_0 = \rho$ and $\rho_{i+1} = \rho_i + (1 - \tau) \tau^i (r - \rho)$. These radii tend to $r$. We use the inequality for each pair $\rho_i$, $\rho_{i+1}$, one after the other:
$$ \Phi(\rho) \le \vartheta^m \Phi(r) + \frac{C W}{(1 - \tau)^2 (r - \rho)^2} \sum_{i=0}^{m-1} \Big( \frac{\vartheta}{\tau^2} \Big)^i . $$
For $m \to \infty$ this is $\int_{B_\rho} |\nabla w|^2 \le \frac{C}{(r - \rho)^2} \int_{B_r} w^2$.

*Part 3.* The function $-u$ has the same property for $g(x, -p)$. So the inequality of part 2 holds for $u$ and $-u$ at all heights. The proofs of @thm:edg-bounded and @lem:edg-oscillation use @eq:edg-levels only for functions $\eta$ that are $1$ on a ball and $0$ outside a larger one. For these it follows from part 2, with a ball between the two. So the proof of @thm:edg-holder works for $u$ with $N_R = 0$.

*Part 4.* He proves the theorem for all functions that satisfy the inequality of part 2, for $u$ and for $-u$ and at all heights. Solutions of equations are his application. The inequality of @lem:edg-isoperimetric is there too: he bounds the integral of $|\nabla u|$ between two heights from below by the sizes of the two sets.
:::

::: solution exr:edg-nash
*Part 1.* We have $|\hat v| \le \lVert v \rVert_{L^1}$, and by @thm:plch-plancherel $\int |2 \pi \xi|^2 |\hat v|^2 \, d\xi = \lVert \nabla v \rVert^2$. So
$$ \lVert v \rVert^2 \le \omega_n \rho^n \lVert v \rVert_{L^1}^2 + \frac{1}{4 \pi^2 \rho^2} \lVert \nabla v \rVert^2 . $$
Choose $\rho^{n+2} = \lVert \nabla v \rVert^2 / \lVert v \rVert_{L^1}^2$. Then $\lVert v \rVert^2 \le C \, \lVert \nabla v \rVert^{2n/(n+2)} \lVert v \rVert_{L^1}^{4/(n+2)}$. The power $\frac{n+2}{n}$ of this is the claim.

*Part 2.* The mass $m = \int u \, dx$ does not depend on $t$. For $E = \lVert u(\cdot, t) \rVert^2$ we get $E' = -2 \int A \nabla u \cdot \nabla u \le -2 a_0 \lVert \nabla u \rVert^2 \le -c \, m^{-4/n} E^{1 + 2/n}$. So $(E^{-2/n})' \ge \frac{2c}{n} m^{-4/n}$, and $E \le C m^2 t^{-n/2}$.

*Part 3.* For data with both signs use part 2 for the positive and the negative part. By the symmetry
$$ \Big| \int (S_t g) \, h \, dx \Big| = \Big| \int g \, (S_t h) \, dx \Big| \le \lVert g \rVert \, \lVert S_t h \rVert \le C t^{-n/4} \lVert g \rVert \, \lVert h \rVert_{L^1} . $$
So $\sup |S_t g| \le C t^{-n/4} \lVert g \rVert$. Now $S_t = S_{t/2} S_{t/2}$, and the two bounds together give the power $t^{-n/2}$.

*Part 4.* He bounds the first moment $\int |x| \, u \, dx$ by a multiple of $\sqrt t$, and for this he uses the entropy $-\int u \log u \, dx$. For the lower bound he follows a mean of $\log(u + \delta)$ with the weight $e^{-|x|^2}$, after scaling to $t = 1$. Moser's bridge in @sec:edg-harnack uses the logarithm too.
:::

::: solution exr:edg-random
For $40$ patterns of each size, with $4 \times 4$ cells in each grain, the program gave

| $m$ | $16$ | $32$ | $64$ |
| --- | --- | --- | --- |
| mean | $1.959$ | $1.971$ | $1.969$ |
| spread | $0.099$ | $0.038$ | $0.019$ |

Other coins give other digits. With $40$ patterns the spread itself has an error of about $11$ percent. The mean hardly depends on $m$, and the spread falls about like $\frac1m$. The reason is that $\bar A_{11}$ is a mean over $m^2$ grains, and grains far away from each other are almost independent. The variance of such a mean is of the order $m^{-2}$, and the spread is its square root.

The limit is $\sqrt{1 \cdot 4} = 2$. The proof is the one for the checkerboard. If we exchange the two materials, we get $4 / k$ in place of $k$, and a pattern with the same law, because the coin is fair. A turn by $90$ degrees does not change the law either. So the limit is $c I$ with $\frac1c = \frac c4$. The computed means are a little below $2$, because the harmonic means at the faces make the grid conduct too badly near the corners. @ex:edg-cell shows the same error for the checkerboard.
:::

::: solution exr:edg-lean-sequence
The proof is an induction. The step needs $2 \cdot 2^k \cdot (2^{-k} y_0)^2 = 2 y_0 \cdot 2^{-k} y_0 \le \frac12 \cdot 2^{-k} y_0$.

```lean
import Mathlib

/-- Fast convergence: the case K = b = 2 and beta = 1. -/
theorem fast_convergence (y : ℕ → ℝ) (h0 : ∀ k, 0 ≤ y k)
    (h : ∀ k, y (k + 1) ≤ 2 * 2 ^ k * y k ^ 2) (hy : y 0 ≤ 1 / 4) (k : ℕ) :
    y k ≤ (1 / 2) ^ k * y 0 := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h1 : y k ^ 2 ≤ ((1 / 2) ^ k * y 0) ^ 2 := pow_le_pow_left₀ (h0 k) ih 2
    have h2 : (2 : ℝ) ^ k * (1 / 2) ^ k = 1 := by
      rw [← mul_pow]; norm_num
    have h3 : 0 ≤ (1 / 2 : ℝ) ^ k * y 0 := by
      have := h0 0
      positivity
    calc y (k + 1) ≤ 2 * 2 ^ k * y k ^ 2 := h k
      _ ≤ 2 * 2 ^ k * ((1 / 2) ^ k * y 0) ^ 2 := by gcongr
      _ = 2 * (2 ^ k * (1 / 2) ^ k) * y 0 * ((1 / 2) ^ k * y 0) := by ring
      _ = 2 * y 0 * ((1 / 2) ^ k * y 0) := by rw [h2]; ring
      _ ≤ 1 / 2 * ((1 / 2) ^ k * y 0) := by
        apply mul_le_mul_of_nonneg_right _ h3
        linarith
      _ = (1 / 2) ^ (k + 1) * y 0 := by ring
```
:::
