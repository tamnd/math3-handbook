---
title: Exercises
---

::: exercise exr:stm-linear-sets {level=1}
Find the stable and unstable sets of the fixed point $0$ for the linear maps of the plane with the matrices
$$ \begin{pmatrix} 3 & 0 \\ 0 & \frac13 \end{pmatrix}, \qquad \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}, \qquad \begin{pmatrix} \frac12 & 0 \\ 0 & \frac13 \end{pmatrix} . $$
:::

::: exercise exr:stm-conjugate-sets {level=1}
1. Let $h$ be a homeomorphism with $h \circ f = g \circ h$ and $f(p) = p$. Show that $h$ maps $W^s(p)$ for $f$ onto $W^s(h(p))$ for $g$, and $W^u(p)$ onto $W^u(h(p))$.
2. Let $f(x, y) = (2x, \, \frac12 y + x^2)$. Find a number $c$ such that $h(x, y) = (x, \, y - c x^2)$ satisfies $h \circ f = A \circ h$ with $A = \operatorname{diag}(2, \frac12)$.
3. Deduce the stable and unstable sets of $0$ for $f$.
:::

::: exercise exr:stm-henon-tangents {level=1}
For the Hénon map $H(x, y) = (1 - 1.4 x^2 + y, \, 0.3 x)$ and its fixed point $p_+$, find the eigenvectors of $DH(p_+)$, and give the equations of the tangent lines of $W^s(p_+)$ and $W^u(p_+)$ at $p_+$. Which of the two lines is steeper?
:::

::: exercise exr:stm-flow-sets {level=1}
For the system $x' = -x$, $y' = y + x^2$, find a number $c$ such that the curve $y = c x^2$ is invariant. Show that it is the stable manifold of $0$ and that the unstable manifold is the $y$-axis.
:::

::: exercise exr:stm-cone-check {level=1}
For $\gamma > 0$ let $C^u_\gamma = \{ (v_u, v_s) : |v_s| \le \gamma |v_u| \}$.

1. Show that $A = \operatorname{diag}(3, \frac12)$ maps $C^u_1$ into $C^u_{1/6}$, and that it stretches every vector of $C^u_1$ by a factor of at least $\frac{3}{\sqrt2}$ in the Euclidean norm.
2. Find the smallest $\gamma'$ such that the matrix with rows $(3, 0.1)$ and $(0.1, \frac12)$ maps $C^u_1$ into $C^u_{\gamma'}$, for the norm $\max(|v_u|, |v_s|)$.
:::

::: exercise exr:stm-invariance-maps {level=2}
1. For $f(x, y) = (2x, \, \frac12 y + x^3)$, write the invariance equation for an unstable manifold of the form $y = \sigma(x)$, find a solution $\sigma(x) = c x^3$, and check that it is the whole unstable set.
2. For $f(x, y) = (2x + y^2, \, \frac12 y)$, show that the $x$-axis is invariant, and find the stable manifold in the form $x = \tau(y)$.
:::

::: exercise exr:stm-linear-graph-transform {level=2}
Let $A$ be the matrix with rows $(2, 0)$ and $(1, \frac12)$.

1. Show that $A$ maps the line $y = s x$ onto the line $y = s' x$ with $s' = \frac12 + \frac14 s$.
2. Find the limit of the slopes $s_k$ of $A^k$ applied to the $x$-axis, and the rate at which they converge. Which eigenvector of $A$ have you found, and how is the rate related to the eigenvalues?
:::

::: exercise exr:stm-perron-flow {level=2}
For the system of @exr:stm-flow-sets, write the equation @eq:stm-perron-flow for a solution $(x(t), y(t))$ that starts at $(\xi, y_0)$ and stays bounded for $t \ge 0$. Solve it, and recover the stable manifold.
:::

::: exercise exr:stm-twisted {level=2}
Let $J$ be the rotation by $\frac\pi2$, $R(\phi)$ the rotation by $\phi$ and $S(\theta)$ the reflection with rows $(\cos\theta, \sin\theta)$ and $(\sin\theta, -\cos\theta)$.

1. Show that $R(-\phi) \, S(\theta) \, R(\phi) = S(\theta - 2\phi)$ and that $R(\phi)$ commutes with $J$.
2. Show that the coordinates $(\tilde u, \tilde z) = R(-\theta/2)(u, z)$ turn @eq:stm-twisted into $\tilde u' = -0.2 \tilde u$, $\tilde z' = 0.1 \tilde z$.
3. Replace $\frac12 J$ by $J$ and $S(\theta)$ by $S(2\theta)$ in @eq:stm-twisted. Show that the multipliers of the cycle are then positive and that its manifolds are annuli.
:::

::: exercise exr:stm-nonhyperbolic {level=2}
For the system $x' = x^2$, $y' = -y$, find the stable set of the equilibrium $0$, and show that it is not a manifold. Which hypothesis of @thm:stm-stable-manifold-flows fails?
:::

