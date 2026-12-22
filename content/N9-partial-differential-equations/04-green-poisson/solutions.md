---
title: Solutions
---

## Check yourself

::: answer chk:pgn-opening
1. $n(n - 2)\omega_n = 4 \cdot 2 \cdot \frac{\pi^2}{2} = 4\pi^2$, so $\Phi(x) = \frac{1}{4\pi^2 |x|^2}$.
2. The area of the small sphere is of the size $\varepsilon^{n-1}$. In step 2 the integrand has the size of $\Phi$, which is $\varepsilon^{2-n}$ (or $|\log\varepsilon|$), and the product tends to $0$. In step 4 it has the size of $\nabla\Phi$, which is $\varepsilon^{1-n}$, and the product does not tend to $0$.
3. Each charge adds its own size, wherever it lies in the ball. The flux is $2 - 1 = 1$.
:::

::: answer chk:pgn-representation
1. With $v = 1$ we get $\int_U \Delta u \, dx = \int_{\partial U} \partial_\nu u \, dS$. So $-\int_U f \, dx = \int_{\partial U} h \, dS$: the heat made in $U$ leaves through the boundary.
2. On the sphere $\Phi(y - x)$ is a constant $c$, and $\int \partial_\nu u \, dS = \int_{B(x, r)} \Delta u \, dy = 0$. Also $-\partial_\nu\Phi = \frac{1}{n\omega_n r^{n-1}}$. So @eq:pgn-representation says that $u(x)$ is the mean of $u$ over the sphere.
3. $G_2 \ge G_1$. As a function of $y$, $G_2 - G_1$ is a difference of two functions $h_x$. So it is harmonic on $U_1$ and continuous on $\bar U_1$. On $\partial U_1$ it equals $G_2 \ge 0$. The maximum principle gives $G_2 - G_1 \ge 0$ on $U_1$.
:::

::: answer chk:pgn-half-space
1. The density is $-P(x, y) = -\frac{2a}{4\pi|x - y|^3}$. Its size is largest at the point of the plane below the charge, where $|x - y| = a$. There it is $-\frac{1}{2\pi a^2}$.
2. $\frac1\pi \int_{-x_2}^{x_2} \frac{x_2}{y^2 + x_2^2} \, dy = \frac2\pi \arctan 1 = \frac12$.
3. Let $\varepsilon > 0$ and choose $A$ with $|g(y)| \le \varepsilon$ for $|y| \ge A$. The part of the integral over $|y| \ge A$ is at most $\varepsilon$, since the mass is $1$. For $x = (0, x_n)$ we have $P(x, y) \le \frac{2}{n\omega_n x_n^{n-1}}$. So the part over $|y| < A$ tends to $0$ as $x_n \to \infty$.
:::

::: answer chk:pgn-ball
1. $\tilde x = (0, 0, 2)$, and the ratio must be $|x| = \frac12$. For the north pole the distances are $\frac12$ and $1$. For $(1, 0, 0)$ they are $\frac{\sqrt5}{2}$ and $\sqrt5$.
2. In step 4. It makes the kernel tend to $0$ at all points $y$ that are not near $x_0$. In step 1 it is also needed, since $|x - y|^{-n}$ by itself is not harmonic.
3. It is $x_1$. The function $x_1$ is harmonic with the boundary values $y_1$, and the solution is unique.
:::

::: answer chk:pgn-consequences
1. Between $\frac29$ and $6$, by @eq:pgn-harnack with $R = 2$ and $\rho = 1$.
2. By @prop:pgn-reflection, $v$ extends to a harmonic function $V$ on $\mathbb{R}^n$ with $|V(x)| \le 1 + |x|$. By part 2 of @cor:plp-liouville it is affine. It is $0$ on the plane $x_n = 0$, so $v = c \, x_n$ with a constant $c$, $|c| \le 1$.
3. The Kelvin transform of $x_3$ is $\frac{x_3}{|x|^3}$. It has the right values for $|x| = 1$, and it tends to $0$.
:::

