---
title: Two answers at a saddle
---

Let $f(x) = \lvert x_1 \rvert - \lvert x_2 \rvert$ on $\mathbb{R}^2$. The function is Lipschitz with the constant $\sqrt2$, and $f(0, t) = -\lvert t \rvert$, so $f$ decreases from $0$ in the directions $(0, 1)$ and $(0, -1)$. The point $0$ is not a local minimizer. A test for minima at $0$ should see this. We compare two sets that take the place of the gradient at a point where $f$ has no derivative (@fig:vrnl-saddle).

## Limits of gradients

Off the two axes $f$ is differentiable, with $\nabla f(x) = (\operatorname{sign} x_1, -\operatorname{sign} x_2)$. As $x \to 0$ these gradients have the four limits $(\pm 1, \pm 1)$. Their convex hull is the square $[-1, 1]^2$, and it contains $0$. @sec:vrnl-clarke shows that this square is the Clarke subdifferential $\partial_C f(0)$, and that $0 \in \partial_C f(x)$ at each local minimizer $x$. So the first test does not exclude $0$.

## Slopes from below

A vector $v$ is a Fréchet subgradient of $f$ at $x$ if $f(u) \ge f(x) + \langle v, u - x \rangle - o(\lVert u - x \rVert)$ as $u \to x$ (@def:vrnl-limiting-subdifferential). At $0$ there is none. Along $u = (0, t)$ the inequality reads $-\lvert t \rvert \ge v_2 t - o(\lvert t \rvert)$. For $t > 0$ it gives $v_2 \le -1$, and for $t < 0$ it gives $v_2 \ge 1$.

Near $0$ the Fréchet subgradients are these.

- If $x_1 \ne 0$ and $x_2 \ne 0$, $f$ is differentiable at $x$, and the only one is $(\operatorname{sign} x_1, -\operatorname{sign} x_2)$.
- If $x_1 = 0$ and $x_2 \ne 0$, then $f(u) = \lvert u_1 \rvert - (\operatorname{sign} x_2) u_2$ near $x$. The Fréchet subgradients are $[-1, 1] \times \{ -\operatorname{sign} x_2 \}$.
- If $x_2 = 0$, the part $-\lvert u_2 \rvert$ excludes each $v$, by the computation at $0$ in the second coordinate.

The limits of these vectors at points $x_k \to 0$ form the set
$$ \partial_L f(0) = [-1, 1] \times \{ -1, 1 \} , $$
two segments that do not contain $0$. @sec:vrnl-normals shows that $0 \in \partial_L f(x)$ at each local minimizer, so the second test excludes $0$.

## The price

The limiting set sees the descent, and the convex hull loses it. But $\partial_L f(0)$ is not convex, and it is not the set of slopes of a sublinear function. So the duality of Chapters 2 and 3 does not apply to it, and its rules need a new tool, the extremal principle of @sec:vrnl-extremal. Also $\partial_L(-f)(0) = \{ -1, 1 \} \times [-1, 1]$, which is not $-\partial_L f(0)$, while @exr:vrnl-clarke-minus shows $\partial_C(-f) = -\partial_C f$. The chapter builds both sets, proves their rules, and then uses them for metric regularity, for limits of functions and for descent methods.

::: check chk:vrnl-opening
1. Find all Fréchet subgradients of $f$ at $(0, 2)$ and at $(3, 0)$.
2. Let $g(x) = \lvert x_1 \rvert + \lvert x_2 \rvert$. Find the limits of its gradients at $0$ and the set of its Fréchet subgradients at $0$.
3. Show that $\partial_L(-f)(0) = \{ -1, 1 \} \times [-1, 1]$.
:::
