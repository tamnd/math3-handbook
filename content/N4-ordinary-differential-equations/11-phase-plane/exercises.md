---
title: Exercises
---

::: exercise exr:phpl-nullclines-three {level=1}
For each system find the nullclines and the equilibria, and give the signs of $x'$ and $y'$ in each region into which the nullclines cut the plane or the quadrant.

1. $x' = x - y$, $y' = 1 - x^2$.
2. $x' = y$, $y' = -x - y$.
3. $x' = x (1 - x - y)$, $y' = y (x - \frac12)$ on the closed quadrant $x, y \ge 0$.
:::

::: exercise exr:phpl-pendulum-energy {level=1}
Consider the pendulum $x'' + \sin x = 0$.

1. Show that $E = \frac12 y^2 - \cos x$ with $y = x'$ is constant along each solution.
2. The pendulum starts at the bottom, $x(0) = 0$, with the velocity $y(0) = 1$. How far does it swing?
3. For which velocities $y(0)$ at the bottom does it go over the top? Which level of $E$ contains the separatrices?
:::

::: exercise exr:phpl-saddle-index {level=1}
Let $\gamma(s) = (\cos 2\pi s, \sin 2\pi s)$ be the unit circle.

1. Compute $I_{\mathbf{f}}(\gamma)$ from @def:phpl-index-curve for $\mathbf{f}(x, y) = (x, -y)$, by writing down a continuous angle of $\mathbf{f} \circ \gamma$.
2. Do the same for $\mathbf{f}(x, y) = (y, x)$, a saddle whose separatrices are the diagonals.
3. Compare both results with @prop:phpl-index-types.
:::

::: exercise exr:phpl-duffing-hand {level=2}
Consider the undamped Duffing equation $x'' = x - x^3$, as the system $x' = y$, $y' = x - x^3$.

1. Find the potential $V$, the equilibria and their types, and draw the graph of $V$.
2. Draw the portrait by hand from the levels of the energy, as in @fig:phpl-potential. Which orbits form the figure eight, and where do they meet the $x$-axis?
3. Describe the orbits with $E < 0$ and with $E > 0$, and the motion of the ball on them.
4. Draw the portrait with a program, for example with `Portrait` of the Go package `phase`, and compare. Then add the damping of @eq:phpl-duffing and compare with @fig:phpl-duffing.
:::

::: exercise exr:phpl-lv-averages {level=2}
Consider $x' = x(4 - 2y)$, $y' = y(-3 + x)$.

1. Find the equilibrium $\mathbf{p}$ in the open quadrant and the first integral $H$ of @eq:phpl-lv-integral.
2. Find the averages of $x$ and $y$ along each cycle, and explain why they do not depend on the cycle.
3. Find the Jacobian matrix at $\mathbf{p}$ and its eigenvalues, and estimate the period of the small cycles.
4. Show that the average of $x'/x$ over a period is $0$, and use this to give a second proof of the average of $y$.
:::

::: exercise exr:phpl-dulac-find {level=2}
Consider $x' = y$, $y' = -x - y + x^2 + y^2$.

1. Compute the divergence of the field. Why does @thm:phpl-dulac with $B = 1$ not rule out closed orbits?
2. Try $B = e^{kx}$ and find $k$ such that $\operatorname{div}(B \mathbf{f})$ has one sign on the whole plane.
3. Conclude that the system has no closed orbit, and check that the equilibria are a stable focus and a saddle.
:::

::: exercise exr:phpl-small-period {level=2}
Let $V$ be a potential with a minimum at $0$, and let $T$ be the period of the orbit of $x'' = -V'(x)$ through $(a, 0)$, given by @eq:phpl-period.

1. For $V(x) = \frac12 \omega^2 x^2$ show that $T = 2\pi / \omega$ for every amplitude $a > 0$.
2. For $V(x) = \frac14 x^4$ show with the substitution $x = a u$ that $T = \frac{4\sqrt2}{a} \int_0^1 \frac{du}{\sqrt{1 - u^4}}$. What happens to the period of small oscillations?
3. For $V$ of class $C^3$ with $V'(0) = 0$ and $V''(0) = \omega^2 > 0$, show that $T \to 2\pi/\omega$ as $a \to 0$. Why does this not contradict part 2?
:::

::: exercise exr:phpl-index-higher {level=2}
Compute the index of the equilibrium $\mathbf{0}$ for each field, written with $z = x + iy$.

