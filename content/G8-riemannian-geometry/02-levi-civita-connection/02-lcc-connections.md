---
title: Connections
---

The two rules of Section 2.1 make sense for the sections of any vector bundle. Normal bundles, bundles of tensors and line bundles all have such derivatives, and the later chapters use them.

Let $\pi \colon E \to M$ be a vector bundle of rank $r$ (@def:vbd-vector-bundle), and let $\Gamma(E)$ be the space of its smooth sections. We also allow complex vector bundles. There each fibre $E_p$ is a complex vector space of dimension $r$, and the local trivializations are complex linear on the fibres. The functions that multiply sections are then complex valued.

::: definition def:lcc-connection (Connection)
A **connection on a vector bundle** $E \to M$ is a map $\nabla \colon \mathfrak{X}(M) \times \Gamma(E) \to \Gamma(E)$, written $(X, s) \mapsto \nabla_X s$, that is additive in $X$ and in $s$ and satisfies for each smooth function $f$
$$ \nabla_{fX} s = f \, \nabla_X s , \qquad \nabla_X(fs) = (Xf) \, s + f \, \nabla_X s . $$ {#eq:lcc-connection}
The section $\nabla_X s$ is the covariant derivative of $s$ along $X$. For a complex bundle, $\nabla_X$ is linear over $\mathbb{C}$, and $f$ may have complex values in the second rule.
:::

::: example ex:lcc-trivial (The trivial bundle)
A section of $M \times \mathbb{R}^r$ is a vector $s = (s^1, \dots, s^r)$ of functions. The map $\nabla_X s = Xs = (Xs^1, \dots, Xs^r)$ is a connection, the trivial one. Let $A$ be an $r \times r$ matrix of $1$-forms on $M$. Then $\nabla_X s = Xs + A(X) s$ is a connection too, since the extra term is linear over functions in both $X$ and $s$.
:::

::: example ex:lcc-projection (Projection)
Let $M$ be a submanifold of $\mathbb{R}^N$. A vector field $Y$ on $M$ is a map $M \to \mathbb{R}^N$ with $Y_p \in T_pM$. Put
$$ \nabla_X Y = (XY)^\top , $$
the orthogonal projection of the ordinary derivative to the tangent space. Projection is linear over functions, and $f Y$ is tangent. So $(X(fY))^\top = (Xf) Y + f (XY)^\top$, and $\nabla$ is a connection on $TM$. The same works for each subbundle of $M \times \mathbb{R}^N$, such as the normal bundle. We call it the connection by projection.
:::

## A connection is local

::: lemma lem:lcc-local (Locality)
Let $\nabla$ be a connection on $E$, and let $p \in M$. The value $(\nabla_X s)_p$ depends only on the vector $X_p$ and on the values of $s$ in a neighbourhood of $p$, however small.
:::

::: proof
By additivity we must show that $(\nabla_X s)_p = 0$ if $s = 0$ near $p$, and also if $X_p = 0$.

Let $s = 0$ on an open $U \ni p$. Take a smooth function $f$ with $f(p) = 1$ and support in $U$. Then $fs = 0$, so
$$ 0 = \nabla_X(fs)_p = (Xf)(p) \, s_p + f(p) (\nabla_X s)_p = (\nabla_X s)_p . $$

Let $X_p = 0$. Take a chart $(U, (x^i))$ at $p$ with $X = X^i \partial_i$ on $U$, and a function $\chi$ with $\chi(p) = 1$ and support in $U$. The fields $\chi \partial_i$ and the functions $\chi X^i$ are defined on all of $M$ if we extend them by $0$. Now $\chi^2 X = (\chi X^i)(\chi \partial_i)$, so
$$ (\nabla_X s)_p = \chi(p)^2 (\nabla_X s)_p = (\nabla_{\chi^2 X} s)_p = X^i(p) \, (\nabla_{\chi \partial_i} s)_p = 0 . $$
:::

So $\nabla_v s \in E_p$ makes sense for one vector $v \in T_pM$ and a section $s$ that is defined near $p$ only. To compute it, extend $v$ and $s$ from a neighbourhood of $p$ to $M$ with a bump function. In particular a connection on $E$ restricts to a connection on $E|_U$ for each open $U$.

## All connections on a bundle

The second half of the proof used only linearity over functions. The same argument, applied to $s$ in a local frame, gives a general fact. Let $A \colon \mathfrak{X}(M) \times \Gamma(E) \to \Gamma(E)$ be linear over functions in both arguments. Then $A(X, s)_p$ depends only on $X_p$ and $s_p$. So $A$ is a $1$-form on $M$ with values in the bundle $\operatorname{End} E$, whose fibre at $p$ is the space of linear maps $E_p \to E_p$. In short, a map that is linear over functions is a tensor.

::: proposition prop:lcc-affine (The space of connections)
1. Each vector bundle has a connection.
2. If $\nabla$ and $\nabla'$ are connections on $E$, then $A = \nabla' - \nabla$ is a $1$-form with values in $\operatorname{End} E$. Conversely, $\nabla + A$ is a connection for each such $A$.
:::

::: proof
For 2, subtract the second rule for $\nabla$ from the one for $\nabla'$. The terms $(Xf) s$ cancel, so $A(X, fs) = f A(X, s)$. Both connections are linear over functions in $X$, so $A$ is a tensor. If $A$ is a tensor, then $\nabla + A$ satisfies @eq:lcc-connection, since the new term is linear over functions.

For 1, cover $M$ by open sets $U_\alpha$ over which $E$ has a frame. The frame gives a trivial connection $\nabla^\alpha$ on $E|_{U_\alpha}$, as in @ex:lcc-trivial. Let $(\chi_\alpha)$ be a partition of unity subordinate to the cover (@thm:pou-partition-exists), and put $\nabla_X s = \sum_\alpha \chi_\alpha \nabla^\alpha_X s$. The first rule holds for each term. For the second,
$$ \nabla_X(fs) = \sum_\alpha \chi_\alpha \big( (Xf) s + f \, \nabla^\alpha_X s \big) = (Xf) s + f \, \nabla_X s , $$
because $\sum_\alpha \chi_\alpha = 1$.
:::

So the connections on $E$ form an affine space. It has no natural origin, and its space of translations is the space of $1$-forms with values in $\operatorname{End} E$. A sum of two connections is not a connection, but a mean with weights of sum $1$ is one.

## The matrix of a connection

Let $s_1, \dots, s_r$ be a frame of $E$ over an open set $U$. Each $\nabla_X s_j$ is a combination of the $s_i$, with coefficients that are linear over functions in $X$. So there are $1$-forms $\omega^i_j$ on $U$ with
$$ \nabla_X s_j = \omega^i_j(X) \, s_i . $$ {#eq:lcc-connection-forms}
The forms $\omega^i_j$ are the **connection forms** of $\nabla$ in the frame, and $\omega = (\omega^i_j)$ is their matrix. The upper index is the row and the lower index is the column. So column $j$ holds the derivative of $s_j$. This choice is fixed for the whole book. For a section $s = y^j s_j$ the product rule gives
$$ \nabla_X s = \big( X y^i + \omega^i_j(X) \, y^j \big) s_i , \qquad \text{in short} \quad \nabla s = dy + \omega y $$ {#eq:lcc-local-formula}
for the column $y$ of components. On the tangent bundle with the frame $\partial_1, \dots, \partial_n$ of a chart, one writes
$$ \nabla_{\partial_i} \partial_j = \Gamma^k_{ij} \, \partial_k , \qquad \omega^k_j = \Gamma^k_{ij} \, dx^i . $$ {#eq:lcc-gamma}
The functions $\Gamma^k_{ij}$ are the Christoffel symbols of $\nabla$ in the chart. The first lower index is the direction of the derivative. Then
$$ \nabla_X Y = \big( X Y^k + \Gamma^k_{ij} X^i Y^j \big) \partial_k . $$ {#eq:lcc-nabla-chart}

::: proposition prop:lcc-connection-matrix (Change of frame)
Let $s'_j = a^i_j s_i$ be a second frame over $U$, with an invertible matrix $a$ of functions. Then the matrix of $\nabla$ in the new frame is
$$ \omega' = a^{-1} \, da + a^{-1} \omega \, a . $$ {#eq:lcc-change-of-frame}
:::

::: proof
By the product rule $\nabla s'_j = da^i_j \, s_i + a^k_j \, \omega^i_k \, s_i = (da + \omega a)^i_j \, s_i$. The old frame is $s_i = (a^{-1})^l_i \, s'_l$. So $\nabla s'_j = \big( a^{-1}(da + \omega a) \big)^l_j \, s'_l$, and the matrix in brackets is $\omega'$.
:::

The term $a^{-1} \, da$ is the correction with second derivatives from @eq:lcc-second-derivatives, where $a$ is a Jacobian matrix.

::: example ex:lcc-polar (Polar coordinates in the plane)
On $\mathbb{R}^2 \setminus \{0\}$ the trivial connection has $\omega = 0$ in the frame $\partial_x, \partial_y$. The unit vectors $e_1 = \partial_r$ and $e_2 = \frac{1}{r} \partial_\theta$ have the components
$$ a = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} , \qquad \omega' = a^{-1} \, da = \begin{pmatrix} 0 & -d\theta \\ d\theta & 0 \end{pmatrix} . $$
So $\nabla e_1 = d\theta \, e_2$ and $\nabla e_2 = -d\theta \, e_1$. The same connection has the matrix $0$ in one frame and not in another.
:::

::: example ex:lcc-sphere-frame (The sphere)
On the unit sphere without the poles take $e_1 = \partial_\varphi$, which points south, and $e_2 = \frac{1}{\sin\varphi} \partial_\theta$, which points east. Section 2.1 computed the connection by projection: along a circle of latitude $\nabla_{\partial_\theta} e_2 = -\cos\varphi \, e_1$. In the same way $\partial_\theta e_1 = \cos\varphi \, e_2$ in $\mathbb{R}^3$. Along a meridian $e_2$ is constant, and the derivative of $e_1$ is normal to the sphere. So
$$ \omega = \begin{pmatrix} 0 & -\cos\varphi \, d\theta \\ \cos\varphi \, d\theta & 0 \end{pmatrix} . $$ {#eq:lcc-sphere-forms}
:::

::: pitfall pit:lcc-not-tensor
The matrix $\omega$ is not a tensor, and the Christoffel symbols are not the components of one. They depend on the frame through the term $a^{-1} \, da$. For each point $p$ there is even a frame with $\omega_p = 0$: take $a$ with $a(p) = I$ and $da_p = -\omega_p$ in @eq:lcc-change-of-frame. The difference of two connections has no such term, and it is a tensor.
:::

::: check chk:lcc-connections
1. Let $\nabla$ be a connection on $TM$. Is $\nabla'_X Y = \nabla_X Y + \langle X, Y \rangle Z$ with a fixed vector field $Z$ a connection? And $\nabla'_X Y = 2 \nabla_X Y$?
2. A real line bundle has a nowhere zero section $s$ over $U$ with $\nabla s = \omega s$. What is the connection form in the frame $e^h s$?
3. Compute the Christoffel symbols of the trivial connection of the plane in the coordinates $(r, \theta)$ from @ex:lcc-polar.
:::
