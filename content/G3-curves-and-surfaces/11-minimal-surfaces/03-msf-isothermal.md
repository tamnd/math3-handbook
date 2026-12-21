---
title: Isothermal coordinates
---

In isothermal coordinates the mean curvature is a Laplacian. This section proves that a surface in isothermal coordinates is minimal exactly when its three coordinate functions are harmonic. It proves that each minimal surface has isothermal coordinates, the case of @thm:ffm-isothermal-existence that Chapter 4 left open, and it deduces that no compact surface is minimal.

## The Laplacian of the chart

Let $\mathbf{x}$ have isothermal coordinates (@def:ffm-isothermal), with $E = G = \lambda^2$ and $F = 0$, where $\lambda > 0$. For a map $\mathbf{x}$ into $\mathbb{R}^3$ we write $\Delta\mathbf{x} = \mathbf{x}_{uu} + \mathbf{x}_{vv}$, the [[laplacian|Laplacian]] of each coordinate.

::: theorem thm:msf-harmonic (Minimal surfaces and harmonic functions)
Let $\mathbf{x} \colon U \to \mathbb{R}^3$ be a parametrization with isothermal coordinates, $E = G = \lambda^2$ and $F = 0$. Then
$$ \mathbf{x}_{uu} + \mathbf{x}_{vv} = 2\lambda^2 H N . $$ {#eq:msf-laplace}
So $\mathbf{x}$ is minimal if and only if its three coordinate functions are [[harmonic-function|harmonic]].
:::

::: proof
Differentiate $\langle \mathbf{x}_u, \mathbf{x}_u \rangle = \langle \mathbf{x}_v, \mathbf{x}_v \rangle$ with respect to $u$, and $\langle \mathbf{x}_u, \mathbf{x}_v \rangle = 0$ with respect to $v$:
$$ \langle \mathbf{x}_{uu}, \mathbf{x}_u \rangle = \langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle , \qquad \langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle + \langle \mathbf{x}_u, \mathbf{x}_{vv} \rangle = 0 . $$
Together they give $\langle \mathbf{x}_{uu} + \mathbf{x}_{vv}, \mathbf{x}_u \rangle = 0$. In the same way $\langle \mathbf{x}_{uu} + \mathbf{x}_{vv}, \mathbf{x}_v \rangle = 0$. So $\Delta\mathbf{x}$ is a multiple of $N$, and the multiple is $\langle \Delta\mathbf{x}, N \rangle = e + g$. With $E = G = \lambda^2$ and $F = 0$, @eq:msf-mean says $H = (e + g)/(2\lambda^2)$. This gives @eq:msf-laplace. Since $\lambda \ne 0$, we have $H = 0$ exactly when $\Delta\mathbf{x} = \mathbf{0}$.
:::

::: lean thm:msf-harmonic
:::

The theorem gives a second proof that Enneper's surface is minimal: its coordinates $u - u^3/3 + uv^2$, $v - v^3/3 + vu^2$ and $u^2 - v^2$ are harmonic. It also gives the second part of the story of @prop:ffm-helicoid-catenoid.

::: example ex:msf-family (The family of the catenoid and the helicoid)
The surfaces $\mathbf{x}_t = \cos t \, \mathbf{c} + \sin t \, \mathbf{h}$ of @eq:ffm-family have $E = G = \cosh^2 v$ and $F = 0$, so they are isothermal. The coordinates of the helicoid are harmonic:
$$ \Delta(\sinh v\sin u) = -\sinh v\sin u + \sinh v\sin u = 0 , \qquad \Delta(-\sinh v\cos u) = 0 , \qquad \Delta u = 0 . $$
The coordinates of the catenoid $\mathbf{c}$ are harmonic too (@exr:msf-catenoid-harmonic), since the catenoid is minimal. So the coordinates of each $\mathbf{x}_t$ are harmonic, and by @thm:msf-harmonic each surface of the family is minimal. The origin of the family is in @sec:msf-weierstrass.
:::

## Isothermal coordinates on a minimal surface

Chapter 4 stated @thm:ffm-isothermal-existence without proof. For a minimal surface the proof is explicit: the new coordinates come from two potentials of fields that the minimal surface equation makes closed.

::: theorem thm:msf-isothermal (Isothermal coordinates on minimal surfaces)
Each point of a minimal surface lies in the image of a parametrization with isothermal coordinates.
:::

::: proof
**Step 1: a graph.** Let $\mathbf{p} \in S$. A rotation of $\mathbb{R}^3$ keeps $H$ and isothermal coordinates. So by @prop:rsf-local-graph we can take a neighbourhood of $\mathbf{p}$ in $S$ that is the graph of a smooth function $h$ over an open disc $B$. Write $p = h_x$, $q = h_y$, $W = \sqrt{1 + p^2 + q^2}$, and let $M$ be the left side of @eq:msf-minimal-equation, so that $M = 0$ on $B$ by @prop:msf-minimal-equation.

**Step 2: two closed fields.** With $r = h_{xx}$, $s = h_{xy}$ and $t = h_{yy}$, the chain rule gives
$$ \frac{\partial}{\partial y} \frac{1 + p^2}{W} - \frac{\partial}{\partial x} \frac{pq}{W} = \frac{ps - qr}{W} - \frac{(1 + p^2)(ps + qt) - pq(pr + qs)}{W^3} = -\frac{qM}{W^3} . $$ {#eq:msf-closed}
For the second equality, multiply out $(ps - qr)(1 + p^2 + q^2)$ and collect the terms. In the same way
$$ \frac{\partial}{\partial y} \frac{pq}{W} - \frac{\partial}{\partial x} \frac{1 + q^2}{W} = \frac{pM}{W^3} . $$
Since $M = 0$, the fields $\big( (1 + p^2)/W, \, pq/W \big)$ and $\big( pq/W, \, (1 + q^2)/W \big)$ are closed on the disc $B$. By @thm:poincare-lemma they have potentials $F_1$ and $F_2$:
$$ \nabla F_1 = \Big( \frac{1 + p^2}{W}, \ \frac{pq}{W} \Big) , \qquad \nabla F_2 = \Big( \frac{pq}{W}, \ \frac{1 + q^2}{W} \Big) . $$

**Step 3: the new coordinates.** Let $\boldsymbol{\psi}(x, y) = (x + F_1, \ y + F_2)$. The graph chart $\mathbf{y}(x, y) = (x, y, h)$ has the matrix of the first fundamental form
$$ g = \begin{pmatrix} 1 + p^2 & pq \\ pq & 1 + q^2 \end{pmatrix} , \qquad \det g = W^2 , \qquad \operatorname{tr} g = 2 + p^2 + q^2 , $$
and Step 2 says that $D\boldsymbol{\psi} = I + g/W$. Its determinant is $2 + (2 + p^2 + q^2)/W > 0$. By @thm:inverse-function, $\boldsymbol{\psi}$ maps a neighbourhood $B'$ of the point under $\mathbf{p}$ one to one onto an open set $V$, with a smooth inverse.

**Step 4: the first fundamental form.** The chart $\mathbf{z} = \mathbf{y} \circ \boldsymbol{\psi}^{-1}$ on $V$ has the matrix $P^{\mathsf T} g P$ with $P = (D\boldsymbol{\psi})^{-1}$, by @eq:ffm-change. The matrices $g$ and $D\boldsymbol{\psi} = (W I + g)/W$ are symmetric and commute, so this matrix is $W^2 g \, (WI + g)^{-2}$. By the theorem of Cayley and Hamilton, $g^2 = (\operatorname{tr} g) \, g - W^2 I$, so
$$ (WI + g)^2 = W^2 I + 2Wg + g^2 = (2W + \operatorname{tr} g) \, g . $$
Hence $W^2 g \, (WI + g)^{-2} = \dfrac{W^2}{2W + \operatorname{tr} g} \, I$. So $\mathbf{z}$ has $E = G = W^2/(2W + 2 + p^2 + q^2)$ and $F = 0$.
:::

For the catenoid and the helicoid the isothermal charts are explicit. The proof matters for surfaces given as graphs, like Scherk's surface, and for the next theorem.

## No compact minimal surfaces

::: theorem thm:msf-no-compact (No compact minimal surface)
There is no compact minimal surface in $\mathbb{R}^3$.
:::

::: proof
Suppose that $S$ is compact and minimal. The continuous function $\lVert \mathbf{p} \rVert^2$ on $S$ takes its largest value at some $\mathbf{p}_0$. By @thm:msf-isothermal there is an isothermal chart $\mathbf{x} \colon V \to S$ with $\mathbf{x}(w_0) = \mathbf{p}_0$. The function $\ell = \langle \mathbf{x}, \mathbf{x} \rangle$ on $V$ has a local maximum at $w_0$. By @thm:msf-harmonic, $\Delta\mathbf{x} = \mathbf{0}$, so
$$ \Delta \ell = 2\lVert \mathbf{x}_u \rVert^2 + 2\lVert \mathbf{x}_v \rVert^2 + 2\langle \mathbf{x}, \Delta\mathbf{x} \rangle = 4\lambda^2 > 0 . $$
This contradicts @prop:hder-no-interior-max.
:::

Chapter 6 gave a different proof (@cor:gcv-no-compact-minimal): a compact surface has an elliptic point, where $K > 0$, but a minimal surface has $K \le 0$ (@prop:msf-nonpositive). The proof above shows more. A piece of a minimal surface cannot touch a sphere from the inside, so a compact piece with a boundary curve lies in the smallest ball about the origin that contains its boundary.

::: check chk:msf-isothermal
1. Find $\Delta\mathbf{x}$ for the sphere chart of @eq:rsf-stereo-inverse, and compare with @eq:msf-laplace.
2. In Step 3 of the proof of @thm:msf-isothermal, find $\boldsymbol{\psi}$ when $h$ is constant.
3. Why does the proof of @thm:msf-no-compact fail for the sphere?
:::
