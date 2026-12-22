---
title: Solutions
---

## Check yourself

::: answer chk:esb-opening
1. No. $v_k \to 0$ in $L^2$, but $v_k' = \cos kx$ has $\int_{-1}^1 \cos^2 kx \, dx \to 1$. So the only possible limit is $0$, and the norms do not tend to $0$.
2. The flux $a u'$ is the same on both sides, so $3 T = 4 - T$ for the temperature $T$ at the joint. Hence $T = 1$.
3. $g = \mathbf{1}_{(0, 1)}$, since $\int_0^1 x \varphi' \, dx = -\int_0^1 \varphi \, dx$.
:::

::: answer chk:esb-weak
1. The first does: $g = \frac12 |x|^{-1/2} \operatorname{sgn} x$ is integrable, and the boundary terms at $\pm\varepsilon$ tend to $0$. The second does not: away from $0$ the derivative would be $-\frac12 |x|^{-3/2} \operatorname{sgn} x$, which is not locally integrable at $0$.
2. $\partial_2 u = 0$ exists, and so does $\partial_1 \partial_2 u = 0$. The derivative $\partial_1 u$ does not exist, because of the jump.
3. To get $g = 0$ almost everywhere on $(0, 1)$. If the Cantor set had positive measure, $g$ could differ from $0$ there.
:::

::: answer chk:esb-spaces
1. For all $p \le \infty$, since the gradient has length $1$. Yes: for $x \ne 0$ the second derivatives are at most $\frac{C}{|x|}$, which is integrable in $\mathbb{R}^3$, and the boundary terms on small spheres tend to $0$.
2. The second derivatives have the size $|x|^{-a - 2}$, which is integrable in $\mathbb{R}^3$ exactly for $a < 1$.
3. By the weak compactness a subsequence of $\nabla u_j$ converges weakly in $L^2(U)$ to some $g$. Pass to the limit in @eq:esb-weak-derivative: $\nabla u = g$.
:::

::: answer chk:esb-density
1. Yes for $L^p(U)$. No for $W^{1,p}(0, 1)$: for a test function $|\varphi(x)| \le \lVert \varphi' \rVert_{L^1}$. If $\varphi_j \to 1$ in $W^{1,p}(0, 1)$, then $\varphi_j' \to 0$, so $\varphi_j \to 0$ uniformly.
2. In the convergence of mollifiers in $L^p$ (@prop:lsp-mollify).
3. Yes. $\zeta_j \ge 0$ and $\rho_\varepsilon \ge 0$, so each $w_j \ge 0$.
:::

::: answer chk:esb-calculus
1. $2u \nabla u$. If $u$ is bounded, it is in $L^2(U)$. In general it is only in $L^1(U)$.
2. $\cos x$ for $0 < x < \pi$ and $0$ for $-\pi < x < 0$.
3. $\nabla u \cdot \nabla u_- = -|\nabla u_-|^2$ almost everywhere, so $\int_U |\nabla u_-|^2 \, dx \le 0$ and $\nabla u_- = 0$.
:::

