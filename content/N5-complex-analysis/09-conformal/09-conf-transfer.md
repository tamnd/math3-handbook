---
title: Transferring problems
---

A conformal map moves a region to another region. This section shows that it also moves harmonic functions, and so moves boundary value problems for the Laplace equation to regions where the solution is known.

## Harmonic functions and holomorphic maps

::: proposition prop:conf-harmonic-composition (Harmonic functions under holomorphic maps)
Let $f \colon U \to V$ be holomorphic, and let $u \colon V \to \mathbb{R}$ be of class $C^2$. Then
$$ \Delta (u \circ f) = |f'|^2 \, (\Delta u) \circ f . $$ {#eq:conf-laplacian-chain}
In particular, if $u$ is a [[harmonic-function]] on $V$, then $u \circ f$ is harmonic on $U$.
:::

::: proof
We use the Wirtinger derivatives of @def:hol-wirtinger, with $\Delta = 4 \frac{\partial^2}{\partial z \, \partial \bar z}$. The chain rule for them reads $\frac{\partial}{\partial z} (u \circ f) = \big( \frac{\partial u}{\partial w} \circ f \big) \frac{\partial f}{\partial z} + \big( \frac{\partial u}{\partial \bar w} \circ f \big) \frac{\partial \bar f}{\partial z}$. Since $f$ is holomorphic, $\frac{\partial f}{\partial z} = f'$ and $\frac{\partial \bar f}{\partial z} = \overline{\partial f / \partial \bar z} = 0$, so
$$ \frac{\partial}{\partial z} (u \circ f) = \Big( \frac{\partial u}{\partial w} \circ f \Big) f' . $$
Now apply $\frac{\partial}{\partial \bar z}$. The factor $f'$ is holomorphic, so $\frac{\partial f'}{\partial \bar z} = 0$, and the chain rule gives $\frac{\partial}{\partial \bar z} \big( \frac{\partial u}{\partial w} \circ f \big) = \big( \frac{\partial^2 u}{\partial w \, \partial \bar w} \circ f \big) \overline{f'}$. Multiply by $4$.
:::

::: lean prop:conf-harmonic-composition
:::

The [[laplacian]] picks up the factor $|f'|^2$, which is the [[determinant]] of the Jacobian matrix of $f$. Harmonic functions do not need the factor: their Laplacian is $0$ before and after.

## The Dirichlet problem

The Dirichlet problem on a region $V$ asks for a function $u$ that is harmonic on $V$, continuous on $\overline V$, and equal to a given function $\varphi$ on the boundary $\partial V$. On a bounded region it has at most one solution, by the maximum principle for harmonic functions, which N2 derives from @prop:hder-no-interior-max. Chapter 8 solves it on the disc with Poisson's integral.

::: corollary cor:conf-dirichlet-transfer (Transfer of the Dirichlet problem)
Let $f$ be a conformal map of $U$ onto $V$ that extends to a homeomorphism of $\overline U$ onto $\overline V$. If $u$ solves the Dirichlet problem on $V$ with the boundary values $\varphi$, then $u \circ f$ solves it on $U$ with the boundary values $\varphi \circ f$.
:::

::: proof
The function $u \circ f$ is harmonic on $U$ by @prop:conf-harmonic-composition, continuous on $\overline U$, and equal to $\varphi \circ f$ on $\partial U$, since $f$ maps $\partial U$ onto $\partial V$.
:::

::: lean cor:conf-dirichlet-transfer
:::

The same works for unbounded regions and for boundary values with jumps, when we ask $u$ to be bounded and continuous up to the boundary except at the jumps. Three simple solutions on $\mathbb{H}$ start the examples. The function $\operatorname{Im} w$ is harmonic, and so is $\arg w = \operatorname{Im} \operatorname{Log} w$ on $\mathbb{H}$, with values in $(0, \pi)$. The function $\frac{1}{\pi} \arg w$ is $0$ on the positive real axis and $1$ on the negative real axis.

::: example ex:conf-dirichlet-regions (Strips, sectors and half discs)
1. On the strip $\{ 0 < \operatorname{Im} z < \pi \}$, with the values $0$ on $\mathbb{R}$ and $1$ on $\mathbb{R} + i\pi$, the solution is $u(z) = \frac{1}{\pi} \arg e^z = \frac{\operatorname{Im} z}{\pi}$.
2. On the sector $\{ 0 < \arg z < \theta \}$, with the values $0$ and $1$ on the two edges, the map $z^{\pi/\theta}$ gives $u(z) = \frac{1}{\pi} \arg z^{\pi/\theta} = \frac{\arg z}{\theta}$.
3. On the upper half disc, with the values $0$ on $(-1, 1)$ and $1$ on the arc, @ex:conf-half-disc gives
$$ u(z) = \frac{1}{\pi} \arg \Big( \frac{1 + z}{1 - z} \Big)^2 = \frac{2}{\pi} \arg \frac{1 + z}{1 - z} . $$ {#eq:conf-half-disc-solution}
At $z = \frac{i}{2}$ this gives $\frac{2}{\pi} \arg \frac{(1 + i/2)^2}{5/4} = \frac{4}{\pi} \arctan \frac12 \approx 0.590$.
:::

## Flow past a wing

In the plane flow of an ideal fluid without vortices, the velocity field is $\overline{F'(z)}$ for a holomorphic function $F$, the complex potential. The streamlines are the level curves of $\operatorname{Im} F$, and a solid wall must be a streamline. The potential $F(z) = z + \frac1z$ has $\operatorname{Im} F = 0$ on the unit circle and $F'(z) \to 1$ at $\infty$, so it describes a uniform flow around the unit disc. If $g$ maps the outside of a wing profile conformally onto the outside of the disc, then $F \circ g$ is the flow past the wing. Kutta and Joukowski added a vortex term to $F$ to make the velocity at the sharp edge finite, and derived the lift of the wing from it.

::: check chk:conf-transfer
1. Find the bounded harmonic function on the quadrant $\{ \operatorname{Re} z > 0, \operatorname{Im} z > 0 \}$ with the value $0$ on the positive real axis and $1$ on the positive imaginary axis.
2. Check @eq:conf-laplacian-chain for $u(w) = |w|^2$ and $f(z) = z^2$.
3. Show that the parts $|x| \ge 1$ of the real axis are streamlines of $F(z) = z + \frac1z$, and find the speed $|F'(z)|$ of the flow at $\pm i$.
:::
