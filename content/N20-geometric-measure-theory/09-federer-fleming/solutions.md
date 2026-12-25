---
title: Answers and solutions
---

## Check yourself

::: answer chk:fefl-opening
1. $\mathbf{M}(T_k') = k \cdot \frac{1}{\sqrt k} = \sqrt k$. And $\frac{1}{\sqrt k} T_k' = T_k$, so the limit is the flow $T$ of @ex:curr-spread.
2. The slice is $0$. The function $f$ is constant on each segment, so for $r \ne \frac jk$ the cut separates whole segments, and no new end points appear.
3. Between $1$ and $5$. Each point costs at least $1$.
:::

::: answer chk:fefl-deformation
1. $u = (0.1, 0.2, 0.4)$ and all $k_i = 0$. The third smallest number is $0.4$, so $\lambda(x) = 0.8$. Division by $0.8$ gives $\psi(x) = (0.625, 0.75, 1)$, a point of the upper face $x_3 = 1$.
2. The set $\{\lambda < t\}$ contains the points with $|u_i| < \frac t2$ for the first $m + 1$ indices. Its measure is at least $t^{m+1}$. So $|\{\lambda^{-(m+1)} > s\}| \ge \frac1s$ for $s \ge 1$, and $\int_1^\infty \frac{ds}{s} = \infty$.
3. $S = 0$, because $\mathbf{M}(S) \le c \, \varepsilon \, \mathbf{M}(\partial T) = 0$. For an integral $T$ the number $\mathbf{M}(P)$ is a whole multiple of $\varepsilon^m$ and at most $c \, \mathbf{M}(T)$. If $c \, \mathbf{M}(T) < \varepsilon^m$, then $P = 0$.
:::

::: answer chk:fefl-isoperimetric
1. $\frac{\sqrt{\pi} \, r}{2 \pi r} = \frac{1}{2 \sqrt\pi} \approx 0.282$. It does not depend on $r$, because both sides of @eq:fefl-isoperimetric have the dimension of a length to the power $m - 1$.
2. It gives $\mathbf{M}(S) = 0$, so that $T = P + \partial R$. Without $S = 0$ the last step says only $T = \partial R + S$.
3. The whole sequence converges weakly to $0$, because the circles leave each compact set. There is no finite net. Take a form $\omega$ with compact support, $\lVert \omega \rVert \le 1$, $\lVert d\omega \rVert \le 1$ and $a = [\![S]\!](\omega) > 0$, and move it with $T_j$. Finitely many currents $P_i$ with compact support are $0$ on the moved form for large $j$. So $\mathbf{F}_{\mathbb{Z}}(T_j - P_i) \ge a$ by @eq:curr-flat-bound.
:::

::: answer chk:fefl-slices-bv
1. By $x_1$ the slice is $[\![(y, \frac43 y)]\!]$ for $0 < y < 3$ and $0$ elsewhere, with the integral $3$. By $x_2$ it is $[\![(\frac34 y, y)]\!]$ for $0 < y < 4$, with the integral $4$. Both are at most $\mathbf{M}(T) = 5$.
2. For $x_1$ and $0 < y < 1$ it is Lebesgue measure on $\{y\} \times [0, 1]$. For $x_2$ it is $0$, because $T(\varphi \, dx^2) = 0$ for all $\varphi$.
3. The boundary is $0$, and $\nu$ is the image of the length measure. It has the density $\frac{2}{\sqrt{1 - y^2}}$ on $(-1, 1)$. No: for $y \to 1$ the interval of radius $r = 1 - y$ around $y$ has the measure $2 \arccos(1 - 2r)$, which is about $4 \sqrt r$. Its quotient by $2r$ goes to infinity.
:::

::: answer chk:fefl-rectifiable-slices
1. The slices by $x_1$ are spread over segments, so the hypothesis fails. In the proof this is @lem:fefl-graphs: no countable family of graphs carries the slices. So Step 1 finds no set $E$.
2. The set of Step 1 exists, and Step 2 gives the tangent direction. In Step 3 the multiplicity is $\theta = \frac12$, which is not whole.
3. With equal $z$ the difference of the two test values is $z |x - x'|$. With different $z$ and $z'$ there is an extra term $(z - z') \frac \rho2$, and @eq:fefl-graph does not follow.
:::

::: answer chk:fefl-compactness
1. The limit is $[\![2]\!]$. The mass falls from $3$ to $1$, so the mass $2$ is lost.
2. @thm:fefl-boundary-rectifiability for $T = [\![E]\!]$ and $m = n$.
3. The proof for dimension $1$ shows that $\mu(\{x\})$ is a whole number for each $x$. Here it is $\frac12$ at $p$.
:::

::: answer chk:fefl-plateau
1. Only $2 [\![p, q]\!]$. It is calibrated by the form of @exr:fefl-segment, so it has least mass. Another minimizer has its support in the segment from $p$ to $q$ (@exr:fefl-hull). The difference of the two is a cycle of dimension $1$ on a line, with compact support, so it is $0$ by @cor:curr-constancy.
2. The image $p_\# T_j$ must again be a filling of $S$. Its boundary is $p_\# S$, and this is $S$ because $p$ fixes $\operatorname{supp} S$.
3. The cylinder has $2 \pi \cdot 0.5 = 3.142$ and the discs have $6.283$. The catenoid has the least area of the three.
:::

::: answer chk:fefl-calibrations
1. The first is closed but has the comass $2$, so it is not one. The second is one: $d\phi = -\sin(x_1) \, dx^1 \wedge dx^1 \wedge dx^2 = 0$, and its comass is $|\cos x_1| \le 1$.
2. Let the areas be $a$ and $a'$. Then $T(dx^1 \wedge dx^2) = a - a'$, which is less than $\mathbf{M}(T) = a + a'$. So $T$ is not calibrated for this form. But it is mass-minimizing. The projection $p$ to the plane does not increase mass. For a filling $T'$ of $\partial T$ the current $p_\# T' - T$ is a cycle of top dimension in the plane with compact support, so it is $0$. Hence $\mathbf{M}(T) \le \mathbf{M}(T')$.
3. $\langle Jv, w \rangle = \langle \partial_{y_1}, w \rangle = \cos \alpha$. The value $1$ needs $\alpha = 0$, and then the plane is complex.
:::

::: answer chk:fefl-computing
1. Let the box be $[0, 3]^3$. A horizontal square at the height $z$ gets $w = -1 + \frac23 z$ with respect to the upward normal. A square orthogonal to the $x$-axis at the place $x$ gets $w = \frac12 - \frac13 x$ with respect to the normal $e_1$, and the same holds for $y$. For each cube the differences are $\frac23$, $-\frac13$ and $-\frac13$ with the sum $0$. All values are at most $1$ in absolute value. On the upper square $w = 1$ and on the lower one $w = -1$, so $\sum_e w_e c_e = 9 + 9 = 18$.
2. $p = c$, $q = 0$, and the sum is $\sum_e c_e$.
3. Take $y_0 = y_2 = -1$ and all other $y_s = 0$. The triangle $0, 1, 2$ replaces the path from $0$ over $1$ to $2$ by one edge, and the triangle $2, 3, 4$ does the same from $2$ to $4$. The new path is $0 \to 2 \to 4 \to 0$.
:::

## Exercises

::: solution exr:fefl-short
1. $\mathbf{M}(T_k) = k \cdot \frac1k = 1$. The $2k$ end points are different, so $\mathbf{M}(\partial T_k) = 2k$.
2. For $\omega = \omega_1 \, dx + \omega_2 \, dy$
$$ T_k(\omega) = \sum_{j=1}^k \int_0^{1/k} \omega_1(x, \tfrac jk) \, dx \to T(\omega) = \int_0^1 \omega_1(0, y) \, dy . $$
Here $\omega_1(x, \frac jk) = \omega_1(0, \frac jk) + O(\frac1k)$, and the rest is a Riemann sum. The limit lives on the segment $\{0\} \times [0, 1]$, with $\lVert T \rVert$ equal to length and $\vec{T} = e_1$.
3. No. The segment has the tangent $e_2$ at each point, and for a rectifiable current $\vec{T}$ is tangent to the set almost everywhere. The masses are bounded, but the masses of the boundaries are not.
:::

::: solution exr:fefl-triangle
Let $\phi = dx^1 \wedge dx^2$, and orient $\Delta$ so that $[\![\Delta]\!](\phi) = a$.

1. The current $[\![\Delta]\!]$ is calibrated for $\phi$ and has the mass $a$. Use @prop:fefl-calibration.

2. Suppose $\mathbf{M}(T) = a$. Then $T$ is calibrated for $\phi$ too, so $\vec{T} = e_1 \wedge e_2$ almost everywhere. Let $N = T \llcorner x_3^2$. By @eq:curr-product-rule
$$ \partial N = (\partial T) \llcorner x_3^2 - T \llcorner (2 x_3 \, dx^3) = 0 . $$
The first term is $0$ because $\partial T$ lives in the plane $x_3 = 0$. The second is $0$ because $\langle dx^3 \wedge \alpha, e_1 \wedge e_2 \rangle = 0$ for each covector $\alpha$. So $N$ is a cycle with compact support, and $N = \partial R$ by @cor:curr-cone. Since $d\phi = 0$,
$$ 0 = R(d\phi) = N(\phi) = \int x_3^2 \, d\lVert T \rVert . $$
So $\lVert T \rVert$ lives on the plane, and $\operatorname{supp} T$ lies in it. This contradicts the assumption.
:::

::: solution exr:fefl-segment
Let $e = \frac{q - p}{|q - p|}$ and $\phi = \sum_i e_i \, dx^i$. This form is closed, its comass is $|e| = 1$, and $[\![p, q]\!](\phi) = \langle e, q - p \rangle = |q - p| = \mathbf{M}([\![p, q]\!])$.

Let $\phi = \sum_i a_i \, dx^i$ with constant $a_i$ be another one. Then $|a| \le 1$ and $\langle a, e \rangle = 1$. By the equality case of the inequality of Cauchy and Schwarz $a = e$. So there is only one.
:::

::: solution exr:fefl-polygon
Let $E_k$ be the region between $S$ and $P_k$. Then $[\![S]\!] - [\![P_k]\!] = \partial [\![E_k]\!]$. The polygon consists of $k$ triangles with the area $\frac12 \sin \frac{2\pi}{k}$. So
$$ \mathbf{F}_{\mathbb{Z}}([\![S]\!] - [\![P_k]\!]) \le \pi - \frac k2 \sin \frac{2\pi}{k} \to 0 . $$
For $k = 6$ the bound is $\pi - \frac{3 \sqrt3}{2} \approx 0.544$. The circle and the polygon meet in $6$ points only, so $\mathbf{M}([\![S]\!] - [\![P_6]\!]) = 2\pi + 6 \approx 12.28$. The two curves are near each other, but the mass does not see it.
:::

::: solution exr:fefl-curve-grid
Let $N$ be the smallest whole number with $N \ge \frac \ell\varepsilon$, so $N \le \frac \ell\varepsilon + 1$. Cut the curve at $a = x_0, x_1, \dots, x_N = b$ into $N$ pieces of length at most $\varepsilon$. Let $v_i$ be a corner nearest to $x_i$. Then each coordinate of $v_i - x_i$ is at most $\frac \varepsilon2$ in absolute value, and $|v_i - x_i| \le \frac{\varepsilon}{\sqrt2}$.

*Edges.* The sum of the absolute values of the coordinates is at most $\sqrt2 \, \varepsilon$ for $x_i - x_{i-1}$. So for $v_i - v_{i-1}$ it is at most $(\sqrt2 + 2) \, \varepsilon < 4 \varepsilon$. It is a whole multiple of $\varepsilon$, so it is at most $3 \varepsilon$. Hence there is a path $Q_i$ along edges from $v_{i-1}$ to $v_i$ of length at most $3 \varepsilon$. Let $P = \sum_i Q_i$. Then $\mathbf{M}(P) \le 3 \varepsilon N \le 3 (\ell + \varepsilon)$.

*Loops.* Let $L_i$ be the closed curve that runs along the $i$th piece to $x_i$, then to $v_i$, back along $Q_i$ to $v_{i-1}$ and to $x_{i-1}$. Its length is at most $\varepsilon + \sqrt2 \, \varepsilon + 3 \varepsilon < 6 \varepsilon$. We take $Q_i$ in the rectangle with the opposite corners $v_{i-1}$ and $v_i$. Then all points of $L_i$ have at most the distance $\varepsilon + \frac{\varepsilon}{\sqrt2} < 2 \varepsilon$ from $x_i$. So the cone $R_i$ over $L_i$ with this vertex has $\partial R_i = L_i$ and $\mathbf{M}(R_i) \le \frac12 \cdot 2 \varepsilon \cdot 6 \varepsilon = 6 \varepsilon^2$. For $R = \sum_i R_i$ we get $\mathbf{M}(R) \le 6 \varepsilon^2 N \le 6 \varepsilon (\ell + \varepsilon)$.

*Sum.* In $\sum_i L_i$ the segments between $x_i$ and $v_i$ cancel for $0 < i < N$. So $\partial R = T + [\![b, v_N]\!] - [\![a, v_0]\!] - P$, and
$$ T = P + \partial R + S , \qquad S = [\![a, v_0]\!] - [\![b, v_N]\!] , \qquad \mathbf{M}(S) \le \sqrt2 \, \varepsilon . $$
The last bound has the form $c \, \varepsilon \, \mathbf{M}(\partial T)$ for $a \ne b$. The other two have an extra $\varepsilon$. It matters only for $\ell < \varepsilon$: a short curve can cross the middle line between two corners, and then $P$ is a whole edge. In @thm:fefl-deformation the good position of the grid avoids this.
:::

::: solution exr:fefl-centers
For $0 \le t \le 1$ the set $\{\lambda < t\}$ is a cube of side $t$. So $\lambda$ has the density $n t^{n-1}$ on $[0, 1]$, and the mean of $\lambda^{-k}$ is $\int_0^1 n \, t^{n-1-k} \, dt = \frac{n}{n - k}$ for $k < n$.

1. For $n = 2$ and $k = 1$ this is $2$.
2. For $k = n - 1$ it is $n$.
3. It is infinite. A map that stretches lengths by $\frac1\lambda$ can stretch a mass of dimension $n$ by $\lambda^{-n}$, and no position of the grid makes this integrable for all currents. It must be so. The boundary of the cube has $\mathcal{H}^n = 0$, so by @thm:curr-absolute the only normal current of dimension $n$ on it is $0$. A push to the boundary would lose the whole current. The swept-out $R$ has the dimension $n + 1$, so it is $0$ too, and it cannot replace what is lost.
:::

::: solution exr:fefl-dust
$\mathbf{M}(T_k) = k^2 \cdot k^{-2} = 1$. For $k \ge 2$ the segments are disjoint, because $k^{-2} < \frac1k$. So $\mathbf{M}(\partial T_k) = 2k^2$, and this holds for $k = 1$ too. For $\omega = \omega_1 \, dx + \omega_2 \, dy$
$$ T_k(\omega) = \sum_{i,j=1}^k \int_0^{k^{-2}} \omega_1( \tfrac ik + t, \tfrac jk ) \, dt \to \int_{[0, 1]^2} \omega_1 \, dx \, dy , $$
because the sum of the numbers $k^{-2} \omega_1(\frac ik, \frac jk)$ is a Riemann sum and the rest is $O(k^{-2})$. The limit is the flow of @ex:curr-spread, which is not rectifiable. All multiplicities are $1$, but the masses of the boundaries are not bounded, and the closure theorem needs this bound.
:::

::: solution exr:fefl-annulus
Let $\phi = dx^1 \wedge dx^2$, let $p$ be the projection to the plane, and let $D_r$ be the disc of radius $r$.

1. For $A = \{1 \le |x| \le 2\}$ in the plane, $\partial [\![A]\!] = [\![S_2]\!] - [\![S_1]\!]$ and $[\![A]\!](\phi) = 3 \pi = \mathbf{M}([\![A]\!])$. So $[\![A]\!]$ is calibrated and mass-minimizing. Let $T$ be another filling of least mass. By @prop:fefl-calibration it is calibrated for $\phi$, and the argument of @exr:fefl-triangle shows that $\operatorname{supp} T$ lies in the plane. Then $T - [\![A]\!]$ is a cycle of dimension $2$ in $\mathbb{R}^2$ with compact support. By @cor:curr-constancy it is $0$.

2. The current $[\![D_2]\!] + [\![D_1]\!]$ has the multiplicity $2$ on $D_1$ and $1$ on the ring. Its mass is $4 \pi + \pi = 5 \pi$, and this is also its value on $\phi$. So it is calibrated, and it is the only minimizer by the same argument.
:::

::: solution exr:fefl-hull
If $\partial T = 0$, then $0$ is a filling, so $T = 0$, and $\operatorname{supp} T = \varnothing \subset C$. So let $\partial T \ne 0$. Then $C$ is compact and not empty. Let $T$ be given by $E$, $\theta$ and $\tau$.

1. Let $x \in \operatorname{supp} T \setminus C$. By strict separation there are a unit vector $e$ and a number $a$ with $\langle e, z \rangle \le a$ for $z \in C$ and $\langle e, x \rangle > a$. The set $\{f > 0\}$ is a neighborhood of $x$, so it has positive measure for $\lVert T \rVert$.

2. The map $p$ is the nearest point map to the half-space $\{f \le 0\}$. It has the Lipschitz constant $1$ and fixes $C$, so $p_\# T$ is an integral filling of $\partial T$. On $\{f \le 0\}$ it is the identity. On $\{f \ge 0\}$ it is $z \mapsto Pz + ae$ with the linear map $Pv = v - \langle v, e \rangle e$. Let $x \in E$ with $f(x) > 0$, let $V = T_xE$, and let $g = \nabla^E f(x)$ be the projection of $e$ to $V$. Take an orthonormal basis $v_1, \dots, v_m$ of $V$ with $g = |g| v_1$. Then $Pv_i = v_i$ for $i \ge 2$, and $Pv_1 = v_1 - |g| e$ is orthogonal to these $v_i$ and has the length $\sqrt{1 - |g|^2}$. So $|\Lambda_m P \, \tau| = \sqrt{1 - |g|^2}$, and @eq:curr-rectifiable-image gives
$$ \mathbf{M}(p_\# T) \le \int_{E \cap \{f \le 0\}} \theta \, d\mathcal{H}^m + \int_{E \cap \{f > 0\}} \sqrt{1 - |\nabla^E f|^2} \; \theta \, d\mathcal{H}^m . $$
Since $\mathbf{M}(T) \le \mathbf{M}(p_\# T)$, the root is $1$ almost everywhere on $E \cap \{f > 0\}$. So $\nabla^E f = 0$ there.

3. For $s > 0$ the slices by $f$ are the slices by $f^+ = \max(f, 0)$. We have $\nabla^E f^+ = \nabla^E f$ on $\{f > 0\}$ and $\nabla^E f^+ = 0$ almost everywhere on the rest of $E$. By @prop:curr-integral-slices for $f^+$, $\int_0^\infty \mathbf{M}(\langle T, f, s \rangle) \, ds = \int_E |\nabla^E f^+| \, \theta \, d\mathcal{H}^m = 0$. So $\langle T, f, s \rangle = 0$ for almost every $s > 0$, and then
$$ \partial( T \llcorner \{f \le s\} ) = (\partial T) \llcorner \{f \le s\} + \langle T, f, s \rangle = \partial T . $$
So $T \llcorner \{f \le s\}$ is an integral filling of $\partial T$. Its mass is $\mathbf{M}(T) - \lVert T \rVert(\{f > s\})$, which is less than $\mathbf{M}(T)$ for small $s$. This is a contradiction. So the support of each mass-minimizing current lies in the convex hull of the support of its boundary.
:::

::: solution exr:fefl-catenoid
The program `Catenoid` of the package `plateau` returns $h$ and the area for a given $c$, and `Root` solves for $c$ by bisection.

| $h$ | $c$ | area |
| --- | --- | --- |
| $0.5$ | $0.9675$ | $3.108$ |
| $1.0$ | $0.8483$ | $5.992$ |
| $1.1$ | $0.8046$ | $6.512$ |
| $1.2$ | $0.7451$ | $7.000$ |
| $1.3$ | $0.6416$ | $7.440$ |

The discs have $2 \pi = 6.283$. The areas are equal at $h = 1.0554$.

For the largest distance put $t = \frac{h}{2c}$. The equation says $c = \frac{1}{\cosh t}$, so $h = \frac{2t}{\cosh t}$. The derivative is $0$ for $t \tanh t = 1$, with the solution $t = 1.1997$. So the largest distance is $1.3255$. For a smaller $h$ there are two solutions, and the smaller $t$ belongs to the larger $c$.
:::

::: solution exr:fefl-omega
1. The forms $\alpha_j = dx^j \wedge dy^j$ commute and have the square $0$. So $\frac12 \Omega^2 = \sum_{j < k} \alpha_j \wedge \alpha_k$. In $\mathbb{C}^2$ this is $dx^1 \wedge dy^1 \wedge dx^2 \wedge dy^2$, the volume form. In $\mathbb{C}^3$ it is the sum of the three terms $\alpha_1 \wedge \alpha_2$, $\alpha_1 \wedge \alpha_3$ and $\alpha_2 \wedge \alpha_3$. They are different basis forms up to sign, so the Euclidean norm is $\sqrt3$. By @thm:fefl-wirtinger the comass is $1$.

2. The four vectors are orthonormal. The terms with $\alpha_3$ contain $dy^3$, which is $0$ on all four vectors. The first term has the value $\cos \alpha$. So the value is $\cos \alpha$, and it is $1$ only for $\alpha = 0$, where the plane is $\mathbb{C}^2 \times \{0\}$.
:::

::: solution exr:fefl-lines
The two discs meet in one point, so both currents have the mass $2 \pi$. On $D_1$ the form $\Omega$ is $dx^1 \wedge dy^1$ and on $D_2$ it is $dx^2 \wedge dy^2$. So $([\![D_1]\!] + [\![D_2]\!])(\Omega) = 2 \pi$, and the sum is calibrated by $\Omega$.

For the difference let $\Omega' = dx^1 \wedge dy^1 - dx^2 \wedge dy^2$. The isometry $(z, w) \mapsto (z, \overline{w})$ takes $\Omega$ to $\Omega'$, so $\Omega'$ is a calibration too. Its value on $[\![D_1]\!] - [\![D_2]\!]$ is $\pi + \pi = 2 \pi$.

The support $D_1 \cup D_2$ is not a surface near $0$. In a surface, $0$ has arbitrarily small neighborhoods that stay connected when we remove $0$. Here each small neighborhood of $0$ falls into parts of $D_1$ and of $D_2$. So a mass-minimizing current can have a crossing in codimension $2$.
:::

::: solution exr:fefl-code
Take `Box(2, 2, 2)` and the chain $c$ on the three faces, with four squares each. `Least` returns $12$, the mass of $c$ itself.

For the proof let $i \in \{1, 2, 3\}$. All squares of $c$ orthogonal to $e_i$ lie in one face and have the same sign $\sigma_i$ with respect to $e_i$. Let $w^i$ be $\sigma_i$ on each square of the box that is orthogonal to $e_i$, and $0$ on all other squares. This is the constant form that measures the projection along $e_i$. It satisfies $D^{\mathsf T} w^i = 0$, because each cube has two such faces with opposite signs. As in part 1 of @prop:fefl-grid, the squares of $c + Dy$ that are orthogonal to $e_i$ have at least the mass $\sum_e w^i_e c_e = 4$. The three directions together give at least $12$.

The three opposite faces of the cube, with the right signs, have the same boundary and also the mass $12$. So the minimizer is not unique.
:::

::: solution exr:fefl-unimodular
Each block of $D$ has the same property as $D$. So it is enough to show that a square matrix $A$ of this kind has the determinant $0$, $1$ or $-1$. We use induction on the size. For the size $1$ the determinant is the entry. For a larger size there are three cases.

- A row of $A$ is $0$. Then $\det A = 0$.
- A row has exactly one entry other than $0$. Expand along this row. So $\det A$ is $\pm 1$ times a smaller determinant of the same kind.
- Each row has one $1$ and one $-1$. Then the sum of the columns is $0$, so $\det A = 0$.

Let $A$ be a nonsingular square block and let $b$ be whole. By Cramer's rule $x_i = \frac{\det A_i}{\det A}$, where $A_i$ has $b$ in place of the $i$th column. The numerator is whole and the denominator is $\pm 1$. So $x$ is whole. The corners of the linear program solve such equations, and this is a second reason for part 2 of @prop:fefl-grid.
:::

::: solution exr:fefl-closure-one
Let $K = \sup_j ( \mathbf{M}(T_j) + \mathbf{M}(\partial T_j) )$.

1. Replace each edge $F$ with the multiplicity $p_F$ by $|p_F|$ parallel arrows in the direction of the sign of $p_F$. The coefficient of $\partial P$ at a corner is the number of arrows that end there minus the number that start there. If $\partial P \ne 0$, begin at a corner with a negative coefficient and follow unused arrows as long as possible. This walk can stop only at a corner with a positive coefficient. Remove the path. The mass of the boundary falls by $2$, and the rest is again a chain of this kind. After $\frac12 \mathbf{M}(\partial P)$ steps the boundary is $0$. Then each walk that follows unused arrows comes back to its start, and we remove closed paths until no arrow is left. Each arrow is used once, so all lengths together are $\sum_F |p_F| \varepsilon = \mathbf{M}(P)$.

2. By @thm:fefl-deformation with $\varepsilon = \frac1j$ and the remarks after it, $T_j = P_j + \partial R_j + S_j$ with $\mathbf{M}(R_j) + \mathbf{M}(S_j) \le \frac{cK}{j} \to 0$. So $P_j \to T$ weakly too. All $P_j$ lie in one ball, and $\mathbf{M}(P_j) + \mathbf{M}(\partial P_j) \le K'$ with $K' = cK$. By part 1, $P_j$ is a sum of at most $\frac12 K'$ paths and of closed paths $\gamma_{j,1}, \gamma_{j,2}, \dots$ with lengths $\ell_{j,1} \ge \ell_{j,2} \ge \dots$. Fill up both lists with constant paths. Since $\sum_i \ell_{j,i} \le K'$, we have $\ell_{j,i} \le \frac{K'}{i}$.

Parametrize each path on $[0, 1]$ with constant speed. All these maps have the Lipschitz constant $K'$ and values in one ball. By @thm:asc-arzela-ascoli and a diagonal sequence we may assume that for each $i$ the maps $\gamma_{j,i}$ converge uniformly to a Lipschitz map $\gamma_i$. We may assume the same for each of the other paths. Uniform convergence with one Lipschitz constant gives weak convergence of the images of $[\![0, 1]\!]$. By @eq:curr-homotopy and @eq:curr-affine-homotopy the difference is the boundary of a current with mass at most $K' \sup |\gamma_{j,i} - \gamma_i|$, plus two short segments at the ends.

3. Let $\gamma$ be a closed path of length $\ell$ through the point $x_0$, and let $L_\omega$ be a Lipschitz constant of $\omega$. A form with constant coefficients is the differential of a function, so it has the integral $0$ along $\gamma$. Subtract the constant form $\omega(x_0)$:
$$ \Big| \int_\gamma \omega \Big| = \Big| \int_\gamma \big( \omega - \omega(x_0) \big) \Big| \le L_\omega \, \ell^2 . $$
So the closed paths with $i > N$ contribute at most
$$ L_\omega \sum_{i > N} \ell_{j,i}^2 \le L_\omega \, \ell_{j,N+1} \, K' \le \frac{L_\omega K'^2}{N + 1} $$
for each $j$. The length of $\gamma_i$ is at most $\liminf_j \ell_{j,i}$. By Fatou's lemma for sums $\sum_i \operatorname{length}(\gamma_i) \le K'$, and the same bound holds for the tail of the limits.

*End.* Let $T'$ be the sum of the limits of the at most $\frac12 K'$ paths and of all $[\![\gamma_i]\!] = \gamma_{i\#} [\![0, 1]\!]$. The sum converges in mass. By part 3 the limits for $j \to \infty$ and $N \to \infty$ can be exchanged, so $P_j \to T'$ and $T = T'$. Each term is rectifiable by @prop:curr-rectifiable-image, so $T$ is rectifiable. The $\gamma_i$ are closed, so $\partial T$ is the sum of the finitely many end points of the other paths, with signs. So $T$ is integral.

The small closed paths could dissolve only if their number and their total length stayed large. But a closed path of length $\ell$ counts only with $\ell^2$, and this is the reason that they disappear in the limit.
:::

::: solution exr:fefl-two-fillings
1. Let $A$ be the set of the $t \in (0, h)$ with $\langle T, x_3, t \rangle = 0$, and suppose that $A$ is not a null set. Then there is a $t \in A$ for which $T_1 = T \llcorner \{x_3 \le t\}$ is normal. Its boundary is $(\partial T) \llcorner \{x_3 \le t\}$, the lower circle with its sign. So $T - T_1$ fills the upper circle. By the calibration $\pm dx^1 \wedge dx^2$ a filling of a unit circle in a horizontal plane has at least the mass $\pi$. So $\mathbf{M}(T) = \mathbf{M}(T_1) + \mathbf{M}(T - T_1) \ge 2 \pi$, a contradiction.

2. Let $T_s = T \llcorner \{ |x_3 - \frac h2| < s \}$ for $0 < s < \frac h2$, and let $\ell(s)$ be the sum of the masses of the slices at $\frac h2 + s$ and $\frac h2 - s$. For almost every $s$ these slices are integral currents of dimension $1$ and $\partial T_s$ is their difference. They are cycles, because $\partial T$ lives in the planes $x_3 = 0$ and $x_3 = h$. By @thm:fefl-isoperimetric they have fillings whose masses are together at most $c^2 \ell(s)^2$. If we replace $T_s$ by the difference of these fillings, we get another filling of $S_h$. Since $T$ has least mass,
$$ g(s) \le c^2 \, \ell(s)^2 . $$
By @thm:curr-slicing, $\ell(s) \le g'(s)$ for almost every $s$. By part 1, $\ell > 0$ almost everywhere, so $g(s) \ge \int_0^s \ell > 0$ for $s > 0$. So $\frac{g'}{\sqrt g} \ge \frac1c$, which means $(\sqrt g)' \ge \frac{1}{2c}$ almost everywhere. The function $\sqrt g$ is increasing, so it grows at least by the integral of its derivative. Hence $\sqrt{g(s)} \ge \frac{s}{2c}$, and $\delta = \frac{1}{4c^2}$.

3. Let $H$ be the set of the $h > 0$ for which the two discs, with their mass $2\pi$, are mass-minimizing.

*$H$ is not empty, and it is bounded below by $1$.* For $h < 1$ the cylinder has the area $2 \pi h < 2 \pi$, so $h \notin H$. Let $h \notin H$. By @thm:fefl-plateau there is a filling $T$ of least mass, and $\mathbf{M}(T) < 2\pi$. By part 2 with $s \to \frac h2$ we get $\frac{\delta h^2}{4} \le 2 \pi$. So each $h > \sqrt{8 \pi / \delta}$ belongs to $H$.

*$H$ has a smallest element.* Let $h_j \in H$ and $h_j \to h > 0$. The discs for $h_j$ converge weakly to the discs for $h$. By @cor:fefl-limits these are mass-minimizing, so $h \in H$. So $H$ is closed in $(0, \infty)$, and it has a smallest element $h_0 \ge 1$.

*Two fillings.* Take $h_j < h_0$ with $h_j \to h_0$, and let $T_j$ be mass-minimizing fillings of $S_{h_j}$. Since $h_j \notin H$, $\mathbf{M}(T_j) < 2\pi$. The supports lie in the convex hulls of the circles, so in one ball. By @thm:fefl-compactness a subsequence converges to an integral current $T$ with $\partial T = S_{h_0}$. By @cor:fefl-limits it is mass-minimizing, and $\mathbf{M}(T_j) \to \mathbf{M}(T)$. Since $h_0 \in H$, $\mathbf{M}(T) = 2\pi$.

Let $A$ be the closed set $\{ |x_3 - \frac{h_0}{2}| \le \frac{h_0}{4} \}$ in this ball. For large $j$ it contains the part of $\operatorname{supp} T_j$ with $|x_3 - \frac{h_j}{2}| < \frac{h_0}{8}$. So $\lVert T_j \rVert(A) \ge \frac{\delta h_0^2}{64}$ by part 2. By @exr:curr-semicontinuity, $\lVert T_j \rVert \to \lVert T \rVert$ weak-star, and part 2 of @prop:hcov-weak-limits gives
$$ \lVert T \rVert(A) \ge \limsup_j \lVert T_j \rVert(A) \ge \frac{\delta h_0^2}{64} > 0 . $$
The two discs have no mass in $A$. So $T$ is a second filling of $S_{h_0}$ with the least mass $2 \pi$.
:::

::: solution exr:fefl-lean
Mathlib defines `IsTotallyUnimodular` by injective choices of rows and columns, and `isTotallyUnimodular_iff_fintype` removes the word injective. The lemma `fromRows_one_isTotallyUnimodular_iff` says that the rows of the unit matrix may be added. An entry of the adjugate is a determinant of such rows, so it is $0$ or $\pm 1$. The determinant of $A$ is $\pm 1$, and its inverse too.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.TotallyUnimodular
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse

open Matrix

/-- An entry of the adjugate is a minor of `A` with the rows of `1` added. -/
theorem adjugate_mem {n : Type*} [Fintype n] [DecidableEq n]
    {A : Matrix n n ℤ} (hA : A.IsTotallyUnimodular) (i j : n) :
    A.adjugate i j ∈ Set.range SignType.cast := by
  have hB := (fromRows_one_isTotallyUnimodular_iff A).mpr hA
  have h : A.updateRow j (Pi.single i 1) =
      (fromRows A (1 : Matrix n n ℤ)).submatrix
        (fun k => if k = j then Sum.inr i else Sum.inl k) id := by
    ext k l
    by_cases hk : k = j
    · have h1 : (1 : Matrix n n ℤ) i l = if i = l then 1 else 0 :=
        Matrix.one_apply
      simp [hk, h1, Pi.single_apply, eq_comm]
    · simp [hk]
  rw [adjugate_apply, h]
  exact (isTotallyUnimodular_iff_fintype _).mp hB n _ _

theorem inv_entries {n : Type*} [Fintype n] [DecidableEq n]
    {A : Matrix n n ℤ} (hA : A.IsTotallyUnimodular) (hd : A.det ≠ 0)
    (i j : n) : A⁻¹ i j = 0 ∨ A⁻¹ i j = 1 ∨ A⁻¹ i j = -1 := by
  obtain ⟨s, hs⟩ := (isTotallyUnimodular_iff_fintype A).mp hA n id id
  obtain ⟨t, ht⟩ := adjugate_mem hA i j
  rw [submatrix_id_id] at hs
  have hu : A.det = 1 ∨ A.det = -1 := by
    rw [← hs] at hd ⊢
    cases s <;> simp at hd ⊢
  have h1 : Ring.inverse A.det * A.det = 1 :=
    Ring.inverse_mul_cancel _ (Int.isUnit_iff.mpr hu)
  have h2 : Ring.inverse A.det = 1 ∨ Ring.inverse A.det = -1 := by
    generalize Ring.inverse A.det = r at h1 ⊢
    rcases hu with h | h <;> rw [h] at h1 <;> omega
  have h3 : A⁻¹ i j = Ring.inverse A.det * A.adjugate i j := by
    rw [inv_def]
    rfl
  rw [h3, ← ht]
  rcases h2 with h | h <;> rw [h] <;> cases t <;> simp
```
:::

::: solution exr:fefl-lagrangian
Let $v_1, \dots, v_m$ be orthonormal in $\mathbb{R}^{2m}$, and let $A$ be the complex $m \times m$ matrix with these columns. Then $\langle dz_1 \wedge \dots \wedge dz_m, v_1 \wedge \dots \wedge v_m \rangle = \det A$, so $\langle \phi, v_1 \wedge \dots \wedge v_m \rangle = \operatorname{Re} \det A$.

*Calibration.* Apply the Gram-Schmidt process over $\mathbb{C}$ to the columns. It subtracts from each column a combination of the earlier ones, which does not change the determinant. The new columns $w_j$ are orthogonal for the Hermitian product, with $|w_j| \le |v_j| = 1$. The matrix $W$ with these columns satisfies $|\det W|^2 = \det(W^* W) = \prod_j |w_j|^2$. So $|\det A| = \prod_j |w_j| \le 1$, and $\operatorname{Re} \det A \le 1$. The form $\phi$ has constant coefficients, so it is closed.

*Equality.* Let $\operatorname{Re} \det A = 1$. Since $|\det A| \le 1$, we have $\det A = 1$, and all $|w_j| = 1 = |v_j|$. The column $v_j$ is the sum of $w_j$ and of an orthogonal vector, so $w_j = v_j$. Hence the $v_j$ are orthonormal for the Hermitian product. So $A$ is unitary with $\det A = 1$, and $V = A(\mathbb{R}^m)$ with the orientation of $Ae_1, \dots, Ae_m$.

Conversely let $U$ be unitary with $\det U = 1$ and $V = U(\mathbb{R}^m)$. The real scalar product is the real part of the Hermitian product. So the columns of $U$ are an orthonormal basis of $V$, and the value of $\phi$ is $\operatorname{Re} \det U = 1$.

The currents that are calibrated for $\phi$ are called *special Lagrangian*. Harvey and Lawson introduced them in [@harveylawson1982].
:::
