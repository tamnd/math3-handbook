---
title: Solutions
---

## Check yourself

::: answer chk:sph-great-circles
1. $\arccos(1/\sqrt{2}) = \pi/4$ and $\arccos(-1) = \pi$.
2. $(1, 0, 0) \times (0, 0, 1) = (0, -1, 0)$, so the poles are $\pm(0, 1, 0)$, and $x_2 = 0$.
3. The poles are $e_3$ and $e_1$, and $e_3 \times e_1 = e_2$. The circles meet at $(0, \pm 1, 0)$.
:::

::: answer chk:sph-isometries
1. The pole is $n = (1, -1, 0)/\sqrt{2}$, and $\sigma(x_1, x_2, x_3) = (x_2, x_1, x_3)$. The mirror is the great circle $x_1 = x_2$.
2. No, since $-I$ fixes no point. It is the product of the reflections in $x_1 = 0$, $x_2 = 0$ and $x_3 = 0$, and it needs three, since $\det(-I) = -1$.
3. The reflection in the equator, as in the proof of @thm:sph-three-reflections.
:::

::: answer chk:sph-trigonometry
1. $\cos(\pi/3) = \cos^2(\pi/3) + \sin^2(\pi/3) \cos A$ gives $1/2 = 1/4 + (3/4) \cos A$, so $\cos A = 1/3$ and $A \approx 70.5^\circ$.
2. By @prop:sph-polar-duality, the sides are $\pi - \pi/2 = \pi/2$, $\pi/2$ and $\pi - \pi/3 = 2\pi/3$.
3. The dual law at $A$ gives $0 = \sin C \cos a$, so $a = \pi/2$, and in the same way $b = \pi/2$.
:::

::: answer chk:sph-area
1. Its area is $2\pi/3$, which is one sixth of $4\pi$.
2. $\pi/2 + \pi/3 + \pi/4 - \pi = \pi/12$.
3. No. The angle sum would be $\pi$, so the area would be $0$ by @thm:sph-girard.
:::

::: answer chk:sph-stereographic
1. $(1, 0)$, $(0, 0)$ and $(0, 3)$, since $1 - 4/5 = 1/5$.
2. The equator goes to the unit circle, and a meridian goes to a line through $0$, since it is a circle through $N$.
3. With $r^2 = 2$ we get $(2, 2, 1)/3$.
:::

::: answer chk:sph-elliptic
1. The inner product is $-1/\sqrt{2}$, its absolute value is $1/\sqrt{2}$, and the distance is $\pi/4$.
2. The cross product of the poles $(1, 0, 0)$ and $(0, 1, -1)$ gives the pair $\pm (0, 1, 1)/\sqrt{2}$.
3. The largest distance is $\pi/2$, for example for the points of $e_1$ and $e_2$.
:::

::: answer chk:sph-compute
1. Arccos loses precision for angles near $0$ and $\pi$, and the tangent vectors would need a normalisation.
2. The equator is a great circle and also a rhumb line with the bearing $90^\circ$, so both distances are $6371 \cdot \pi/2 \approx 10008$ km.
3. The midpoints are $(1, 1, 0)/\sqrt{2}$, $(0, 1, 1)/\sqrt{2}$ and $(1, 0, 1)/\sqrt{2}$, and each two are at the distance $1$.
:::

## Exercises

::: solution exr:sph-new-york-madrid
The inner product of the two points is $0.6174$, so the distance is $\arccos 0.6174 = 0.9054$, which is $51.87^\circ$, or $6371 \cdot 0.9054 \approx 5768$ km.
:::

::: solution exr:sph-three-right
By @thm:sph-dual-law-cosines, $\cos a = (\cos A + \cos B \cos C)/(\sin B \sin C) = 0$, so $a = b = c = \pi/2$. By @thm:sph-girard, the area is $3\pi/2 - \pi = \pi/2$, one eighth of the sphere.
:::

::: solution exr:sph-polar-octant
The unit vector orthogonal to $e_2$ and $e_3$ with $\langle A', e_1 \rangle > 0$ is $e_1$. So the octant triangle is its own polar triangle, and indeed $\pi - \pi/2 = \pi/2$.
:::

::: hint exr:sph-cosines-dot
Write $\langle p \times q, r \times s \rangle = \langle p, q \times (r \times s) \rangle$ and expand $q \times (r \times s) = \langle q, s \rangle r - \langle q, r \rangle s$. For the normals, $\langle C \times A, C \times B \rangle = \cos c - \cos a \cos b$, and $|C \times A| = \sin b$, $|C \times B| = \sin a$, and the angle between the normals is $C$.
:::

::: hint exr:sph-law-sines
Expand the determinant of the matrix with the entries $1$ on the diagonal and $\cos a$, $\cos b$, $\cos c$ elsewhere. This matrix is $N^{\mathsf{T}} N$, where $N$ has the columns $A$, $B$, $C$, so $\Delta = \det(N)^2$. The proof of @thm:sph-law-sines gives $\Delta = \sin^2 a \sin^2 b \sin^2 C$.
:::

