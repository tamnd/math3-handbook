---
title: A gallery
---

Four families of laws return in every later chapter. All of them are isotropic, and three of them have a constant length. They differ in the tails of their projections, which the next section measures.

The first law is the uniform law on the sphere. Let $\sigma$ be the surface measure of N6 on $S^{n-1}$ (@def:cvar-surface-measure). We write $\sigma_{n-1} = \sigma / \sigma(S^{n-1})$ for the uniform probability measure on the sphere, and $\theta$ for a random point with this law. By @thm:cvar-polar, $\sigma_{n-1}$ is invariant under rotations: $Q\theta$ has the same law as $\theta$ for each orthogonal matrix $Q$. The next lemma gives this law from Gaussian vectors, and with it the facts of this chapter pass from one law to the other.

::: lemma lem:rvd-direction (Length and direction of a Gaussian vector) {lean="none: the surface measure is there, the independence is not"}
The direction $g / \lvert g \rvert$ of a standard Gaussian vector in $\mathbb{R}^n$ is uniform on $S^{n-1}$, and it is independent of the length $\lvert g \rvert$.
:::

::: proof
Let $f : S^{n-1} \to [0, \infty)$ and $h : (0, \infty) \to [0, \infty)$ be Borel functions. The density of $g$ depends only on $\lvert x \rvert$, so in polar coordinates (@thm:cvar-polar) the integral is a product:
$$ \mathbb{E} \Big[ f\Big( \frac{g}{\lvert g \rvert} \Big) h(\lvert g \rvert) \Big] = \int_{S^{n-1}} f \, d\sigma \cdot \int_0^\infty h(r) \, \frac{r^{n-1} e^{-r^2/2}}{(2\pi)^{n/2}} \, dr = \int_{S^{n-1}} f \, d\sigma_{n-1} \cdot \int_0^\infty h(r) f_n(r) \, dr , $$
with the density $f_n$ of @eq:rvd-length-density. With $h = 1$ this gives the law of $g / \lvert g \rvert$, and the product gives the independence.
:::

::: proposition prop:rvd-gallery (Isotropic laws) {lean="none: a list of examples"}
These random vectors in $\mathbb{R}^n$ are isotropic:

1. $\sqrt n \, \theta$ with $\theta$ uniform on $S^{n-1}$;
2. a random point of the cube $\{-1, 1\}^n$, with independent random signs as coordinates;
3. the standard Gaussian vector $g$;
4. $\sqrt n \, e_J$, where $e_1, \ldots, e_n$ is an orthonormal basis and $J$ is uniform on $\{1, \ldots, n\}$;
5. $\sqrt{N/A} \, u_J$, where $u_1, \ldots, u_N \in \mathbb{R}^n$ satisfy $\sum_{i=1}^N u_i u_i^{\mathsf T} = A I_n$ with $A > 0$, and $J$ is uniform on $\{1, \ldots, N\}$.
:::

::: proof
(1) A change of the sign of one coordinate and an exchange of two coordinates are orthogonal maps, so they keep the law of $\theta$. The first gives $\mathbb{E}[\theta_i \theta_j] = -\mathbb{E}[\theta_i \theta_j] = 0$ for $i \ne j$. The second gives $\mathbb{E}[\theta_i^2] = \mathbb{E}[\theta_j^2]$, and the sum of these $n$ numbers is $\mathbb{E} \lvert \theta \rvert^2 = 1$. So each is $\frac1n$.

(2), (3) The coordinates are independent with the mean $0$ and the variance $1$.

(5) $\mathbb{E}[u_J u_J^{\mathsf T}] = \frac1N \sum u_i u_i^{\mathsf T} = \frac AN I_n$.

(4) This is (5) with $N = n$ and $A = 1$, because $\sum e_i e_i^{\mathsf T} = I_n$.
:::

@fig:rvd-gallery shows the five laws in the plane. In dimension $2$ they look alike. In dimension $n$ the sphere has a continuum of points, the cube has $2^n$ points, and the basis has $n$ points.

::: figure fig:rvd-gallery {fig=p8-rvd-gallery width=1.0 panels=5}
Five isotropic laws in the plane: (a) the circle of radius $\sqrt2$, (b) the cube of signs, (c) the Gaussian law with two level curves of the density, (d) the basis times $\sqrt2$, (e) three vectors of length $\sqrt2$ with angles of $120$ degrees. The dashed circle in each picture has the radius $\sqrt2$.
:::

In (5) the vectors $u_i$ are usually more than $n$, and then they are not orthogonal. But the identity $\sum u_i u_i^{\mathsf T} = A I_n$, applied to $x$, gives
$$ \sum_{i=1}^N \langle x, u_i \rangle \, u_i = A x , \qquad \sum_{i=1}^N \langle x, u_i \rangle^2 = A \lvert x \rvert^2 , $$ {#eq:rvd-frame}
so the products with the $u_i$ determine $x$, like coordinates in a basis. In signal processing such a family is called a tight frame. Its use is in the surplus of vectors: errors in the products partly cancel, and a lost product can be recovered from the others if $A$ is large enough (@exr:rvd-frame).

::: example ex:rvd-triangle (An equilateral triangle)
Let $u_k = (\cos \frac{2\pi k}{3}, \sin \frac{2\pi k}{3})$ for $k = 0, 1, 2$, the unit vectors of @fig:rvd-frame. Then
$$ \sum_{k=0}^{2} u_k u_k^{\mathsf T} = \begin{pmatrix} 1 + \frac14 + \frac14 & 0 - \frac{\sqrt3}{4} + \frac{\sqrt3}{4} \\ 0 - \frac{\sqrt3}{4} + \frac{\sqrt3}{4} & 0 + \frac34 + \frac34 \end{pmatrix} = \frac32 \, I_2 . $$
Here $N = 3$ and $A = \frac32$, so $\sqrt2 \, u_J$ is isotropic. The trace gives $A$ in general: $n A = \sum \lvert u_i \rvert^2$, which is $N$ for unit vectors.
:::

::: figure fig:rvd-frame {fig=p8-rvd-frame width=0.9 panels=2}
(a) Three unit vectors with equal angles. (b) The vector $x = (1.2, 0.9)$ from its three products: the arrows $\frac23 \langle x, u_k \rangle u_k$, one after the other, end at $x$.
:::

::: check chk:rvd-gallery
1. Which of the five laws has independent coordinates in every dimension?
2. Do the four vectors $\pm e_1, \pm e_2$ in the plane satisfy the identity in (5)? With which $A$?
3. What is the law of $\theta$ for $n = 1$?
:::
