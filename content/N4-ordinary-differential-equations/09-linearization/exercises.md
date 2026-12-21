---
title: Exercises
---

::: exercise exr:lzn-jacobians {level=1}
Find all equilibria of each system, the Jacobian matrix at each of them, and the type of the linearization (@thm:lsys-classification).

1. $x' = y$, $y' = x - x^3$.
2. $x' = x(2 - x - y)$, $y' = y(x - 1)$.
3. $x' = y - x^2$, $y' = x - y$.
:::

::: exercise exr:lzn-damped-pendulum {level=1}
For the pendulum @eq:lzn-pendulum with $c \ge 0$, find the linearization at each equilibrium $(k\pi, 0)$, $k \in \mathbb{Z}$, and its type for $c = 0$, $0 < c < 2$, $c = 2$ and $c > 2$. Which of the equilibria are hyperbolic?
:::

::: exercise exr:lzn-hyperbolic {level=1}
Is the origin a hyperbolic equilibrium? If it is, what does @thm:lzn-hartman-grobman say about it?

1. $x' = -x + y^2$, $y' = -2y + x^2$.
2. $x' = y$, $y' = -x^3 - y$.
3. $x' = x(1 - y)$, $y' = y(x - 1)$, at the equilibrium $(1, 1)$ in place of the origin.
4. $x' = \sin(x + y)$, $y' = e^x - 1$.
:::

::: exercise exr:lzn-lotka-volterra {level=1}
The predator-prey system of Lotka and Volterra with positive constants $a$, $b$, $c$, $d$ is $x' = x(a - b y)$, $y' = y(-c + d x)$.

1. Find the two equilibria in the closed quadrant and their linearizations.
2. Show that the equilibrium inside the quadrant is not hyperbolic.
3. Show that $H(x, y) = d x - c \ln x + b y - a \ln y$ is constant along solutions in the open quadrant. Chapter 11 uses $H$ to show that the orbits there are closed curves.
:::

::: exercise exr:lzn-competition-rates {level=2}
Two species compete according to $x' = x(1 - x - a y)$, $y' = y(1 - b x - y)$ with $a, b > 0$ and $ab \ne 1$.

1. Find the equilibria on the axes and their types.
2. Show that there is an equilibrium $(x^*, y^*)$ inside the quadrant exactly when $1 - a$ and $1 - b$ have the same sign as $1 - ab$, and find it.
3. Show that its Jacobian matrix has the trace $-(x^* + y^*)$ and the determinant $x^* y^* (1 - ab)$.
4. Classify it for $a = b = \frac12$ and for $a = b = 2$. In which case can the two species live together?
:::

::: exercise exr:lzn-sir-threshold {level=2}
Consider the SIR model @eq:lzn-sir with $\rho = \gamma / \beta$ and the start $(S_0, I_0)$ with $S_0, I_0 > 0$.

1. Show that if $S_0 > \rho$, the largest value of $I$ is $I_{\max} = I_0 + S_0 - \rho \ln S_0 - \rho + \rho \ln \rho$.
2. Show that $I(t) \to 0$ and that $S(t)$ tends to a limit $S_\infty > 0$, which solves $S_\infty - \rho \ln S_\infty = I_0 + S_0 - \rho \ln S_0$.
3. For $\beta = 0.5$, $\gamma = 0.2$, $S_0 = 0.99$ and $I_0 = 0.01$, compute $I_{\max}$ and $S_\infty$, the latter by Newton's method.
:::

::: exercise exr:lzn-stable-manifold {level=2}
Consider $x' = x$, $y' = -y + x^2$.

1. Solve the system with $(x(0), y(0)) = (x_0, y_0)$.
2. Find the stable and the unstable set of the origin, and check that they are tangent to the eigenvector lines.
3. Find a conjugacy of the form $\mathbf{h}(x, y) = (x, y + c x^2)$ between the system and its linearization.
:::

::: exercise exr:lzn-hopf-polar {level=2}
1. Solve $r' = \mu r - r^3$ with $r(0) = r_0 > 0$ for $\mu > 0$. Hint: $w = r^{-2}$ solves a linear equation. Show that $r(t) \to \sqrt\mu$.
2. For the subcritical system $r' = \mu r + r^3$, $\theta' = 1$ with $\mu < 0$, find the periodic orbit, and show that the solutions inside it tend to $\mathbf{0}$ and those outside it are unbounded.
3. What happens in the subcritical system for $\mu > 0$?
:::

