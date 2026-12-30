---
title: Solutions
---

## Check yourself

::: answer chk:arch-opening
1. The chord is $y = 2x$, so the segment has the area $\int_0^2 (2x - x^2)\,dx = 4 - \frac83 = \frac43$. The tangent is parallel to the chord where $2x = 2$, at $(1, 1)$. The triangle with vertices $(0, 0)$, $(2, 4)$ and $(1, 1)$ has the area $\frac12|2 \cdot 1 - 4 \cdot 1| = 1$.
2. Let the chord lie on $y = mx + q$. The distance of $(x, f(x))$ from it is $g(x)/\sqrt{1 + m^2}$, with $g(x) = mx + q - f(x)$. So it is greatest where $g$ is greatest, that is, where $g'(x) = m - f'(x) = 0$.
3. $(x - a)(b - x) = bx - x^2 - ab + ax = (a + b)x - ab - x^2$.
:::

::: answer chk:arch-texts
1. $1998 - 1906 = 92$ years.
2. The Method, which was lost; much of On Floating Bodies, which was known only in Latin; and two short propositions and the preface of the Stomachion [@heath1912, p. 6].
3. An author does not quote himself by name as an authority. The quotations show that a later writer put the text together and named Archimedes as a source.
:::

::: answer chk:arch-circle
1. Facts 1 and 3 exclude $C > K$: fact 3 gives an inscribed polygon with area greater than $K$, and fact 1 makes its area less than $K$. Facts 2 and 3 exclude $C < K$ in the same way, with a circumscribed polygon.
2. $1162\tfrac18^2 + 153^2 = 1350534.52 + 23409 = 1373943.52$ and $1172\tfrac18^2 = 1373877.02$, so the inequality holds.
3. The inner chain bounds $p_n = n/\csc(\pi/n)$ from below, so it needs $\csc$ from above. The outer chain bounds $P_n = n/\cot(\pi/n)$ from above, so it needs $\cot$ from below.
:::

::: answer chk:arch-quadrature
1. $48 + 12 + 3 + 1 = 64 = \frac43 \cdot 48$.
2. Fact 2 gives the formula for $\Pi_k$. Fact 3 gives $2R_{k+1} < R_k$, which the first case needs.
3. The second case finds $\Pi_k > S$, and it needs $\Pi_k < S$ for the contradiction. A polygon inside the segment has a smaller area than the segment.
:::

::: answer chk:arch-method
1. At $x = 1$ we get $b\,s(x) = 2 \cdot 1 \cdot 1 = 2$ and $x\,t(x) = 1 \cdot 2 \cdot 1 = 2$.
2. The restatement integrates the identity of the slices, and it computes the moment $\int_0^b x\,t(x)\,dx$ by the fundamental theorem. Archimedes needs the centre of gravity of the triangle for this moment.
3. At $x = r$ the left side is $2r(\pi r^2 + \pi r^2) = 4\pi r^3$, and the right side is $4\pi r^2 \cdot r = 4\pi r^3$.
4. They write "something rather like a one-to-one correspondence" and "almost as if they possessed numbers".
:::

::: answer chk:arch-spiral
1. The circle meets the spiral where $\theta/\pi = \frac13$, so at $\theta = \pi/3$. This is the angle of $60^\circ$.
2. $\angle BCO = 30^\circ$ and $OC = 2r\cos 30^\circ = r\sqrt3$.
3. Ruler and compass divide a segment into three equal parts by parallel lines, as in Elements VI.9.
:::

::: answer chk:arch-apollonius
1. $\ell = 2 \cdot 2 \cdot \frac12 \cdot 1 / \frac{\sqrt3}{2} = 4/\sqrt3$, $c = (-\frac12) \cdot 1 / \frac34 = -\frac23$ and $d = 2 \cdot 2 \cdot \frac12 \cdot \frac{\sqrt3}{2} / \frac12 = 2\sqrt3$. Here $\ell/d = \frac23 = |c|$, and $c < 0$, so the section is an ellipse.
2. At $\varphi = 0$ we get $c = \sin^2\alpha/\cos^2\alpha > 0$, a hyperbola. A parabola needs $\varphi = \alpha > 0$.
3. The hyperbola: *hyperbole* is an excess.
:::

::: answer chk:arch-tools
1. $\cos 20^\circ = 0.93969$, and $4c^3 - 3c = 3.31908 - 2.81908 = 0.50000$.
2. At $(0, 0)$ and at $(\pm\sqrt3/2, \frac34)$. Then $\cos 3\theta = 0$, so $3\theta = 90^\circ$. The roots $0$ and $\pm\sqrt3/2$ are $\cos 90^\circ$, $\cos 30^\circ$ and $\cos 150^\circ$.
3. Solid: Menaechmus solves it with two conics.
:::

