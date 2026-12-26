---
title: Parallel surfaces
---

Move each point of a surface by the same distance $t$ along its normal. The points form a new surface, parallel to the first, like the surface of a layer of paint of thickness $t$. Its area and the volume of the layer are polynomials in $t$, and their coefficients are the area, the total mean curvature and the total Gauss curvature. This gives the mean curvature a meaning of its own.

## The curvatures of a parallel surface

::: definition def:gcv-parallel-surface (Parallel surface)
Let $S$ be an oriented surface with the unit normal $\mathbf{N}$, and let $t$ be a number. The **parallel surface** of $S$ at the distance $t$ is the set $S^t$ of the points $\mathbf{p} + t\,\mathbf{N}(\mathbf{p})$, $\mathbf{p} \in S$. A chart $\mathbf{x}$ of $S$ gives the map $\mathbf{x}^t = \mathbf{x} + t\,\mathbf{N}$.
:::

::: lean def:gcv-parallel-surface
:::

::: proposition prop:gcv-parallel (Curvatures of a parallel surface) {lean="none: this library has only the area formula at one point, not the curvatures of the parallel surface"}
In a chart with the chart normal,
$$ \mathbf{x}^t_u \times \mathbf{x}^t_v = \big( 1 - 2Ht + Kt^2 \big)\, \mathbf{x}_u \times \mathbf{x}_v . $$ {#eq:gcv-parallel-area}
Where $1 - 2Ht + Kt^2 > 0$, the map $\mathbf{x}^t$ is regular, its chart normal at $\mathbf{x}^t(u, v)$ is $\mathbf{N}(u, v)$, and its principal curvatures are $k_i/(1 - tk_i)$ in the same principal directions. So
$$ K^t = \frac{K}{1 - 2Ht + Kt^2} , \qquad H^t = \frac{H - Kt}{1 - 2Ht + Kt^2} . $$ {#eq:gcv-parallel}
:::

::: proof
Since $\mathbf{N}_u = -W\mathbf{x}_u$, we have $\mathbf{x}^t_u = (I - tW)\,\mathbf{x}_u$ and $\mathbf{x}^t_v = (I - tW)\,\mathbf{x}_v$, with $I$ the identity of $T_{\mathbf{p}}S$. As in the proof of @lem:gcv-normal-cross, their cross product is $\det(I - tW)\,\mathbf{x}_u \times \mathbf{x}_v$. In a basis of principal directions $\det(I - tW) = (1 - tk_1)(1 - tk_2) = 1 - 2Ht + Kt^2$.

Where this factor is positive, $\mathbf{x}^t_u$ and $\mathbf{x}^t_v$ lie in $T_{\mathbf{p}}S$ and their cross product is a positive multiple of $\mathbf{N}$. So the chart normal of $\mathbf{x}^t$ is $\mathbf{N}$, and its derivative is $\mathbf{N}_u = -W\mathbf{x}_u = -W(I - tW)^{-1}\mathbf{x}^t_u$, and the same for $v$. So the shape operator of $\mathbf{x}^t$ is $W(I - tW)^{-1}$. A principal direction $\mathbf{e}_i$ of $W$ is an eigenvector of it with the eigenvalue $k_i/(1 - tk_i)$. Then $K^t = k_1k_2/((1 - tk_1)(1 - tk_2))$, and
$$ H^t = \frac{1}{2}\Big( \frac{k_1}{1 - tk_1} + \frac{k_2}{1 - tk_2} \Big) = \frac{k_1 + k_2 - 2tk_1k_2}{2(1 - tk_1)(1 - tk_2)} = \frac{H - Kt}{1 - 2Ht + Kt^2} . $$
:::

For the sphere of radius $r$ with the outward normal, $k_i = -1/r$, and the parallel surface has $k_i/(1 - tk_i) = -1/(r + t)$. It is the sphere of radius $r + t$.

The factor $1 - tk_i$ vanishes at $t = 1/k_i$, at the centre $\mathbf{p} + \mathbf{N}/k_i$ of the principal curvature. These centres form the [focal set]{.idx} of $S$, and the parallel surfaces are singular where they meet it. The same happens in the plane: a curve $\boldsymbol{\alpha}$ with the unit normal $\mathbf{n}$ and the signed curvature $\kappa$ has $(\boldsymbol{\alpha} + t\mathbf{n})' = (1 - t\kappa)\,\boldsymbol{\alpha}'$, and its parallel curves have cusps on its evolute, as @fig:gcv-parallel shows.

::: figure fig:gcv-parallel {fig=g3-gcv-parallel width=0.62}
An ellipse with the semi-axes $2$ and $1.4$ (thick), its parallel curves at the distances $-0.5$, $0.5$ and $1.7$ along the inward normal (thin), and its evolute, the curve of its centres of curvature (dashed). The curve at the distance $1.7$ has four cusps on the evolute, where $1 - t\kappa = 0$.
:::

## Steiner's formula

For a compact surface, the parallel surfaces at small distances are regular and do not cross themselves.

::: lemma lem:gcv-tube (Small parallel surfaces)
Let $S$ be a compact oriented surface. There is an $\varepsilon > 0$ such that $1 - 2Hs + Ks^2 > 0$ on $S$ for $\lvert s \rvert < \varepsilon$, and the map $(\mathbf{p}, s) \mapsto \mathbf{p} + s\,\mathbf{N}(\mathbf{p})$ is one to one on $S \times (-\varepsilon, \varepsilon)$.
:::

::: proof
The principal curvatures are continuous by @prop:gcv-principal-from-kh, so they are bounded on $S$ by a number $k$. For $\lvert s \rvert < 1/(2k)$ both factors $1 - sk_i$ are positive.

Suppose that no $\varepsilon$ makes the map one to one. Then for each $n$ there are pairs $(\mathbf{p}_n, s_n) \ne (\mathbf{q}_n, \sigma_n)$ with $\lvert s_n \rvert, \lvert \sigma_n \rvert < 1/n$ and the same image. By @thm:bolzano-weierstrass-rn we may assume that $\mathbf{p}_n \to \mathbf{p}$ and $\mathbf{q}_n \to \mathbf{q}$. Since $\lVert \mathbf{p}_n - \mathbf{q}_n \rVert \le \lvert s_n \rvert + \lvert \sigma_n \rvert$, $\mathbf{p} = \mathbf{q}$. Let $\mathbf{x}$ be a chart about $\mathbf{p} = \mathbf{x}(u_0, v_0)$. The map $\mathbf{G}(u, v, s) = \mathbf{x}(u, v) + s\,\mathbf{N}(u, v)$ has the columns $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ in its Jacobian matrix at $(u_0, v_0, 0)$, and they are independent. By @thm:inverse-function, $\mathbf{G}$ is one to one near $(u_0, v_0, 0)$. For large $n$ both pairs lie in this neighbourhood, which is a contradiction.
:::

::: theorem thm:gcv-steiner (Steiner's formula)
Let $S$ be a compact oriented surface, and let $\varepsilon$ be as in @lem:gcv-tube. For $\lvert t \rvert < \varepsilon$ the area of $S^t$ is
$$ A(S^t) = A(S) - 2t\iint_S H\,dA + t^2 \iint_S K\,dA , $$ {#eq:gcv-steiner-area}
and for $0 < t < \varepsilon$ the volume of the layer $\{ \mathbf{p} + s\,\mathbf{N}(\mathbf{p}) : \mathbf{p} \in S, \ 0 \le s \le t \}$ is
$$ V(t) = t\,A(S) - t^2\iint_S H\,dA + \frac{t^3}{3} \iint_S K\,dA . $$ {#eq:gcv-steiner-volume}
:::

::: proof
Cut $S$ into pieces $\mathbf{x}(Q)$ in charts. On each piece, @eq:gcv-parallel-area with a positive factor gives
$$ A(\mathbf{x}^t(Q)) = \iint_Q \big( 1 - 2Ht + Kt^2 \big)\, \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert \, du\,dv . $$
Add over the pieces. For the volume, the map $\mathbf{G}$ of the lemma is one to one on $Q \times [0, t]$. The determinant of its Jacobian matrix is the triple product $\langle \mathbf{x}^s_u \times \mathbf{x}^s_v, \mathbf{N} \rangle = (1 - 2Hs + Ks^2)\lVert \mathbf{x}_u \times \mathbf{x}_v \rVert > 0$. By @thm:change-of-variables the volume of $\mathbf{G}(Q \times [0, t])$ is the integral of this over $Q \times [0, t]$. Integrate in $s$ first and add over the pieces.
:::

These polynomials are **Steiner's formula**. For the sphere of radius $r$ with the outward normal, $\iint H\,dA = -4\pi r$ and $\iint K\,dA = 4\pi$, and @eq:gcv-steiner-area gives $4\pi r^2 + 8\pi rt + 4\pi t^2 = 4\pi(r + t)^2$. For the torus of @eq:gmap-torus, $H\,dA = -\frac12(A + 2R\cos v)\,du\,dv$ by @eq:gcv-torus, so $\iint H\,dA = -2\pi^2 A$. With $\iint K\,dA = 0$ this gives $A(S^t) = 4\pi^2 A(R + t)$, the area of the torus with the tube radius $R + t$.

The derivative of @eq:gcv-steiner-area at $t = 0$ is $-2\iint H\,dA$. So the total mean curvature is the rate at which the area changes when the surface moves along its normals. Chapter 11 moves each point by its own distance and finds the surfaces whose area cannot decrease to first order: they are those with $H = 0$.

::: check chk:gcv-parallel
1. Find $K^t$ and $H^t$ for the parallel surfaces of the cylinder of radius $r$ with the outward normal, and describe the surfaces.
2. For which $t$ does @eq:gcv-steiner-volume give the volume of the shell between the spheres of radius $r$ and $r + t$? Check it.
:::
