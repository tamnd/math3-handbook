---
title: The sphere looks Gaussian
---

Take a random point of the sphere of radius $\sqrt n$ and look at one of its coordinates, or at the first $k$ of them. The last section says that their tails are Gaussian. In fact their whole law is close to the Gaussian law. The reason is @lem:rvd-direction: the coordinates of $\sqrt n \, \theta$ are $\frac{\sqrt n}{\lvert g \rvert} g_1, \ldots, \frac{\sqrt n}{\lvert g \rvert} g_k$, and the common factor is close to $1$. To say how close, we compute the density.

::: proposition prop:rvd-coordinates (The law of some coordinates) {lean="none: the marginals of the surface measure are not in Mathlib"}
Let $1 \le k < n$ and let $\theta$ be uniform on $S^{n-1}$. The vector $(\theta_1, \ldots, \theta_k)$ has the density
$$ \frac{\Gamma(\frac n2)}{\pi^{k/2} \, \Gamma(\frac{n-k}{2})} \, \big( 1 - \lvert y \rvert^2 \big)^{(n-k)/2 - 1} \qquad (y \in \mathbb{R}^k , \ \lvert y \rvert < 1) , $$ {#eq:rvd-coordinates}
and the density is $0$ for $\lvert y \rvert \ge 1$. For $n \ge 2$ one coordinate of $\sqrt n \, \theta$ has the density
$$ c_n \Big( 1 - \frac{x^2}{n} \Big)^{(n-3)/2} \quad (\lvert x \rvert < \sqrt n) , \qquad c_n = \frac{\Gamma(\frac n2)}{\sqrt{\pi n} \; \Gamma(\frac{n-1}{2})} . $$ {#eq:rvd-one-coordinate}
:::

::: proof
Let $f \ge 0$ be a Borel function on $\mathbb{R}^k$. We compute the integral $I$ of $f(x' / \lvert x \rvert) \, e^{-\lvert x \rvert^2}$ over $x = (x', x'') \in \mathbb{R}^k \times \mathbb{R}^{n-k}$ in two ways. Polar coordinates in $\mathbb{R}^n$ (@thm:cvar-polar) give
$$ I = \sigma(S^{n-1}) \; \mathbb{E} f(\theta_1, \ldots, \theta_k) \; J , \qquad J = \int_0^\infty e^{-\rho^2} \rho^{n-1} \, d\rho . $$
For the second way use Tonelli's theorem (@thm:fub-tonelli) and polar coordinates in $x''$ only, with $r = \lvert x'' \rvert$:
$$ I = \sigma(S^{n-k-1}) \int_0^\infty \int_{\mathbb{R}^k} f\Big( \frac{x'}{\sqrt{\lvert x' \rvert^2 + r^2}} \Big) e^{-\lvert x' \rvert^2 - r^2} \, dx' \; r^{n-k-1} \, dr . $$
For fixed $r$ put $x' = r y / \sqrt{1 - \lvert y \rvert^2}$ with $\lvert y \rvert < 1$. Then $\lvert x' \rvert^2 + r^2 = r^2 / (1 - \lvert y \rvert^2)$, and the argument of $f$ is $y$. This map stretches by $r (1 - \lvert y \rvert^2)^{-3/2}$ in the direction of $y$ and by $r (1 - \lvert y \rvert^2)^{-1/2}$ in the $k - 1$ directions orthogonal to it. So its Jacobian is $r^k (1 - \lvert y \rvert^2)^{-(k+2)/2}$, and by @thm:cvar-change-of-variables
$$ I = \sigma(S^{n-k-1}) \int_{\lvert y \rvert < 1} f(y) \, (1 - \lvert y \rvert^2)^{-(k+2)/2} \int_0^\infty e^{-r^2/(1 - \lvert y \rvert^2)} \, r^{n-1} \, dr \, dy . $$
The inner integral is $(1 - \lvert y \rvert^2)^{n/2} J$, with $r = \rho \sqrt{1 - \lvert y \rvert^2}$. Compare the two results. The density is $(1 - \lvert y \rvert^2)^{(n - k - 2)/2}$ times $\sigma(S^{n-k-1}) / \sigma(S^{n-1})$, and @prop:cvar-sphere-area gives this ratio. For the second formula take $k = 1$ and $y = x / \sqrt n$.
:::

The exponent $\frac{n-3}{2}$ is $0$ for $n = 3$. So a coordinate of a random point of the ordinary sphere is uniform on its interval. This is the theorem of Archimedes on the areas of zones (@exr:rvd-archimedes). For $n = 2$ the density is infinite at the ends, and for larger $n$ it approaches the bell. @fig:rvd-sphere-density shows three cases.

::: figure fig:rvd-sphere-density {fig=p8-rvd-sphere-density width=0.9}
The density of one coordinate of $\sqrt n \, \theta$ for $n = 3$, $5$ and $20$, and the density of $N(0, 1)$ (dashed). For $n = 3$ the coordinate is uniform on $[-\sqrt3, \sqrt3]$.
:::

For fixed $x$, $(1 - \frac{x^2}{n})^{(n-3)/2} \to e^{-x^2/2}$. The next theorem makes this a statement on laws. It is the **Poincaré-Maxwell-Borel theorem**. The notes of this chapter say how it got three names.

::: theorem thm:rvd-maxwell (Poincaré-Maxwell-Borel theorem) {lean="none: the surface measure in the limit is not in Mathlib"}
Let $k \ge 1$ be fixed, and for $n > k$ let $\theta^{(n)}$ be uniform on $S^{n-1}$. Let $f_n$ be the density of the first $k$ coordinates of $\sqrt n \, \theta^{(n)}$, and let $\varphi_k(x) = (2\pi)^{-k/2} e^{-\lvert x \rvert^2/2}$. Then
$$ \int_{\mathbb{R}^k} \lvert f_n(x) - \varphi_k(x) \rvert \, dx \longrightarrow 0 \qquad (n \to \infty) . $$ {#eq:rvd-maxwell}
In particular, the first $k$ coordinates of $\sqrt n \, \theta^{(n)}$ converge in law to a standard Gaussian vector in $\mathbb{R}^k$.
:::

::: proof
By @prop:rvd-coordinates, $f_n = a_n h_n$ with a constant $a_n$ and
$$ h_n(x) = \Big( 1 - \frac{\lvert x \rvert^2}{n} \Big)^{(n-k)/2 - 1} \ \text{ for } \lvert x \rvert < \sqrt n , \qquad h_n(x) = 0 \ \text{ otherwise} . $$
We use dominated convergence and avoid the gamma functions in $a_n$. Let $n \ge 2k + 4$. Then the exponent $\frac{n-k-2}{2}$ is at least $\frac n4$, and $1 - u \le e^{-u}$ gives $0 \le h_n(x) \le e^{-\lvert x \rvert^2/4}$, an integrable bound without $n$. For fixed $x$,
$$ \log h_n(x) = \frac{n-k-2}{2} \log\Big( 1 - \frac{\lvert x \rvert^2}{n} \Big) \longrightarrow - \frac{\lvert x \rvert^2}{2} . $$
So by @thm:mct-dominated $\int h_n \, dx \to \int e^{-\lvert x \rvert^2/2} \, dx = (2\pi)^{k/2}$. Since $\int f_n \, dx = 1$, this says $a_n \to (2\pi)^{-k/2}$. Hence $f_n \to \varphi_k$ at each point. The numbers $a_n$ are bounded, say by $a$, so $\lvert f_n - \varphi_k \rvert \le a e^{-\lvert x \rvert^2/4} + \varphi_k$, and dominated convergence again gives @eq:rvd-maxwell.

For each Borel set $B$ the difference of the two probabilities of $B$ is at most the integral in @eq:rvd-maxwell. In particular the means of each bounded continuous function converge.
:::

::: remark rem:rvd-diaconis-freedman (How many coordinates)
The theorem has a fixed $k$. Diaconis and Freedman proved that the integral in @eq:rvd-maxwell is at most
$$ \frac{2(k+3)}{n - k - 3} \qquad (1 \le k \le n - 4) $$ {#eq:rvd-diaconis-freedman}
[@diaconisfreedman1987]. So $k$ can grow with $n$ as long as $k/n \to 0$. They also show that the order $k/n$ is right. @exr:rvd-total-variation proves the bound $40 k/n$ from @eq:rvd-coordinates without gamma functions. All $n$ coordinates together are far from Gaussian: the sum of their squares is exactly $n$.
:::

One consequence is used often: a projection of a random direction is rarely much smaller than $1/\sqrt n$. The function $\log \Gamma$ is convex, so $\Gamma(\frac n2)^2 \le \Gamma(\frac{n-1}{2}) \, \Gamma(\frac{n+1}{2}) = \frac{n-1}{2} \, \Gamma(\frac{n-1}{2})^2$. With @eq:rvd-one-coordinate
$$ c_n \le \sqrt{\frac{n-1}{2 \pi n}} < \frac{1}{\sqrt{2\pi}} < 0.4 . $$ {#eq:rvd-density-bound}
For $n \ge 3$ the density of $\langle \sqrt n \, \theta, x \rangle$ is at most $c_n$, so $\mathbb{P}(\lvert \langle \theta, x \rangle \rvert \le t / \sqrt n) \le 0.8 \, t$ for each unit vector $x$. With $t = \frac12$ the probability is at most $0.4$. Chapter 6 needs this for the least singular value of a matrix.

::: check chk:rvd-maxwell
1. Is there a density for the first $n$ coordinates of $\theta$, the case $k = n$? For $k = n - 1$, where is the density large?
2. For $n = 5$ write the density of one coordinate of $\theta$ and compute $\mathbb{P}(\lvert \theta_1 \rvert \le \frac12)$.
3. The surface of the sphere $S^{999}$ is cut by two parallel hyperplanes at a distance $0.0316$ from the centre. Which share of the surface is between them, approximately?
:::