::: answer chk:arch-transmission
1. The Method: Suidas alludes to it, and Heron's Metrica quotes three of its propositions [@heath1912, p. 6]. On Floating Bodies was known in Latin before the palimpsest was found.
2. Only some of his works survive. Before 1906 no surviving work showed the mechanical method as a way of finding results, but Archimedes used it.
:::

## Exercises

::: solution exr:arch-sqrt3
$265^2 = 70225 < 70227 = 3 \cdot 153^2$, and $1351^2 = 1825201 > 1825200 = 3 \cdot 780^2$. Since all the numbers are positive, this gives $265/153 < \sqrt3 < 1351/780$. The difference is
$$ \frac{1351 \cdot 153 - 265 \cdot 780}{780 \cdot 153} = \frac{206703 - 206700}{119340} = \frac{3}{119340} = \frac{1}{39780}. $$
:::

::: solution exr:arch-pi-width
$3\tfrac{10}{71} = 223/71 = 3.140845$ and $3\tfrac17 = 22/7 = 3.142857$. The difference is $(22 \cdot 71 - 223 \cdot 7)/497 = (1562 - 1561)/497 = 1/497$. Since $3.140845 < 3.14159 < 3.142857$, the number $3.14159$ lies in the interval.
:::

::: solution exr:arch-unit-segment
The area is $\int_{-1}^{1} (1 - x^2)\,dx = 2 - \frac23 = \frac43$. The triangle has the base $2$ and the height $1$, so its area is $1$. The chord from $(0, 0)$ to $(1, 1)$ has slope $1$, and the tangent has slope $1$ at $(\frac12, \frac14)$. The triangle with these three vertices has the area $\frac12|1 \cdot \frac14 - 1 \cdot \frac12| = \frac18$. The other triangle is its mirror image in the $y$-axis.
:::

::: solution exr:arch-finite-sum
With the common denominator $48$, the left side is $(48 + 12 + 3 + 1)a/48 = 64a/48 = \frac43 a$. In general,
$$ \Big(1 - \frac14\Big)\sum_{k=0}^{n} 4^{-k} = 1 - 4^{-(n+1)}, \qquad \text{so} \qquad \sum_{k=0}^{n} \frac{a}{4^k} = \frac43 a - \frac43 \cdot \frac{a}{4^{n+1}} = \frac43 a - \frac13 \cdot \frac{a}{4^n}. $$
Add $\frac13 \cdot a/4^n$ to both sides to get @eq:arch-finite-sum.
:::

::: solution exr:arch-sphere-surface
By @thm:cone-sphere-volume the sphere has the volume $\frac43\pi r^3$ and the surface $4\pi r^2$. The cylinder has the volume $\pi r^2 \cdot 2r = 2\pi r^3$, and $\frac43 \pi r^3 = \frac23 \cdot 2\pi r^3$. Its curved surface is $2\pi r \cdot 2r = 4\pi r^2$, which is the surface of the sphere. With the two bases its surface is $4\pi r^2 + 2\pi r^2 = 6\pi r^2$, and $4\pi r^2 = \frac23 \cdot 6\pi r^2$.
:::

::: solution exr:arch-doubling-bisector
Put $\theta = \pi/n$, $a = 1/p_n$ and $b = 1/P_n$. Then $\cot\theta = nb$, $\csc\theta = na$, $\cot(\theta/2) = 2n/P_{2n}$ and $\csc(\theta/2) = 2n/p_{2n}$. The first rule of @eq:arch-bisector gives $2n/P_{2n} = nb + na$, so $2/P_{2n} = a + b$. This is $P_{2n} = 2p_nP_n/(p_n + P_n)$.

The second rule gives $4n^2/p_{2n}^2 = 4n^2/P_{2n}^2 + 1$. At the angle $\theta$ we have $1 = \csc^2\theta - \cot^2\theta = n^2(a^2 - b^2)$. So
$$ \frac{4}{p_{2n}^2} = (a + b)^2 + a^2 - b^2 = 2a(a + b) = a \cdot \frac{4}{P_{2n}} = \frac{4}{p_nP_{2n}}. $$
Hence $p_{2n}^2 = p_nP_{2n}$.
:::

::: solution exr:arch-p96
A short program gives these values. They agree with @ex:arch-perimeters.

