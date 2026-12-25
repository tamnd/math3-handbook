---
title: Exercises
---

::: exercise exr:vff-saddle {level=1}
Let $X = x \, \partial/\partial x - y \, \partial/\partial y$ on $\mathbb{R}^2$. Find the integral curve through each point $(x_0, y_0)$, and the flow $\theta_t$. Check the group law, and show that each curve lies on a hyperbola $xy = c$ or on an axis. How many integral curves lie on the two axes? Is $X$ complete?
:::

::: exercise exr:vff-circle-sine {level=1}
On $S^1$, with the angle $\theta$, let $X = \sin\theta \, \partial_\theta$, where $\partial_\theta$ is the rotation field of @ex:vff-circle.

1. Write $X$ as a field of $\mathbb{R}^2$ along $S^1$, and find its zeros.
2. Show that the integral curve through the angle $\theta_0 \in (0, \pi)$ satisfies $\tan(\theta/2) = e^t \tan(\theta_0/2)$.
3. Where does this curve go as $t \to \infty$ and as $t \to -\infty$? Is $X$ complete?
:::

::: exercise exr:vff-plane-brackets {level=1}
Compute these brackets on $\mathbb{R}^2$ with @eq:vff-bracket-coordinates.

1. $[x \, \partial/\partial y - y \, \partial/\partial x, \ x \, \partial/\partial x + y \, \partial/\partial y]$. What does the answer say about rotations and scalings?
2. $[\partial/\partial x, \ x^2 \, \partial/\partial y]$ and $[x \, \partial/\partial x, \ x^2 \, \partial/\partial y]$.
:::

::: exercise exr:vff-linear-pushforward {level=1}
Let $A$ and $B$ be real $n \times n$ matrices with $A$ invertible, and let $X(\mathbf{x}) = B\mathbf{x}$ on $\mathbb{R}^n$. Show that $A_*X$ is the field $\mathbf{x} \mapsto ABA^{-1}\mathbf{x}$. For $A = \operatorname{diag}(2, 1)$ and the rotation field $X = -y \, \partial/\partial x + x \, \partial/\partial y$, find $A_*X$ and the curves of $A_*X$.
:::

::: exercise exr:vff-stereographic-coordinate {level=2}
Let $\varphi_N$ and $\varphi_S$ be the stereographic charts of $S^2$, with $\varphi_S \circ \varphi_N^{-1}(\mathbf{u}) = \mathbf{u}/\lVert \mathbf{u} \rVert^2$. Write $\mathbf{u} = (u^1, u^2)$ for the coordinates of $\varphi_N$ and $\mathbf{w} = (w^1, w^2)$ for those of $\varphi_S$.

1. Show that on the overlap of the two charts
$$ \frac{\partial}{\partial u^1} = \big( (w^2)^2 - (w^1)^2 \big) \frac{\partial}{\partial w^1} - 2 w^1 w^2 \, \frac{\partial}{\partial w^2} . $$
2. Conclude that $\partial/\partial u^1$ extends to a smooth vector field on $S^2$ with exactly one zero. Where is it?
:::

::: exercise exr:vff-bracket-derivation {level=2}
Let $X$ and $Y$ be smooth fields on $M$, and let $f, g \in C^\infty(M)$. Show that $[X, Y](fg) = f \, [X, Y]g + g \, [X, Y]f$. Then show by an example on $\mathbb{R}$ that the operator $f \mapsto X(Yf)$ by itself does not obey this product rule.
:::

::: exercise exr:vff-s3-frame {level=2}
On $S^3 \subseteq \mathbb{R}^4$ let
$$ X_1 = (-x_2, x_1, -x_4, x_3) , \quad X_2 = (-x_3, x_4, x_1, -x_2) , \quad X_3 = (-x_4, -x_3, x_2, x_1) . $$

1. Show that $X_1$, $X_2$ and $X_3$ are smooth fields on $S^3$, and that at each point $p$ they are an orthonormal basis of $T_pS^3$.
2. For matrices $A$ and $B$, show that the linear fields $A\mathbf{x}$ and $B\mathbf{x}$ have the bracket $[A\mathbf{x}, B\mathbf{x}] = (BA - AB)\mathbf{x}$.
3. Compute $[X_1, X_2]$, $[X_2, X_3]$ and $[X_3, X_1]$.
:::