1. $\mathbf{f}(z) = \bar z^2$, that is $(x^2 - y^2, -2xy)$.
2. $\mathbf{f}(z) = z^n$ and $\mathbf{f}(z) = \bar z^n$ for an integer $n \ge 1$.
3. $\mathbf{f}(x, y) = (x^2, -y)$. Draw the field near $\mathbf{0}$.
4. Why does none of these contradict @prop:phpl-index-types?
:::

::: exercise exr:phpl-lienard {level=2}
Consider $x'' + g(x) x' + x = 0$ with $g$ of class $C^1$, as the system $x' = y$, $y' = -x - g(x) y$.

1. Show that there is no closed orbit when $g > 0$ everywhere.
2. Rayleigh's equation $x'' - (1 - x'^2) x' + x = 0$ has the system $x' = y$, $y' = -x + y - y^3$. Show that a closed orbit must surround $\mathbf{0}$ and cannot lie in the strip $|y| < 1/\sqrt3$.
3. Show that the van der Pol equation and Rayleigh's equation are related: if $x$ solves Rayleigh's equation, then $u = \sqrt3 \, x'$ solves $u'' - (1 - u^2) u' + u = 0$.
:::

::: exercise exr:phpl-compute {level=2 compute=true}
Draw the portrait of a planar system of your choice, with its nullclines and its separatrices, by a program: your own Runge-Kutta solver with @alg:phpl-portrait, or the Go package `phase`. A good first choice is the damped pendulum $x' = y$, $y' = -\sin x - \frac12 y$ on $[-2\pi, 2\pi] \times [-3.5, 3.5]$.

1. Find the equilibria, their Jacobian matrices and their types.
2. Draw the nullclines, orbits from a grid, and the four separatrices of each saddle, traced from the saddle along the eigenvectors forward and backward in time.
3. Check the index of a small circle around each equilibrium with `Index` and `Circle`.
4. For the damped pendulum, find the smallest velocity $y_0$ such that the pendulum that starts at $(0, y_0)$ goes over the top.
:::

::: exercise exr:phpl-lean {level=2 lean=true}
Prove in Lean, with `HasDerivAt` and `ring`, that the energy $H(x, y) = \frac12 y^2 - \cos x$ of the pendulum has the derivative $0$ along each solution of $x' = y$, $y' = -\sin x$, and deduce that it is constant along each solution defined on $\mathbb{R}$.
:::

::: lean exr:phpl-lean
:::

::: exercise exr:phpl-lv-logistic {level=3}
Consider the prey with a logistic term, $x' = x(a - e x - b y)$, $y' = y(-c + d x)$ with $a, b, c, d, e > 0$ and $a d > c e$.

1. Show that the system has exactly one equilibrium $\mathbf{p} = (x^*, y^*)$ in the open quadrant $Q$.
2. Let $H(x, y) = d(x - x^* \log x) + b(y - y^* \log y)$. Show that $\frac{d}{dt} H(x(t), y(t)) = -d e (x - x^*)^2$ along each solution in $Q$.
3. Show that each solution that starts in $Q$ stays in a compact subset of $Q$ and exists for all $t \ge 0$.
4. Show with part 2 that there is no closed orbit in $Q$, without @thm:phpl-dulac.
:::

::: exercise exr:phpl-fta {level=3}
Let $p(z) = z^n + a_{n-1} z^{n-1} + \dots + a_0$ be a polynomial with complex coefficients and $n \ge 1$, read as a field on $\mathbb{R}^2 = \mathbb{C}$.

1. Show that $|p(z) - z^n| < |z^n|$ on the circle $|z| = R$ when $R > 1 + |a_0| + \dots + |a_{n-1}|$.
2. Show with @thm:phpl-index-homotopy that the circle of radius $R$ has the index $n$ with respect to $p$.
3. Deduce from @cor:phpl-index-disc that $p$ has a zero.
4. For $p(z) = z^2 + 1$ find the index of each zero with @prop:phpl-index-types, and check @thm:phpl-index-sum.
:::

::: exercise exr:phpl-orbit-count {level=3}
Let $\mathbf{f}$ be of class $C^2$ on $\mathbb{R}^2$ with finitely many equilibria, all with $\det D\mathbf{f} \ne 0$.