| $n$ | $P_n$ | $p_n$ | $P_n - p_n$ |
| --- | --- | --- | --- |
| $12$ | $3.215390$ | $3.105829$ | $0.109562$ |
| $24$ | $3.159660$ | $3.132629$ | $0.027031$ |
| $48$ | $3.146086$ | $3.139350$ | $0.006736$ |
| $96$ | $3.142715$ | $3.141032$ | $0.001683$ |

Each doubling divides the width by about $4$.
:::

::: solution exr:arch-lever-integrals
The tangent at $C$ has slope $-2$, so it is $y = 2 - 2x$, and it meets the line $x = -1$ at $F = (-1, 4)$. The vertex is $B = (0, 1)$. The line $CB$ is $y = 1 - x$, and it meets $AF$ at $K = (-1, 2)$. Then $H = K + (K - C) = (-3, 4)$, at the horizontal distance $2$ from $K$.

Over the point $x$ the slice of the segment is $s(x) = 1 - x^2$, and the slice of the triangle $CFA$ is $t(x) = 2 - 2x$. The middle point of the slice of the triangle is $(x, 1 - x)$, on the line $CK$, at the horizontal distance $x + 1$ from $K$. The slices balance:
$$ 2\,s(x) = 2(1 - x)(1 + x) = (x + 1)\,t(x). $$
By the fundamental theorem, $\int_{-1}^{1} (x + 1)(2 - 2x)\,dx = \int_{-1}^{1} 2(1 - x^2)\,dx = \frac83$. So $2 \int_{-1}^{1} s(x)\,dx = \frac83$, and the segment has the area $\frac43$. The triangle $CFA$ has the area $\frac12 \cdot 4 \cdot 2 = 4$, and the triangle $ABC$ has the area $1$.
:::

::: solution exr:arch-spiral-60
The arm at $60^\circ$ meets the spiral where $\theta = \pi/3$, so $OQ = \frac13$. The circle has the radius $\frac19$, and it meets the first turn where $\theta/\pi = \frac19$, so at $\theta = \pi/9$, which is $20^\circ$.

The point $O$, the starting line and the point $(-1, 0)$ at the end of the first half turn give a unit. The circle of radius $\frac19$ is then constructible. Suppose that ruler and compass could find its point $R$ on the spiral. Then they could draw the ray $OR$ at $20^\circ$, and so trisect the constructible angle of $60^\circ$. By @thm:rcc-trisection this is impossible.
:::

::: solution exr:arch-neusis-exists
Since $x < 45^\circ$, we have $\cos^2 x > \frac12$ and $OC = 2r\cos x > r$, so $C$ lies outside the circle. Let $B$ be the point of the circle, on the side of $DE$ where $A$ lies, with $\angle BOC = x$. By the law of cosines,
$$ BC^2 = r^2 + 4r^2\cos^2 x - 2 \cdot r \cdot 2r\cos x \cdot \cos x = r^2. $$
So $BC = r$. The line $CB$ meets the circle at $B$ and at a second point $A'$, both on the ray from $C$ through $B$. By the power of the point $C$, $CB \cdot CA' = OC^2 - r^2 = r^2(4\cos^2 x - 1)$. So $CA' = r(4\cos^2 x - 1) > r = CB$, and $B$ lies between $C$ and $A'$. Now @prop:arch-neusis-trisect gives $\angle A'OE = 3x = \angle AOE$. The point $A'$ lies on the same side of $DE$ as $B$ and $A$, so $A' = A$.

At $135^\circ$ we have $x = 45^\circ$ and $CA' = r = CB$. The line touches the circle at $B$, and $A = B$, so there is no chord $AB$.
:::

::: solution exr:arch-parabola-cone
Here $\sin\alpha = \frac35$ and $\cos\alpha = \frac45$. So $P = (-3, 0, 4)$ and $u = (\frac35, 0, \frac45)$. The point $P + xu + ye_2$ has $x_1 = \frac35 x - 3$, $x_2 = y$ and $x_3 = 4 + \frac45 x$. The cone is $x_1^2 + x_2^2 = \frac{9}{16}x_3^2$, so
$$ y^2 = 9\Big(1 + \frac{x}{5}\Big)^2 - 9\Big(\frac{x}{5} - 1\Big)^2 = \frac{36}{5}x. $$
So $\ell = \frac{36}{5}$. This agrees with $4s\sin^2\alpha = 4 \cdot 5 \cdot \frac{9}{25}$. At $x = 5$ we get $y^2 = 36$, and the ordinates are $y = \pm 6$.
:::

