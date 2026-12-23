---
title: Formulas in coordinates
---

Let $\Phi \colon V \to G$ be a diffeomorphism from an open set $V \subseteq \mathbb{R}^n$ onto an open set of $G$. The [left velocity]{.idx} of the $i$-th coordinate curve is $\Phi^{-1}\partial_i\Phi = d(L_{\Phi^{-1}})\partial_i\Phi \in \mathfrak{g}$. For a matrix group it is a product of matrices. Let $\omega$ be a left-invariant $n$-form whose value on a fixed basis of $\mathfrak{g}$ is $1$. Then $\omega(\partial_1\Phi, \dots, \partial_n\Phi) = \det(\Phi^{-1}\partial_1\Phi, \dots, \Phi^{-1}\partial_n\Phi)$ in this basis. So by @lem:lhaa-density
$$ \int_{\Phi(V)} f \, d|\omega| = \int_V f(\Phi(t)) \, \big| \det(\Phi^{-1}\partial_1\Phi, \dots, \Phi^{-1}\partial_n\Phi) \big| \, dt . $$ {#eq:lhaa-velocities}
This finds the left Haar measure in all coordinates. Sometimes no computation is necessary.

::: example ex:lhaa-three-groups (Three groups without a computation)
**Invertible matrices.** On $GL(n, \mathbb{R})$ the measure $|\det x|^{-n} \, dx$ is a left and a right Haar measure (@prop:rmk-haar-examples). The group is open in $\mathbb{R}^{n^2}$, and the map $x \mapsto gx$ acts on each of the $n$ columns by $g$. So its determinant is $(\det g)^n$, and the rows give the same for $x \mapsto xg$.

**The Heisenberg group.** By @eq:gliea-heisenberg the left and the right translations of $\mathrm{Heis} = \mathbb{R}^3$ are affine maps, whose linear parts are triangular with ones on the diagonal. So $dx \, dy \, dz$ is a left and a right Haar measure.

**The group $SU(2)$.** As unit quaternions it is $S^3$. Section 5.1 showed that the surface measure $\sigma$ is invariant. So $\mu_{SU(2)} = \sigma/(2\pi^2)$ by the uniqueness.
:::

::: example ex:lhaa-euler (Euler angles)
Write rotations as $\Phi(\alpha, \beta, \gamma) = R_z(\alpha)R_y(\beta)R_z(\gamma)$ with $0 < \alpha, \gamma < 2\pi$ and $0 < \beta < \pi$, where $R_y$ and $R_z$ are turns about $\mathbf{e}_2$ and $\mathbf{e}_3$. We identify $\mathfrak{so}(3)$ with $\mathbb{R}^3$. By @lem:gexp-left-velocity the three left velocities are $R_z(\gamma)^{-1}R_y(\beta)^{-1}\mathbf{e}_3$, $R_z(\gamma)^{-1}\mathbf{e}_2$ and $\mathbf{e}_3$. We multiply all three by $R_z(\gamma)$, and this does not change the determinant. Now $R_y(\beta)^{-1}\mathbf{e}_3 = (-\sin\beta, 0, \cos\beta)$, so the absolute value of the determinant is $\sin\beta$.

The map $\Phi$ is injective here. It misses only the products with $\beta \in \{0, \pi\}$ or $\alpha = 0$ or $\gamma = 0$, which are images of surfaces and curves and have measure zero. The integral of $\sin\beta$ is $2\pi \cdot 2 \cdot 2\pi = 8\pi^2$. Hence
$$ d\mu_{SO(3)} = \frac{\sin\beta}{8\pi^2} \, d\alpha \, d\beta \, d\gamma . $$ {#eq:lhaa-euler}
So $\alpha$ and $\gamma$ are uniform, but $\beta$ is not. The number $\cos\beta$ is uniform on $[-1, 1]$ (@fig:lhaa-euler).
:::

::: figure fig:lhaa-euler {fig=g12-lhaa-euler width=1.0}
Haar measure of $SO(3)$ in Euler angles. (a) The density $\frac12\sin\beta$ of the angle $\beta$. The six strips have equal probability, and they are wide near $0$ and $\pi$. (b) The point $R_z(\alpha)R_y(\beta)\mathbf{e}_3$ on the sphere has the angle $\beta$ to $\mathbf{e}_3$. The same six values of $\beta$ cut the sphere into zones of equal height, so $\cos\beta$ is uniform.
:::

## Coordinates of the first kind

The exponential map gives coordinates on every Lie group. Choose a basis of $\mathfrak{g}$, let $dX$ be Lebesgue measure in its coordinates, and let $\omega$ be the left-invariant $n$-form with the value $1$ on this basis.

::: proposition prop:lhaa-exp-density (Haar measure in coordinates of the first kind)
Let $V \subseteq \mathfrak{g}$ be an open set on which $\exp$ is injective, such that no eigenvalue of $\operatorname{ad} X$ for $X \in V$ is $2\pi ik$ with an integer $k \ne 0$. Then $\exp$ is a diffeomorphism from $V$ onto an open set, and for each Borel function $f \ge 0$
$$ \int_{\exp V} f \, d|\omega| = \int_V f(\exp X) \, j(X) \, dX , \qquad j(X) = \Big| \det\frac{1 - e^{-\operatorname{ad} X}}{\operatorname{ad} X} \Big| = \prod_\lambda \Big| \frac{1 - e^{-\lambda}}{\lambda} \Big| . $$ {#eq:lhaa-exp-density}
The product runs over the eigenvalues $\lambda$ of $\operatorname{ad} X$ on $\mathfrak{g} \otimes \mathbb{C}$ with their multiplicity, and a factor with $\lambda = 0$ is $1$. For the right Haar measure with the same density at $e$ the density is $j(-X)$. If $G$ is connected and unimodular, then
$$ j(X) = j(-X) = \prod_\lambda \Big| \frac{\sinh(\lambda/2)}{\lambda/2} \Big| . $$ {#eq:lhaa-exp-sinh}
:::

::: proof
By @cor:gexp-regular $\exp$ is a local diffeomorphism at each point of $V$, and it is injective. So it is a diffeomorphism onto an open set. By @thm:gexp-derivative the left velocities of the coordinate curves are the columns of the matrix of $\beta(\operatorname{ad} X)$ with $\beta(z) = (1 - e^{-z})/z$. Now @eq:lhaa-velocities gives the integral with $j(X) = |\det\beta(\operatorname{ad} X)|$. Over $\mathbb{C}$ we can write $\operatorname{ad} X$ as a triangular matrix. Then $\beta(\operatorname{ad} X)$ is triangular with the numbers $\beta(\lambda)$ on the diagonal.

By part 2 of @prop:lhaa-modular the right Haar measure has the density $\Delta_G(\exp X)^{-1}j(X)$. This is $|\det e^{\operatorname{ad} X}| \, j(X)$, and $e^z\beta(z) = \beta(-z)$, so it is $j(-X)$. For a connected unimodular group the sum of the $\lambda$ is $\operatorname{tr}\operatorname{ad} X = 0$, because $1 = \det\operatorname{Ad}(\exp tX) = e^{t\operatorname{tr}\operatorname{ad} X}$ for all $t$. So we can multiply the product by $\prod_\lambda e^{\lambda/2} = 1$.
:::

The formula holds only where $\exp$ is injective. The image $\exp V$ can miss a set of positive measure. In $SL(2, \mathbb{R})$ the map $\exp$ is not onto. If $\mathfrak{g}$ is nilpotent, all $\lambda$ are $0$ and $j = 1$. This agrees with the Heisenberg group.

::: example ex:lhaa-so3-exp (The ball of rotation vectors)
A vector $X = \theta\mathbf{n} \in \mathbb{R}^3 = \mathfrak{so}(3)$ gives the rotation $\exp X = R(\mathbf{n}, \theta)$. Let $V$ be the ball $\theta < \pi$. There $\exp$ is injective, and $\operatorname{ad} X$ is the map $\mathbf{y} \mapsto X \times \mathbf{y}$ with the eigenvalues $0$ and $\pm i\theta$. So
$$ j(X) = \Big( \frac{\sin(\theta/2)}{\theta/2} \Big)^2 . $$ {#eq:lhaa-so3-density}
It falls from $1$ at the center to $4/\pi^2 \approx 0.405$ at the boundary (@fig:lhaa-exp). The image is all of $SO(3)$ except the turns by $180^\circ$. These are the image of a sphere, so they have measure zero. The total mass is
$$ \int_0^\pi 4\pi\theta^2 \, \frac{4\sin^2(\theta/2)}{\theta^2} \, d\theta = 8\pi\int_0^\pi (1 - \cos\theta) \, d\theta = 8\pi^2 . $$
So the angle has the density $8\pi(1 - \cos\theta)/(8\pi^2) = (1 - \cos\theta)/\pi$, as in @eq:lhaa-angle.
:::

::: figure fig:lhaa-exp {fig=g12-lhaa-exp width=1.0}
Haar measure of $SO(3)$ in the ball of rotation vectors. (a) A section through the center of the ball of radius $\pi$. Darker rings have a larger density. (b) The density as a function of the angle $\theta$, with the value $4/\pi^2$ at $\theta = \pi$.
:::

::: check chk:lhaa-formulas
1. A program chooses the three Euler angles uniformly. Which rotations come up too often?
2. In the group of the maps $ax + b$ let $X = xv_1 + yv_2$. The eigenvalues of $\operatorname{ad} X$ are $0$ and $x$. Find $j(X)$, and the density of the right Haar measure.
3. Why does @eq:lhaa-exp-density not hold for $SO(3)$ and the ball $\theta < 2\pi$?
:::