::: exercise exr:vff-linear-growth {level=2}
Let $X$ be a smooth field on $\mathbb{R}^n$ with $\lVert X(\mathbf{x}) \rVert \le C(1 + \lVert \mathbf{x} \rVert)$ for a constant $C$. Show that $X$ is complete. Use @prop:vff-escape, and bound $1 + \lVert \gamma(t) \rVert$ by $(1 + \lVert \gamma(0) \rVert) e^{Ct}$ for $t \ge 0$.
:::

::: exercise exr:vff-reparametrize {level=2}
Let $X$ be a smooth field on $\mathbb{R}^n$, and let $f$ be a smooth function with $f > 0$.

1. Let $\gamma \colon J \to \mathbb{R}^n$ be an integral curve of $fX$ with $0 \in J$. Put $\tau(s) = \int_0^s f(\gamma(r)) \, dr$. Show that $\tau$ is a diffeomorphism of $J$ onto an interval $J'$, and that $\beta = \gamma \circ \tau^{-1}$ is an integral curve of $X$.
2. Show that $X / \sqrt{1 + \lVert X \rVert^2}$ is complete.

So each field on $\mathbb{R}^n$ has the same curves as a complete field, with other speeds.
:::

::: exercise exr:vff-cube {level=2}
Let $F \colon \mathbb{R} \to \mathbb{R}$, $F(x) = x^3$. Show that $d/dx$ is $F$-related to no smooth field on $\mathbb{R}$. Show that $x \, d/dx$ is $F$-related to $3y \, d/dy$, and check item 2 of @prop:vff-related-flows with the two flows.
:::

::: exercise exr:vff-projective {level=2}
Let $X_0 = d/dx$, $X_1 = x \, d/dx$ and $X_2 = x^2 \, d/dx$ on $\mathbb{R}$.

1. Show that $[f \, d/dx, \ g \, d/dx] = (fg' - gf') \, d/dx$, and compute the three brackets $[X_i, X_j]$ with $i < j$.
2. Find the flows of $X_0$, $X_1$ and $X_2$, with their flow domains. Show that each map $\theta_t$ has the form $x \mapsto (ax + b)/(cx + d)$.
3. Which of the three fields are complete?
:::

::: exercise exr:vff-stereographic-x {level=2}
Let $L_x = (0, -z, y)$ on $S^2$, and let $(u, v)$ be the coordinates of $\varphi_N(x, y, z) = (x, y)/(1 - z)$.

1. Show that $(\varphi_N)_* L_x = uv \, \partial/\partial u + \frac12 (1 - u^2 + v^2) \, \partial/\partial v$, and find its zeros.
2. The curves of $L_x$ lie on the planes $x = c$. Use @prop:vff-related-flows to show that the curves of $(\varphi_N)_* L_x$ lie on the line $u = 0$ and on the circles $(u - 1/c)^2 + v^2 = 1/c^2 - 1$ with $0 < |c| < 1$.
3. Check directly that the field is tangent to these circles.
:::

::: exercise exr:vff-kronecker-period {level=2}
Let $\gamma$ be the curve @eq:vff-kronecker.

1. Let $\alpha = a/b$ with integers $a$ and $b > 0$ that have no common factor. Show that the least $T > 0$ with $\gamma(t + T) = \gamma(t)$ is $2\pi b$. How many times does the curve go round in the angle $u$ and in the angle $v$ before it closes?
2. Let $\alpha$ be irrational. Show that $\gamma(t + T) = \gamma(t)$ for no $T \ne 0$.
:::

::: exercise exr:vff-rotation-derivative {level=2}
Check @eq:vff-lie-derivative for $X = L_z$ and $Y = L_x$ on $S^2$. The flow of $L_z$ is $R_t$ of @ex:vff-sphere-flow, and $R(\mathbf{a} \times \mathbf{b}) = R\mathbf{a} \times R\mathbf{b}$ for each rotation $R$. Show that the vector of @eq:vff-lie-derivative at $p$ is $(R_{-t}\mathbf{e}_1) \times p$, and compare its derivative at $t = 0$ with @eq:vff-rotation-brackets.
:::