::: answer chk:pgn-perron
1. In step 1 the maximum makes the sequence $v_k$ increasing. In step 2 it gives a member of $S_g$ that is above both $V_k$ and $w$.
2. The harmonic functions are the affine ones, and the subharmonic functions are the convex ones. The largest convex function with $v(0) \le g(0)$ and $v(1) \le g(1)$ is the chord $u_g(x) = (1 - x) g(0) + x \, g(1)$.
3. The ball $B(0, 1)$ does not meet the shell, and $x_0$ lies on its boundary. So $a = 0$ and $R = 1$ is one choice.
:::

::: answer chk:pgn-irregular
1. It is again $0$. By the maximum principle $u_g \le 0$. For $\varepsilon > 0$ the function $\max\big( {-1}, -\varepsilon ( \frac{1}{|x|} - 1 ) \big)$, with the value $-1$ at $0$, belongs to $S_g$. For $\varepsilon \to 0$ it tends to $0$ at each $x \in U$.
2. Yes, the constant $0$. The example shows that each $v \in S_g$ is at most $0$ on $U$, and by continuity also at the point $0$.
3. The points $t e_1$ with $0 \le t < 1$ are not regular: near such a point the complement of $U$ is a part of the segment, so all late terms of the series are $0$. The end $e_1$ lies on the unit sphere. There $U$ has an exterior ball, and the point is regular.
:::

::: answer chk:pgn-computing
1. The exact result is $1$. So the rule is far too coarse for this $x$, which must be near the sphere. All results for this $x$ and $m$ are useless.
2. At a charge $\Phi(x - s_j)$ is infinite, so $v$ would not be harmonic on $U$ and continuous on $\bar U$. Then the maximum principle does not apply to $v - u$.
3. If the maximum was taken over all of $\partial U$, the error at the center is at most $2 \cdot 10^{-6}$. A maximum over many points makes this only plausible.
:::

::: answer chk:pgn-p4-link
1. The probability is the harmonic function that is $1$ for $|x| = 1$ and $0$ for $|x| = 2$. This is $\frac{2}{|x|} - 1$.
2. It is $\int G(x, y) \, dy$, so $-\Delta u = 1$ on the ball and $u = 0$ on the sphere. Hence $u = \frac16 (1 - |x|^2)$ and $u(0) = \frac16$.
:::

## Exercises

::: solution exr:pgn-harmonic
Let $\delta_{ij}$ be $1$ for $i = j$ and $0$ otherwise. From $\partial_i \Phi = -\frac{1}{n\omega_n} x_i |x|^{-n}$ and $\partial_j |x|^{-n} = -n x_j |x|^{-n-2}$ we get
$$ \partial_j \partial_i \Phi(x) = -\frac{1}{n\omega_n} \Big( \frac{\delta_{ij}}{|x|^n} - \frac{n x_i x_j}{|x|^{n+2}} \Big) . $$
Put $j = i$ and add. The sum of the $\delta_{ii}$ is $n$, and the sum of the $x_i^2$ is $|x|^2$. So $\Delta\Phi = -\frac{1}{n\omega_n} \big( n|x|^{-n} - n|x|^{-n} \big) = 0$.
:::

::: solution exr:pgn-cube-flux
On the sphere $\nabla\Phi \cdot \frac{x}{r} = -\frac{1}{n\omega_n r^{n-1}}$, and the area is $n\omega_n r^{n-1}$. The product is $-1$.

Remove the ball $\bar B(0, \frac12)$ from the cube. On the rest $\nabla\Phi$ has the divergence $0$. By the divergence theorem the flux out of the cube equals the flux out of the sphere, so it is $-1$. The six faces are exchanged by rotations and reflections that do not change $\Phi$. So the flux out of one face is $-\frac16$.
:::

