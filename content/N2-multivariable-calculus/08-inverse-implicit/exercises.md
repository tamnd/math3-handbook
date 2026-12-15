---
title: Exercises
---

::: exercise exr:inv-exp-map {level=1}
Let $\mathbf{f}(x, y) = (e^x \cos y, \ e^x \sin y)$, the complex exponential $z \mapsto e^z$ written in real coordinates.

1. Compute $D\mathbf{f}(x, y)$ and show that $\det D\mathbf{f}(x, y) = e^{2x}$, so that $\mathbf{f}$ is a local diffeomorphism at every point of the plane.
2. Show that $\mathbf{f}$ is not one to one on $\mathbb{R}^2$.
3. Let $\mathbf{g}$ be the local inverse of $\mathbf{f}$ near $\mathbf{f}(0, \pi/2) = (0, 1)$ with $\mathbf{g}(0, 1) = (0, \pi/2)$. Find $D\mathbf{g}(0, 1)$.
:::

::: exercise exr:inv-implicit-apply {level=1}
For each equation and point, decide whether the implicit function theorem defines $y$ as a $C^1$ function $\varphi$ of $x$ near the point. If it does, find $\varphi'$ at the point.

1. $x^3 + y^3 - 3xy = 0$ at $(\tfrac32, \tfrac32)$.
2. $x^3 + y^3 - 3xy = 0$ at $(0, 0)$.
3. $x e^y + y = 0$ at $(0, 0)$.
:::

::: exercise exr:inv-regular-values {level=1}
Let $F(x, y) = x^2 - y^2$.

1. Find the critical points and the critical values of $F$. Which values are regular?
2. Sketch the level sets $F = 1$, $F = 0$ and $F = -1$. Which of them is a smooth curve at each of its points?
3. Find the tangent space of the level set $F = 1$ at $(\sqrt2, 1)$.
:::

::: exercise exr:inv-contraction-practice {level=1}
Let $\mathbf{g}(x, y) = \big(\tfrac14(1 + \cos y), \ \tfrac14 \sin x + \tfrac12\big)$.

1. Show that $\lVert D\mathbf{g}(x, y) \rVert \le \tfrac14$ at every point, so that $\mathbf{g}$ is a contraction of $\mathbb{R}^2$.
2. Compute $\mathbf{x}_1$ and $\mathbf{x}_2$ from $\mathbf{x}_0 = (0, 0)$.
3. How many steps does @eq:inv-contraction-error ask for an error below $10^{-6}$?
:::

::: exercise exr:inv-newton-one-step {level=1}
For the system $x^2 + y^2 = 4$, $xy = 1$ of @ex:inv-newton-circle:

1. Do one Newton step from $(2, 0)$.
2. Explain why Newton's method cannot start at $(1, 1)$. How do the circles $x^2 + y^2 = r^2$ and the hyperbolas $xy = c$ meet on the line $y = x$?
:::

::: exercise exr:inv-second-derivative {level=2}
Let $F$ be of class $C^2$, with $F(a, b) = 0$ and $F_y(a, b) \ne 0$, and let $\varphi$ be the implicit function of @thm:implicit-function-two-variables.

1. Show that $\varphi$ is of class $C^2$, and that
$$ \varphi'' = -\frac{F_{xx} F_y^2 - 2F_{xy} F_x F_y + F_{yy} F_x^2}{F_y^3} , $$
with the partial derivatives taken at $(x, \varphi(x))$.
2. Check the formula for the circle $x^2 + y^2 = 1$ at $(0.6, 0.8)$.
:::

::: exercise exr:inv-not-c1 {level=2}
Let $f(x) = x + 2x^2 \sin(1/x)$ for $x \ne 0$ and $f(0) = 0$.

1. Show that $f$ is differentiable on $\mathbb{R}$ and that $f'(0) = 1$.
2. Show that $f'(1/(2\pi k)) = -1$ and $f'(1/((2k + 1)\pi)) = 3$ for each positive integer $k$.
3. Show that $f$ is not one to one on any interval $(-\delta, \delta)$. Which hypothesis of @thm:inverse-function fails?
:::

::: exercise exr:inv-polar-inverse {level=2}
Let $\mathbf{P}(r, \theta) = (r\cos\theta, r\sin\theta)$ be the polar map (@def:polar-map).

1. Use @prop:inverse-derivative-rn to find the partial derivatives of $r$ and $\theta$ with respect to $x$ and $y$, in terms of $x$, $y$ and $r$.
2. Check $\partial r/\partial x$ by differentiating $r = \sqrt{x^2 + y^2}$.
3. Show that $\partial \theta / \partial x$ is not $1/(\partial x / \partial \theta)$, and explain why.
:::

