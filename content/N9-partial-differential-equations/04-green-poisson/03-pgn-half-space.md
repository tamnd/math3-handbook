---
title: The half-space
---

## A charge and its image

Let $\mathbb{R}^n_+ = \{ x \in \mathbb{R}^n : x_n > 0 \}$. A charge sits at $x \in \mathbb{R}^n_+$, and the boundary plane is a conductor with the potential $0$. We look for a function that is harmonic in the half-space and equal to $\Phi(y - x)$ on the plane. Let
$$ x^* = (x_1, \dots, x_{n-1}, -x_n) $$
be the mirror image of $x$. A point $y$ of the plane has the same distance from $x$ and from $x^*$. So $\Phi(y - x^*)$ has the right values on the plane. Its singularity lies at $x^*$, outside the half-space. This is the **method of images**: replace the conductor by charges outside the region (@fig:pgn-images).

::: figure fig:pgn-images {fig=n9-pgn-images width=0.95}
(a) The charge $+1$ at $x$ and its image $-1$ at $x^*$, with the curves of equal potential in the upper half. On the plane the two potentials cancel. (b) The Poisson kernel of the half-plane against $y$, for points at the heights $1$, $\frac12$ and $\frac14$. Each curve has the area $1$ below it.
:::

We define
$$ G(x, y) = \Phi(y - x) - \Phi(y - x^*) , \qquad x \in \mathbb{R}^n_+ , \ y \in \overline{\mathbb{R}^n_+} , \ y \ne x . $$ {#eq:pgn-half-space-green}
The half-space is not bounded, so @def:pgn-green does not cover it. But $G$ has the same properties. It vanishes for $y_n = 0$. It is positive inside, because $y$ is nearer to $x$ than to $x^*$ and $\Phi$ decreases with the distance. It is symmetric, since $|y - x^*| = |y^* - x|$. For all $n \ge 2$ it tends to $0$ as $|y| \to \infty$.

The outward normal is $-e_n$, so $-\partial_\nu G$ is the derivative of $G$ with respect to $y_n$. By @eq:pgn-gradient, for $y_n = 0$,
$$ -\partial_\nu G(x, y) = \frac{x_n}{n\omega_n |x - y|^n} + \frac{x_n}{n\omega_n |x^* - y|^n} = \frac{2 x_n}{n \omega_n |x - y|^n} . $$ {#eq:pgn-half-space-kernel}
We call this function $P(x, y)$, with $x \in \mathbb{R}^n_+$ and $y \in \mathbb{R}^{n-1}$ as a point of the plane. In the picture of electricity $-P(x, y)$ is the density of the charge that $x$ draws onto the plane.

## Poisson's formula

Formula @eq:pgn-green-solution suggests the solution $\int P(x, y) g(y) \, dy$. The formula was not proved for a set that is not bounded, so we check the result directly.

The total mass of the kernel is $1$. To see it, put $y = x' + x_n w$ with $x' = (x_1, \dots, x_{n-1})$. The factors $x_n$ cancel, and polar coordinates in $\mathbb{R}^{n-1}$ with $|w| = \tan\theta$ give
$$ \int_{\mathbb{R}^{n-1}} P(x, y) \, dy = \frac{2}{n\omega_n} \int_{\mathbb{R}^{n-1}} \frac{dw}{(1 + |w|^2)^{n/2}} = \frac{2 (n - 1) \omega_{n-1}}{n \omega_n} \int_0^{\pi/2} \sin^{n-2}\theta \, d\theta . $$ {#eq:pgn-half-space-mass}
Let $W_m = \int_0^{\pi/2} \sin^m \theta \, d\theta$. The slices of the unit ball give $\omega_n = 2\omega_{n-1} W_n$, and an integration by parts gives $n W_n = (n - 1) W_{n-2}$. So $n \omega_n = 2 (n - 1) \omega_{n-1} W_{n-2}$, and the mass is $1$.

::: proposition prop:pgn-half-space (Poisson's formula for the half-space)
Let $g$ be bounded and continuous on $\mathbb{R}^{n-1}$, and let
$$ u(x) = \int_{\mathbb{R}^{n-1}} P(x, y) \, g(y) \, dy = \frac{2 x_n}{n\omega_n} \int_{\mathbb{R}^{n-1}} \frac{g(y)}{|x - y|^n} \, dy , \qquad x_n > 0 . $$ {#eq:pgn-half-space-formula}
Then $u$ is harmonic on $\mathbb{R}^n_+$, $|u| \le \sup |g|$, and $u(x) \to g(y_0)$ as $x \to (y_0, 0)$, for each $y_0 \in \mathbb{R}^{n-1}$. Among the bounded functions this is the only harmonic function on $\mathbb{R}^n_+$ with these boundary values.
:::

@exr:pgn-half-space asks for the proof. The existence part has the same steps as the proof of @thm:pgn-poisson-ball for the ball, which the next section gives in full. The uniqueness part uses a reflection. If $w$ is the difference of two bounded solutions, it is $0$ on the plane. Its odd extension $w(x^*) = -w(x)$ is harmonic on $\mathbb{R}^n$ by @prop:pgn-reflection. That proposition depends on the formula for the ball and not on this section. The extension is bounded, so it is constant by Liouville's theorem, and the constant is $0$.

Without the word "bounded" the claim is false: the function $x_n$ is harmonic, and it is $0$ on the plane.

::: example ex:pgn-half-plane (The half-plane)
For $n = 2$ we have $n\omega_n = 2\pi$. The Green's function of the upper half-plane and its Poisson kernel are
$$ G(x, y) = \frac{1}{2\pi} \log \frac{|y - x^*|}{|y - x|} , \qquad P(x, y) = \frac{1}{\pi} \, \frac{x_2}{(x_1 - y)^2 + x_2^2} . $$ {#eq:pgn-half-plane}
Let the ray $y > 0$ of the boundary have the temperature $1$, and the ray $y < 0$ the temperature $0$. The integral is $u = \frac12 + \frac1\pi \arctan \frac{x_1}{x_2}$. This is $1 - \frac{\theta}{\pi}$ with the polar angle $\theta$ of $x$. The function $g$ jumps at $0$, and there $u$ has no limit: along each ray from $0$ it has another constant value. At all other boundary points $u$ takes the values of $g$.
:::

## More than one mirror

Two conductors at a right angle need three images, like a corner between two mirrors.

::: example ex:pgn-quarter-plane (The quarter-plane)
Let $Q = \{ x_1 > 0, \ x_2 > 0 \}$ and $x = (a, b) \in Q$. Put the charge $-1$ at $(a, -b)$ to make the potential $0$ on the axis $x_2 = 0$. This spoils the other axis. Put $-1$ at $(-a, b)$ and $+1$ at $(-a, -b)$. The two axes are now symmetry lines on which the four potentials cancel in pairs. So
$$ G(x, y) = \frac{1}{2\pi} \log \frac{|y - (a, -b)| \, |y - (-a, b)|}{|y - (a, b)| \, |y - (-a, -b)|} . $$ {#eq:pgn-quarter-plane}
For $x = (1, 1)$ and $y = (2, 1)$ this is $\frac{1}{2\pi} \log \frac{\sqrt5 \cdot 3}{1 \cdot \sqrt{13}} = 0.0988$. In the half-plane $x_2 > 0$ the value is $\frac{1}{2\pi} \log \sqrt5 = 0.1281$. The second cold wall lowers it.
:::

A corner of $60°$ needs five images, and an angle $\frac{\pi}{k}$ needs $2k - 1$. For most angles the images never close up, or one of them falls into the region itself. The method of images works only for special shapes. For a slab between two planes it gives an infinite series of images.

::: check chk:pgn-half-space
1. A unit charge sits at the height $a$ above a conducting plane in $\mathbb{R}^3$. Where is the charge density on the plane largest, and what is it there?
2. What is $\int_{|y| < x_n} P(x, y) \, dy$ for $x = (0, x_n)$ and $n = 2$?
3. Let $g \to 0$ as $|y| \to \infty$. Show that $u(0, x_n) \to 0$ as $x_n \to \infty$.
:::