::: exercise exr:vff-commuting-local {level=3}
Let $X$ and $Y$ be smooth fields on $M$, not necessarily complete, with the flows $\theta$ and $\psi$. Suppose that $[X, Y] = 0$ on a neighbourhood $W$ of $p$. Show that there are an $\varepsilon > 0$ and an open set $U \ni p$ such that $\theta_t \circ \psi_s(q)$ and $\psi_s \circ \theta_t(q)$ are defined and equal for $q \in U$ and $|s|, |t| < \varepsilon$.
:::

::: exercise exr:vff-two-parameter {level=3}
Let $X$ and $Y$ be smooth fields on $M$ with the flows $\theta$ and $\psi$, and let $p \in M$. For small $s$ and $t$ put $c(s, t) = \psi_{-s} \circ \theta_{-t} \circ \psi_s \circ \theta_t(p)$. Show that in a chart at $p$
$$ \hat{c}(s, t) = \hat{p} + st \, [X, Y]^\wedge(\hat{p}) + O\big( (|s| + |t|)^3 \big) . $$
Use $c(s, 0) = c(0, t) = p$ and @eq:vff-gap.
:::

::: exercise exr:vff-linear-part {level=3}
Let $X$ be a smooth field on $M$ with $X_p = 0$. Let $\hat{X}$ and $\tilde{X}$ be its local representatives in two charts at $p$, with the transition map $\tau$.

1. Show that $\tilde{X}(\tau(\mathbf{x})) = D\tau(\mathbf{x}) \, \hat{X}(\mathbf{x})$.
2. Show that $D\tilde{X}(\tau(\hat{p})) = D\tau(\hat{p}) \, D\hat{X}(\hat{p}) \, D\tau(\hat{p})^{-1}$. Why does this need $X_p = 0$?
3. Let $X = d/dx$ on $\mathbb{R}$, with the second chart $y = e^x$. Find $\tilde{X}$, and show that the formula of item 2 fails at each point.
:::

::: exercise exr:vff-lie {level=4 source=lie1888}
Read the first chapters of the first volume of Lie and Engel's *Theorie der Transformationsgruppen* [@lie1888]. How does Lie write an infinitesimal transformation, and how is it related to a one-parameter group of transformations? Which combination of two infinitesimal transformations $Xf$ and $Yf$ does he form, and why is it again an infinitesimal transformation? Which condition on these combinations does he give for $r$ infinitesimal transformations to generate a group?
:::

::: exercise exr:vff-jacobi {level=4 source=jacobi1862}
Read the opening sections of Jacobi's *Nova methodus* [@jacobi1862], published by Clebsch after Jacobi's death. Which problem about partial differential equations does Jacobi want to solve? Which combination of two linear first order operators $A(f)$ and $B(f)$ does he form, and why does it contain no second derivatives of $f$? Which identity among three brackets does he prove, and how is it related to @eq:vff-jacobi?
:::

::: exercise exr:vff-compute {level=2 compute=true}
The package `examples/G4/flow` has `Flow`, `Hopf`, `Rotation` and `Gap`.

1. Run `Flow` for the field `Hopf` from $(\frac12, \frac12, \frac12, \frac12)$ to $t = 2$ with $n = 10$, $20$ and $40$ steps, and compare with the exact curve $t \mapsto e^{it}z$. By which factor does the error fall when $n$ doubles? What does this say about the method?
2. Let $\mathbf{q} = (0.3, -0.5, 0.7)$. Compute $\lVert \texttt{Gap}(L_x, L_y, \mathbf{q}, t, 50) \rVert / t^2$ for $t = 0.2, 0.1, \dots, 0.00625$. Which number does it approach, and how fast? Which vector does the gap divided by $t^2$ approach?
:::

::: exercise exr:vff-lean {level=2 lean=true}
In Mathlib, `VectorField.lieBracket 𝕜 V W x` is the bracket of two vector fields on a normed space, given as maps $V, W \colon E \to E$. It is $DW(x) \, V(x) - DV(x) \, W(x)$, as in @prop:vff-bracket-coordinates. Show that the bracket is antisymmetric, item 1 of @thm:vff-bracket-jacobi.

```lean
example (V W : ℝ × ℝ → ℝ × ℝ) (x : ℝ × ℝ) :
    VectorField.lieBracket ℝ V W x = - VectorField.lieBracket ℝ W V x := by
  sorry
```
:::

::: lean exr:vff-lean
:::
