---
title: The technique of Wiener and Hopf
---

The split into two half-planes works for more than integral equations. It solves boundary value problems where the condition changes its type at one point. Here is a problem of this kind (@fig:whop-mixed). Find $u(x, y)$ for $y > 0$ with
$$ \Delta u = u , \qquad u(x, 0) = e^{-x} \ \text{ for } x > 0 , \qquad \partial_y u(x, 0) = 0 \ \text{ for } x < 0 . $$ {#eq:whop-mixed}
For example, $u$ can be the steady temperature of a thin plate that loses heat through its faces. Its edge is held at the temperature $e^{-x}$ for $x > 0$, and it is insulated for $x < 0$. How much heat goes through the edge near the point 0?

::: figure fig:whop-mixed {fig=n24-whop-mixed width=0.85}
The half-plane with the two boundary conditions, and level lines of the solution $u$. The lines meet the insulated part of the edge at right angles. They end on the other part, where the value $u = e^{-x}$ is given, and they are crowded at the point 0.
:::

## The class of functions

We must say which functions we allow and what the boundary conditions mean. Let $u$ be a function of class $C^2$ for $y > 0$ with
$$ \Delta u = u , \qquad \int_0^\infty \int_{-\infty}^\infty \big( |u|^2 + |\nabla u|^2 \big) \, dx \, dy < \infty . $$ {#eq:whop-energy-class}
We say that $u$ has *finite energy*. Put $m(\omega) = \sqrt{\omega^2 + 1}$.

::: lemma lem:whop-representation (Solutions of finite energy) {lean="none: Mathlib has no boundary values for functions with a finite Dirichlet integral"}
If $u$ is as in @eq:whop-energy-class, then there is a function $A$ on $\mathbb{R}$ with $\int m |A|^2 \, d\omega < \infty$ and
$$ u(x, y) = \frac{1}{2\pi} \int_{-\infty}^\infty A(\omega) \, e^{-m(\omega) y} \, e^{-i\omega x} \, d\omega \qquad (y > 0) . $$ {#eq:whop-representation}
Conversely, for each such $A$ this formula gives a function with the properties @eq:whop-energy-class. In both cases
$$ \int_0^\infty \int_{-\infty}^\infty \big( |u|^2 + |\nabla u|^2 \big) \, dx \, dy = \frac{1}{2\pi} \int_{-\infty}^\infty m(\omega) \, |A(\omega)|^2 \, d\omega . $$ {#eq:whop-energy}
As $y \to 0$, the functions $u(\cdot, y)$ tend in $L^2(\mathbb{R})$ to the function $f$ with $\hat f = A$.
:::

::: proof
The plan: we show that $u$ tends to 0 at $\infty$, and we solve the boundary value problem in $y \ge \delta$ by a formula. By the maximum principle the formula gives $u$. Then $\delta \to 0$.

*Step 1: $u$ is small at $\infty$.* We may assume that $u$ is real. We have $\Delta(u^2) = 2|\nabla u|^2 + 2u^2 \ge 0$. By @prop:green-flux-form in a disc, the derivative in $\varrho$ of the mean of $u^2$ over the circle of radius $\varrho$ about a point is the integral of $\Delta(u^2)$ over the disc, divided by $2\pi\varrho$. So these means increase with $\varrho$, and $u(P)^2$ is at most the mean of $u^2$ over each disc with the center $P$ in the half-plane. Take the radius $\frac\delta2$ and $P = (x, y)$ with $y \ge \delta$. Since $u^2$ is integrable, its integral over these discs tends to 0 as $|P| \to \infty$. So $u(x, y) \to 0$ as $|(x, y)| \to \infty$ in $y \ge \delta$.

*Step 2: a formula.* By Tonelli's theorem $g(x) = u(x, \delta)$ and $g'(x) = \partial_x u(x, \delta)$ are in $L^2(\mathbb{R})$ for almost every $\delta > 0$. For such $\delta$ we have $m \hat g \in L^2$ (@prop:tdis-sobolev-integer). Since $\frac1m \in L^2$, the Cauchy-Schwarz inequality gives $\hat g \in L^1$. Let
$$ w(x, y) = \frac{1}{2\pi} \int_{-\infty}^\infty \hat g(\omega) \, e^{-m(y - \delta)} \, e^{-i\omega x} \, d\omega \qquad (y \ge \delta) . $$
This function is continuous for $y \ge \delta$, and $w(x, \delta) = g(x)$. For $y > \delta$ we can differentiate under the integral, and $\Delta w = (m^2 - \omega^2) w = w$ holds under the integral.

Also $w \to 0$ at $\infty$. To see this, let $\varepsilon > 0$ and take a smooth function $h$ with compact support and $\lVert \hat g - h \rVert_1 < \varepsilon$. This changes $w$ by at most $\varepsilon$ everywhere. For $h$ the integral is at most $\lVert h \rVert_1 e^{-(y - \delta)}$, which is small for large $y$. For $y$ in a bounded interval an integration by parts in $\omega$ shows that it is at most $\frac{C}{|x|}$.

*Step 3: $u = w$.* The difference $D = u - w$ is continuous for $y \ge \delta$, is 0 for $y = \delta$, tends to 0 at $\infty$, and satisfies $\Delta D = D$. If its real part were positive somewhere, it would have a positive maximum at a point with $y > \delta$. There $\Delta \operatorname{Re} D \le 0$, but also $\Delta \operatorname{Re} D = \operatorname{Re} D > 0$. This is impossible. We argue in the same way for $-\operatorname{Re} D$ and for the imaginary part, so $D = 0$.

*Step 4: $\delta \to 0$.* Write $g_\delta$ for $u(\cdot, \delta)$. For two values $\delta < \delta'$ as in Step 2, the formula for $w$ at $y = \delta'$ gives $\hat g_{\delta'} = \hat g_\delta e^{-m(\delta' - \delta)}$. So $A = \hat g_\delta e^{m\delta}$ does not depend on $\delta$, and @eq:whop-representation holds for $y \ge \delta$ with arbitrarily small $\delta$. By Plancherel's theorem in $x$
$$ \int_\delta^\infty \int_{-\infty}^\infty \big( |u|^2 + |\nabla u|^2 \big) \, dx \, dy = \frac{1}{2\pi} \int_{-\infty}^\infty (1 + \omega^2 + m^2) \, |A|^2 \, \frac{e^{-2m\delta}}{2m} \, d\omega = \frac{1}{2\pi} \int_{-\infty}^\infty m \, |A|^2 e^{-2m\delta} \, d\omega . $$
For $\delta \to 0$ monotone convergence gives @eq:whop-energy, and the right side is finite.

*The converse.* If $\int m|A|^2 \, d\omega < \infty$, then for $y > 0$ the factor $e^{-my}$ allows all derivatives under the integral, and $\Delta u = u$. The last computation gives @eq:whop-energy. Finally, $\widehat{u(\cdot, y)} - A = (e^{-my} - 1)A$ tends to 0 in $L^2$ by dominated convergence.
:::

So $f(x) = u(x, 0)$ exists as a limit in $L^2(\mathbb{R})$. The derivative $\partial_y u(\cdot, y)$ has the transform $-m A e^{-my}$, and this need not have a limit in $L^2$. But for each smooth $\varphi$ with compact support the numbers $\int \partial_y u(x, y) \varphi(x) \, dx$ have a limit as $y \to 0$. It is $-\frac{1}{2\pi} \int m(\omega) A(\omega) \hat\varphi(-\omega) \, d\omega$. So we can say what a solution is.

::: definition def:whop-mixed (Solution of the mixed problem) {lean="none: rests on lem:whop-representation"}
A function $u$ with the properties @eq:whop-energy-class *solves the mixed problem* @eq:whop-mixed if

1. its boundary function $f$ satisfies $f(x) = e^{-x}$ for almost all $x > 0$;
2. $\int \partial_y u(x, y) \, \varphi(x) \, dx \to 0$ as $y \to 0$ for each $\varphi \in C_c^\infty(-\infty, 0)$.
:::

## The technique

Two functions on the boundary are unknown: the flux $q(x) = -\partial_y u(x, 0)$ for $x > 0$, and the boundary value $f(x)$ for $x < 0$. To find them, we assume for the moment that both are integrable. The theorem below does not need this assumption. Let
$$ H(\omega) = \int_0^\infty q(x) \, e^{i\omega x} \, dx , \qquad F_-(\omega) = \int_{-\infty}^0 f(x) \, e^{i\omega x} \, dx . $$
Then $H$ is bounded and continuous for $\operatorname{Im} \omega \ge 0$ and holomorphic for $\operatorname{Im} \omega > 0$, and $F_-$ has these properties in the lower half-plane. The function $e^{-x}$ on $(0, \infty)$ has the transform $\frac{i}{\omega + i}$. By @eq:whop-representation the transform of the flux is $m$ times the transform of the boundary function:
$$ H(\omega) = \sqrt{\omega^2 + 1} \, \Big( \frac{i}{\omega + i} + F_-(\omega) \Big) , \qquad \omega \in \mathbb{R} . $$ {#eq:whop-technique}
This is one equation with two unknown functions, as in @eq:whop-half-line-transform. The **Wiener-Hopf technique** solves it in four moves.

*Factor.* We take the principal branch of each square root. Then $\sqrt{\omega + i}$ is holomorphic for $\operatorname{Im} \omega > -1$ and $\sqrt{\omega - i}$ for $\operatorname{Im} \omega < 1$. For real $\omega$ the numbers $\omega + i$ and $\omega - i$ have opposite arguments, so $\sqrt{\omega^2 + 1} = \sqrt{\omega + i} \sqrt{\omega - i}$. We divide by the factor of the upper half-plane:
$$ \frac{H(\omega)}{\sqrt{\omega + i}} = \sqrt{\omega - i} \, F_-(\omega) + \frac{i \sqrt{\omega - i}}{\omega + i} . $$

*Split.* The last term is holomorphic in the lower half-plane except for a pole at $-i$. At this point $\sqrt{\omega - i} = \sqrt{-2i} = 1 - i$, and $i(1 - i) = 1 + i$. So we move the pole to the left side:
$$ \frac{H(\omega)}{\sqrt{\omega + i}} - \frac{1 + i}{\omega + i} = \sqrt{\omega - i} \, F_-(\omega) + i \, \frac{\sqrt{\omega - i} - (1 - i)}{\omega + i} . $$ {#eq:whop-technique-split}

*Continue.* The left side is holomorphic in the upper half-plane, and the right side is holomorphic in the lower one. They agree on the real line. So together they are an entire function $E$, by the argument in the proof of @prop:whop-unique-factors.

*Use the growth.* The left side is bounded, and the right side is at most $C(1 + |\omega|)^{1/2}$. So $E$ is a polynomial (@prop:cif-polynomial-growth), and its growth is less than that of $\omega$. Hence $E$ is constant. The left side tends to 0 as $|\omega| \to \infty$ in the upper half-plane, so $E = 0$.

The left side of @eq:whop-technique-split is now 0, and this gives the flux:
$$ H(\omega) = \frac{1 + i}{\sqrt{\omega + i}} . $$ {#eq:whop-flux-transform}
For $x^{-1/2} e^{-x}$ on $(0, \infty)$ the transform is $\Gamma(\frac12) (1 - i\omega)^{-1/2} = \sqrt\pi \, e^{i\pi/4} / \sqrt{\omega + i}$, because $1 - i\omega = -i(\omega + i)$. Since $1 + i = \sqrt2 \, e^{i\pi/4}$, the flux is $q(x) = \sqrt{\frac2\pi} \, x^{-1/2} e^{-x}$.

The solution itself has the transform $A = \frac Hm$ on the boundary. The inverse transform leads to the *complementary error function* $\operatorname{erfc}(s) = \frac{2}{\sqrt\pi} \int_s^\infty e^{-t^2} \, dt$. We do not compute it, because the result can be checked directly.

## The theorem

::: theorem thm:whop-mixed-problem (The mixed problem) {lean="none: rests on lem:whop-representation"}
There is exactly one $u$ with finite energy that solves the mixed problem @eq:whop-mixed. With $r = \sqrt{x^2 + y^2}$ it is
$$ u(x, y) = e^{-x} \operatorname{erfc} \sqrt{r - x} . $$ {#eq:whop-mixed-solution}
For $x < 0$ its boundary value is $e^{|x|} \operatorname{erfc} \sqrt{2|x|}$. For $x > 0$ the derivative $\partial_y u(x, 0)$ exists, and
$$ -\partial_y u(x, 0) = \sqrt{\frac{2}{\pi x}} \, e^{-x} . $$ {#eq:whop-flux}
:::

::: proof
The plan: for the uniqueness we test the second condition with the difference of two solutions itself, and this gives the energy. For the existence we check the formula.

*Step 1: uniqueness.* Let $u$ be the difference of two solutions, with the boundary function $f$ and $A = \hat f$. Then $f = 0$ almost everywhere on $(0, \infty)$, and
$$ \int_{-\infty}^\infty m(\omega) \, A(\omega) \, \hat\varphi(-\omega) \, d\omega = 0 \qquad \text{for all } \varphi \in C_c^\infty(-\infty, 0) . $$ {#eq:whop-test}
If $\varphi$ is the complex conjugate of $\psi$, then $\hat\varphi(-\omega)$ is the complex conjugate of $\hat\psi(\omega)$. We claim that there are functions $\psi_j \in C_c^\infty(-\infty, 0)$ with $\int m |\hat\psi_j - A|^2 \, d\omega \to 0$. By @eq:whop-test and the Cauchy-Schwarz inequality this gives $\int m |A|^2 \, d\omega = 0$, so $u = 0$.

We build $\psi_j$ in three steps, and each one makes a small error in this norm. First we move $f$ to the left: $f(x + \varepsilon)$ has the transform $e^{-i\omega\varepsilon} A$, and $\int m |e^{-i\omega\varepsilon} - 1|^2 |A|^2 \, d\omega \to 0$ by dominated convergence. This function is 0 for $x > -\varepsilon$. Second, we take the convolution with a smooth function $\varrho_\eta \ge 0$ with $\int \varrho_\eta = 1$ that is 0 outside $(-\eta, \eta)$, with $\eta < \varepsilon$. The transform is multiplied by $\hat\varrho_\eta$, which is bounded by 1 and tends to 1 as $\eta \to 0$. The result $\psi$ is smooth, it is 0 for $x > -\varepsilon + \eta$, and $\psi$ and $\psi'$ are in $L^2$. Third, let $\chi$ be a smooth function with compact support and $\chi = 1$ near 0. Then $\chi(\frac xR) \psi$ tends to $\psi$ in $L^2$ as $R \to \infty$, and so does the derivative. Since $m \le 1 + \omega^2$, the integral with $m$ is at most $2\pi$ times the sum of the squares of these two $L^2$ norms.

*Step 2: the equation.* Let $s = \sqrt{r - x}$. In polar coordinates $r - x = 2r \sin^2 \frac\theta2$, so $s = \sqrt{2r} \, \sin \frac\theta2$. This is $\sqrt2$ times the imaginary part of the holomorphic function $\sqrt z$ with $z = x + iy$. Hence $\Delta s = 0$. The derivative of $\sqrt z$ is $\frac{1}{2\sqrt z}$, so
$$ |\nabla s|^2 = \frac{2}{4|z|} = \frac{1}{2r} , \qquad \partial_x s = \sqrt2 \operatorname{Im} \frac{1}{2\sqrt z} = -\frac{\sin(\theta/2)}{\sqrt{2r}} = -\frac{s}{2r} . $$
The function $F(s) = \operatorname{erfc}(s)$ satisfies $F'' = -2sF'$. For $u = e^{-x} F(s)$ we get
$$ \Delta u = e^{-x} \big( F - 2F' \, \partial_x s + F'' \, |\nabla s|^2 + F' \, \Delta s \big) = e^{-x} \Big( F + \frac{sF'}{r} - \frac{2sF'}{2r} \Big) = u . $$

*Step 3: finite energy.* For $s \ge 0$ we have $\operatorname{erfc}(s) \le e^{-s^2}$, because $s^2 + t^2 \le (s + t)^2$ for $t \ge 0$. So $0 < u \le e^{-x - (r - x)} = e^{-r}$. Also $|F'(s)| = \frac{2}{\sqrt\pi} e^{-s^2}$, and
$$ |\nabla u| \le u + e^{-x} |F'(s)| \, |\nabla s| \le e^{-r} \Big( 1 + \frac{2}{\sqrt\pi} \cdot \frac{1}{\sqrt{2r}} \Big) . $$
The square of this is integrable over the half-plane, since $\frac1r$ is integrable near 0 in the plane.

*Step 4: the boundary conditions.* Let $y \to 0$. For $x > 0$ we have $s \to 0$ and $u \to e^{-x}$. For $x < 0$ we have $s \to \sqrt{2|x|}$. Since $u \le e^{-|x|}$, the convergence is also in $L^2(\mathbb{R})$, so the boundary function is $f(x) = e^{-x}$ for $x > 0$. This is the first condition. Near a point $(x, 0)$ with $x < 0$ the formula @eq:whop-mixed-solution defines a smooth function that is even in $y$. So $\partial_y u(x, y) \to 0$ as $y \to 0$, uniformly on each compact subset of $(-\infty, 0)$. This is the second condition.

*Step 5: the flux.* For $x > 0$ and $y \to 0$ we have $\theta \to 0$ and
$$ \partial_y s = \sqrt2 \operatorname{Im} \frac{i}{2\sqrt z} = \frac{\cos(\theta/2)}{\sqrt{2r}} \to \frac{1}{\sqrt{2x}} , \qquad \partial_y u = e^{-x} F'(s) \, \partial_y s \to -\frac{2}{\sqrt\pi} \cdot \frac{e^{-x}}{\sqrt{2x}} . $$
This is @eq:whop-flux.
:::

@fig:whop-flux shows the two boundary functions of the solution, the flux and the value.

::: figure fig:whop-flux {fig=n24-whop-flux width=0.85}
Left: the flux $\sqrt{2/(\pi x)} \, e^{-x}$ through the edge for $x > 0$. For $x < 0$ the flux is 0. Right: the boundary value of $u$, which is $e^{-x}$ for $x > 0$ and $e^{|x|} \operatorname{erfc} \sqrt{2|x|}$ for $x < 0$. It is continuous at 0 with the value 1, but its slope on the left is infinite.
:::

At the point 0 the flux is infinite like $x^{-1/2}$, and $u \approx 1 - \frac{2}{\sqrt\pi} \sqrt{2r} \sin \frac\theta2$. The crack of @sec:siec-hypersingular has the same square root at its tip. In both problems the condition on the boundary changes its type at one point, and the exponent $\frac12$ comes from this change.

::: pitfall pit:whop-energy (Without the energy there are more solutions)
The function $v = r^{-1/2} e^{-r} \sin \frac\theta2$ satisfies $\Delta v = v$. It is 0 for $x > 0$, $y = 0$, and $\partial_y v = 0$ for $x < 0$, $y = 0$. So $u + cv$ satisfies all three conditions of @eq:whop-mixed at each point with $y > 0$ or $x \ne 0$. But $|\nabla v|$ grows like $r^{-3/2}$ at 0, and its square is not integrable there. In the technique $v$ belongs to a constant $E \ne 0$. Its flux is not integrable at 0, so our assumption on $q$ excluded it. In such problems the condition at the edge point is a part of the problem.
:::

::: example ex:whop-mixed-slow (A boundary value that decreases more slowly)
Let $0 < c < 1$, and replace $e^{-x}$ by $e^{-cx}$ in @eq:whop-mixed. The pole moves from $-i$ to $-ic$. The number to move to the left side is $i \sqrt{-ic - i} = \sqrt{1 + c} \, e^{i\pi/4}$, so
$$ H(\omega) = \sqrt{1 + c} \, e^{i\pi/4} \, \frac{\sqrt{\omega + i}}{\omega + ic} = \sqrt{1 + c} \, \frac{e^{i\pi/4}}{\sqrt{\omega + i}} \Big( 1 + \frac{i(1 - c)}{\omega + ic} \Big) . $$
A product of transforms is the transform of a convolution. So under the assumptions of the technique the flux is
$$ q(x) = \sqrt{1 + c} \left( \frac{e^{-x}}{\sqrt{\pi x}} + \sqrt{1 - c} \; e^{-cx} \operatorname{erf} \sqrt{(1 - c)x} \right) , \qquad \operatorname{erf} = 1 - \operatorname{erfc} . $$ {#eq:whop-flux-slow}
For $c \to 1$ this is @eq:whop-flux. For large $x$ it is close to $\sqrt{1 - c^2} \, e^{-cx}$, the flux of the solution $e^{-cx - \sqrt{1 - c^2} \, y}$ that does not know about the insulated part. For $c = \frac12$ the quotient of the two is 2.6482 at $x = 0.1$, 1.1666 at $x = 1$ and 1.0085 at $x = 4$.
:::

## Sommerfeld's half-plane

The best known problem of this kind is from optics. A plane wave meets a screen that covers a half-line of the plane. One looks for $u$ with $\Delta u + k^2 u = 0$ outside the screen and $u = 0$ on it. Far away, $u$ must be the sum of the incident wave, the reflected wave where there is one, and a wave that decreases. Sommerfeld solved it in 1896 [@sommerfeld1896]. His solution is a contour integral, and he found it with solutions of the equation on a Riemann surface; [@merzon2021] gives the formula. The later literature also solves it with the technique of this section. The function to factor is then $\sqrt{\omega^2 - k^2}$, with zeros on the real line. One treats it as a limit of problems with a complex $k$. We do not carry this out.

::: check chk:whop-technique
1. The boundary value on $x > 0$ is $2e^{-x}$ instead of $e^{-x}$, and $\partial_y u = 0$ for $x < 0$. Find $u$. What is the total flux $\int_0^\infty q(x) \, dx$?
2. In the step "use the growth", what would we know about $E$ if we knew only $|H(\omega)| \le C(1 + |\omega|)$?
3. Show with @eq:whop-energy that $\int \int (|u|^2 + |\nabla u|^2) \, dx \, dy = \int_0^\infty q(x) \, e^{-x} \, dx$ for the solution of @thm:whop-mixed-problem. Compute the value.
:::