::: exercise exr:inv-space-curve {level=2}
The surfaces $x^2 + y^2 + z^2 = 3$ and $x^2 - y^2 + z = 1$ meet in a curve through $(1, 1, 1)$.

1. Show that $(1, 1, 1)$ is a regular point of $\mathbf{F}(x, y, z) = (x^2 + y^2 + z^2, \ x^2 - y^2 + z)$.
2. Find the tangent line of the curve at $(1, 1, 1)$.
3. Which variables can serve as the parameter of the curve near $(1, 1, 1)$? Find $dy/dx$ and $dz/dx$ there.
:::

::: exercise exr:inv-one-variable {level=2}
Let $f \colon \mathbb{R} \to \mathbb{R}$ be of class $C^1$ with $f'(x) \ne 0$ for all $x$. Show that $f$ is one to one, that $f(\mathbb{R})$ is an open interval $J$, and that $f$ is a diffeomorphism of $\mathbb{R}$ onto $J$. Compare with @exr:inv-exp-map: why does the argument fail in the plane?
:::

::: exercise exr:inv-cusp {level=2}
Let $\mathbf{f}(x, y) = (x, \ y^3 + xy)$.

1. Find the set where $\det D\mathbf{f} = 0$. Sketch it.
2. For $t > 0$, find three points with the image $(-t^2, 0)$. Conclude that $\mathbf{f}$ is not one to one on any disc around the origin.
3. Show that $\mathbf{f}$ is one to one on the half-plane $x > 0$.
:::

::: exercise exr:inv-perturbation {level=2}
Let $A$ be an invertible $n \times n$ matrix, and let $N$ be an $n \times n$ matrix with $\lVert A^{-1} \rVert \, \lVert N - A \rVert \le \theta < 1$.

1. Show that $N$ is invertible and that $\lVert N^{-1} \rVert \le \lVert A^{-1} \rVert / (1 - \theta)$.
2. Show that $\lVert N^{-1} - A^{-1} \rVert \le \lVert A^{-1} \rVert^2 \, \lVert N - A \rVert / (1 - \theta)$. Conclude that the map $M \mapsto M^{-1}$ is continuous on the invertible matrices.
:::

::: exercise exr:inv-newton-compute {level=2}
Use the Go function `Solve` of @sec:inv-newton, or a program of your own, for the system
$$ x^2 + y^2 + z^2 = 6, \qquad x + y + z = 4, \qquad x = z^3 . $$

1. Run Newton's method from $(2, 2, 0)$ and from $(2, 1, 1)$. Show that the two starts lead to two different solutions, and check that $(1, 2, 1)$ is one of them.
2. Print the errors $e_k = \lVert \mathbf{x}_k - \mathbf{p} \rVert$, plot $\log_{10} e_k$ against $k$, and check that the error is roughly squared at each step near the end.
3. Explain why the start $(1.5, 1.5, 1.5)$ fails.
:::

::: exercise exr:inv-from-implicit {level=3}
@sec:inv-implicit derives the implicit function theorem from the inverse function theorem. Prove the converse: derive @thm:inverse-function from @thm:implicit-function. Let $\mathbf{f} \colon U \to \mathbb{R}^n$ be of class $C^1$ with $D\mathbf{f}(\mathbf{a})$ invertible, and apply the implicit function theorem to $\mathbf{F}(\mathbf{y}, \mathbf{x}) = \mathbf{f}(\mathbf{x}) - \mathbf{y}$ on $\mathbb{R}^n \times U$, solving for $\mathbf{x}$. Construct the open sets $V$ and $W$ of the inverse function theorem, and show that $\mathbf{f}$ sends $V$ one to one onto $W$ with an inverse of class $C^1$.
:::

::: exercise exr:inv-system-near {level=3}
The system
$$ x + y + z + u^2 = 0, \qquad x - y + z + u + z^3 = 0 $$
holds at the origin of $\mathbb{R}^4$.

1. Show that near the origin the system defines $x$ and $y$ as $C^1$ functions of $(z, u)$, and find their four partial derivatives at the origin.
2. Use them to estimate the solution with $z = 0.1$ and $u = 0.2$, and compare with the exact solution.
3. For which pairs of variables does the theorem apply at the origin? Prove that the system does not define $x$ and $z$ as $C^1$ functions of $(y, u)$ near the origin.
:::

::: exercise exr:inv-global-lipschitz {level=3}
Let $\mathbf{g} \colon \mathbb{R}^n \to \mathbb{R}^n$ satisfy $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ with $L < 1$, and let $\mathbf{f}(\mathbf{x}) = \mathbf{x} + \mathbf{g}(\mathbf{x})$.