::: solution exr:pgn-quarter-plane
1. For $y_2 = 0$ the point $y$ has the same distance from $(a, b)$ and $(a, -b)$, and the same distance from $(-a, b)$ and $(-a, -b)$. So the quotient is $1$ and the logarithm is $0$. For $y_1 = 0$ the pairs are $(a, b), (-a, b)$ and $(a, -b), (-a, -b)$.
2. The polar angle $\theta$ is harmonic on the quarter-plane, as the imaginary part of the logarithm. It is $0$ on the side $x_2 = 0$ and $\frac\pi2$ on the side $x_1 = 0$. So $u = 1 - \frac{2\theta}{\pi}$ is bounded and has the right values. At $(\sqrt3, 1)$ the angle is $\frac\pi6$, and $u = \frac23$.
:::

::: solution exr:pgn-center
$K(0, y) = \frac{r^2}{n\omega_n r \cdot r^n} = \frac{1}{n\omega_n r^{n-1}}$, which is $1$ divided by the area of the sphere. So Poisson's formula at $x = 0$ is the mean value property. If $x \ne 0$, then $|x - y|$ depends on $y$, and so does $K(x, y)$. So only $x = 0$ has this property.
:::

::: solution exr:pgn-shell
As in @ex:pgn-uniform-ball, the thin shell of radius $s$ adds $\frac{s^2}{\max(s, |x|)} \, ds$. With $\rho = |x|$:

- For $\rho \le a$, $u = \int_a^b s \, ds = \frac{b^2 - a^2}{2}$.
- For $a \le \rho \le b$, $u = \int_a^\rho \frac{s^2}{\rho} \, ds + \int_\rho^b s \, ds = \frac{b^2}{2} - \frac{\rho^2}{6} - \frac{a^3}{3\rho}$.
- For $\rho \ge b$, $u = \int_a^b \frac{s^2}{\rho} \, ds = \frac{b^3 - a^3}{3\rho}$.

The potential is constant in the hollow, so the field is $0$ there. Between the radii the field is $-u' = \frac{\rho}{3} - \frac{a^3}{3\rho^2}$, which increases. Outside it is $\frac{b^3 - a^3}{3\rho^2}$, which decreases. So it is strongest on the outer surface $\rho = b$.
:::

::: solution exr:pgn-symmetry
*Part 1.* For each $x$ the function $h_x$ solves a Dirichlet problem, and by @cor:plp-uniqueness there is only one solution.

*Part 2.* Fix $x$ and write $v(y) = G(x, y)$. As $y \to x$, $\Phi(y - x) \to \infty$ and $h_x$ is bounded, so $v \to \infty$. Hence $v > 0$ on $\bar B(x, \varepsilon) \setminus \{x\}$ for small $\varepsilon$. On $U \setminus \bar B(x, \varepsilon)$ the function $v$ is harmonic. It is continuous on the closure, and on the boundary it is $0$ or positive. The maximum principle gives $v \ge 0$.

Now let $U$ be connected. Then $U \setminus \{x\}$ is connected too, since $n \ge 2$. Suppose that $v(y) = 0$ for some $y \ne x$ in $U$. Then the harmonic function $v \ge 0$ has a minimum at $y$. By @thm:plp-strong-maximum for $-v$ it is $0$ on $U \setminus \{x\}$. But $v > 0$ near $x$.

*Part 3.* Let $x \ne y$, $v = G(x, \cdot)$ and $w = G(y, \cdot)$. Let $\varepsilon$ be so small that the closed balls of radius $\varepsilon$ around $x$ and $y$ are disjoint and lie in $U$. Let $V_\varepsilon$ be $U$ without these balls. Near $\bar V_\varepsilon$ both functions are of class $C^2$, and on $V_\varepsilon$ they are harmonic. On $\partial U$ both are $0$. So the second identity on $V_\varepsilon$ is
$$ 0 = \int_{\partial B(x, \varepsilon)} (v \, \partial_\nu w - w \, \partial_\nu v) \, dS + \int_{\partial B(y, \varepsilon)} (v \, \partial_\nu w - w \, \partial_\nu v) \, dS , $$
where $\nu$ points into the balls. Near $x$ the function $w$ is of class $C^2$, and $v = \Phi(\cdot - x) - h_x$. As in step 2 of the proof of @thm:pgn-representation, the first integral tends to $-w(x)$ as $\varepsilon \to 0$. The part with $h_x$ tends to $0$, since its integrand is bounded. On the second sphere $v$ and $w$ exchange their parts, and the integral tends to $+v(y)$. So $v(y) = w(x)$, which is $G(x, y) = G(y, x)$.
:::

