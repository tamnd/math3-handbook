---
title: The ball
---

## The image point

Let $x$ be a point of the ball $B(0, r)$, $x \ne 0$. For a plane mirror the image had the same distance as $x$ from each point of the boundary. For a sphere no point outside has this property. But there is a point whose distances have a constant ratio to those of $x$, and this is enough. Let
$$ \tilde x = \frac{r^2}{|x|^2} \, x . $$ {#eq:pgn-image-point}
This is the point on the ray from $0$ through $x$ with $|x| \, |\tilde x| = r^2$. For $|y| = r$ we compute
$$ |x|^2 |y - \tilde x|^2 = |x|^2 r^2 - 2 r^2 \, x \cdot y + r^4 = r^2 \big( |x|^2 - 2 x \cdot y + r^2 \big) = r^2 |y - x|^2 . $$
Hence
$$ |y - x| = \frac{|x|}{r} \, |y - \tilde x| \qquad \text{for } |y| = r . $$ {#eq:pgn-ratio}
@fig:pgn-ball-image shows the reason. The triangles $0xy$ and $0y\tilde x$ have the same angle at $0$, and $\frac{|x|}{r} = \frac{r}{|\tilde x|}$. So they are similar.

::: figure fig:pgn-ball-image {fig=n9-pgn-ball-image width=0.7}
The image point $\tilde x$ of $x$ in a circle of radius $r$, with $|x| \, |\tilde x| = r^2$. The triangles $0xy$ and $0y\tilde x$ are similar with the ratio $\frac{|x|}{r}$, for each point $y$ of the circle.
:::

So for $|y| = r$ the value $\Phi(y - x)$ equals $\Phi\big( \frac{|x|}{r} (y - \tilde x) \big)$, and as a function of $y$ this is harmonic except at $\tilde x$, outside the ball. The factor $\frac{|x|}{r}$ does not disturb this, by @prop:plp-rotation. For $x = 0$ the value on the sphere is the constant $\Phi(r e_1)$. So the ball has the Green's function
$$ G(x, y) = \Phi(y - x) - \Phi\Big( \frac{|x|}{r} (y - \tilde x) \Big) \quad (x \ne 0) , \qquad G(0, y) = \Phi(y) - \Phi(r e_1) . $$ {#eq:pgn-ball-green}
For $n = 3$ the second term is the potential of the charge $-\frac{r}{|x|}$ at $\tilde x$. The image charge is larger than $1$. The computation above, now for all $y$, gives
$$ \frac{|x|^2}{r^2} |y - \tilde x|^2 = \frac{|x|^2 |y|^2}{r^2} - 2 x \cdot y + r^2 . $$ {#eq:pgn-symmetric-form}
This is symmetric in $x$ and $y$, as @prop:pgn-symmetry demands, and it covers $x = 0$ too.

## The Poisson kernel

Next we compute $-\partial_\nu G$ on the sphere. Let $|y| = r$ and $x \ne 0$. By @eq:pgn-gradient and the chain rule, with $\lambda = \frac{|x|}{r}$,
$$ \nabla_y G(x, y) = -\frac{y - x}{n\omega_n |y - x|^n} + \frac{\lambda^2 (y - \tilde x)}{n\omega_n \lambda^n |y - \tilde x|^n} = -\frac{(y - x) - (\lambda^2 y - x)}{n\omega_n |y - x|^n} , $$
because $\lambda |y - \tilde x| = |y - x|$ and $\lambda^2 \tilde x = x$. The numerator is $(1 - \lambda^2) y$. The normal is $\nu = \frac{y}{r}$, and $y \cdot \frac{y}{r} = r$. So $-\partial_\nu G = \frac{(1 - \lambda^2) r}{n\omega_n |x - y|^n}$, which is the function in the next definition. For $x = 0$ the same formula follows from $G(0, y)$.

::: definition def:pgn-poisson-ball (Poisson kernel for the ball)
The **Poisson kernel for the ball** $B(0, r)$ is
$$ K(x, y) = \frac{r^2 - |x|^2}{n\omega_n r \, |x - y|^n} , \qquad |x| < r , \ |y| = r . $$ {#eq:pgn-kernel}
:::

For $n = 2$ and $r = 1$ this is $\frac{1}{2\pi} \, \frac{1 - |x|^2}{|x - y|^2}$, the [[poisson-kernel]] of the disc. For $x = 0$ the kernel is $\frac{1}{n\omega_n r^{n-1}}$, and then the integral is the mean over the sphere. When $x$ comes close to the sphere, the kernel gathers its mass near the point $\frac{r}{|x|} x$ (@fig:pgn-kernel).

::: figure fig:pgn-kernel {fig=n9-pgn-kernel width=0.8}
The Poisson kernel of the unit ball in $\mathbb{R}^3$, times the area $4\pi$, against the angle between $x$ and $y$, for $|x| = 0.2$, $0.5$ and $0.8$. The mean over the sphere is $1$ for each $x$. The vertical scale is logarithmic.
:::

## Existence for continuous data

::: theorem thm:pgn-poisson-ball (Poisson's formula for the ball)
Let $g$ be continuous on the sphere $\partial B(0, r)$ in $\mathbb{R}^n$, $n \ge 2$. Let
$$ u(x) = \int_{\partial B(0, r)} K(x, y) \, g(y) \, dS(y) \ \ (|x| < r) , \qquad u(x) = g(x) \ \ (|x| = r) . $$ {#eq:pgn-poisson-ball}
Then $u$ is harmonic on $B(0, r)$ and continuous on $\bar B(0, r)$.
:::

::: proof
The plan has four steps. Show that $K$ is harmonic in $x$, and that its integral over the sphere is $1$. Then differentiate under the integral. Last, show that near the boundary point $x_0$ the kernel puts almost all of its mass near $x_0$.

*Step 1: $K$ is harmonic in $x$.* Fix $y$ with $|y| = r$ and let $z = x - y$. From $x = y + z$ we get $r^2 - |x|^2 = -2 y \cdot z - |z|^2$, and
$$ n \omega_n r \, K(x, y) = -2 \sum_{i=1}^n y_i \, \frac{z_i}{|z|^n} - |z|^{2 - n} . $$ {#eq:pgn-kernel-split}
The function $|z|^{2-n}$ is harmonic for $z \ne 0$, and it is constant if $n = 2$. By @eq:pgn-gradient, $\frac{z_i}{|z|^n}$ is a constant times $\partial_i \Phi(z)$, and derivatives of harmonic functions are harmonic. So $K$ is harmonic in $x$ on $B(0, r)$. Moreover $K > 0$.

*Step 2: the mass is $1$.* Let $m(x) = \int_{\partial B(0, r)} K(x, y) \, dS(y)$. For $|x| \le \rho < r$ and $|y| = r$ we have $|x - y| \ge r - \rho$. So $K$ and each of its derivatives in $x$ are bounded there, and the measure $dS$ is finite. By @thm:mct-parameter-derivative we may differentiate twice under the integral, and the derivatives are continuous. By step 1, $m$ is harmonic. If $R$ is an orthogonal matrix, then $K(Rx, Ry) = K(x, y)$, and $dS$ is invariant under $R$ (@thm:cvar-polar). So $m(Rx) = m(x)$, and $m$ is constant on each sphere around $0$. By the mean value property this constant is $m(0)$. Since $K(0, y) = \frac{1}{n\omega_n r^{n-1}}$, we have $m(0) = 1$.

*Step 3: $u$ is harmonic.* Let $M = \max |g|$. The derivatives of $K(x, y) g(y)$ in $x$ have the bounds of step 2 times $M$. So we may differentiate under the integral again, and $\Delta u(x) = \int \Delta_x K(x, y) g(y) \, dS(y) = 0$.

*Step 4: the boundary values.* Let $|x_0| = r$ and $\varepsilon > 0$. Choose $\delta > 0$ with $|g(y) - g(x_0)| \le \varepsilon$ for $|y| = r$, $|y - x_0| < \delta$. Let $|x| < r$ and $|x - x_0| < \frac{\delta}{2}$. By step 2,
$$ |u(x) - g(x_0)| = \Big| \int K(x, y) \big( g(y) - g(x_0) \big) \, dS(y) \Big| \le \varepsilon + 2M \int_{|y - x_0| \ge \delta} K(x, y) \, dS(y) . $$ {#eq:pgn-near-boundary}
In the last integral $|x - y| \ge \frac{\delta}{2}$. So it is at most $\frac{r^2 - |x|^2}{n\omega_n r} \big( \frac{2}{\delta} \big)^n \cdot n\omega_n r^{n-1}$. As $x \to x_0$, $|x| \to r$ and this tends to $0$. So $|u(x) - g(x_0)| \le 2\varepsilon$ for $x$ near $x_0$. Along the sphere $u = g$ is continuous. So $u$ is continuous on $\bar B(0, r)$.
:::

The proof uses the mean value property and the computation of the kernel. It uses no subharmonic function. This is important for the order of the arguments. The harmonic lift of @prop:plp-lift needs a solution of the Dirichlet problem in a ball. Now we have it, so the lift exists for each ball $\bar B \subset U$.

::: theorem thm:pgn-dirichlet-ball (The Dirichlet problem in a ball)
Let $B = B(a, r)$ be a ball in $\mathbb{R}^n$, $n \ge 2$, and let $g$ be continuous on $\partial B$.

1. There is exactly one function $u$ that is continuous on $\bar B$, harmonic on $B$, and equal to $g$ on $\partial B$. It is
$$ u(x) = \frac{r^2 - |x - a|^2}{n\omega_n r} \int_{\partial B} \frac{g(y)}{|x - y|^n} \, dS(y) , \qquad x \in B . $$ {#eq:pgn-poisson-general}
2. If $u_1$ and $u_2$ belong to the data $g_1$ and $g_2$, then $\max_{\bar B} |u_1 - u_2| = \max_{\partial B} |g_1 - g_2|$.
:::

::: proof
For $a = 0$ the function of @thm:pgn-poisson-ball is a solution. For general $a$, translate: $u(x + a)$ is harmonic on $B(0, r)$ if and only if $u$ is harmonic on $B$. There is at most one solution, and part 2 holds, by @cor:plp-uniqueness.
:::

This is the first part of the milestone of this volume. The Dirichlet problem in a ball is well-posed: a solution exists, it is unique, and it depends continuously on the data (@def:pcl-well-posed). The theorem has a second use. Each function that is continuous on $\bar B$ and harmonic on $B$ is the Poisson integral of its boundary values. So @eq:pgn-poisson-general gives all values inside from the values on the sphere, as Cauchy's formula does for holomorphic functions.

::: remark rem:pgn-bounded-data (Data with jumps)
Steps 1 to 3 need only that $g$ is bounded and measurable. Step 4 needs that $g$ is continuous at the one point $x_0$. So for a bounded Borel function $g$ the Poisson integral is harmonic, lies between $\inf g$ and $\sup g$, and has the limit $g(x_0)$ at each point where $g$ is continuous.
:::

::: example ex:pgn-hemisphere (The ball with a hot upper half)
Let $n = 3$, $r = 1$, and let $g = 1$ on the upper half of the sphere and $0$ on the lower half. At the point $x = (0, 0, h)$ with $0 < |h| < 1$ and for a point $y$ of the sphere at the height $t$ we have $|x - y|^2 = 1 + h^2 - 2ht$. The strip of the sphere between $t$ and $t + dt$ has the area $2\pi \, dt$. So
$$ u(0, 0, h) = \frac{1 - h^2}{2} \int_0^1 \frac{dt}{(1 + h^2 - 2ht)^{3/2}} = \frac12 \Big( 1 + \frac1h \Big( 1 - \frac{1 - h^2}{\sqrt{1 + h^2}} \Big) \Big) . $$ {#eq:pgn-hemisphere}
For $h = \frac12$ the value is $\frac12 \big( 1 + 2 \big( 1 - \frac{0.75}{1.118034} \big) \big) = 0.8291796$. This is the number of the opening. At $h = -\frac12$ the temperature is $1 - 0.8291796 = 0.1708204$. For small $h$ it is about $\frac12 + \frac34 h$. As $h \to 1$ it tends to $1$, as @rem:pgn-bounded-data says. On the equator $g$ jumps, and there $u$ has no limit.
:::

::: check chk:pgn-ball
1. Find $\tilde x$ for $x = (0, 0, \frac12)$ in the unit ball. Check @eq:pgn-ratio for the north pole $y = (0, 0, 1)$ and for $y = (1, 0, 0)$.
2. In the proof, where does the factor $r^2 - |x|^2$ do its work?
3. What is $\int_{\partial B(0, 1)} K(x, y) \, y_1 \, dS(y)$ for $|x| < 1$?
:::
