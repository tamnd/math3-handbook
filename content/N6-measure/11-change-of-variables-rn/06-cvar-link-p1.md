---
title: "Link: densities of transformed variables"
---

P1 found the density of $T(X, Y)$ for a change of variables in the plane (@thm:jd-change-of-variables), the density of a sum as a convolution (@thm:convolution-density), and the Box-Muller method (@thm:box-muller). This section proves all three with @thm:cvar-change-of-variables, in every dimension.

## The density of $\varphi(X)$ {#sec:cvar-probability link=P1}

A [[random-vector|random vector]] $X$ in $\mathbb{R}^n$ has the [[joint-density|density]] $f$ when $\mathbb{P}(X \in B) = \int_B f \, dm$ for every Borel set $B$. The boxes form a π-system that generates the Borel sets, so by @prop:salg-sigma-finite-uniqueness it is enough that this holds for boxes, as in @def:joint-density.

::: proposition prop:cvar-density (Density of a transformed vector)
Let $U, V \subseteq \mathbb{R}^n$ be open, let $\varphi : U \to V$ be a $C^1$ diffeomorphism, and let $X$ have a density $f$ that is $0$ outside $U$. Then $Y = \varphi(X)$ has the density
$$ g(y) = f(\varphi^{-1}(y)) \, |\det D\varphi^{-1}(y)| \quad (y \in V) , \qquad g = 0 \text{ outside } V . $$
:::

::: proof
Since $f = 0$ outside $U$, $\mathbb{P}(X \notin U) = 0$. So $X \in U$ almost surely, and $Y = \varphi(X)$ is defined almost surely. Let $\psi = \varphi^{-1}$ and let $B$ be a Borel set. Then $\mathbb{P}(Y \in B) = \mathbb{P}(X \in \psi(B \cap V)) = \int_U f \, \mathbf{1}_{\psi(B \cap V)} \, dm$. Apply @eq:cvar-cov to the diffeomorphism $\psi : V \to U$. Since $\mathbf{1}_{\psi(B \cap V)} \circ \psi = \mathbf{1}_{B \cap V}$, the integral is $\int_{B \cap V} (f \circ \psi) |\det D\psi| \, dm = \int_B g \, dm$.
:::

Let $X$ and $Y$ be [[independent-random-variables|independent]] with densities $f_X$ and $f_Y$. The vector $(X, Y)$ has the density $f_X(x) f_Y(y)$ by @thm:independence-product-density. The linear map $\varphi(x, y) = (x + y, y)$ has $\det D\varphi = 1$ and the inverse $(s, y) \mapsto (s - y, y)$. So $(X + Y, Y)$ has the density $f_X(s - y) f_Y(y)$, and by Tonelli's theorem $X + Y$ has the density
$$ f_{X+Y}(s) = \int_{\mathbb{R}} f_X(s - y) f_Y(y) \, dy = (f_X * f_Y)(s) , $$
the [[convolution]] of @def:fub-convolution. This proves @thm:convolution-density for all densities.

::: proposition prop:cvar-box-muller (The Box-Muller method)
Let $U_1$ and $U_2$ be independent and uniform on $(0, 1)$, and put
$$ X = \sqrt{-2 \ln U_1} \, \cos(2\pi U_2) , \qquad Y = \sqrt{-2 \ln U_1} \, \sin(2\pi U_2) . $$
Then $X$ and $Y$ are independent and [[standard-normal-distribution|standard normal]].
:::

::: proof
The map $\varphi(u_1, u_2) = \sqrt{-2 \ln u_1} \, (\cos 2\pi u_2, \sin 2\pi u_2)$ is the polar map $P$ after $(u_1, u_2) \mapsto (\sqrt{-2 \ln u_1}, 2\pi u_2)$. So it is a $C^1$ diffeomorphism of $(0, 1)^2$ onto the plane without the half line $\{ (x, 0) : x \ge 0 \}$, with the inverse $u_1 = e^{-(x^2 + y^2)/2}$. With $\rho = \sqrt{-2 \ln u_1}$ we have $\frac{d\rho}{du_1} = -\frac{1}{\rho u_1}$, so
$$ \det D\varphi(u_1, u_2) = \rho \cdot \Big( -\frac{1}{\rho u_1} \Big) \cdot 2\pi = -\frac{2\pi}{u_1} . $$
The density of $(U_1, U_2)$ is $1$ on $(0, 1)^2$. By @prop:cvar-density, $(X, Y)$ has the density $\frac{u_1}{2\pi} = \frac{1}{2\pi} e^{-(x^2 + y^2)/2}$ off a null half line. This is the product of two standard normal densities, so $X$ and $Y$ are independent and standard normal by @thm:independence-product-density.
:::

@fig:cvar-box-muller shows the map on $300$ points.

::: figure fig:cvar-box-muller {fig=n6-cvar-box-muller width=0.9}
Left: $300$ points $(u_1, u_2)$, uniform in the unit square, with the lines $u_1 = \frac12$ and $u_2 = \frac18$. Right: their images under the Box-Muller map. The line $u_1 = \frac12$ goes to the circle of radius $\sqrt{2 \ln 2} \approx 1.18$, and the line $u_2 = \frac18$ to the half line $y = x > 0$. The points with $u_1 > \frac12$ land inside the circle.
:::

::: check chk:cvar-link-p1
1. Let $X$ be uniform on $(0, 1)$. Find the density of $Y = e^X$.
2. Let $X$ and $Y$ be independent and uniform on $(0, 1)$. Find the density of $X + Y$.
3. In the Box-Muller method, find $\mathbb{P}(X^2 + Y^2 \le 2 \ln 2)$.
:::