::: solution exr:pgn-harnack-three
First let $u$ be harmonic on an open set around the closed ball. For $|x| = \frac12$ and $|y| = 1$ the distance lies between $\frac12$ and $\frac32$. So
$$ 4\pi K(x, y) = \frac{3/4}{|x - y|^3} \quad \text{lies between} \quad \frac{3/4}{27/8} = \frac29 \quad \text{and} \quad \frac{3/4}{1/8} = 6 . $$
Multiply by $u(y) \ge 0$ and take the mean over the sphere, which is $u(0)$ for the factor $1$. In general apply @prop:pgn-harnack, whose proof uses smaller balls and a limit.

Let $u(x) = \frac{1 - |x|^2}{|x - e_1|^3}$, which is $4\pi K(x, e_1)$. It is positive and harmonic with $u(0) = 1$. At $\frac12 e_1$ it is $\frac{3/4}{1/8} = 6$, and at $-\frac12 e_1$ it is $\frac{3/4}{27/8} = \frac29$.
:::

::: solution exr:pgn-half-ball
1. Let $g(y) = u(y)$ for $|y| = 1$, $y_n \ge 0$, and $g(y) = -u(y^*)$ for $y_n < 0$. Since $u = 0$ for $y_n = 0$, $g$ is continuous. Let $V$ be its Poisson integral. We have $|x^* - y| = |x - y^*|$, and the reflection does not change $dS$. So
$$ V(x^*) = \int K(x^*, y) g(y) \, dS(y) = \int K(x, y^*) g(y) \, dS(y) = \int K(x, y) g(y^*) \, dS(y) = -V(x) . $$
   Hence $V = 0$ for $x_n = 0$. On the boundary of $B^+$ the functions $V$ and $u$ agree. By uniqueness $V = u$ on $B^+$, and $V$ is the extension.
2. The function $V$ is harmonic on the ball, and $V = \partial_n V = 0$ for $x_n = 0$. We show that all derivatives of $V$ are $0$ at the points with $x_n = 0$. Derivatives in the directions $e_1, \dots, e_{n-1}$ of $V$ and of $\partial_n V$ are $0$ there. A derivative with at least two factors $\partial_n$ reduces to these by $\partial_n^2 V = -(\partial_1^2 + \dots + \partial_{n-1}^2) V$, used again and again. So the Taylor series of $V$ at $0$ is $0$. By @prop:plp-analytic and the remark after it, $V = 0$ on the ball.
:::

::: solution exr:pgn-half-ball-green
Let $G$ be the Green's function @eq:pgn-ball-green of the ball, with $r = 1$. We claim that $G^+(x, y) = G(x, y) - G(x^*, y)$ for $x \in B^+$.

As a function of $y$, $G(x^*, y)$ is harmonic on $B^+$ and continuous on $\bar B^+$, since its pole $x^*$ lies below the plane. So $G^+ = \Phi(y - x) - h(y)$ with $h$ continuous on $\bar B^+$ and harmonic on $B^+$. For $|y| = 1$ both terms are $0$. For $y_n = 0$ we have $y = y^*$. The formula of $G$ contains only distances, so $G(x^*, y) = G(x, y^*) = G(x, y)$. So $G^+ = 0$ on the whole boundary of $B^+$, and by uniqueness it is the Green's function.