::: answer chk:esb-domains
1. With $y_1 = \frac{x_1 - x_2}{\sqrt2}$ and $y_2 = \frac{x_1 + x_2}{\sqrt2}$ the square is $\{ y_2 > |y_1| \}$ near $0$. So $\psi(y_1) = |y_1|$.
2. $\nu = \frac{(m \operatorname{sgn} y', -1)}{\sqrt{1 + m^2}}$ and $dS = \sqrt{1 + m^2} \, dy'$, for $y' \ne 0$.
3. $Rw(y) = |y_n|$, which is not of class $C^1$.
:::

::: answer chk:esb-traces
1. $\partial U = \{0, 1\}$ with the counting measure, and $Tu = (u(0), u(1))$ for the continuous function in the class of $u$. The formula is $\int_0^1 u v' \, dx = -\int_0^1 v u' \, dx + u(1) v(1) - u(0) v(0)$.
2. Let $u_\delta = 1$ for points at a distance less than $\delta$ from $\partial U$ and $0$ elsewhere. The norm in $L^p(U)$ tends to $0$ with $\delta$, but the boundary values are $1$.
3. The left side is $n \omega_n r^{n - 1}$ and the right side is $C \omega_n r^n$. So $C \ge \frac nr$, which tends to $\infty$ as $r \to 0$.
:::

::: answer chk:esb-energy-space
1. $1 - |x|$ is, by @prop:esb-zero-boundary. For $\sqrt{1 - |x|}$ the square of the gradient is $\frac{1}{4(1 - |x|)}$, which is not integrable. So it is not even in $H^1(B_1)$.
2. Take test functions $\psi_j \to u$. Then $(\psi_j)_+ \to u_+ = u$ by part 1 of @prop:esb-zero-rules. These functions have compact supports, and mollification with a small radius gives $\varphi_j \ge 0$.
3. No. In dimension $1$ convergence in $H^1$ implies uniform convergence, as in @exr:esb-product. So functions in $H_0^1(U)$ have the limit $0$ at the point $0$. The function $1 - |x|$ has the limit $1$ there.
:::

::: answer chk:esb-computing
1. $\cos^2 \theta = \frac12 + \frac12 \cos 2\theta$, so $E = \pi \cdot 2 \cdot \frac14 = \frac\pi2$.
2. No, since $\sum_k k \cdot k^{-2} = \infty$. For the second, $\sum_k \frac{1}{k \log^2(k + 1)} < \infty$, so it is a trace.
3. The increments $0.40$ and $0.20$ have the ratio $\frac12$. The sum of the rest is $0.10 + 0.05 + \dots = 0.20$, so the limit is about $3.80$.
:::

## Exercises

::: solution exr:esb-positive-part
For a test function $\varphi$ we have $\int_0^\infty x \varphi' \, dx = -\int_0^\infty \varphi \, dx$. So the weak derivative is $\mathbf{1}_{(0, \infty)}$. If $g$ were a weak derivative of the step function, then $\int g \varphi \, dx = -\int_0^\infty \varphi' \, dx = \varphi(0)$. Test functions that are $0$ near $0$ show that $g = 0$ almost everywhere, so $\varphi(0) = 0$ for all $\varphi$. This is false.
:::

::: solution exr:esb-power-line
For $a = 0$ and for $a > \frac12$. For $a \ne 0$ the classical derivative $a |x|^{a - 1} \operatorname{sgn} x$ is the only candidate, and its square is integrable at $0$ exactly for $2a - 2 > -1$. For $a > \frac12$ the function is continuous with the value $0$ at $0$. Integration by parts on both sides of $0$ shows that the candidate is the weak derivative.
:::

::: solution exr:esb-hat
$\int u^2 \, dx = 2 \int_0^h (1 - \frac xh)^2 \, dx = \frac{2h}{3}$, and $|u'| = \frac1h$ on an interval of length $2h$, so $\int u'^2 \, dx = \frac2h$. As $h \to 0$ the function tends to $0$ in $L^2$, and its energy tends to $\infty$. A narrow peak of height $1$ is expensive on the line.
:::

::: solution exr:esb-direction
With $r = |x|$ we have $\partial_i v_j = \frac{\delta_{ij}}{r} - \frac{x_i x_j}{r^3}$. The sum of the squares is $\frac{n}{r^2} - \frac{2}{r^2} + \frac{1}{r^2} = \frac{n - 1}{r^2}$.

By @prop:cvar-power-integrable $r^{-p}$ is integrable on $B_1$ exactly for $p < n$. If all components are in $W^{1,p}(B_1)$, then the classical gradient outside $0$ is the weak gradient, so $p < n$. By a rotation this holds if one component is. Conversely let $p < n$. As in @prop:esb-powers the integral over the sphere $|x| = \varepsilon$ is at most $C \varepsilon^{n - 1}$, because $|v| = 1$. It tends to $0$, since $n \ge 2$.
:::

::: solution exr:esb-constant
On each ball $B \Subset U$ the constants $u_\varepsilon$ converge in $L^1(B)$, so their limit $u$ is constant almost everywhere on $B$. Call this constant $c(B)$. If two balls meet, their intersection has positive measure, so their constants agree. Fix a ball $B_0$. Let $V$ be the union of all balls $B \Subset U$ with $c(B) = c(B_0)$, and $W$ the union of the others. Both are open, they are disjoint, and their union is $U$. Since $U$ is connected and $V$ is not empty, $W$ is empty. Countably many of the balls cover $U$, so $u = c(B_0)$ almost everywhere.
:::

::: solution exr:esb-product
*Part 1.* For a test function $\varphi(x)^2 = 2 \int_{-\infty}^x \varphi \varphi' \, dy \le \int (\varphi^2 + \varphi'^2) \, dy$. By @prop:esb-local-approximation test functions are dense in $H^1(\mathbb{R})$. Let $\varphi_j \to u$. Then $(\varphi_j)$ converges uniformly, to $u$ almost everywhere, and the bound holds for $u$. So functions of $H^1(\mathbb{R})$ are bounded, and @prop:esb-chain gives the product.

*Part 2.* Let $s = \log \frac{e}{r}$, so $r \, \partial_r s = -1$. For $0 < b < 1$ and $w = s^b$ near $0$ the energy in $B_{1/2}$ is
$$ 2\pi \int_0^{1/2} b^2 s^{2b - 2} \, \frac{dr}{r} = 2\pi b^2 \int_{\log 2e}^\infty s^{2b - 2} \, ds , $$
which is finite exactly for $b < \frac12$. For $u$ we have $b = \frac13$, and the boundary term on $|x| = \varepsilon$ tends to $0$, so $u \in H^1(\mathbb{R}^2)$. For $u^2$ we have $b = \frac23$ near $0$, and the energy is infinite.
:::

::: solution exr:esb-interval
Let $w(x) = \int_a^x u' \, dy$. Since $u' \in L^p(a, b) \subseteq L^1(a, b)$, $w$ is absolutely continuous with $w' = u'$ almost everywhere (@thm:ldiff-ftc). For a test function $\varphi$ Fubini's theorem gives
$$ \int_a^b w \varphi' \, dx = \int_a^b u'(y) \int_y^b \varphi'(x) \, dx \, dy = -\int_a^b u' \varphi \, dy . $$
So $u - w$ has the weak derivative $0$, and $u - w = c$ almost everywhere (@prop:esb-constant). Let $\tilde u = w + c$. Hölder's inequality gives $|\tilde u(x) - \tilde u(y)| \le \int_y^x |u'| \, dz \le |x - y|^{1 - 1/p} \lVert u' \rVert_{L^p(a, b)}$ for $y < x$.

For the converse, $w(x) = w(a) + \int_a^x w' \, dy$ by @thm:ldiff-ftc, and the same computation shows that $w'$ is the weak derivative.
:::

::: solution exr:esb-indicator
Let $g$ be a weak derivative $\partial_i \mathbf{1}_{B_1}$ on $B_2$. On $B_1$ and on $B_2 \setminus \bar B_1$ the function is constant, so $g = 0$ there. The sphere is a null set, so $g = 0$ almost everywhere on $B_2$ for each $i$. By @prop:esb-constant $\mathbf{1}_{B_1}$ is constant almost everywhere on $B_2$, which is false. On $U = B_2 \setminus \partial B_1$ the function is constant on each component, so it is in $W^{1,p}(U)$ with the gradient $0$.
:::

::: solution exr:esb-one
Suppose that test functions $\varphi_j$ on $U$ converge to $1$ in $W^{1,p}(U)$. Extended by $0$ they converge in $W^{1,p}(\mathbb{R}^n)$ to $\mathbf{1}_U$, and their gradients converge to $0$. So $\nabla \mathbf{1}_U = 0$ on $\mathbb{R}^n$. By @prop:esb-constant $\mathbf{1}_U$ is constant almost everywhere. But it is $1$ on $U$ and $0$ outside a bounded set.
:::

::: solution exr:esb-lines
*From lines to weak derivatives.* Let $\varphi$ be a test function. On almost every line parallel to $e_i$ the function $\tilde u \varphi$ is absolutely continuous on compact intervals in $U$. Finitely many such intervals cover the support of $\varphi$ on the line, and $\varphi$ is $0$ near their ends. So $\int \tilde u \, \partial_i \varphi \, dx_i = -\int \partial_i \tilde u \, \varphi \, dx_i$. Integrate over the lines with Fubini's theorem.

*From weak derivatives to lines.* By @thm:esb-meyers-serrin there are smooth $u_j \to u$ in $W^{1,p}(U)$ with $\lVert u_{j+1} - u_j \rVert_{W^{1,p}(U)} \le 2^{-j}$. Let $v_j = u_{j+1} - u_j$, and let $Q$ be a closed box in $U$. By Hölder's inequality $\sum_j \int_Q (|v_j| + |\partial_i v_j|) \, dx < \infty$. So on almost every line $\ell$ parallel to $e_i$ we have $\sum_j \int_{\ell \cap Q} (|v_j| + |\partial_i v_j|) \, dx_i < \infty$. On an interval $I$ a function $v$ of class $C^1$ satisfies $\max |v| \le \frac{1}{|I|} \int_I |v| + \int_I |v'|$. Hence on such a line $u_j$ converges uniformly on $\ell \cap Q$, and $\partial_i u_j$ converges in $L^1(\ell \cap Q)$. The limit is absolutely continuous, and its derivative is the limit of $\partial_i u_j$.

Let $\tilde u(x) = \lim u_j(x)$ where the limit exists, and $\tilde u(x) = 0$ elsewhere. Then $\tilde u = u$ almost everywhere. Countably many boxes $Q$ with rational corners have interiors that cover $U$, and each compact interval in $U$ on a line is covered by finitely many of them. So on almost every line $\tilde u$ is absolutely continuous on each compact interval in $U$. For almost every $x$ its partial derivative is the limit of $\partial_i u_j(x)$ along a subsequence, which is $\partial_i u(x)$ and is in $L^p(U)$.
:::

::: solution exr:esb-max
*Part 1.* $\max(u, v) = v + (u - v)_+$ and $\min(u, v) = u - (u - v)_+$. By @lem:esb-truncation $\nabla \max(u, v)$ is $\nabla u$ on $\{ u > v \}$ and $\nabla v$ on $\{ u \le v \}$, and $\nabla \min(u, v)$ is $\nabla v$ and $\nabla u$ on these sets. On $\{ u = v \}$ the two gradients agree almost everywhere.

*Part 2.* For $u \in C_c^\infty(\mathbb{R}^n)$ the function $u_+$ is continuous on $\bar U$, so its trace is $(u|_{\partial U})_+$. Let such $u_j \to u$ in $W^{1,p}(U)$. Then $(u_j)_+ \to u_+$ by @prop:esb-zero-rules, so $T((u_j)_+) \to T(u_+)$. Also $(Tu_j)_+ \to (Tu)_+$ in $L^p(\partial U)$, because $|s_+ - t_+| \le |s - t|$. So $T(u_+) = (Tu)_+$. For $u - v$ in place of $u$ and with @thm:esb-trace-kernel: $(u - v)_+ \in W_0^{1,p}(U)$ if and only if $(Tu - Tv)_+ = 0$.
:::

::: solution exr:esb-second-reflection
Let $u$ be the restriction of a function in $C_c^\infty(\mathbb{R}^n)$. At $x_n = 0$ the values agree, since $3 - 2 = 1$, and so do the derivatives in $x_n$, since $-3 + 2 \cdot 2 = 1$. The derivatives in the other directions agree too. So $Eu$ is of class $C^1$. Its first derivatives are Lipschitz, with classical derivatives outside $\{ x_n = 0 \}$. By @prop:esb-lipschitz these are the weak second derivatives. With the substitutions $x_n \to -x_n$ and $x_n \to -2x_n$ each derivative up to order $2$ has a norm on the lower half-space of at most $C \lVert u \rVert_{W^{2,p}(\mathbb{R}^n_+)}$. The restrictions are dense in $W^{2,p}(\mathbb{R}^n_+)$, by a cutoff for large $|x|$ and a shift as in @thm:esb-density-boundary. So $E$ is bounded on the whole space.

The simple reflection has the derivative $-\partial_n u$ in $x_n$ below the plane. It jumps unless $\partial_n u = 0$ on the plane, so there is no weak second derivative in $x_n$.
:::

::: solution exr:esb-point-capacity
Let $f = \log \log \frac{e}{|x|}$ on $B_1$ and $f = 0$ outside. With $s = \log \frac er$ the energy of $f$ is $n \omega_n \int_0^1 r^{n - 3} s^{-2} \, dr$, which is finite for $n \ge 2$, and as in @ex:esb-loglog $f \in H^1(\mathbb{R}^n)$. The function $\xi_k = \min((f - k)_+, 1)$ has values in $[0, 1]$, it is $1$ near $0$, and it is $0$ outside the ball where $f > k$. The radius of this ball tends to $0$ as $k \to \infty$. By @lem:esb-truncation
$$ \int |\nabla \xi_k|^2 \, dx \le \int_{\{f > k\}} |\nabla f|^2 \, dx \to 0 . $$
Let $\varphi$ be a test function on $U$, and let $\psi_k = (1 - \xi_k) \varphi$. Then $\varphi - \psi_k = \xi_k \varphi$ and $\nabla (\xi_k \varphi) = \xi_k \nabla \varphi + \varphi \nabla \xi_k$ both tend to $0$ in $L^2(U)$. The function $\psi_k$ is $0$ near $0$ and has compact support, so a mollifier with a small radius gives a test function on $U \setminus \{0\}$ close to $\psi_k$. Hence each test function on $U$ is in the closure of $C_c^\infty(U \setminus \{0\})$, and the two closures are equal.

For $n = 1$ this is false. By @exr:esb-product convergence in $H^1$ implies uniform convergence, so a limit of functions that vanish at $0$ vanishes at $0$.
:::

::: solution exr:esb-half-cutoff
*Part 1.* $u$ has first derivatives that we can compute under the integral, and $\hat u(\xi, 0) = \hat g(\xi)$. With $s = t m$, and since $1 + 4\pi^2 |\xi|^2 \le 4\pi^2 m^2$,
$$ \int_0^\infty (1 + 4\pi^2 |\xi|^2) \, \chi(tm)^2 \, dt \le 4\pi^2 m A , \qquad \int_0^\infty m^2 \chi'(tm)^2 \, dt = m B . $$
Multiply by $|\hat g|^2$ and integrate over $\xi$. Plancherel's theorem gives the claim.

*Part 2.* Since $\chi$ and $\chi'$ are in $L^2$, the function $\chi^2$ has an integrable derivative and tends to $0$. So
$$ 4\pi^2 A + B \ge -2 \int_0^\infty 2\pi \chi \chi' \, ds = 2\pi \, \chi(0)^2 = 2\pi . $$
Equality holds for $\chi' = -2\pi \chi$, that is $\chi(s) = e^{-2\pi s}$. So the constant $5$ in @prop:esb-half-trace can be replaced by $\sqrt{2\pi} = 2.51$.
:::

::: solution exr:esb-gagliardo
*Part 1.* Let $h > 0$. The way over the height $h$ gives
$$ |g(x + h) - g(x)| \le \int_0^h |\partial_t u(x, s)| \, ds + \int_0^h |\partial_x u(x + s, h)| \, ds + \int_0^h |\partial_t u(x + h, s)| \, ds . $$
Let $F(s)$ and $G(s)$ be the norms of $\partial_t u(\cdot, s)$ and $\partial_x u(\cdot, s)$ in $L^p(\mathbb{R})$. By Minkowski's inequality for integrals
$$ \frac1h \lVert g(\cdot + h) - g \rVert_{L^p} \le \frac2h \int_0^h F(s) \, ds + G(h) = 2 \int_0^1 F(h\sigma) \, d\sigma + G(h) . $$
Take the norm in $L^p(0, \infty)$ in the variable $h$. By Minkowski's inequality again the first term gives at most $2 \int_0^1 \sigma^{-1/p} \, d\sigma \, \lVert F \rVert_{L^p} = \frac{2p}{p - 1} \lVert F \rVert_{L^p}$. This is Hardy's inequality of @exr:bop-hardy for general $p$. The double integral is $2 \int_0^\infty h^{-p} \lVert g(\cdot + h) - g \rVert_{L^p}^p \, dh$, so the claim follows.

*Part 2.* Choose $g_j \in C_c^\infty(\mathbb{R})$ with $g = \sum_j g_j$ in $L^1(\mathbb{R})$ and $\lVert g_j \rVert_{L^1} \le 2^{-j}$ for $j \ge 2$. Choose $h_j \in (0, 1]$ with $h_j \lVert g_j' \rVert_{L^1} \le 2^{-j}$, and let $u_j(x, t) = g_j(x) (1 - t/h_j)_+$. Then
$$ \lVert u_j \rVert_{L^1} = \tfrac{h_j}{2} \lVert g_j \rVert_{L^1} , \qquad \lVert \partial_x u_j \rVert_{L^1} = \tfrac{h_j}{2} \lVert g_j' \rVert_{L^1} , \qquad \lVert \partial_t u_j \rVert_{L^1} = \lVert g_j \rVert_{L^1} . $$
So $\sum_j u_j$ converges in $W^{1,1}(\mathbb{R}^2_+)$, and the trace of the sum is $\sum_j g_j = g$. For $p = 1$ every function in $L^1$ is a trace, which is not so for $p > 1$.
:::

::: solution exr:esb-h-equals-w
*Part 1.* The function $w_j - \zeta_j u$ is $0$ outside a compact subset of $U$, so it is in $W_0^{k,p}(U)$ by @prop:esb-local-approximation. The sum of the norms of these functions is at most $\delta$, so their series converges in $W^{k,p}(U)$. The sum is $v - u$, and $W_0^{k,p}(U)$ is closed.

*Part 2.* If $u$ is continuous, $\zeta_j u$ is continuous with compact support. So $\varepsilon_j$ can be chosen such that also $|w_j - \zeta_j u| \le 2^{-j} \delta$ everywhere. Outside $\bar U_m$ all terms with $V_j \subseteq U_m$ are $0$, that is all terms with $j \le m - 1$. Hence $|v - u| \le \sum_{j \ge m} 2^{-j} \delta = 2^{1 - m} \delta$ outside $\bar U_m$. For each $m$ the points of $U$ that are close enough to $\partial U$, and those with large $|x|$, lie outside $\bar U_m$. So $|v - u| \to 0$ there.

*Part 3.* Let $v$ be the function of part 2 with $k = 1$, and $v = u$ on $\partial U$. By part 2 $v - u$ is continuous on $\bar U$, so $v$ is.
:::

::: solution exr:esb-compute-powers
With `PowerEnergy` in `examples/N11/sobolev`:

| $a$ | $\varepsilon = 10^{-2}$ | $\varepsilon = 10^{-4}$ | $\varepsilon = 10^{-6}$ |
| --- | --- | --- | --- |
| $0.4$ | $6.05$ | $8.46$ | $9.42$ |
| $0.5$ | $14.47$ | $28.94$ | $43.40$ |
| $0.6$ | $34.20$ | $120.10$ | $335.87$ |

For $a = 0.4$ the energy tends to $\frac{4\pi a^2}{1 - 2a} = 10.05$. For $a = 0.5$ it is $\pi \log \frac1\varepsilon$ and grows by the same amount in each step. For $a = 0.6$ it grows like $\varepsilon^{-0.2}$, by the factor $10^{0.4} = 2.51$ in the end. For $a = 0.4$ the missing part is $\varepsilon^{0.2}$ of the whole, so $1$ percent needs $\varepsilon = 10^{-10}$.
:::

::: solution exr:esb-lean-abs
On $(-1, 0)$ we have $|x| = -x$ and on $(0, 1)$ we have $|x| = x$. Integrate by parts on each half. The boundary terms are $0$.

```lean
import Mathlib

open MeasureTheory

theorem abs_weak_deriv {φ : ℝ → ℝ} (hd : Differentiable ℝ φ)
    (hc : Continuous (deriv φ)) (hl : φ (-1) = 0) (hr : φ 1 = 0) :
    ∫ x in (-1 : ℝ)..1, |x| * deriv φ x
      = -∫ x in (-1 : ℝ)..1, (SignType.sign x : ℝ) * φ x := by
  have parts : ∀ a b : ℝ, ∫ x in a..b, x * deriv φ x
      = b * φ b - a * φ a - ∫ x in a..b, φ x := fun a b => by
    simpa using intervalIntegral.integral_mul_deriv_eq_deriv_mul
      (u := fun x => x) (u' := fun _ => 1) (fun x _ => hasDerivAt_id' x)
      (fun x _ => (hd x).hasDerivAt) (by simp) (hc.intervalIntegrable a b)
  have h0 : ∀ᵐ x : ℝ, x ≠ 0 := by simp [ae_iff]
  have hL : ∀ᵐ x : ℝ, x ∈ Set.uIoc (-1 : ℝ) 0 → x < 0 := by
    filter_upwards [h0] with x hx hm
    rw [Set.uIoc_of_le (by norm_num)] at hm
    exact lt_of_le_of_ne hm.2 hx
  have hR : ∀ x : ℝ, x ∈ Set.uIoc (0 : ℝ) 1 → 0 < x := fun x hm => by
    rw [Set.uIoc_of_le (by norm_num)] at hm
    exact hm.1
  have a1 : ∫ x in (-1 : ℝ)..0, |x| * deriv φ x = ∫ x in (-1 : ℝ)..0, φ x := by
    rw [intervalIntegral.integral_congr_ae (g := fun x => -(x * deriv φ x))
      (by filter_upwards [hL] with x hx hm; simp [abs_of_neg (hx hm)]),
      intervalIntegral.integral_neg, parts]
    simp [hl]
  have a2 : ∫ x in (0 : ℝ)..1, |x| * deriv φ x = -∫ x in (0 : ℝ)..1, φ x := by
    rw [intervalIntegral.integral_congr_ae (g := fun x => x * deriv φ x)
      (.of_forall fun x hm => by simp [abs_of_pos (hR x hm)]), parts]
    simp [hr]
  have b1 : ∀ᵐ x : ℝ, x ∈ Set.uIoc (-1 : ℝ) 0 →
      (SignType.sign x : ℝ) * φ x = -φ x := by
    filter_upwards [hL] with x hx hm
    simp [sign_neg (hx hm)]
  have b2 : ∀ᵐ x : ℝ, x ∈ Set.uIoc (0 : ℝ) 1 →
      (SignType.sign x : ℝ) * φ x = φ x :=
    .of_forall fun x hm => by simp [sign_pos (hR x hm)]
  have hφ : ∀ a b : ℝ, IntervalIntegrable φ volume a b :=
    hd.continuous.intervalIntegrable
  have hs : ∀ a b : ℝ, IntervalIntegrable
      (fun x => (SignType.sign x : ℝ) * φ x) volume a b := fun a b => by
    refine (hφ a b).mono_fun ?_ (.of_forall fun x => ?_)
    · exact ((measurable_from_top (f := fun s : SignType => (s : ℝ))).comp
        measurable_sign).aestronglyMeasurable.mul
        hd.continuous.aestronglyMeasurable
    · rcases lt_trichotomy x 0 with h | h | h <;> simp [h]
  have ha : ∀ a b : ℝ, IntervalIntegrable
      (fun x => |x| * deriv φ x) volume a b := fun a b =>
    (continuous_abs.mul hc).intervalIntegrable a b
  rw [← intervalIntegral.integral_add_adjacent_intervals
      (ha (-1) 0) (ha 0 1),
    ← intervalIntegral.integral_add_adjacent_intervals
      (hs (-1) 0) (hs 0 1),
    a1, a2, intervalIntegral.integral_congr_ae b1,
    intervalIntegral.integral_congr_ae b2, intervalIntegral.integral_neg]
  ring
```
:::
