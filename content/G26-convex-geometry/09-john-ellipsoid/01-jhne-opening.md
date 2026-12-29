---
title: An ellipse in a triangle
---

In this chapter $B$ is the closed unit ball of $\mathbb{R}^n$, $S^{n-1}$ is the unit sphere, $\kappa_n = \operatorname{vol}(B)$ (@thm:volume-ball) and $h_K$ is the support function of a convex body $K$ (@def:cbod-support-function). For a vector $u$, the matrix $u u^T$ is the matrix of the map $x \mapsto \langle x, u \rangle u$. An ellipsoid is an image $\mathcal{E} = AB + b$ of the ball under an invertible affine map.

Which ellipse of largest area fits in the triangle $\Delta$ with the corners $(0, 0)$, $(4, 0)$ and $(0, 3)$? We use two facts that Section 9.2 proves. First, there is exactly one such ellipse. Second, an invertible affine map $T$ multiplies all areas by the same number $|\det T|$ (@thm:det-volume), and it carries ellipses to ellipses. So $T$ carries the largest ellipse in a body $K$ to the largest ellipse in $TK$.

Start with a regular triangle $R$ whose inscribed circle is $B$. Its side is $2\sqrt{3}$ and its area is $3\sqrt{3}$. The rotation $Q$ by the angle $2\pi/3$ about $0$ maps $R$ onto $R$. So $Q$ maps the largest ellipse $\mathcal{E}$ in $R$ to an ellipse in $R$ with the same area, and uniqueness gives $Q\mathcal{E} = \mathcal{E}$. The center of $\mathcal{E}$ is then fixed by $Q$, so it is $0$. Write $\mathcal{E} = \{ x : x^T M x \le 1 \}$ with $M$ symmetric. Then $Q^T M Q = M$, so $M$ commutes with $Q$. Let $Mv = \lambda v$ with $v \ne 0$. Then $MQv = QMv = \lambda Qv$, and $v$ and $Qv$ span the plane, so $M = \lambda I$. Thus $\mathcal{E}$ is a disc about $0$ in $R$, and the largest such disc is $B$. The ratio of the areas is
$$ \frac{\operatorname{vol}(B)}{\operatorname{vol}(R)} = \frac{\pi}{3\sqrt{3}} \approx 0.6046 . $$

Now let $T$ be the affine map that carries the corners of $R$ to the corners of $\Delta$. It carries the middle points of the sides to the middle points, and $B$ to the largest ellipse in $\Delta$. This ellipse has its center at the centroid $(4/3, 1)$ and touches the sides at $(2, 0)$, $(0, 3/2)$ and $(2, 3/2)$. A computation of $T$ gives the equation
$$ 9 \left(x - \tfrac{4}{3}\right)^2 + 12 \left(x - \tfrac{4}{3}\right) (y - 1) + 16 (y - 1)^2 \le 12 . $$ {#eq:jhne-steiner}
You can check it on the sides. On the line $y = 0$, with $X = x - 4/3$, the boundary gives $9X^2 - 12X + 4 = (3X - 2)^2 = 0$, so the ellipse meets this side only at $x = 2$. On the line $x = 0$, with $Y = y - 1$, it gives $(4Y - 2)^2 = 0$, so $y = 3/2$. The point $(2, 3/2)$ satisfies @eq:jhne-steiner with equality. The matrix of the form has determinant $9 \cdot 16 - 6^2 = 108$, so the area is $12\pi/\sqrt{108} = 2\pi/\sqrt{3} \approx 3.6276$. That is the part $\pi/(3\sqrt{3})$ of the area $6$ of $\Delta$, as the map $T$ predicts. This ellipse is Steiner's inellipse of the triangle.

So the largest ellipse touches the triangle at three points, and in the regular position these are three unit vectors $u_1, u_2, u_3$ at the angles $2\pi/3$ apart. With $c_i = 2/3$ they give
$$ \sum_{i=1}^3 c_i u_i = 0 , \qquad \sum_{i=1}^3 c_i u_i u_i^T = I . $$
The first identity holds since the three vectors add to $0$. For the second, $\sum_i \langle x, u_i \rangle^2 = \frac{3}{2} |x|^2$ for each $x$, a sum of three cosines squared. John's theorem in Section 9.3 says that such weights on the points of contact are exactly the sign of a largest ellipsoid.

::: check chk:jhne-opening

1. Find the largest ellipse in the triangle with the corners $(0, 0)$, $(2, 0)$ and $(0, 2)$: its center and its area.
2. Why is the largest ellipse in a square a disc?
3. Check $\sum_i \langle x, u_i \rangle^2 = \frac{3}{2}$ for $x = (1, 0)$ and $u_i = (\cos \theta_i, \sin \theta_i)$ with $\theta_i = \pi/2, 7\pi/6, 11\pi/6$.
:::