For $n = 3$ there are four charges: $1$ at $x$, $-\frac{1}{|x|}$ at $\tilde x = \frac{x}{|x|^2}$, $-1$ at $x^*$, and $+\frac{1}{|x|}$ at the reflection of $\tilde x$.
:::

::: solution exr:pgn-kelvin
Let $\rho = |x|$. Then $J_{ij} = \partial_j \sigma_i = \rho^{-2} \big( \delta_{ij} - \frac{2 x_i x_j}{\rho^2} \big)$, with $\delta_{ij}$ equal to $1$ for $i = j$ and $0$ otherwise. The matrix in brackets is a reflection, so $J$ is symmetric and $J J^{\mathsf T} = \rho^{-4} I$. The radial Laplacian (@prop:plp-radial) gives $\Delta \rho^{-2} = (-2)(n - 4) \rho^{-4}$. Hence
$$ \Delta \sigma_i = x_i \, \Delta \rho^{-2} + 2 \, \partial_i \rho^{-2} = \big( {-2(n - 4)} - 4 \big) x_i \rho^{-4} = (4 - 2n) \, x_i \rho^{-4} . $$

Let $w(x) = u(\sigma(x))$, and write $\nabla u$ and $\Delta u$ for the values at $\sigma(x)$. The chain rule gives
$$ \Delta w = \sum_{i, j} (J J^{\mathsf T})_{ij} \, \partial_i \partial_j u + \nabla u \cdot \Delta\sigma = \rho^{-4} \Delta u + (4 - 2n) \rho^{-4} \, x \cdot \nabla u , $$
$$ x \cdot \nabla w = (J x) \cdot \nabla u = -\rho^{-2} \, x \cdot \nabla u . $$
The function $\rho^{2-n}$ is harmonic, with the gradient $(2 - n) \rho^{-n} x$. So
$$ \Delta(\rho^{2-n} w) = \rho^{2-n} \Delta w + 2 (2 - n) \rho^{-n} \, x \cdot \nabla w = \rho^{-n-2} \Delta u + \big( (4 - 2n) - 2(2 - n) \big) \rho^{-n-2} \, x \cdot \nabla u . $$
The last bracket is $0$, and this is @eq:pgn-kelvin-laplacian. The factor $\rho^{-n-2}$ is never $0$, and $\sigma$ maps $U^\circ$ onto $U$. So $\mathcal{K}u$ is harmonic exactly if $u$ is.

Finally $\sigma(\sigma(x)) = x$ and $|\sigma(x)| = \frac1\rho$. So $\mathcal{K}(\mathcal{K}u)(x) = \rho^{2-n} \cdot \rho^{n-2} \, u(x) = u(x)$.
:::

::: solution exr:pgn-half-space
*Harmonic.* By @eq:pgn-gradient, $P(x, y) = -2 \, \partial_n \Phi(x - y)$ for $y$ in the plane. A derivative of a harmonic function is harmonic, so $P$ is harmonic in $x$. Let $x$ stay in a closed ball $\bar B \subset \mathbb{R}^n_+$. There $P$ and its first and second derivatives in $x$ are at most $C (1 + |y|)^{-n}$ in absolute value, with a constant $C$ that depends on $\bar B$. This is integrable on $\mathbb{R}^{n-1}$, and $g$ is bounded. By @thm:mct-parameter-derivative we may differentiate twice under the integral, so $\Delta u = 0$.

*Bounded.* $P > 0$ has the integral $1$ by @eq:pgn-half-space-mass. So $|u| \le \sup|g|$.

