---
title: The rotation index
---

Walk once around a closed curve and watch the direction in which you face. When you are back at the start you face the same way, so the direction has turned by a whole number of full turns. This number is the rotation index. This section defines it with an angle function, proves that it does not depend on the choices made, and shows that it does not change when the curve is deformed through regular curves.

## Closed curves and their index

A closed regular curve $\boldsymbol{\gamma} : [a, b] \to \mathbb{R}^2$ of class $C^k$ is one whose periodic extension to $\mathbb{R}$, with period $b - a$, is of class $C^k$. For $k = 1$ this means $\boldsymbol{\gamma}(a) = \boldsymbol{\gamma}(b)$ and $\boldsymbol{\gamma}'(a) = \boldsymbol{\gamma}'(b)$. Its unit tangent $\mathbf{T} = \boldsymbol{\gamma}'/\lVert \boldsymbol{\gamma}' \rVert$ is continuous on $[a, b]$, so it has an angle function $\theta$ by @thm:gpc-lifting. Since $\mathbf{e}(\theta(b)) = \mathbf{T}(b) = \mathbf{T}(a) = \mathbf{e}(\theta(a))$, the difference $\theta(b) - \theta(a)$ is a multiple of $2\pi$.

::: definition def:gpc-rotation-index (Rotation index)
The **rotation index** of a closed regular plane curve $\boldsymbol{\gamma}$ of class $C^1$ on $[a, b]$ is the integer
$$ n_{\boldsymbol{\gamma}} = \frac{\theta(b) - \theta(a)}{2\pi} , $$
where $\theta$ is an angle function of $\boldsymbol{\gamma}$.
:::

::: lean def:gpc-rotation-index
:::

::: theorem thm:gpc-rotation-integer (Properties of the rotation index)
Let $\boldsymbol{\gamma}$ be a closed regular plane curve of class $C^1$ on $[a, b]$.

1. The integer $n_{\boldsymbol{\gamma}}$ does not depend on the choice of the angle function.
2. It does not change under a reparametrization $t = h(u)$ with $h' > 0$, and it changes sign under the reversal $u \mapsto \boldsymbol{\gamma}(a + b - u)$.
3. It does not depend on the start point: the same curve run from $c$ to $c + (b - a)$ has the same index.
4. If $\boldsymbol{\gamma}$ is of class $C^2$ with length $L$ and $\boldsymbol{\beta}$ is its arc length parametrization, then
$$ n_{\boldsymbol{\gamma}} = \frac{1}{2\pi} \int_0^L \kappa_s(s)\,ds . $$ {#eq:gpc-index-integral}
:::

::: proof
1. Two angle functions differ by a constant, which cancels in $\theta(b) - \theta(a)$.

2. If $\tilde{\boldsymbol{\gamma}} = \boldsymbol{\gamma} \circ h$ with $h' > 0$, then $\tilde{\boldsymbol{\gamma}}' = h'\,(\boldsymbol{\gamma}' \circ h)$ has the unit tangent $\mathbf{T} \circ h$, so $\theta \circ h$ is an angle function of $\tilde{\boldsymbol{\gamma}}$. It has the same values at the ends. The reversed curve has the unit tangent $-\mathbf{T}(a + b - u) = \mathbf{e}(\theta(a + b - u) + \pi)$, so its angle changes by $\theta(a) - \theta(b)$.

3. Extend $\boldsymbol{\gamma}$ periodically to $\mathbb{R}$ and take an angle function $\theta$ on $\mathbb{R}$, by the remark after @thm:gpc-lifting. The function $t \mapsto \theta(t + b - a) - \theta(t)$ is continuous and takes values in $2\pi\mathbb{Z}$, so it is constant. Its value at $t = c$ is $2\pi$ times the index from $c$, and its value at $t = a$ is $2\pi n_{\boldsymbol{\gamma}}$.

4. By part 2 we may use $\boldsymbol{\beta}$, and by @prop:gpc-angle-derivative its angle function has $\theta' = \kappa_s$. Integrate from $0$ to $L$.
:::

The integral @eq:gpc-index-integral is the total signed turning of the tangent. Some books take it as the definition of the rotation index. That only works for curves of class $C^2$, while the definition by the angle function needs only $C^1$.

## The index as a winding number

N2 measured how often a closed curve winds around a point by the winding number of @def:winding-number. The rotation index is a winding number too, of the velocity curve $\boldsymbol{\gamma}'$, which never passes through $\mathbf{0}$ because $\boldsymbol{\gamma}$ is regular.

