---
title: The sphere
---

The direction of a Gaussian vector is uniform on the sphere (@lem:rvd-direction). So the concentration in Gauss space should give the concentration on the sphere. The scale changes: the vector $g$ has a length near $\sqrt n$, and the point $\theta = g/\lvert g \rvert$ has the length $1$. A fluctuation of the order $1$ in Gauss space becomes one of the order $1/\sqrt n$ on the sphere.

::: theorem thm:cms-sphere (Concentration on the sphere) {lean="none: Mathlib has the surface measure but no concentration on the sphere"}
There is a universal constant $c > 0$ with this property. Let $n \ge 1$ and let $f : S^{n-1} \to \mathbb{R}$ be $1$-Lipschitz. Then for all $t \ge 0$
$$ \mathbb{P}\big( \lvert f(\theta) - \mathbb{E} f(\theta) \rvert \ge t \big) \le 2 e^{-c n t^2} , $$ {#eq:cms-sphere}
and $c = \frac1{9\pi^2}$ is enough. Each of the two tails has the bound $e^{-cnt^2}$.
:::

A function on the sphere is not a function of $g$ yet. The first try is $f(x/\lvert x \rvert)$, but this function changes fast near the origin and is not Lipschitz. The factor $\lvert x \rvert$ repairs this. The function
$$ F(x) = \lvert x \rvert \, f\Big( \frac{x}{\lvert x \rvert} \Big) \quad (x \ne 0) , \qquad F(0) = 0 $$ {#eq:cms-extension}
extends $f$ to a homogeneous function on $\mathbb{R}^n$. @fig:cms-extension shows an example in the plane.

::: figure fig:cms-extension {fig=p8-cms-extension width=1.0 panels=2}
(a) The function $f(\xi) = \xi_1 \xi_2$ on the circle, as a function of the angle in degrees. (b) Its extension $F(x) = x_1 x_2/\lvert x \rvert$ to the plane. The curves are the level sets of $F$ for the values $\pm 0.2$, $\pm 0.4$ and $\pm 0.6$ (dashed for negative values), and the circle has the radius $1$.
:::

::: proof
We may subtract a constant from $f$ and assume $\mathbb{E} f(\theta) = 0$.

*The extension is Lipschitz.* Since $f$ has the mean $0$, $\lvert f(\xi) \rvert = \lvert \mathbb{E}[f(\xi) - f(\theta)] \rvert \le \mathbb{E} \lvert \xi - \theta \rvert \le 2$ for every $\xi$. Let $\lvert x \rvert \ge \lvert y \rvert > 0$. Then
$$ F(x) - F(y) = \big( \lvert x \rvert - \lvert y \rvert \big) f\Big( \frac{x}{\lvert x \rvert} \Big) + \lvert y \rvert \Big( f\Big( \frac{x}{\lvert x \rvert} \Big) - f\Big( \frac{y}{\lvert y \rvert} \Big) \Big) . $$
The first term is at most $2 \lvert x - y \rvert$ in absolute value. The second one is at most $\lvert y \rvert \, \big\lvert \frac{x}{\lvert x \rvert} - \frac{y}{\lvert y \rvert} \big\rvert$, and this is at most $\lvert x - y \rvert$ by @exr:cms-extension-constant. For $y = 0$ we have $\lvert F(x) \rvert \le 2 \lvert x \rvert$. So $F$ is $3$-Lipschitz.

*From $g$ to $\theta$.* Let $\theta = g/\lvert g \rvert$. This is defined with probability $1$, and by @lem:rvd-direction it is uniform on the sphere and independent of $\lvert g \rvert$. So $\mathbb{E} F(g) = \mathbb{E} \lvert g \rvert \cdot \mathbb{E} f(\theta) = 0$, and @eq:cms-gauss-mgf with $L = 3$ gives
$$ \mathbb{E} \exp\big( \lambda \lvert g \rvert f(\theta) \big) \le e^{9\pi^2\lambda^2/8} \qquad (\lambda \in \mathbb{R}) . $$
Let $m = \mathbb{E} \lvert g \rvert$. For each fixed value $\xi$ of $\theta$ Jensen's inequality (@prop:lsp-jensen) gives $\mathbb{E} \exp(\lambda \lvert g \rvert f(\xi)) \ge \exp(\lambda m f(\xi))$. By the independence and Tonelli's theorem
$$ \mathbb{E} \exp\big( \lambda m f(\theta) \big) \le e^{9\pi^2\lambda^2/8} . $$ {#eq:cms-sphere-mgf}

*The tail.* By Chernoff's bound $\mathbb{P}(f(\theta) \ge t) \le \exp(-\lambda m t + 9\pi^2\lambda^2/8)$ for $\lambda \ge 0$. The choice $\lambda = 4mt/(9\pi^2)$ gives $\exp(-2m^2t^2/(9\pi^2))$. For $n \ge 2$ we have $m^2 \ge n - 1 \ge \frac n2$ by @exr:rvd-variance-half, and for $n = 1$ we have $m^2 = \frac2\pi > \frac12$. So
$$ \mathbb{P}(f(\theta) \ge t) \le e^{-nt^2/(9\pi^2)} . $$
The same bound for $-f$ gives @eq:cms-sphere.
:::

As in the proof of @thm:rvd-sphere, the random length can only increase the exponential moment, so we can replace it by its mean. The proof does not have to treat the event that $\lvert g \rvert$ is small.

The exponent $n$ is the right one. The function $f(\xi) = \xi_1$ has the variance $\frac1n$, so its deviations from the mean cannot be smaller than the order $1/\sqrt n$ (@exr:cms-exponent). The constant $\frac1{9\pi^2} = 0.0113$ is far from the best one. Isoperimetry gives $\frac14$ around the median (@prop:cms-half-measure).

The distance along the sphere, which is the angle between $\xi$ and $\eta$, is at least $\lvert \xi - \eta \rvert$. So the theorem covers fewer functions than one with the angle. But the angle is at most $\frac\pi2 \lvert \xi - \eta \rvert$, so a function that is $1$-Lipschitz for the angle is $\frac\pi2$-Lipschitz here. Only the constant changes.

::: example ex:cms-subspace (The distance to a subspace)
Let $V \subseteq \mathbb{R}^n$ be a subspace of dimension $k$ with $1 \le k < n$. The distance $d(\theta, V)$ is the length of the projection of $\theta$ to $V^\perp$, and it is $1$-Lipschitz. By @prop:rvd-gallery each orthonormal basis of $V^\perp$ gives $\mathbb{E} \, d(\theta, V)^2 = \frac{n-k}n$. The theorem says that $d(\theta, V)$ differs from its mean by more than a large multiple of $1/\sqrt n$ only with a small probability.

We can compute the mean. The projection of $g$ to $V^\perp$ is a standard Gaussian vector of $V^\perp$ with a length that we call $r$. Since $r = \lvert g \rvert \, d(\theta, V)$ with independent factors,
$$ \mathbb{E} \, d(\theta, V) = \frac{\mathbb{E} \lvert g^{(n-k)} \rvert}{\mathbb{E} \lvert g^{(n)} \rvert} , $$ {#eq:cms-subspace-mean}
where $g^{(j)}$ is a standard Gaussian vector in $\mathbb{R}^j$. For $n = 1{,}000$ and $k = 900$ this is $0.3155$, close to $\sqrt{0.1} = 0.3162$, and the standard deviation is $0.021$. In dimension $1{,}000$ a random point has almost the same distance to each fixed subspace of dimension $900$, and the subspace is not near.
:::

::: check chk:cms-sphere
1. Which part of the proof uses $\mathbb{E} f(\theta) = 0$?
2. For which $t$ does @eq:cms-sphere with $c = \frac1{9\pi^2}$ say something for $n = 1$?
3. Let $f$ be $1$-Lipschitz on the sphere of radius $\sqrt n$ in $\mathbb{R}^n$. Which bound follows for $f(\sqrt n \, \theta)$?
:::