*Boundary values.* Let $M = \sup |g|$, $y_0 \in \mathbb{R}^{n-1}$ and $\varepsilon > 0$. Choose $\delta$ with $|g(y) - g(y_0)| \le \varepsilon$ for $|y - y_0| < \delta$. Let $|x - (y_0, 0)| < \frac\delta2$. For $|y - y_0| \ge \delta$ we have $|x - y| \ge |y - y_0| - \frac\delta2 \ge \frac12 |y - y_0|$. So
$$ |u(x) - g(y_0)| \le \varepsilon + 2M \cdot \frac{2 x_n}{n\omega_n} \int_{|y - y_0| \ge \delta} \frac{2^n \, dy}{|y - y_0|^n} . $$
The last integral is finite, since the power $n$ is larger than the dimension $n - 1$. The bound tends to $\varepsilon$ as $x_n \to 0$.

*Uniqueness.* Let $w$ be the difference of two bounded solutions, with $w = 0$ on the plane. By @prop:pgn-reflection with $W = \mathbb{R}^n$ it extends to a harmonic function on $\mathbb{R}^n$, and the extension is bounded. By @cor:plp-liouville it is constant, and the constant is $0$.
:::

::: solution exr:pgn-exterior-ball
1. Let $w$ be the difference of two solutions, and let $\varepsilon > 0$. For large $S$ we have $|w| \le \varepsilon$ on $|x| = S$, and $w = 0$ on $|x| = 1$. The maximum principle on $1 < |x| < S$ gives $|w| \le \varepsilon$ there. Let $S \to \infty$ and then $\varepsilon \to 0$.
2. Let $v$ solve the Dirichlet problem in the unit ball with the data $g$ (@thm:pgn-dirichlet-ball). Let $u = \mathcal{K}v$, so $u(x) = \frac{1}{|x|} v\big( \frac{x}{|x|^2} \big)$ for $|x| \ge 1$. It is harmonic for $|x| > 1$, continuous for $|x| \ge 1$, and equal to $g$ for $|x| = 1$. Since $|v| \le \max|g|$, it tends to $0$ at infinity.
   For $|y| = 1$, @eq:pgn-ratio gives $\big| \frac{x}{|x|^2} - y \big| = \frac{|x - y|}{|x|}$. So
$$ u(x) = \frac{1}{|x|} \cdot \frac{1 - |x|^{-2}}{4\pi} \int \frac{|x|^3 g(y)}{|x - y|^3} \, dS(y) = \frac{|x|^2 - 1}{4\pi} \int_{|y| = 1} \frac{g(y)}{|x - y|^3} \, dS(y) . $$
3. $|x| \, u(x) = v\big( \frac{x}{|x|^2} \big) \to v(0)$, which is the mean of $g$ over the sphere. From far away the sphere looks like a point charge $4\pi v(0)$.
:::

::: solution exr:pgn-punctured-disc
1. Suppose that $u$ is such a function, and let $C = \max u$. For $\varepsilon > 0$ the function $q(x) = \varepsilon \log \frac{1}{|x|}$ is harmonic for $0 < |x| < 1$ and $0$ on the circle. For all small $s$ we have $q \ge C$ on $|x| = s$. The maximum principle on $s < |x| < 1$ gives $u \le q$ there, and so $u \le q$ for $0 < |x| < 1$. Let $\varepsilon \to 0$. Then $u \le 0$ for $0 < |x| < 1$, and by continuity $u(0) \le 0$. This contradicts $u(0) = 1$.
2. By @prop:plp-radial the solution is $\frac{\log |x|}{\log \delta}$. For $\delta = 10^{-6}$ and $|x| = \frac12$ this is $\frac{\log 2}{6 \log 10} = 0.0502$. As $\delta \to 0$ it tends to $0$, but slowly.
:::