::: hint exr:sph-small-cosines
The law of cosines gives $\cos a = \cos^2 a + \sin^2 a \cos A$, and $\sin^2 a = (1 - \cos a)(1 + \cos a)$. The limits are $\pi/3$ and $\pi$, and $A = \pi/2$ for $a = \pi/2$.
:::

::: solution exr:sph-stereo-angles
1. The circle $C$ meets the equator at two antipodal points $\pm w$, and $s$ fixes the equator.
2. Here $\alpha = 1/\sqrt{2}$, $\beta = 0$, $\gamma = -1/\sqrt{2}$, $h = 0$. By @thm:sph-stereographic-circles, the image is the circle with the centre $(1, 0)$ and the radius $\sqrt{2}$. It passes through $(0, \pm 1)$.
3. A meridian goes to a line through $0$, and a parallel $x_3 = h$ goes to a circle with the centre $0$. They meet at a right angle.
:::

::: solution exr:sph-pentagon
Cut the pentagon into three triangles by the arcs from one corner. By @thm:sph-girard, its area is $5\alpha - 3\pi$, which is $\pi/3$ for $\alpha = 2\pi/3$. The area is positive, so $\alpha > 3\pi/5 = 108^\circ$, the angle of a regular pentagon in the plane.
:::

::: hint exr:sph-stereo-antipode
Use $|z|^2 = (1 + x_3)/(1 - x_3)$, so $1/\bar{z} = z/|z|^2 = (x_1 + i x_2)/(1 + x_3)$. A fixed point of $z \mapsto -1/\bar{z}$ would have $|z|^2 = -1$, and the antipodal map has no fixed point either.
:::

::: hint exr:sph-fix-three
(1) By @thm:sph-isometries the isometry is a matrix $A$ that fixes a basis, so $A = I$. (2) Let $w = x \times y$. Then $A w = \det(A) \, w$. If $\det A = 1$, use (1). If $\det A = -1$, then $A$ agrees with the reflection with the pole $w/|w|$ on $x$, $y$, $w$.
:::

::: hint exr:sph-twelve-pentagons
Each angle is $2\pi/3$, so each pentagon has the area $\pi/3$ by @exr:sph-pentagon, and $F \pi/3 = 4\pi$. For Euler's formula, count $E = 5F/2$ and $V = 5F/3$, so $F/6 = 2$. The regular dodecahedron gives the cover.
:::

::: hint exr:sph-angle-sum-range
The hemisphere $\langle x, A' \rangle \ge 0$ is the union of $T$, $T_B$, $T_C$ and $-T_A$ from the proof of @thm:sph-girard, so $\operatorname{area}(T) < 2\pi$. For the values, use @exr:sph-small-cosines: an equilateral triangle with the side $a$ exists for $0 < a < 2\pi/3$, and its angle runs through $(\pi/3, \pi)$.
:::

::: hint exr:sph-two-reflections
Both reflections fix $u$ and map the plane $P$ orthogonal to $u$ to itself. In $P$ they are reflections in two lines through $0$ at the angle $\theta$, and their product is the rotation by $2\theta$. For the converse, take two great circles through the axis at half the angle.
:::

::: hint exr:sph-solve-sas
Find $a$ by @thm:sph-law-cosines. Then solve the same law for $\cos B$ and $\cos C$, and find $B$ and $C$ by arccos. The triangle has $a = 50.58^\circ$, $B = 59.18^\circ$, $C = 102.42^\circ$ and the area $0.5516$. The law of sines gives only $\sin C$, and arcsin gives $C = 77.58^\circ$, since $C$ and $\pi - C$ have the same sine. The true angle $C$ is obtuse.
:::

::: hint exr:sph-girard-invention
(1) The hemisphere has the area $2\pi$, and four right angles are $2\pi$. (2) Cut the polygon into $n - 2$ triangles: its area is its angle sum minus $(n - 2)\pi$. (3) The square is a face of the cube projected from its centre, with the area $4\pi/6$ and four angles $2\pi/3$.
:::

::: hint exr:sph-legendre-euler
(1) Each face maps to a convex spherical polygon, and the images cover the sphere once. (2) The frame has $8 + 8$ corners, $16$ quadrilateral faces and $12 + 12 + 8$ edges. No point $O$ sees the whole boundary along rays that meet it once.
:::

::: hint exr:sph-euler-trig
For the first two, put $\cos C = 0$ and $\sin C = 1$ into the laws of cosines and sines. For the third, put $\cos a = \cos c / \cos b$ into the law of cosines at $A$ and use $1 - \cos^2 b = \sin^2 b$. For the fourth, write $\tan A = \sin A / \cos A$ and use the first three.
:::