::: exercise exr:stm-pendulum-heteroclinic {level=2}
The pendulum $\theta'' + \sin\theta = 0$ has saddles at $(\pm\pi, 0)$ in the plane of $(\theta, \theta')$.

1. Show that $\theta(t) = 4 \arctan e^t - \pi$ is a solution, that $\theta'(t) = 2 \operatorname{sech} t$, and that the solution tends to $-\pi$ as $t \to -\infty$ and to $\pi$ as $t \to \infty$.
2. Deduce that $(0, 2)$ is a heteroclinic point of the pendulum in the plane, and a homoclinic point of the pendulum on the cylinder, where $\theta$ is taken modulo $2\pi$.
:::

::: exercise exr:stm-center-family {level=2}
Let $x' = a x^3 + x y$, $y' = -y + x^2$, with a real parameter $a$.

1. Find the centre manifold $y = h(x)$ up to the terms of degree $4$, and the reduced equation up to the terms of degree $5$.
2. For which $a$ is the origin asymptotically stable, and for which is it unstable?
3. For $a = -1$, show that the parabola $y = x^2$ consists of equilibria. Is the origin stable?
:::

::: exercise exr:stm-pendulum-melnikov {level=3}
Consider the forced pendulum $\theta'' + \sin\theta = \varepsilon (\gamma \cos t - \delta \theta')$ with $\gamma, \delta \ge 0$, a perturbation of the Hamiltonian system with $H(\theta, y) = \frac12 y^2 - \cos\theta$.

1. Use the solution of @exr:stm-pendulum-heteroclinic and @thm:stm-melnikov to show that $M(t_0) = -8\delta + 2\pi\gamma \operatorname{sech}\frac\pi2 \cos t_0$. You may use $\int_{\mathbb{R}} \operatorname{sech} t \cos t \, dt = \pi \operatorname{sech}\frac\pi2$.
2. Deduce that for $\delta = 0$ and every $\gamma > 0$ the manifolds cross transversally for small $\varepsilon > 0$.
3. Find the threshold of $\gamma/\delta$ above which $M$ has simple zeros.
:::

::: exercise exr:stm-duffing-frequency {level=3}
In @ex:stm-duffing the threshold @eq:stm-duffing-threshold depends on the frequency $\omega$ of the force.

1. Show that the threshold tends to $\infty$ as $\omega \to 0$ and as $\omega \to \infty$, and explain why a slow force and a fast force both have little effect.
2. Show that the threshold is smallest where $x \tanh x = 1$ for $x = \pi\omega/2$, and compute this $\omega$ and the smallest threshold.
:::

::: exercise exr:stm-compute-henon {level=2 compute=true}
For the Hénon map with $a = 1.4$ and $b = 0.3$, use @alg:stm-unstable, with the package `manifold` or your own program, to compute both branches of $W^u(p_+)$, with $s_0 = \pm 10^{-4}$, $h = 0.002$ and $10$ pieces.

1. Report the number of points and the length of each branch. By what factor does the length grow from one piece to the next, and why?
2. Iterate the orbit of $(0, 0)$ $1000$ times, and then take the next $2000$ points. How far is each of them from the computed curve?
3. What goes wrong if you run the algorithm with $f$ in place of $f \circ f$?
:::

::: exercise exr:stm-lean {level=2 lean=true}
Define the map @eq:stm-parabola-map in Lean on `ℝ × ℝ`. Prove that $w(x, y) = y - x^2$ satisfies $w \circ f = 2w$ with `ring`, deduce that the parabola $y = x^2$ is invariant, and prove $w(f^k(p)) = 2^k w(p)$ for the iterates `f^[k]` by induction on $k$.
:::

::: exercise exr:stm-hadamard {level=4 source=hadamard1901}
Hadamard's note [@hadamard1901] builds the invariant curves of a saddle of a map of the plane.

1. State the hypotheses Hadamard puts on the map, and compare them with those of @thm:stm-unstable-manifold.
2. Find the step where he iterates a curve, and explain how it is the graph transform of @def:stm-graph-transform.
3. Hadamard also treats surfaces in higher dimensions. What does he say about them, and which part of this chapter proves it?
:::

::: exercise exr:stm-perron-paper {level=4 source=perron1929}
Perron's paper [@perron1929] studies the solutions of $x' = Bx + g(t, x)$ that tend to $0$.

1. State his main theorem about these solutions: the hypotheses on $B$ and on $g$, and the dimension of the family of solutions that tend to $0$.
2. Find the integral equation that he solves, and compare it with @eq:stm-perron-flow.
3. Perron allows $g$ to depend on $t$. Which step of the proof of @thm:stm-stable-manifold-flows still works when $g$ depends on $t$, and what does the conclusion become?
:::