::: solution exr:pgn-exterior-cone
1. We may take $\alpha < \pi$. Let $s = \frac12$ and $\beta = r^{1/2} \cos\frac\theta2$. This is the real part of $\sqrt z$, so it is harmonic away from the ray $\theta = \pi$. In $U \cap B(0, \rho)$ we have $|\theta| \le \pi - \alpha$, and the same holds for all points of $\bar U \cap B(0, \rho)$ except $0$. There $\cos\frac\theta2 \ge \cos\frac{\pi - \alpha}{2} > 0$. So $\beta$ is continuous, $0$ at $0$ and positive elsewhere on $\bar U \cap \bar B(0, \frac\rho2)$. It is a barrier near $0$, and @lem:pgn-barrier shows that $0$ is regular.
2. Rotate so that the segment is $\theta = \pi$, $0 \le r \le \rho$. Take $s = \frac14$ and $\beta = r^{1/4} \cos\frac\theta4$. It is harmonic away from the ray $\theta = \pi$, so on $U \cap B(0, \rho)$. It is an even function of $\theta$, so its limits from both sides of the ray agree, and $\beta$ is continuous on $\mathbb{R}^2$. Since $\cos\frac\theta4 \ge \cos\frac\pi4 > 0$, it is positive except at $0$. So it is a barrier near $0$.

In $\mathbb{R}^3$ this fails: @ex:pgn-spine contains a segment that ends at $0$.
:::

::: solution exr:pgn-green-essay
1. For $y \in \partial U$ and small $t > 0$ we have $G(x, y - t\nu) \ge 0 = G(x, y)$. So $\partial_\nu G(x, y) \le 0$. Put $u = 1$ in @eq:pgn-green-solution, with $f = 0$ and $g = 1$. This gives $1 = -\int_{\partial U} \partial_\nu G(x, y) \, dS(y)$, so the total charge is $-1$. The wall takes up exactly the opposite charge.
2. With $\Gamma = 4\pi G$ the formula is $u(x) = -\frac{1}{4\pi} \int_{\partial U} u(y) \, \partial_\nu \Gamma(x, y) \, dS(y)$. By part 1 the value $u(x)$ is a mean of the boundary values. The weight at $y$ is the density of the charge, with the opposite sign, that a unit charge at $x$ draws to $y$. So one experiment with a charge at $x$ gives $u(x)$ for all boundary values.
3. Fix $x$ with $0 < |x| < 1$. Suppose that $h_x$ exists. Let $h$ be the function of @def:pgn-green for the whole ball. Then $w = h_x - h$ is continuous on the closed ball, harmonic for $0 < |y| < 1$ and $0$ on the sphere. For $\varepsilon > 0$ compare $\pm w$ with $\varepsilon (\frac{1}{|y|} - 1)$ as in @ex:pgn-punctured-ball. This gives $w = 0$, also at $0$ by continuity. So $h_x(0) = h(0) = \Phi(x) - G(x, 0)$, where $G$ is the Green's function of the ball, and $G(x, 0) > 0$. But @def:pgn-green asks for $h_x(0) = \Phi(x)$. This is a contradiction. In physical terms a point holds no charge.
:::

::: solution exr:pgn-perron-1923
1. A function $w$ is superharmonic with $w \ge g$ on $\partial U$ exactly if $-w$ belongs to $S_{-g}$. So $\bar u_g = \inf w = -\sup(-w) = -u_{-g}$. By @thm:pgn-perron it is harmonic. If $v \in S_g$ and $w$ is as above, then $v - w$ is subharmonic, and it is at most $0$ on $\partial U$. So $v \le w$ on $U$. Take the supremum over $v$ and the infimum over $w$.
2. By @thm:pgn-regular the problem has a solution $h$. By @thm:pgn-perron, $h = u_g$, and the same theorem for $-g$ gives $-h = u_{-g}$. So $\bar u_g = h = u_g$.
3. There $u_g = 0$, so $\bar u_g \ge 0$. For $\varepsilon > 0$ let $w = \min\big( 1, \varepsilon ( \frac{1}{|x|} - 1 ) \big)$ with $w(0) = 1$. It is continuous on the closed ball and superharmonic on $U$, as a minimum of two harmonic functions. On $\partial U$ it equals $g$. So $0 \le \bar u_g \le w$, and $\varepsilon \to 0$ gives $\bar u_g = 0$.

So both constructions agree here, although the common function does not solve the problem.
:::

