---
title: Laplace's equation in a half-plane
---

Let $U = \{ (x, y) : x \in \mathbb{R}, \ y > 0 \}$ be the upper half-plane. We look for a harmonic function $u$ on $U$ with $u = f$ on the line $y = 0$: a steady temperature with a given temperature at the edge. The table of Section 12.1 gives the factor $e^{-2\pi y|\xi|}$. By part 4 of @ex:ftr-four and a change of scale it is the transform of a kernel you know from N5.

::: definition def:fpde-half-plane-kernel (Poisson kernel for the half-plane)
The **Poisson kernel for the half-plane** is the family of functions
$$ P_y(x) = \frac{1}{\pi} \, \frac{y}{x^2 + y^2} , \qquad y > 0 , \qquad \text{with } \hat P_y(\xi) = e^{-2\pi y |\xi|} . $$ {#eq:fpde-half-plane-kernel}
:::

N5 wrote $Q_y$ for this kernel. We have $P_y > 0$, $\int P_y = \hat P_y(0) = 1$ and $P_y(x) = y^{-1} P_1(x/y)$. So @lem:fpde-means applies with $\varepsilon = y$. The product of the factors gives $P_y * P_{y'} = P_{y + y'}$. With $z = x + iy$ we have $P_y(x) = -\frac1\pi \operatorname{Im} \frac1z$, which is harmonic on $U$. @fig:fpde-half-plane shows the kernel. It falls only like $x^{-2}$, much more slowly than the heat kernel.

::: figure fig:fpde-half-plane {fig=n8-fpde-half-plane width=0.8}
The Poisson kernel for the half-plane at the heights $y = 0.1$, $0.5$ and $1$. The values at $x = 0$ are $\frac{1}{\pi y} = 3.183$, $0.637$ and $0.318$, and each area is $1$.
:::

::: theorem thm:fpde-half-plane (The Dirichlet problem in the half-plane)
1. Let $f$ be bounded and continuous on $\mathbb{R}$. Then $u(x, y) = (P_y * f)(x)$ is harmonic on $U$ with $|u| \le \sup |f|$, and $u(x, y) \to f(x_0)$ as $(x, y) \to (x_0, 0)$. It is the only bounded harmonic function on $U$ with these boundary values.
2. Let $f \in L^p(\mathbb{R})$ with $1 \le p < \infty$. Then $u(x, y) = (P_y * f)(x)$ is harmonic on $U$, $\lVert u(\cdot, y) \rVert_p \le \lVert f \rVert_p$, and $u(\cdot, y) \to f$ in $L^p$ as $y \to 0$.
3. For $f \in L^2(\mathbb{R})$ we have $\mathcal{F} u(\cdot, y) = e^{-2\pi y|\xi|} \mathcal{F} f$.
:::

::: proof
For $(x, y)$ in a compact subset of $U$, the derivatives of $P_y(x - s)$ in $x$ and $y$ are at most $\frac{C}{1 + s^2}$, and this function of $s$ is in every $L^q$. So for bounded $f$ and for $f \in L^p$ we may differentiate under the integral, and $u$ is harmonic like the kernel. The bounds and limits are @lem:fpde-means.

For uniqueness let $w$ be the difference of two bounded solutions with the same boundary values. We may take $w$ real. With $w = 0$ for $y = 0$ it is continuous on the closed half-plane. By @thm:harm-schwarz-reflection it extends to a harmonic function on $\mathbb{C}$ by $w(x, -y) = -w(x, y)$. The extension is bounded, so it is constant by @cor:harm-liouville, and the constant is $0$.

For part 3, @thm:ftr-convolution gives the formula for $f \in \mathcal{S}(\mathbb{R})$. Both sides are continuous in $f$ for the norm of $L^2$, and $\mathcal{S}(\mathbb{R})$ is dense there.
:::

Boundedness cannot be left out: $u(x, y) = y$ is harmonic, and it is $0$ on the line. In the table it belongs to $\xi = 0$, where $\hat u_{yy} = 0$ has the solutions $1$ and $y$.

::: remark rem:fpde-corner (Why not all tempered data)
The function $e^{-2\pi y|\xi|}$ has a corner at $\xi = 0$, so it is not of temperate growth. Its product with a general $\hat f \in \mathcal{S}'(\mathbb{R})$ is not defined. The integral shows the same limit: for $f(x) = x^2$ the product $P_y(x - s) \, s^2$ tends to $\frac y\pi$ as $|s| \to \infty$, and the integral diverges. The heat kernel accepts all of $\mathcal{S}'(\mathbb{R})$, and $P_y$ does not.
:::

## From the disc to the half-plane

N5 found harmonic functions in the unit disc by @thm:harm-poisson-formula. The map $\phi(z) = \frac{z - i}{z + i}$ takes $U$ onto the disc, $i$ to $0$, and the line onto the circle without the point $1$. A point $s$ of the line goes to $e^{i\theta} = \phi(s)$, and
$$ \frac{d\theta}{ds} = \frac{\phi'(s)}{i \, \phi(s)} = \frac{2i}{(s + i)^2} \cdot \frac{s + i}{i (s - i)} = \frac{2}{1 + s^2} . $$
For $z \in U$ we have $1 - |\phi(z)|^2 = \frac{4y}{|z + i|^2}$ and $|\phi(s) - \phi(z)|^2 = \frac{4 |s - z|^2}{(1 + s^2) |z + i|^2}$. So the kernel of the disc turns into ours:
$$ \frac{1}{2\pi} \, \frac{1 - |\phi(z)|^2}{|\phi(s) - \phi(z)|^2} \, d\theta = \frac1\pi \, \frac{y}{|s - z|^2} \, ds = P_y(x - s) \, ds . $$
A harmonic function stays harmonic after a holomorphic change of variable. This is why the two formulas are one.

## The conjugate function

On $U$ a real harmonic $u$ is the real part of a holomorphic function $u + iv$. What are the boundary values of $v$? Let
$$ \tilde P_y(x) = \frac1\pi \, \frac{x}{x^2 + y^2} , \qquad \text{so that} \qquad P_y(x) + i \tilde P_y(x) = \frac{i}{\pi z} , \quad z = x + iy . $$

::: proposition prop:fpde-conjugate (The Hilbert transform as a boundary value)
Let $f \in L^2(\mathbb{R})$ be real, $u(\cdot, y) = P_y * f$ and $v(\cdot, y) = \tilde P_y * f$. Then $u + iv$ is holomorphic on $U$, $v(\cdot, y) = P_y * (Hf)$, and $v(\cdot, y) \to Hf$ in $L^2$ as $y \to 0$.
:::

::: proof
We have $(u + iv)(z) = \frac i\pi \int \frac{f(s)}{z - s} \, ds$. This is holomorphic on $U$, since we may differentiate under the integral. The function $\tilde P_y$ is in $L^2(\mathbb{R})$. Its transform is $-i \operatorname{sgn}(\xi) \, e^{-2\pi y|\xi|}$, because the inverse transform of that function is
$$ 2 \operatorname{Re} \Big( -i \int_0^\infty e^{-2\pi(y - ix)\xi} \, d\xi \Big) = \operatorname{Re} \frac{-i}{\pi (y - ix)} = \frac1\pi \, \frac{x}{x^2 + y^2} . $$
By @prop:plch-product, $\tilde P_y * f$ is the inverse transform of $-i \operatorname{sgn}(\xi) e^{-2\pi y|\xi|} \mathcal{F} f = e^{-2\pi y|\xi|} \mathcal{F}(Hf)$. By @thm:fpde-half-plane this is $P_y * (Hf)$, and it tends to $Hf$ in $L^2$.
:::

::: example ex:fpde-conjugate (A pair of conjugate functions)
Let $f(x) = \frac{1}{1 + x^2} = \pi P_1(x)$. Then $P_y * f = \pi P_{1 + y}$, so
$$ u(x, y) = \frac{1 + y}{x^2 + (1 + y)^2} , \qquad v(x, y) = \frac{x}{x^2 + (1 + y)^2} , \qquad u + iv = \frac{i}{z + i} . $$
At $y = 0$ we read off $Hf(x) = \frac{x}{1 + x^2}$, without a principal value.
:::

::: check chk:fpde-half-plane
1. Find the bounded harmonic function on $U$ with the boundary values $\cos x$.
2. Which harmonic functions on $U$ have the boundary values $0$ and satisfy $0 \le u \le y$?
3. Let $f \in L^2(\mathbb{R})$ be real. Compare $\lVert u(\cdot, y) \rVert_2$ and $\lVert v(\cdot, y) \rVert_2$.
:::
