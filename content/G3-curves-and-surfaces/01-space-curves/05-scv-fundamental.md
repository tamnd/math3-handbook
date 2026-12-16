---
title: The fundamental theorem of curves
---

N2 stated in a remark that the curvature and the torsion determine a curve (@rem:cur-fundamental-theorem). We now prove it. The proof turns the Frenet equations around. Instead of reading $\kappa$ and $\tau$ off a given frame, we solve the equations for the frame with $\kappa$ and $\tau$ given, and then integrate the tangent to get the curve. Two points need care. The solution of the equations must be an orthonormal frame, and the curve built from it must have the given curvature and torsion.

## The frame stays orthonormal

Write the frame as the matrix $F$ whose rows are $\mathbf{T}$, $\mathbf{N}$ and $\mathbf{B}$. The Frenet equations @eq:cur-frenet say $F' = KF$ with
$$ K = \begin{pmatrix} 0 & \kappa & 0 \\ -\kappa & 0 & \tau \\ 0 & -\tau & 0 \end{pmatrix} , \qquad K^{\mathsf T} = -K . $$ {#eq:scv-frenet-matrix}
A frame is orthonormal exactly when $F$ is an orthogonal matrix, that is, $FF^{\mathsf T} = I$. A skew-symmetric $K$ keeps this property.

::: lemma lem:scv-skew-orthonormal (Skew-symmetric systems keep frames orthonormal)
Let $K : [a, b] \to \mathbb{R}^{3 \times 3}$ be continuous with $K(s)^{\mathsf T} = -K(s)$ for all $s$, and let $F$ solve $F' = KF$ with $F(s_0)$ orthogonal. Then $F(s)$ is orthogonal and $\det F(s) = \det F(s_0)$ for all $s \in [a, b]$.
:::

::: proof
Let $P = FF^{\mathsf T}$. By the product rule and $K^{\mathsf T} = -K$,
$$ P' = F'F^{\mathsf T} + F(F')^{\mathsf T} = KFF^{\mathsf T} + FF^{\mathsf T}K^{\mathsf T} = KP - PK . $$
This is a linear system for the nine entries of $P$, with continuous coefficients, and $P(s_0) = I$. The constant function $I$ solves the same system, since $KI - IK = 0$. By the uniqueness part of @thm:scv-linear-ode, $P(s) = I$ for all $s$. So $F(s)$ is orthogonal, and $\det F(s) = \pm 1$. A continuous function with values in $\{1, -1\}$ on an interval is constant, by the intermediate value theorem.
:::

## The theorem

::: theorem thm:scv-fundamental (Fundamental theorem of the local theory of curves)
Let $I$ be an interval, $\kappa : I \to \mathbb{R}$ of class $C^1$ with $\kappa > 0$, and $\tau : I \to \mathbb{R}$ continuous.

1. There is a unit speed curve $\boldsymbol{\beta} : I \to \mathbb{R}^3$ of class $C^3$ with curvature $\kappa$ and torsion $\tau$.
2. For $s_0 \in I$, a point $\mathbf{p}_0$ and an orthonormal basis $\mathbf{T}_0, \mathbf{N}_0, \mathbf{B}_0$ with $\mathbf{B}_0 = \mathbf{T}_0 \times \mathbf{N}_0$, there is exactly one such curve with $\boldsymbol{\beta}(s_0) = \mathbf{p}_0$ and the frame $\mathbf{T}_0, \mathbf{N}_0, \mathbf{B}_0$ at $s_0$.
3. Two unit speed curves on $I$ with the curvature $\kappa$ and the torsion $\tau$ differ by a proper rigid motion: $\boldsymbol{\beta}_2 = M \circ \boldsymbol{\beta}_1$.
:::

::: proof
*Existence.* Let $I = [a, b]$ first. Let $F$ be the solution of $F' = KF$ on $I$ with $K$ from @eq:scv-frenet-matrix and $F(s_0)$ the matrix with the rows $\mathbf{T}_0, \mathbf{N}_0, \mathbf{B}_0$ (@thm:scv-linear-ode). Call its rows $\mathbf{T}, \mathbf{N}, \mathbf{B}$. By @lem:scv-skew-orthonormal they form an orthonormal basis for each $s$, with $\det F = \det F(s_0) = 1$, so $\mathbf{B} = \mathbf{T} \times \mathbf{N}$. Let
$$ \boldsymbol{\beta}(s) = \mathbf{p}_0 + \int_{s_0}^s \mathbf{T}(u)\,du . $$
Then $\boldsymbol{\beta}' = \mathbf{T}$ has length $1$, and $\boldsymbol{\beta}'' = \mathbf{T}' = \kappa\mathbf{N}$. Since $\kappa$ and $\mathbf{N}$ are of class $C^1$, $\boldsymbol{\beta}$ is of class $C^3$. Its curvature is $\lVert \kappa\mathbf{N} \rVert = \kappa$, its principal normal is $\mathbf{T}'/\kappa = \mathbf{N}$, and its binormal is $\mathbf{T} \times \mathbf{N} = \mathbf{B}$. From $\mathbf{B}' = -\tau\mathbf{N}$, its torsion is $\tau$ (@def:torsion).

*Uniqueness.* Let $\tilde{\boldsymbol{\beta}}$ be a second such curve, with the same point and frame at $s_0$. By @thm:frenet-equations its frame $\tilde F$ satisfies $\tilde F' = K\tilde F$ with the same $K$ and the same value at $s_0$. By @thm:scv-linear-ode, $\tilde F = F$. So $\tilde{\boldsymbol{\beta}}' = \mathbf{T} = \boldsymbol{\beta}'$, and the two curves agree at $s_0$, so they agree everywhere.

*Any interval.* If $I$ is not closed and bounded, it is the union of closed intervals $[a_n, b_n]$ that contain $s_0$ and grow with $n$. The curves on these intervals agree on their overlaps, by uniqueness, and together they form the curve on $I$.

*Rigid motions.* Let $\boldsymbol{\beta}_1$ and $\boldsymbol{\beta}_2$ have the curvature $\kappa$ and the torsion $\tau$, with the frames $F_1$ and $F_2$. Let $Q$ be the matrix that maps the frame of $\boldsymbol{\beta}_1$ at $s_0$ to that of $\boldsymbol{\beta}_2$: $Q = F_2(s_0)^{\mathsf T}F_1(s_0)$. It is orthogonal, and $\det Q = 1 \cdot 1 = 1$. Let $M(\mathbf{x}) = Q\mathbf{x} + \boldsymbol{\beta}_2(s_0) - Q\boldsymbol{\beta}_1(s_0)$. By @prop:scv-invariance the curve $M \circ \boldsymbol{\beta}_1$ has curvature $\kappa$, torsion $\tau$, and the frame $QF_1(s_0)$, as rows, at $s_0$. This is the frame of $\boldsymbol{\beta}_2$ at $s_0$, and $M(\boldsymbol{\beta}_1(s_0)) = \boldsymbol{\beta}_2(s_0)$. By part 2, $M \circ \boldsymbol{\beta}_1 = \boldsymbol{\beta}_2$.
:::

The theorem says that the shape of a space curve with $\kappa > 0$ is fixed by two functions, its curvature and its torsion as functions of arc length. These are its [natural equations]{.idx}. Two curves with the same $\kappa$ and opposite $\tau$ are mirror images. The mirror of the first has the torsion $-\tau$ by @prop:scv-invariance, and by part 3 it differs from the second by a proper motion. So the two differ by an improper motion.

## Constant curvature and torsion

::: corollary cor:scv-helix-unique (Curves with constant curvature and torsion)
Let $\kappa > 0$ and $\tau$ be constants. Every unit speed curve with curvature $\kappa$ and torsion $\tau$ is, up to a proper rigid motion, the helix
$$ \boldsymbol{\beta}(s) = \big(r\cos(s/w), \, r\sin(s/w), \, cs/w\big) , \qquad r = \frac{\kappa}{\kappa^2 + \tau^2} , \quad c = \frac{\tau}{\kappa^2 + \tau^2} , \quad w = \sqrt{r^2 + c^2} . $$
For $\tau = 0$ it is a circle of radius $1/\kappa$.
:::

::: proof
By @ex:cur-helix-frenet this helix has curvature $r/w^2$ and torsion $c/w^2$, also for $c \le 0$. With the given $r$ and $c$, $w^2 = r^2 + c^2 = 1/(\kappa^2 + \tau^2)$, so $r/w^2 = \kappa$ and $c/w^2 = \tau$. Part 3 of @thm:scv-fundamental does the rest.
:::

So the helix plays the role among space curves that the circle plays among plane curves: it is the only curve that looks the same at every point. A rigid motion that moves the helix along itself, a screw motion, carries the point at $s$ to the point at $s + \ell$ for each $\ell$. @fig:scv-helix-family shows helices with $\kappa = 1$. As $\tau$ grows from $0$, the circle opens into a helix whose radius shrinks and whose pitch first grows and then shrinks.

::: figure fig:scv-helix-family {fig=g3-scv-helix-family width=1.0}
Five unit speed curves of the same length with curvature $\kappa = 1$ and the torsions $0$, $0.3$, $0.7$, $1.2$ and $2$. Each is a helix of radius $\kappa/(\kappa^2 + \tau^2)$, and the first is the unit circle.
:::

The same idea applies to periodic functions. If $\kappa$ and $\tau$ have the period $\ell$, the curve $s \mapsto \boldsymbol{\beta}(s + \ell)$ has the same curvature and torsion as $\boldsymbol{\beta}$.

::: corollary cor:scv-periodic (Periodic curvature and torsion)
If $\kappa$ and $\tau$ are defined on $\mathbb{R}$ and have the period $\ell > 0$, there is a proper rigid motion $M$ with $\boldsymbol{\beta}(s + \ell) = M(\boldsymbol{\beta}(s))$ for all $s$. The curve is closed with period $\ell$ if and only if $M$ is the identity.
:::

::: proof
Part 3 of @thm:scv-fundamental, applied to $\boldsymbol{\beta}$ and $s \mapsto \boldsymbol{\beta}(s + \ell)$, gives $M$. If $M$ is the identity, $\boldsymbol{\beta}(s + \ell) = \boldsymbol{\beta}(s)$. Conversely, let the curve be closed with period $\ell$. Then $M$ fixes the point $\boldsymbol{\beta}(s_0)$, and its linear part $Q$ fixes the frame at $s_0$. So $Q = I$, and $M$ is the identity.
:::

For most periodic $\kappa$ and $\tau$ the motion $M$ is not the identity, and the curve is not closed. Its pieces over the periods are congruent copies of each other, as the curve of @fig:scv-rebuild shows.

::: check chk:scv-fundamental
1. Which unit speed curves have $\kappa = 2$ and $\tau = 0$? Which have $\kappa = 1$ and $\tau = -1$?
2. In the proof of @lem:scv-skew-orthonormal, where is $K^{\mathsf T} = -K$ used?
3. A unit speed curve has $\kappa(s) = 1$ and $\tau(s) = 0$ for $s \le 0$, and $\kappa(s) = 1$, $\tau(s) = 1$ for $s > 0$. Describe it.
:::