::: solution exr:pgn-ellipsoid-square
Let $q = 1 - x_1^2 - \frac{x_2^2}{0.64} - \frac{x_3^2}{0.36}$. It is $0$ on $\partial U$, and $\Delta q = -2 \big( 1 + \frac{1}{0.64} + \frac{1}{0.36} \big)$. The function $x_1^2 + c \, q$ is harmonic for $\frac1c = 1 + \frac{1}{0.64} + \frac{1}{0.36}$, so $c = 0.18725618$. This is also the value at the center.

The program gives these errors, first on the boundary and then inside.

| $k$ | $s = 1.5$ | $s = 2$ | $s = 3$ | $s = 4$ |
| --- | --- | --- | --- | --- |
| $25$ | $8.0 \cdot 10^{-2}$, $6.0 \cdot 10^{-2}$ | $4.3 \cdot 10^{-2}$, $3.5 \cdot 10^{-2}$ | $1.8 \cdot 10^{-2}$, $1.5 \cdot 10^{-2}$ | $8.6 \cdot 10^{-3}$, $7.1 \cdot 10^{-3}$ |
| $50$ | $3.1 \cdot 10^{-2}$, $2.1 \cdot 10^{-2}$ | $1.2 \cdot 10^{-2}$, $9.4 \cdot 10^{-3}$ | $2.9 \cdot 10^{-3}$, $2.2 \cdot 10^{-3}$ | $8.8 \cdot 10^{-4}$, $6.7 \cdot 10^{-4}$ |
| $100$ | $1.2 \cdot 10^{-2}$, $7.5 \cdot 10^{-3}$ | $2.8 \cdot 10^{-3}$, $1.8 \cdot 10^{-3}$ | $2.5 \cdot 10^{-4}$, $1.3 \cdot 10^{-4}$ | $3.6 \cdot 10^{-5}$, $1.7 \cdot 10^{-5}$ |
| $200$ | $2.0 \cdot 10^{-3}$, $1.1 \cdot 10^{-3}$ | $1.9 \cdot 10^{-4}$, $1.0 \cdot 10^{-4}$ | $4.8 \cdot 10^{-6}$, $2.2 \cdot 10^{-6}$ | $2.3 \cdot 10^{-7}$, $1.0 \cdot 10^{-7}$ |

In each case the error inside is smaller than the error on the boundary, as @eq:pgn-error-bound says. For these data the larger surface is better. The solution is a polynomial, so it is harmonic on the whole space, and the potential of far charges is smoother. For $s = 2$ and $k = 200$ the program gives $0.18725632$ at the center.
:::

::: solution exr:pgn-lean-radial
The first derivative of $s \mapsto s^{-1}$ is $-(s^2)^{-1}$ for all real $s$ in Mathlib, where $0^{-1} = 0$. The second derivative at $r > 0$ is $\frac{2}{r^3}$.

```lean
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

theorem one_div_radial {r : ℝ} (hr : 0 < r) :
    deriv (deriv fun s : ℝ => s⁻¹) r + 2 / r * deriv (fun s : ℝ => s⁻¹) r = 0 := by
  have h1 : (deriv fun s : ℝ => s⁻¹) = fun s => -(s ^ 2)⁻¹ := by
    funext s
    exact deriv_inv
  have h : HasDerivAt (fun s : ℝ => -(s ^ 2)⁻¹) (2 / r ^ 3) r := by
    have h2 := HasDerivAt.fun_inv (hasDerivAt_pow 2 r) (by positivity)
    refine HasDerivAt.congr_deriv (HasDerivAt.fun_neg h2) ?_
    norm_num
    field_simp
  rw [h1, h.deriv]
  field_simp
  ring
```

On paper, $w' = -\frac{1}{r^2}$ and $w'' = \frac{2}{r^3}$, so $w'' + \frac2r w' = \frac{2}{r^3} - \frac{2}{r^3} = 0$.
:::