::: exercise exr:lzn-saddle-node {level=2}
Consider @eq:lzn-saddle-node at $r = 0$, that is $x' = -x^2$, $y' = -y$.

1. Solve the system.
2. Find the stable set of $\mathbf{0}$, and show that some solutions starting arbitrarily close to $\mathbf{0}$ are unbounded.
3. Draw the phase portrait, and compare it with the portraits for $r < 0$ and $r > 0$.
:::

::: exercise exr:lzn-flow-derivative {level=2}
For @eq:lzn-quadratic-saddle, compute $D\varphi_t(\boldsymbol{\xi})$ for every $\boldsymbol{\xi} = (x_0, y_0)$ from the solution formula. Check that it is $e^{tA}$ at $\boldsymbol{\xi} = \mathbf{0}$, and that at $\boldsymbol{\xi} = (1, 0)$ it solves the variational equation $X' = D\mathbf{f}(\varphi_t(\boldsymbol{\xi})) X$ with $X(0) = I$.
:::

::: exercise exr:lzn-compute {level=2 compute=true}
Program @alg:lzn-unstable-manifold, or use the Go package `manifold`, for the damped Duffing equation $x' = y$, $y' = x - x^3 - \delta y$ with $\delta = 0.1$.

1. Find the eigenvalues and unit eigenvectors at the saddle $\mathbf{0}$.
2. Compute the branch of the unstable manifold that leaves to the right. Find its first two turning points in $x$ and the value of $H = \frac12 y^2 - \frac12 x^2 + \frac14 x^4$ at the first, and its end point.
3. Compute the branch of the stable manifold that comes in from the left side, starting at $-\varepsilon \mathbf{v}_s$ and integrating backward. Find its first three crossings of the axis $y = 0$.
4. Check your program with $\delta = 0$, where the right unstable branch reaches $x = \sqrt 2$.
:::

::: exercise exr:lzn-lean {level=2 lean=true}
The pendulum field without damping is $\mathbf{f}(x_1, x_2) = (x_2, -\sin x_1)$. Prove in Lean, with `HasFDerivAt` and `fderiv`, that its derivative at $(0, 0)$ is the linear map $(y_1, y_2) \mapsto (y_2, -y_1)$, the map with the matrix $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$.
:::

::: lean exr:lzn-lean
:::

::: exercise exr:lzn-quadratic-form {level=3}
Let all eigenvalues of the real matrix $A$ have negative real part.

1. Show that $P = \int_0^\infty e^{t A^\mathsf{T}} e^{tA} \, dt$ converges and is symmetric and positive definite, and that $A^\mathsf{T} P + P A = -I$.
2. Let $\mathbf{f}(\mathbf{p} + \mathbf{y}) = A\mathbf{y} + \mathbf{r}(\mathbf{y})$ as in @eq:lzn-remainder, and $V(\mathbf{y}) = \mathbf{y}^\mathsf{T} P \mathbf{y}$. Show that $\frac{d}{dt} V(\mathbf{y}(t)) \le -\frac12 |\mathbf{y}(t)|^2$ along solutions with small $|\mathbf{y}|$, and deduce @thm:lzn-attracting with some rate $\mu > 0$.
3. Find $P$ for $A = \begin{pmatrix} -1 & 4 \\ 0 & -1 \end{pmatrix}$ by solving $A^\mathsf{T} P + P A = -I$.
:::

::: exercise exr:lzn-unstable-not-stable {level=3}
Let $\mathbf{p}$ be an equilibrium, and let $A = D\mathbf{f}(\mathbf{p})$ have an eigenvalue with positive real part. Show that there is a $\delta > 0$ such that every neighbourhood of $\mathbf{p}$ contains a point whose solution leaves the ball of radius $\delta$ about $\mathbf{p}$. Hint: write $\mathbb{R}^n = E_+ \oplus E_-$, where $E_+$ belongs to the eigenvalues with positive real part (@thm:jor-decomposition), use adapted inner products on both parts, and study $V = |\mathbf{u}|_*^2 - |\mathbf{v}|_*^2$ for $\mathbf{y} = \mathbf{u} + \mathbf{v}$.
:::

