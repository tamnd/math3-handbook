---
title: The field of values and transient growth
---

The eigenvalues decide $A^k$ and $e^{tA}$ for large $k$ and $t$, but for a nonnormal matrix they say little about moderate $k$ and $t$. The field of values controls $e^{tA}$ for small $t$, and the Kreiss theorem ties the powers to the pseudospectra.

## The field of values

::: definition def:ept-field-of-values (Field of values)
The **field of values**, or numerical range, of $A$ is the set
$$ W(A) = \{ x^{*} A x : x \in \mathbb{C}^n, \ \lVert x \rVert = 1 \} . $$
:::

::: lean def:ept-field-of-values
:::

::: proposition prop:ept-spectrum-in-field (Basic properties)
Let $A$ be an $n \times n$ matrix.

1. Every eigenvalue of $A$ lies in $W(A)$.
2. $W(A)$ is compact, $W(U^{*} A U) = W(A)$ for unitary $U$, and $W(\alpha A + \beta I) = \alpha W(A) + \beta$ for complex $\alpha$ and $\beta$.
3. If $A$ is normal, $W(A)$ is the convex hull of the eigenvalues. If $A$ is Hermitian, $W(A) = [\lambda_n, \lambda_1]$.
:::

::: proof
For a unit eigenvector $x$ with $A x = \lambda x$ we get $x^{*} A x = \lambda$, which proves the first claim. The other claims are @exr:ept-field-basic.
:::

::: lean prop:ept-spectrum-in-field
:::

For a $2 \times 2$ matrix $W(A)$ has an exact description.

::: proposition prop:ept-elliptical-range (Elliptical range theorem) {lean="none: the description of the field of values of a 2 by 2 matrix as an elliptical disc needs a long computation in the plane, and Mathlib has no elliptical discs"}
Let $A$ be $2 \times 2$ with the eigenvalues $\lambda_1$ and $\lambda_2$. Then $W(A)$ is the closed elliptical disc with foci $\lambda_1$ and $\lambda_2$ and minor axis of length $\operatorname{dep}(A)$. If $\operatorname{dep}(A) = 0$, it is the segment from $\lambda_1$ to $\lambda_2$.
:::

::: proof
A unitary Schur form gives $A = Q \begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix} Q^{*}$ with $\lvert c \rvert = \operatorname{dep}(A)$. Shifting, rotating and a diagonal unitary similarity move the foci and $W(A)$ alike (@prop:ept-spectrum-in-field), so we may assume $A = \begin{pmatrix} a & b \\ 0 & -a \end{pmatrix}$ with $a, b \ge 0$.

