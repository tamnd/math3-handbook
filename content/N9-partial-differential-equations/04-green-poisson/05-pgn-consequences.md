---
title: What the formula gives
---

## Harnack's inequality with the best constants

@thm:plp-harnack compares the values of a positive harmonic function. Poisson's formula gives the best constants for a ball.

::: proposition prop:pgn-harnack (Harnack's inequality in a ball) {lean="none: needs the Poisson formula for a ball in R^n, which Mathlib does not have"}
Let $u \ge 0$ be harmonic on $B(a, R)$ in $\mathbb{R}^n$, and let $|x - a| = \rho < R$. Then
$$ \frac{R^{n-2} (R - \rho)}{(R + \rho)^{n-1}} \, u(a) \le u(x) \le \frac{R^{n-2} (R + \rho)}{(R - \rho)^{n-1}} \, u(a) . $$ {#eq:pgn-harnack}
For each $\rho$ there are positive harmonic functions with equality on the left and on the right.
:::

::: proof
Let $a = 0$ and $\rho < r < R$. The function $u$ is harmonic on an open set around $\bar B(0, r)$, so it is the Poisson integral of its values on $\partial B(0, r)$. For $|y| = r$ we have $r - \rho \le |x - y| \le r + \rho$, and so
$$ \frac{(r - \rho)(r + \rho)}{n\omega_n r (r + \rho)^n} \le K(x, y) \le \frac{(r - \rho)(r + \rho)}{n\omega_n r (r - \rho)^n} . $$
Multiply by $u(y) \ge 0$ and integrate. The integral of $u$ over the sphere is $n\omega_n r^{n-1} u(0)$, by the mean value property. This gives @eq:pgn-harnack with $r$ in place of $R$. Let $r \to R$.

For equality take $u(x) = K(x, y)$ with a fixed $|y| = R$. By step 1 of the proof of @thm:pgn-poisson-ball it is harmonic and positive on $B(0, R)$. At $x = \frac{\rho}{R} y$ the distance is $|x - y| = R - \rho$, and the right side is attained. At $x = -\frac{\rho}{R} y$ the left side is attained.
:::

For $n = 2$ the constants are $\frac{R - \rho}{R + \rho}$ and $\frac{R + \rho}{R - \rho}$, as in N5 (@thm:harm-harnack). In $\mathbb{R}^3$ halfway to the boundary, $\rho = \frac{R}{2}$, they are $\frac29$ and $6$. In high dimensions the bounds are weaker. For $n = 10$ and $\rho = \frac{R}{2}$ the upper constant is $\frac32 \cdot 2^9 = 768$.

## Reflection

::: proposition prop:pgn-reflection (Reflection principle in $\mathbb{R}^n$) {lean="none: needs the converse of the mean value property in R^n, which Mathlib does not have"}
Let $W$ be an open set in $\mathbb{R}^n$ that is symmetric under $x \mapsto x^*$, the reflection in the plane $x_n = 0$. Let $W^+$ be its part with $x_n > 0$ and $I$ its part with $x_n = 0$. Let $v$ be continuous on $W^+ \cup I$, harmonic on $W^+$ and $0$ on $I$. Then the function
$$ V(x) = v(x) \ \text{ on } W^+ \cup I , \qquad V(x) = -v(x^*) \ \text{ for } x \in W , \ x_n < 0 , $$ {#eq:pgn-reflection}
is harmonic on $W$.
:::

::: proof
The function $V$ is continuous, since $v = 0$ on $I$. For $x_n < 0$ it is harmonic by @prop:plp-rotation. Let $a \in I$ and $\bar B(a, r) \subset W$. By @thm:pgn-dirichlet-ball there is a function $h$, continuous on $\bar B(a, r)$ and harmonic inside, with $h = V$ on the sphere. The function $-h(x^*)$ is harmonic too, and on the sphere it equals $-V(x^*) = V(x)$. By uniqueness $-h(x^*) = h(x)$. In particular $h = 0$ where $x_n = 0$.

So on the boundary of the upper half of the ball, $h$ and $V$ agree: on the round part by the choice of $h$, and on the flat part because both are $0$. Both are harmonic inside, and uniqueness on the half-ball gives $h = V$ there. The lower half is the same. So $V = h$ is harmonic near $a$.
:::

In particular $v$ is smooth up to the flat part $I$ of the boundary.

## The Kelvin transform

The map $x \mapsto \frac{x}{|x|^2}$ is the inversion in the unit sphere. It exchanges the inside of the sphere without $0$ and the outside. In the plane it is conformal up to a reflection, so $u\big( \frac{x}{|x|^2} \big)$ is harmonic if $u$ is. For $n \ge 3$ a factor is needed.

::: definition def:pgn-kelvin (Kelvin transform)
Let $u$ be a function on an open set $U \subseteq \mathbb{R}^n \setminus \{0\}$, and let $U^\circ$ be the set of the $x \ne 0$ with $\frac{x}{|x|^2} \in U$. The **Kelvin transform** of $u$ is the function
$$ \mathcal{K}u(x) = |x|^{2 - n} \, u\Big( \frac{x}{|x|^2} \Big) , \qquad x \in U^\circ . $$ {#eq:pgn-kelvin}
:::

::: lean def:pgn-kelvin
:::

::: proposition prop:pgn-kelvin (The Laplacian of a Kelvin transform) {lean="none: this library has only that the transform is its own inverse, not the formula for the Laplacian"}
If $u$ is of class $C^2$ on $U$, then on $U^\circ$
$$ \Delta(\mathcal{K}u)(x) = |x|^{-n-2} \, (\Delta u)\Big( \frac{x}{|x|^2} \Big) . $$ {#eq:pgn-kelvin-laplacian}
So $\mathcal{K}u$ is harmonic if and only if $u$ is harmonic. Moreover $\mathcal{K}(\mathcal{K}u) = u$.
:::

@exr:pgn-kelvin asks for the proof. For example, the Kelvin transform of the constant $1$ is $|x|^{2-n}$. The transform of $x_1$ is $\frac{x_1}{|x|^n}$, which up to a factor is a derivative of $\Phi$. Each homogeneous harmonic polynomial of degree $k$ gives in this way a harmonic function that decays like $|x|^{2-n-k}$.

## Outside a sphere

Let $n \ge 3$, and let $g$ be continuous on the sphere $|y| = r$. We look for a harmonic function on $|x| > r$ with the boundary values $g$. Without a condition at infinity the solution is not unique, because $1 - \big( \frac{r}{|x|} \big)^{n-2}$ is harmonic and $0$ on the sphere. The condition is
$$ u(x) \to 0 \qquad \text{as } |x| \to \infty . $$ {#eq:pgn-decay}
The Kelvin transform carries the exterior to the ball without $0$, and a computation shows that the solution is
$$ u(x) = \frac{|x|^2 - r^2}{n\omega_n r} \int_{|y| = r} \frac{g(y)}{|x - y|^n} \, dS(y) , \qquad |x| > r . $$ {#eq:pgn-exterior}
Only the sign of $r^2 - |x|^2$ has changed. @exr:pgn-exterior-ball proves this for $n = 3$. For large $|x|$ the solution is about $\frac{r}{|x|}$ times the mean of $g$ for $n = 3$.

In the plane the decay condition is wrong. For $g = 1$ no solution tends to $0$: a bounded harmonic function on $|x| > r$ has a limit at infinity, and the mean over each circle stays the same. For $n = 2$ one asks that $u$ is bounded. Then there is exactly one solution (@exr:plp-exterior), given by the same formula, and its limit at infinity is the mean of $g$. The difference comes from $\Phi$: for $n \ge 3$ it is bounded near infinity, and for $n = 2$ it is not.

::: example ex:pgn-conducting-sphere (A point charge and a conducting sphere)
A conducting sphere of radius $r$ in $\mathbb{R}^3$ has the potential $0$. A charge $q$ sits at a point $a$ outside, with $|a| = d > r$. The same computation as for the ball gives the image: the charge $-\frac{qr}{d}$ at $\tilde a = \frac{r^2}{d^2} a$, inside the sphere. Outside the sphere the potential is
$$ u(x) = \frac{q}{4\pi} \Big( \frac{1}{|x - a|} - \frac{r}{d} \, \frac{1}{|x - \tilde a|} \Big) . $$ {#eq:pgn-conducting-sphere}
It is $0$ on the sphere by @eq:pgn-ratio, and it tends to $0$ at infinity. The flux of $-\nabla u$ out of the sphere shows that the sphere carries the total charge $-\frac{qr}{d}$.

Now let the sphere be insulated, with a given total charge $Q$. Its potential is then an unknown constant. We add the charge $Q + \frac{qr}{d}$ at the center, which keeps the potential constant on the sphere and makes the total $Q$. The force on $q$ is $q$ times the field of the two charges in the sphere. For $r = 1$, $d = 2$ and $q = 1$ they are $Q + \frac12$ at the distance $2$ and $-\frac12$ at the distance $\frac32$. So the force away from the sphere is
$$ \frac{1}{4\pi} \Big( \frac{Q + \frac12}{4} - \frac{\frac12}{(3/2)^2} \Big) = \frac{1}{4\pi} \Big( \frac{Q}{4} - \frac{7}{72} \Big) . $$
It is negative for $Q < \frac{7}{18}$. So a sphere with a small positive charge attracts a positive point charge that is near enough.
:::

::: check chk:pgn-consequences
1. A positive harmonic function on $B(0, 2) \subset \mathbb{R}^3$ has the value $1$ at $0$. Between which numbers does it lie on the sphere $|x| = 1$?
2. Let $v$ be harmonic for $x_n > 0$ and continuous for $x_n \ge 0$, with $v = 0$ on the plane and $|v(x)| \le 1 + |x|$. What is $v$?
3. Find the harmonic function on $|x| > 1$ in $\mathbb{R}^3$ that is $y_3$ on the unit sphere and tends to $0$ at infinity.
:::
