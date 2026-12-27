---
title: "Link: twist maps and periodic orbits"
---

The question of this chapter is older than symplectic geometry. In 1912 Poincaré asked it for maps of a ring [@poincare1912]. This section compares the ring with the torus.

## A ring whose boundaries turn

Let $R = S^1 \times [0, 1]$ be a ring with the area form $dx \wedge dy$. A homeomorphism $\varphi$ of $R$ that keeps each boundary circle and the orientation has lifts $\tilde\varphi$ to the strip $\mathbb{R} \times [0, 1]$, and two lifts differ by an integer shift of $x$.

::: theorem thm:genf-poincare-birkhoff (Poincaré and Birkhoff) {lean="none: Mathlib has no such theorem"}
Let $\varphi$ be a homeomorphism of $R$ that keeps the area, the orientation and each boundary circle. Let a lift $\tilde\varphi$ move all points of the line $y = 0$ to the left and all points of the line $y = 1$ to the right. Then at least two points of $R$ lie below fixed points of $\tilde\varphi$.
:::

We state it and do not prove it. Poincaré proved special cases. Birkhoff proved in 1913 that there is a fixed point, but his argument for a second one had a gap [@birkhoff1913a]. He closed it in 1926 in a more general theorem [@birkhoff1926]. Brown and Neumann wrote a complete proof in modern terms [@brownneumann1977]. @fig:genf-ring shows an example with exactly two fixed points.

::: figure fig:genf-ring {fig=g16-genf-ring width=0.95}
A map of a ring that turns the two boundary circles in opposite senses. (a) The ring. The curves are the images of radial segments, and the dots are the two fixed points. (b) The lift to the strip. The dashed lines are vertical segments, and the solid curves are their images.
:::

| Space | Condition besides the area | Fixed points at least | Reason |
| --- | --- | --- | --- |
| closed disc | none | $1$ | @cor:exc-brouwer, also without the area |
| ring | the boundary circles turn in opposite senses | $2$ | @thm:genf-poincare-birkhoff |
| torus $T^2$ | the map is in $\operatorname{Ham}(T^2)$ | $3$, or $4$ if nondegenerate | @thm:genf-arnold-torus, @thm:genf-nondegenerate-torus |

## The action of a twist map

Let $n = 1$ and let @eq:genf-step define $\Phi$ on the cylinder, with $V$ periodic in $x'$. Suppose that $y \mapsto \partial_yV(x', y)$ is an increasing bijection of $\mathbb{R}$ with a positive derivative. Then $x$ and $x'$ determine $y$, and $\Phi$ is a *twist map*. Let $h(x, x') = y(x' - x) - V(x', y)$ for this $y$. The derivative of the right side in $y$ is zero, so
$$ y = -\partial_1h(x, x') , \qquad y' = \partial_2h(x, x') . $$ {#eq:genf-twist}
For the standard map @eq:genf-standard we get $h = \frac1{2\tau}(x' - x)^2 + \frac{\kappa}{2\pi}\cos 2\pi x'$. If we eliminate each $y_j$ from the discrete action in this way, there remains the function $\mathcal{H}(x_0, \dots, x_{N - 1}) = \sum_jh(x_j, x_{j + 1})$ with $x_N = x_0 + p$ for an integer $p$. This is not the function of @sec:genf-generating. It has half as many variables, it needs the twist, and $V$ is not periodic in $y$. In return, the integer $p$ is free. A critical point is an orbit that is back after $N$ steps and has gone $p$ times around the cylinder.

For the standard map $\mathcal{H}$ tends to $\infty$ with each difference $x_{j + 1} - x_j$, and it does not change if we add $1$ to all $x_j$. So it has a minimum. Hence for all $N \ge 1$ and $p$ there is an orbit with $x_N = x_0 + p$ and $y_N = y_0$. On the torus the quadratic form has both signs, and we needed the classes of @sec:genf-conley-zehnder.

::: check chk:genf-link-dynamics
1. Find the orbits with $N = 1$ and $p = 0$ of the standard map from the function $\mathcal{H}(x_0) = h(x_0, x_0)$.
2. Let $\varphi(x, y) = (x + y - \frac12, y)$ on $R$. Check the hypotheses of @thm:genf-poincare-birkhoff and find the fixed points of $\tilde\varphi$.
3. Which condition of @thm:genf-poincare-birkhoff does the rotation of $R$ by $\frac13$ violate?
:::