::: proposition prop:gpc-winding-tangent (The rotation index as a winding number)
For a closed regular plane curve $\boldsymbol{\gamma}$ of class $C^2$, $n_{\boldsymbol{\gamma}} = w(\boldsymbol{\gamma}', \mathbf{0})$.
:::

::: proof
The curve $\boldsymbol{\gamma}' = (x', y')$ is closed and of class $C^1$. By @eq:li-winding,
$$ w(\boldsymbol{\gamma}', \mathbf{0}) = \frac{1}{2\pi} \int_a^b \frac{x'y'' - y'x''}{x'^2 + y'^2}\,dt = \frac{1}{2\pi} \int_a^b \kappa_s\, \lVert \boldsymbol{\gamma}' \rVert\,dt , $$
by @eq:gpc-signed-formula. With $ds = \lVert \boldsymbol{\gamma}' \rVert\,dt$, the last integral is $\int_0^L \kappa_s\,ds$, and @eq:gpc-index-integral finishes the proof.
:::

The proof of @thm:winding-integer in N2 built an angle function of $\boldsymbol{\gamma}(t) - \mathbf{p}$ by integration. That method needs a curve of class $C^1$ to integrate along, which is why the proposition asks for $\boldsymbol{\gamma}$ of class $C^2$. The lifting theorem needs only continuity.

::: example ex:gpc-index-examples (Circles, the figure eight and the limaçon)
The circle $(\cos kt, \sin kt)$, $0 \le t \le 2\pi$, runs $k$ times around. Its angle function is $kt + \pi/2$, so its index is $k$, for every integer $k \ne 0$.

The figure eight $\boldsymbol{\gamma}(t) = (\sin t, \sin t\cos t)$, $0 \le t \le 2\pi$, has $\boldsymbol{\gamma}'(t) = (\cos t, \cos 2t) \ne \mathbf{0}$. Let $R(x, y) = (-x, y)$ be the reflection in the $y$-axis. Then $\boldsymbol{\gamma}(t + \pi) = R\boldsymbol{\gamma}(t)$, so the second loop is the mirror image of the first. If $\theta$ is an angle function on $[0, \pi]$, then $R\,\mathbf{e}(\alpha) = \mathbf{e}(\pi - \alpha)$ shows that $\pi - \theta(t - \pi)$ is an angle function on $[\pi, 2\pi]$. The two pieces agree at $t = \pi$ up to a multiple of $2\pi$, which we add to the second. The second half then turns by $-(\theta(\pi) - \theta(0))$, the first by $\theta(\pi) - \theta(0)$, and the index is $0$.

The limaçon $\boldsymbol{\gamma}(t) = (\tfrac12 + \cos t)(\cos t, \sin t)$ of @fig:li-winding-number is easiest in complex notation, with $\boldsymbol{\gamma} = \tfrac12 e^{it} + \tfrac12(e^{2it} + 1)$. Then
$$ \boldsymbol{\gamma}'(t) = i e^{2it}\big(1 + \tfrac12 e^{-it}\big) . $$
The angle of a product is the sum of the angles. The first factor has the angle function $2t + \pi/2$. The second factor lies in the disc of radius $\tfrac12$ about $1$, so its principal argument is continuous and has the same value at $t = 0$ and $t = 2\pi$. So the index is $2$. @exr:gpc-epicycle-proof uses the same method for a whole family of curves. @fig:gpc-rotation shows the figure eight, a simple curve, the limaçon and a fourth curve with their indices.
:::

::: figure fig:gpc-rotation {fig=g3-gpc-rotation width=1.0}
Four closed curves with the rotation indices $0$, $1$, $2$ and $-1$: the figure eight, a simple curve that is not convex, the limaçon $r = \frac12 + \cos t$, and the curve $e^{-it} + 0.4\,e^{2it}$, which runs clockwise. The arrows give the direction of the parameter.
:::

## Regular homotopies

The rotation index stays the same when the curve is deformed, as long as it stays closed and regular during the whole deformation.

A [regular homotopy]{.idx} between two closed regular curves $\boldsymbol{\gamma}_0$ and $\boldsymbol{\gamma}_1$ on $[a, b]$ is a family $\boldsymbol{\gamma}_u$, $0 \le u \le 1$, of closed regular curves of class $C^1$ on $[a, b]$. The maps $(u, t) \mapsto \boldsymbol{\gamma}_u(t)$ and $(u, t) \mapsto \boldsymbol{\gamma}_u'(t)$ must be continuous on $[0, 1] \times [a, b]$. For example, $\boldsymbol{\gamma}_u(t) = (\cos t, (1 + u)\sin t)$ deforms the circle into an ellipse.

::: proposition prop:gpc-homotopy-invariant (The index under a regular homotopy)
Two closed regular curves joined by a regular homotopy have the same rotation index.
:::

::: proof
The map $\boldsymbol{\varphi}(u, t) = \boldsymbol{\gamma}_u'(t)/\lVert \boldsymbol{\gamma}_u'(t) \rVert$ is continuous on the rectangle $K = [0, 1] \times [a, b]$, which is compact and convex. By @thm:gpc-lifting it has an angle function $\Theta$ on $K$. For each $u$, $t \mapsto \Theta(u, t)$ is an angle function of $\boldsymbol{\gamma}_u$. So $u \mapsto (\Theta(u, b) - \Theta(u, a))/2\pi$ is continuous and integer valued on $[0, 1]$, and it is constant by the intermediate value theorem.
:::

So the figure eight, with index $0$, cannot be deformed through regular curves into a circle, with index $1$. In a deformation of one into the other, some curve must have a point with $\boldsymbol{\gamma}_u' = \mathbf{0}$, such as a cusp. The converse holds too. We state it without proof.

::: theorem thm:gpc-whitney-graustein (Whitney-Graustein)
Two closed regular plane curves of class $C^1$ on $[a, b]$ are joined by a regular homotopy if and only if they have the same rotation index [@whitney1937].
:::

Whitney's paper also counts the index of a curve whose only self-crossings are simple crossings, from the crossing points with a sign at each (@exr:gpc-whitney-paper).

::: check chk:gpc-rotation-index
1. Find the rotation index of the ellipse $(3\cos t, -\sin t)$, $0 \le t \le 2\pi$.
2. A closed curve of class $C^2$ and length $10$ has $\kappa_s \le 0.5$ everywhere. Show that its rotation index is at most $0$.
3. Why is a family of circles $\boldsymbol{\gamma}_u(t) = (u\cos t, u\sin t)$, $0 \le u \le 1$, not a regular homotopy?
:::