::: solution exr:arch-hyperbola
The symptom becomes
$$ y^2 = \frac{2b^2}{a}x + \frac{b^2}{a^2}x^2 = \frac{b^2}{a^2}(x^2 + 2ax) = \frac{b^2}{a^2}\big((x + a)^2 - a^2\big). $$
With $X = x + a$ this is $y^2 = \frac{b^2}{a^2}(X^2 - a^2)$, that is, $X^2/a^2 - y^2/b^2 = 1$. The vertex $P$ is at $X = a$, and $P'$ at $x = -d$ is at $X = -a$.
:::

::: solution exr:arch-fact3
The plan is to show that the gap between the polygon and the circle loses more than half at each doubling. Then @lem:eucl-x1 makes the gap less than $e$. We use that area is additive and that a region inside another has the smaller area, as Archimedes does.

Inscribed polygons. Let $g_k$ be $C$ minus the area of the inscribed regular $4 \cdot 2^k$-gon. The gap $g_k$ is made of the circular segments on the sides. Take one side $AB$, let $E$ be the middle point of its arc, and draw the tangent at $E$. It is parallel to $AB$. The arc is less than a semicircle, so the segment lies in the rectangle on $AB$ with its other side on the tangent. The doubling adds the triangle $AEB$, which is half of this rectangle. The tangent meets the circle only at $E$, so the segment is less than the rectangle. So the triangle is more than half of the segment, and $g_{k+1} < g_k/2$.

Circumscribed polygons. Let $G_k$ be the area of the circumscribed regular $4 \cdot 2^k$-gon minus $C$. Take a vertex $T$, with the points of contact $A$ and $B$ on its two sides. Let $E$ be the middle point of the arc $AB$. By symmetry $E$ lies on $OT$, and the tangent at $E$ is at right angles to $OT$. Let it meet $TA$ at $F$ and $TB$ at $G$. The doubling cuts off the triangle $TFG$ at each vertex. The points of contact of the new polygon are equally spaced, so it is regular, with twice the sides.

The triangle $TEF$ has a right angle at $E$, so $TF > FE$. The two tangents from $F$ are equal, so $FE = FA$, and $TF > FA$. The triangles $TEF$ and $AEF$ have the vertex $E$ and their bases $TF$ and $FA$ on one line, so the triangle $TEF$ is larger. The region between $FA$, $FE$ and the arc $AE$ lies in the triangle $AEF$. So the triangle $TEF$ is more than half of the region between $TA$, $TE$ and the arc $AE$. The same holds on the side of $B$. So $G_{k+1} < G_k/2$.

Given $e > 0$, @lem:eucl-x1 gives a $k$ with $g_k < e$ and a $j$ with $G_j < e$. The inscribed $4 \cdot 2^k$-gon and the circumscribed $4 \cdot 2^j$-gon then satisfy fact 3.
:::

::: solution exr:arch-convergence
We have $P_n - p_n = n\tan\theta - n\sin\theta = n\tan\theta\,(1 - \cos\theta)$. For $n \ge 6$ we have $0 < \theta \le \pi/6$, so $\cos\theta \ge \sqrt3/2$. With $\sin\theta \le \theta$ this gives $\tan\theta \le 2\theta/\sqrt3$. Also $1 - \cos\theta = 2\sin^2(\theta/2) \le \theta^2/2$. Hence
$$ P_n - p_n \le n \cdot \frac{2\theta}{\sqrt3} \cdot \frac{\theta^2}{2} = \frac{n\theta^3}{\sqrt3} = \frac{\pi^3}{\sqrt3\,n^2}. $$
Since $\pi < 3.1416$, we have $\pi^3 < 31.01$ and $\pi^3/\sqrt3 < 17.91 < 18$. As in the proof of @thm:arch-pi-bounds, $p_n < \pi < P_n$. So $0 < P_n - \pi < 18/n^2$ and $0 < \pi - p_n < 18/n^2$, and both sequences tend to $\pi$.
:::

::: solution exr:arch-multitude
This exercise is open, and the answer depends on your reading. These are points to check.

1. The argument needs the members of each pair of collections to be matched one with one. In the reading of the paper, each line of the rectangle and its triangle in the prism come from one cutting plane (p. 25).
2. Equal multitude by itself cannot give a ratio of areas or volumes. A short segment and a long one have equally many points in the modern sense, but their lengths differ. So the argument also needs a relation between the matched members, and a step from the members to the wholes. Find where Heath's text and the paper make this step.
3. A modern reader might add a bijection, equal cardinality, or an integral that turns lines into an area. The text supports a matching. The paper writes "almost as if they possessed numbers" (p. 26), so it does not support a theory of cardinals. Say which additions the damaged text cannot decide.
:::