1. Show that $\mathbf{f}$ is a bijection of $\mathbb{R}^n$ onto $\mathbb{R}^n$, and that its inverse satisfies $\lVert \mathbf{f}^{-1}(\mathbf{y}) - \mathbf{f}^{-1}(\mathbf{y}') \rVert \le \lVert \mathbf{y} - \mathbf{y}' \rVert/(1 - L)$.
2. Let $\mathbf{g}$ also be of class $C^1$. Show that $\lVert D\mathbf{g}(\mathbf{x}) \rVert \le L$, and conclude that $\mathbf{f}$ is a diffeomorphism of $\mathbb{R}^n$ onto $\mathbb{R}^n$.
:::

::: exercise exr:inv-open-map {level=3}
Let $U \subseteq \mathbb{R}^n$ be open, and let $\mathbf{F} \colon U \to \mathbb{R}^m$ be of class $C^1$ with $m \le n$. Suppose that every point of $U$ is a regular point of $\mathbf{F}$. Show that $\mathbf{F}(O)$ is open for each open set $O \subseteq U$. Hint: near a point, write $\mathbf{F}$ as the map $\mathbf{G}$ of the proof of @thm:implicit-function followed by a projection.
:::

::: exercise exr:inv-kantorovich {level=4 source=ortega2000}
This exercise proves the theorem of Kantorovich. Unlike @thm:newton-rn, it does not assume a solution: it checks conditions at the start $\mathbf{x}_0$ and concludes that a solution exists. Let $U \subseteq \mathbb{R}^n$ be open, let $\mathbf{F} \colon U \to \mathbb{R}^n$ be differentiable, and let $\mathbf{x}_0 \in U$ with $D\mathbf{F}(\mathbf{x}_0)$ invertible. Let $\beta$, $\gamma$ and $\eta$ be positive numbers with
$$ \lVert D\mathbf{F}(\mathbf{x}_0)^{-1} \rVert \le \beta, \qquad \lVert D\mathbf{F}(\mathbf{x}_0)^{-1} \mathbf{F}(\mathbf{x}_0) \rVert \le \eta, \qquad K = \beta\gamma, \qquad h = K\eta \le \tfrac12 , $$
let $t^* = (1 - \sqrt{1 - 2h})/K$, and suppose that the closed ball $\bar B = \bar B(\mathbf{x}_0, t^*)$ lies in $U$ and that $\lVert D\mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{y}) \rVert \le \gamma \lVert \mathbf{x} - \mathbf{y} \rVert$ on $\bar B$.

1. Show that $\lVert \mathbf{F}(\mathbf{y}) - \mathbf{F}(\mathbf{x}) - D\mathbf{F}(\mathbf{x})(\mathbf{y} - \mathbf{x}) \rVert \le \tfrac{\gamma}{2} \lVert \mathbf{y} - \mathbf{x} \rVert^2$ for $\mathbf{x}, \mathbf{y}$ in $\bar B$. Hint: for a unit vector $\mathbf{w}$, apply the fundamental theorem of calculus to $\psi(t) = \mathbf{w} \cdot \big(\mathbf{F}(\mathbf{x} + t(\mathbf{y} - \mathbf{x})) - t \, D\mathbf{F}(\mathbf{x})(\mathbf{y} - \mathbf{x})\big)$.
2. Let $\mathbf{x} \in \bar B$ with $\lVert \mathbf{x} - \mathbf{x}_0 \rVert \le t < 1/K$. Show that $D\mathbf{F}(\mathbf{x})$ is invertible with $\lVert D\mathbf{F}(\mathbf{x})^{-1} \rVert \le \beta/(1 - Kt)$. Use @exr:inv-perturbation.
3. Let $p(t) = \tfrac{K}{2} t^2 - t + \eta$, whose smaller root is $t^*$. Show that Newton's method for $p$ from $t_0 = 0$ gives an increasing sequence $t_k < t^*$ that converges to $t^*$.
4. Prove by induction that the Newton iterates $\mathbf{x}_k$ for $\mathbf{F}$ are defined and that $\lVert \mathbf{x}_{k+1} - \mathbf{x}_k \rVert \le t_{k+1} - t_k$ and $\lVert \mathbf{x}_k - \mathbf{x}_0 \rVert \le t_k$ for all $k$.
5. Conclude that the iterates converge to a point $\mathbf{p}$ of $\bar B$ with $\mathbf{F}(\mathbf{p}) = \mathbf{0}$.
:::