1. A closed orbit $\Gamma$ is run clockwise. Let $\gamma$ be its parametrization the other way round. Show that $I_{\mathbf{f}}(\gamma) = 1$.
2. Show that a closed orbit surrounds an odd number of equilibria, exactly one more of index $+1$ than of index $-1$.
3. For $x' = y$, $y' = x - x^3$ of @exr:phpl-duffing-hand, which sets of equilibria can a closed orbit surround? Compare with the closed orbits you found there.
4. Find the equilibria of $x' = x^2 - 1$, $y' = -y(x^2 + 1)$ and their indices. Which closed orbits does @thm:phpl-orbit-encloses still allow? Rule them out.
:::

::: exercise exr:phpl-dulac-annulus {level=3}
Let $D = \{ \mathbf{x} : r_1 < \lVert \mathbf{x} - \mathbf{c} \rVert < r_2 \}$ be a ring in $W$, and let $B$ be a Dulac function for $\mathbf{f}$ on $D$. You may use that two disjoint simple closed curves in $D$ that both surround the hole bound a ring $A \subset D$ between them, and that Green's theorem holds on $A$ with both boundary curves.

1. Show that a closed orbit in $D$ surrounds the hole $\lVert \mathbf{x} - \mathbf{c} \rVert \le r_1$.
2. Show that $D$ contains at most one closed orbit.
3. Show that the unit circle is the only closed orbit of @eq:phpl-ring in the region $r > 1/\sqrt2$.
:::

::: exercise exr:phpl-hopf {level=3}
This exercise proves @lem:phpl-hopf by the method of Hopf [@hopf1935]. Let $\gamma \colon [0, 1] \to \mathbb{R}^2$ be as in the lemma, extended to $\mathbb{R}$ with the period $1$. Choose the parameter so that $\gamma(0)$ has the smallest $y$-coordinate on the curve. Then $\gamma'(0)$ is horizontal. Take the counterclockwise case, in which $\gamma'(0)$ points to the right. Let $T = \{ (s, t) : 0 \le s \le t \le 1 \}$, and let
$$ F(s, t) = \frac{\gamma(t) - \gamma(s)}{\lVert \gamma(t) - \gamma(s) \rVert} \ \text{for} \ s < t , \ (s, t) \ne (0, 1) , \qquad F(s, s) = \frac{\gamma'(s)}{\lVert \gamma'(s) \rVert} , \qquad F(0, 1) = -\frac{\gamma'(0)}{\lVert \gamma'(0) \rVert} . $$

1. Show that $F \colon T \to S^1$ is continuous.
2. Show that the winding number of $\gamma'$ is the change of a continuous angle of $F$ along the diagonal from $(0, 0)$ to $(1, 1)$, divided by $2\pi$, and that it equals the change along the two sides from $(0, 0)$ to $(0, 1)$ and from $(0, 1)$ to $(1, 1)$.
3. Show that on the first side $F$ lies in the closed upper half plane and runs from $(1, 0)$ to $(-1, 0)$, and on the second side in the closed lower half plane from $(-1, 0)$ to $(1, 0)$. Conclude that the winding number is $1$.
4. How does the clockwise case follow?
:::

::: exercise exr:phpl-volterra-paper {level=4 source=volterra1926}
Volterra's note in Nature [@volterra1926] explains the fish catches of the Adriatic during the First World War.

1. Read the note and write its two equations for the prey and the predators in the notation of @def:phpl-lotka-volterra.
2. State his three laws, and say which parts of @thm:phpl-lotka-volterra prove the first two.
3. Fishing removes both species in proportion to their numbers, at the rate $\varepsilon$ with $0 < \varepsilon < a$. Write the new system, and show that the average of the prey rises from $c/d$ to $(c + \varepsilon)/d$ and that of the predators falls from $a/b$ to $(a - \varepsilon)/b$. This is his third law.
4. Explain with part 3 why the share of the predators in the catches rose while there was less fishing.
:::

::: exercise exr:phpl-lotka-paper {level=4 source=lotka1925}
Lotka treats a host and a parasite in Chapter VIII of his book [@lotka1925].

1. Read the chapter and write his two equations in the notation of @def:phpl-lotka-volterra. What do the four constants mean for the host and the parasite?
2. Lotka finds the integral curves by separating the variables. Derive @eq:phpl-lv-integral in this way from $\frac{dy}{dx} = \frac{y(-c + d x)}{x(a - b y)}$.
3. He finds the period of small oscillations from the linear equations near $\mathbf{p}$. Show that it is $2\pi / \sqrt{a c}$.
4. Compare this period with the periods of @ex:phpl-lv-numbers. Does the period of a cycle depend on its size?
:::