Up to a factor of modulus 1, every unit vector is $x = (\cos t, e^{i \varphi} \sin t)$ with $0 \le t \le \pi / 2$. With $s = 2 t$ and $B = b / 2$,
$$ x^{*} A x = a \cos s + B \sin s \, e^{i \varphi} , \qquad 0 \le s \le \pi . $$ {#eq:ept-2x2-field}
Let $u + i v$ be this point and $R^{2} = a^{2} + B^{2}$. We claim that $W(A)$ is the set $\mathcal{E}$ given by $u^{2} / R^{2} + v^{2} / B^{2} \le 1$, with foci $\pm a$ and minor axis $2 B = \operatorname{dep}(A)$.

$W(A) \subseteq \mathcal{E}$: by the Cauchy-Schwarz inequality, $u^{2} = (a \cos s + B \sin s \cos \varphi)^{2} \le R^{2} (\cos^{2} s + \sin^{2} s \cos^{2} \varphi)$. So $u^{2} / R^{2} \le 1 - \sin^{2} s \sin^{2} \varphi = 1 - v^{2} / B^{2}$.

$\mathcal{E} \subseteq W(A)$: for fixed $s$ the points @eq:ept-2x2-field form the circle with centre $a \cos s$ and radius $B \sin s$. A point $(u, v)$ lies on it when $h = u^{2} + v^{2} - B^{2} - 2 a u \gamma + R^{2} \gamma^{2}$ vanishes, with $\gamma = \cos s$. At $\gamma = \pm 1$, $h = (u \mp a)^{2} + v^{2} \ge 0$. At $\gamma = a u / R^{2}$, $h = B^{2} (u^{2} / R^{2} + v^{2} / B^{2} - 1) \le 0$ on $\mathcal{E}$. So $h$ has a zero. If $b = 0$ the points fill the segment $[-a, a]$.
:::

::: theorem thm:ept-toeplitz-hausdorff (Toeplitz and Hausdorff) {lean="none: the proof reduces to the elliptical range theorem for compressions of order 2, prop:ept-elliptical-range, which is also not stated"}
The field of values of every square matrix is convex.
:::

::: proof
Let $z_1 = x_1^{*} A x_1$ and $z_2 = x_2^{*} A x_2$ with unit $x_1$, $x_2$, not multiples of each other. Let the $n \times 2$ matrix $P$ have orthonormal columns spanning $x_1$ and $x_2$. The unit vectors of the span are $P w$ with $\lVert w \rVert = 1$, and $(P w)^{*} A (P w) = w^{*} P^{*} A P w$. So $W(P^{*} A P)$ is a subset of $W(A)$ that contains $z_1$ and $z_2$. By @prop:ept-elliptical-range it is convex, so it contains the segment from $z_1$ to $z_2$.
:::

## Computing the boundary

Since $\operatorname{Re} x^{*} A x = x^{*} H x$ with $H = (A + A^{*}) / 2$, the largest real part on $W(A)$ is $\lambda_1(H)$, reached at a unit eigenvector $x$ of $H$. Rotating $A$ by $e^{-i \phi}$ gives the other directions (@exr:ept-support).

::: algorithm alg:ept-field-boundary (Boundary of the field of values)
1. for $\phi = 2 \pi k / m$, $k = 0, \dots, m - 1$:
2. | $H \leftarrow (e^{-i \phi} A + e^{i \phi} A^{*}) / 2$
3. | $x \leftarrow$ a unit eigenvector of $H$ for its largest eigenvalue
4. | $z_k \leftarrow x^{*} A x$
5. return the points $z_0, \dots, z_{m - 1}$, in counterclockwise order
:::

`FieldBoundary` in `examples/C3/pspec/` writes $H = P + i Q$ as the real symmetric matrix with the blocks $P$, $-Q$, $Q$ and $P$, which has the same eigenvalues twice, and uses a Jacobi solver. @fig:ept-field shows two fields of values.

::: figure fig:ept-field {fig=c3-ept-field width=0.9}
(a) $W(A)$ for the rows $(1, 2)$ and $(0, 3)$: the elliptical disc $(u - 2)^{2} / 2 + v^{2} \le 1$ (accent) with foci 1 and 3 (black). Grey dots are $x^{*} A x$ for 400 random unit $x$. (b) A random real $R$ of order 8: the boundary of $W(R)$ from 180 directions and the eigenvalues. The numerical abscissa is $0.548$ (dashed), against $0.427$ for the eigenvalues. The numerical radius is $0.723$, and $\lVert R \rVert = 0.954$.
:::

## The numerical abscissa and the exponential

The **numerical abscissa** $\omega(A) = \max \operatorname{Re} W(A) = \lambda_1(H)$ controls the start of $e^{tA}$:
$$ \lVert e^{tA} \rVert \le e^{t \omega(A)} \quad (t \ge 0) , \qquad \frac{d}{dt} \lVert e^{tA} \rVert \Big|_{t = 0^{+}} = \omega(A) . $$ {#eq:ept-omega}
For the bound, $x(t) = e^{tA} x_0$ has $\frac{d}{dt} \lVert x \rVert^{2} = 2 \operatorname{Re} x^{*} A x \le 2 \omega(A) \lVert x \rVert^{2}$. For the slope, the largest eigenvalue of $(I + t A)^{*} (I + t A) = I + 2 t H + t^{2} A^{*} A$ is $1 + 2 t \omega(A) + O(t^{2})$.

The spectral abscissa $\alpha(A) = \max \operatorname{Re} \lambda_i \le \omega(A)$ controls $e^{tA}$ as $t \to \infty$. If $\alpha(A) < 0 < \omega(A)$, the norm first grows and later decays, which is called **transient growth**. A normal matrix has none, since $\lVert e^{tA} \rVert = e^{t \alpha(A)}$ and $\lVert A^k \rVert = \rho(A)^k$.

## Powers and the Kreiss matrix theorem

For powers, $\lVert A^k \rVert \to 0$ when the [[spectral-radius|spectral radius]] $\rho(A)$ is below 1. How far $\lVert A^k \rVert$ can rise first (@fig:ept-transient) is measured by the Kreiss constant
$$ K(A) = \sup_{\lvert z \rvert > 1} (\lvert z \rvert - 1) \, \lVert (z I - A)^{-1} \rVert . $$ {#eq:ept-kreiss}
In terms of pseudospectra, $K(A) > \eta / \varepsilon$ when $\Lambda_\varepsilon(A)$ contains a point with $\lvert z \rvert > 1 + \eta$.

::: theorem thm:ept-kreiss (The Kreiss matrix theorem) {lean="none: the upper bound needs a contour integral of the resolvent and a bound on the arc length of rational curves, and Mathlib has no such estimate"}
For every $n \times n$ matrix $A$,
$$ K(A) \le \sup_{k \ge 0} \lVert A^k \rVert \le e \, n \, K(A) . $$
:::

For the lower bound let $M = \sup_k \lVert A^k \rVert < \infty$. For $\lvert z \rvert > 1$ the Neumann series $(z I - A)^{-1} = \sum_{k \ge 0} A^k / z^{k + 1}$ has norm at most $M / (\lvert z \rvert - 1)$. The upper bound is harder (@exr:ept-kreiss).

::: figure fig:ept-transient {fig=c3-ept-transient width=0.9}
(a) $\lVert A^k \rVert$ for the rows $(0.9, 5)$ and $(0, 0.8)$. It rises to $13.48$ at $k = 6$, then decays. The dashed curve is $0.9^{k}$, the rate of the spectral radius. The dashed line is $K(A) = 8.61$. (b) $\lVert e^{tB} \rVert$ for $B = A - I$, with spectral abscissa $-0.1$. It starts with the slope $\omega(B) = 2.35$ (black segment) and peaks at $12.5$ near $t = 6.9$.
:::

In panel (a) the bounds of @thm:ept-kreiss read $8.61 \le 13.48 \le 46.8$. The eigenvalues do not suggest a growth by a factor of 13. The field of values predicts the start of $\lVert e^{tB} \rVert$, and the pseudospectra bound its size.

::: check chk:ept-field
1. Find $W(A)$ and $\omega(A)$ for $A = \operatorname{diag}(1, i)$.
2. What is $\omega(A)$ for the matrix with rows $(0, 2)$ and $(0, 0)$, and what does it say about $\lVert e^{tA} \rVert$ for small $t$?
3. Show from the Neumann series that $\lVert (z I - A)^{-1} \rVert \le 1 / (\lvert z \rvert - \lVert A \rVert)$ when $\lvert z \rvert > \lVert A \rVert$. What does this say about $\Lambda_\varepsilon(A)$?
:::