::: exercise exr:lzn-sinks-conjugate {level=3}
Let $B = \begin{pmatrix} -1 & -4 \\ 4 & -1 \end{pmatrix}$, and let $R(\theta)$ be the rotation by the angle $\theta$.

1. Show that $e^{tB} = e^{-t} R(4t)$.
2. Show that $\mathbf{h}(\mathbf{y}) = R(-4 \ln |\mathbf{y}|) \mathbf{y}$ for $\mathbf{y} \ne \mathbf{0}$, $\mathbf{h}(\mathbf{0}) = \mathbf{0}$, is a homeomorphism of $\mathbb{R}^2$ with $\mathbf{h}(e^{-t}\mathbf{y}) = e^{tB} \mathbf{h}(\mathbf{y})$. So the stable node $\mathbf{y}' = -\mathbf{y}$ and the stable focus $\mathbf{y}' = B\mathbf{y}$ are topologically conjugate.
3. Show that $\mathbf{h}$ is not differentiable at $\mathbf{0}$.
:::

::: exercise exr:lzn-unstable-manifold {level=3}
Consider $x' = -x + y^2$, $y' = y$.

1. Find the unstable and the stable set of the origin.
2. Reverse time and exchange the names of $x$ and $y$. Show that the new system has the form @eq:lzn-planar-saddle, and that its stable set is the unstable set of the old one with the coordinates exchanged. Why does @prop:lzn-planar-saddle not apply directly, and which cut-off makes it apply?
3. Find a smooth conjugacy with the linearization.
:::

::: exercise exr:lzn-hartman-paper {level=4 source=hartman1960}
Hartman's paper [@hartman1960] proves the theorem that now carries his name together with Grobman's. It proves first a lemma on maps $\mathbf{x} \mapsto A\mathbf{x} + \mathbf{F}(\mathbf{x})$ of $\mathbb{R}^n$, with a matrix $A$ without eigenvalues of modulus $1$ and a perturbation $\mathbf{F}$ of small Lipschitz constant, and then passes to differential equations.

1. Read the lemma, and list its hypotheses on $A$ and $\mathbf{F}$. Show that if $\mathbf{y}' = A\mathbf{y}$ is hyperbolic, then $e^{A}$ has no eigenvalue of modulus $1$.
2. Explain how a cut-off as in @sec:lzn-stable-manifold turns the time-$1$ map of $\mathbf{x}' = A\mathbf{x} + \mathbf{r}(\mathbf{x})$ into a map to which the lemma applies.
3. Let $\varphi_t$ be a flow on $\mathbb{R}^n$, and let $\mathbf{h}$ be a homeomorphism with $\mathbf{h} \circ \varphi_1 = e^{A} \circ \mathbf{h}$. Show that $\mathbf{H}(\mathbf{x}) = \int_0^1 e^{-sA} \mathbf{h}(\varphi_s(\mathbf{x})) \, ds$ satisfies $\mathbf{H} \circ \varphi_t = e^{tA} \circ \mathbf{H}$ for all $t$. If the conjugacy of the form $I + \mathbf{u}$ with a bounded continuous $\mathbf{u}$ is unique, show that $\mathbf{H} = \mathbf{h}$.
4. The conjugacy of @eq:lzn-quadratic-saddle with its linearization is smooth, that of @exr:lzn-sinks-conjugate is not. Can the latter be replaced by a smooth one?
:::

::: exercise exr:lzn-kermack-paper {level=4 source=kermack1927}
Kermack and McKendrick [@kermack1927] write $x$, $y$ and $z$ for the numbers of susceptible, infected and removed people, with the infection rate $\kappa$ and the removal rate $l$.

1. Find their equations for $\frac{dx}{dt}$, $\frac{dy}{dt}$ and $\frac{dz}{dt}$ in the case of constant rates, and relate them to @eq:lzn-sir. What is their threshold density, in the notation $\rho$ of @ex:lzn-sir?
2. They show that if the initial density exceeds the threshold by a small amount $n$, the epidemic reduces it to about the same amount below the threshold. Derive this from the equation for $S_\infty$ in @exr:lzn-sir-threshold, for $I_0 \to 0$ and small $n = S_0 - \rho$.
3. They fit the deaths per week in the plague of Bombay in 1905-06 by $\frac{dz}{dt} = 890 \operatorname{sech}^2(0.2 t - 3.4)$. Compute the total number of deaths predicted from $t = 0$ on.
:::
