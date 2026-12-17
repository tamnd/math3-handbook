---
title: Vector fields and the Poincaré-Hopf theorem
---

At each moment the wind on the Earth has a direction and a speed at each place. Is there always a place with no wind? The answer is yes, and the reason is the number $\chi(S^2) = 2$. On a torus-shaped planet the wind could blow everywhere at once. This section explains why. The tool is the index of a zero of a vector field, a whole number that counts how the field turns around the zero, and the theorem says that these numbers add up to $\chi(S)$.

## Zeros in the plane

Look first at four fields in the plane, drawn in @fig:ggb-indices. Go once around the origin counterclockwise on the circle $(r\cos t, r\sin t)$, and watch the direction of the field.

1. The field $(x, y)$ points away from the origin. On the circle it is $r(\cos t, \sin t)$, and it turns once counterclockwise.
2. The field $(-y, x)$ circles the origin. On the circle it is $r(-\sin t, \cos t) = r(\cos(t + \frac{\pi}{2}), \sin(t + \frac{\pi}{2}))$, and it also turns once counterclockwise.
3. The field $(x, -y)$ is a saddle. On the circle it is $r(\cos t, -\sin t) = r(\cos(-t), \sin(-t))$, and it turns once clockwise.
4. The field $(x^2 - y^2, \ 2xy)$ is the square $z^2$ of $z = x + iy$. On the circle it is $r^2(\cos 2t, \sin 2t)$, and it turns twice counterclockwise.

The number of turns is the [[winding-number|winding number]] of the closed curve that the field traces, around $\mathbf{0}$ (@def:winding-number). For the curve $(\cos nt, \sin nt)$ with $0 \le t \le 2\pi$, @eq:li-winding gives $\frac{1}{2\pi}\int_0^{2\pi} n\,dt = n$. So the four zeros have the indices $1$, $1$, $-1$ and $2$.

::: figure fig:ggb-indices {fig=g3-ggb-indices width=1.0}
Four vector fields in the plane with a zero at the origin: $(x, y)$, $(-y, x)$, $(x, -y)$ and $(x^2 - y^2, 2xy)$. On the dashed circle a few arrows of the field are drawn darker. As the point goes once around the circle counterclockwise, the field turns $1$, $1$, $-1$ and $2$ times. These are the indices of the zeros.
:::

## The index on a surface

A [[vector-field|vector field]] on the oriented surface $S$ is a smooth map $\mathbf{w}$ from $S$ to $\mathbb{R}^3$ with $\mathbf{w}(\mathbf{p}) \in T_{\mathbf{p}}S$ for each $\mathbf{p}$. Smooth means that $\mathbf{w} \circ \mathbf{x}$ is smooth for each chart $\mathbf{x}$. A zero $\mathbf{p}$ of $\mathbf{w}$ is isolated if some neighbourhood of $\mathbf{p}$ contains no other zero.

On a surface there is no fixed direction against which to count turns, so we use the frame $\mathbf{e}_1$, $\mathbf{e}_2$ of a positive chart (@eq:lgb-frame). Let $\mathbf{x} \colon U \to S$ be a positive chart. The field gives the smooth map
$$ \mathbf{c}(u, v) = \big( \mathbf{w} \cdot \mathbf{e}_1, \ \mathbf{w} \cdot \mathbf{e}_2 \big) \quad \text{at } \mathbf{x}(u, v) , $$ {#eq:ggb-components}
from $U$ to $\mathbb{R}^2$, which is $\mathbf{0}$ exactly at the zeros of $\mathbf{w}$.

::: definition def:ggb-index (Index of a zero)
Let $\mathbf{p}$ be an isolated zero of a vector field $\mathbf{w}$ on an oriented surface, let $\mathbf{x} \colon U \to S$ be a positive chart with $\mathbf{x}(\mathbf{q}) = \mathbf{p}$, and let $r > 0$ be so small that the closed disc of radius $r$ around $\mathbf{q}$ lies in $U$ and contains no other zero. Let $\boldsymbol{\beta}_r(t) = \mathbf{q} + r(\cos t, \sin t)$ for $0 \le t \le 2\pi$. The **index** of $\mathbf{w}$ at $\mathbf{p}$ is the winding number
$$ I_{\mathbf{p}}(\mathbf{w}) = w(\mathbf{c} \circ \boldsymbol{\beta}_r, \mathbf{0}) . $$ {#eq:ggb-index}
:::

It is an integer by @thm:winding-integer. It counts the turns of $\mathbf{w}$ against the frame as we go once around $\mathbf{p}$ counterclockwise. At a point $\mathbf{p}$ with $\mathbf{w}(\mathbf{p}) \ne \mathbf{0}$ the same number is $0$, since for small $r$ the curve $\mathbf{c} \circ \boldsymbol{\beta}_r$ stays near $\mathbf{c}(\mathbf{q}) \ne \mathbf{0}$, in an open half plane without $\mathbf{0}$ (@prop:li-winding-rules). The definition uses a chart, a frame and a radius. The next results show that the index does not depend on them.

Write $\mathbf{c} = (c_1, c_2)$. Where $\mathbf{c} \ne \mathbf{0}$, put
$$ P = \frac{c_1 \, \partial_u c_2 - c_2 \, \partial_u c_1}{c_1^2 + c_2^2} , \qquad Q = \frac{c_1 \, \partial_v c_2 - c_2 \, \partial_v c_1}{c_1^2 + c_2^2} . $$
By the chain rule, the line integral of $P\,du + Q\,dv$ along a closed curve $\boldsymbol{\beta}$ in $U$ is the line integral of the form in @eq:li-winding along $\mathbf{c} \circ \boldsymbol{\beta}$, so it is $2\pi\,w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0})$. Near each point with $\mathbf{c} \ne \mathbf{0}$ the map $\mathbf{c}/\lVert \mathbf{c} \rVert$ has a smooth angle function $\psi$, and $P = \psi_u$, $Q = \psi_v$. So $Q_u - P_v = \psi_{vu} - \psi_{uv} = 0$.

::: lemma lem:ggb-index-region (Zeros inside a simple region)
Let $\mathbf{x} \colon U \to S$ be a positive chart, and let $R = \mathbf{x}(D)$ be a simple region in this chart, with the positively oriented boundary $\boldsymbol{\alpha} = \mathbf{x} \circ \boldsymbol{\beta}$. Let $\mathbf{w}$ be a vector field with no zero on $\boldsymbol{\alpha}$ and finitely many zeros $\mathbf{p}_1, \dots, \mathbf{p}_k$ in $R$, with $\mathbf{p}_j = \mathbf{x}(\mathbf{q}_j)$. Let $\mathbf{u} = \mathbf{w}/\lVert \mathbf{w} \rVert$ along $\boldsymbol{\alpha}$, with the arc length $s$. Then:

1. $w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0}) = \sum_{j=1}^{k} w(\mathbf{c} \circ \boldsymbol{\beta}_j, \mathbf{0})$, where $\boldsymbol{\beta}_j$ is a circle around $\mathbf{q}_j$, run counterclockwise, whose closed disc lies inside $\boldsymbol{\beta}$ and contains no other zero;
2. $2\pi\,w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0}) = \displaystyle\oint_{\boldsymbol{\alpha}} \Big[ \frac{D\mathbf{u}}{ds} \Big] ds + \iint_R K\,dA$.
:::

::: proof
1. Shrink the circles until their closed discs do not meet. Let $D'$ be $D$ without the insides of the circles. The functions $P$ and $Q$ are of class $C^1$ on an open set that contains $D'$, namely $U$ without the zeros. Green's theorem (@thm:green-general) gives
$$ \oint_{\boldsymbol{\beta}} P\,du + Q\,dv - \sum_{j=1}^{k} \oint_{\boldsymbol{\beta}_j} P\,du + Q\,dv = \iint_{D'} (Q_u - P_v)\,du\,dv = 0 , $$
since the circles are run clockwise in $\partial D'$. Divide by $2\pi$. For the circles we chose first, which may be larger, apply the same argument to the region between the larger and the smaller circle. Each circle gives the same winding number.
2. Let $\psi$ be an angle of $\mathbf{u}$ against $\mathbf{e}_1$ along the whole closed curve $\boldsymbol{\alpha}$. It is continuous at the vertices too, since $\mathbf{u}$ is a field on $S$, not the tangent of the curve. Its total change is $2\pi\,w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0})$. By @eq:lgb-frame-derivative, on each side $[D\mathbf{u}/ds] = \psi' + a\,u' + b\,v'$. Add the integrals over the sides. The terms $\psi'$ give $2\pi\,w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0})$. The functions $a$ and $b$ are smooth on $U$, which contains $D$, so Green's theorem and @eq:lgb-frame-curvature give
$$ \oint_{\boldsymbol{\beta}} a\,du + b\,dv = \iint_D (b_u - a_v)\,du\,dv = -\iint_R K\,dA , $$
as in the proof of @thm:lgb-gauss-bonnet. So $\oint [D\mathbf{u}/ds]\,ds = 2\pi\,w(\mathbf{c} \circ \boldsymbol{\beta}, \mathbf{0}) - \iint_R K\,dA$.
:::

::: proposition prop:ggb-index-independent (The index is well defined)
The index $I_{\mathbf{p}}(\mathbf{w})$ does not depend on the radius $r$ or on the positive chart $\mathbf{x}$.
:::

::: proof
The radius: item 1 of @lem:ggb-index-region, with $D$ the disc of the larger radius and $k = 1$, says that the two circles give the same winding number.

The chart: let $\mathbf{x}$ and $\mathbf{y}$ be positive charts with $\mathbf{x}(\mathbf{q}) = \mathbf{y}(\mathbf{q}') = \mathbf{p}$. Choose $r$ so small that $R = \mathbf{y}(\bar{B})$, for the closed disc $\bar{B}$ of radius $r$ around $\mathbf{q}'$, lies in the image of $\mathbf{x}$ and contains no zero other than $\mathbf{p}$. The map $\mathbf{x}^{-1} \circ \mathbf{y}$ is a diffeomorphism. It maps the circle onto a simple closed curve $\boldsymbol{\beta}$, and it maps the open disc onto a connected open set whose boundary is $\boldsymbol{\beta}$, which is the inside of $\boldsymbol{\beta}$ (@thm:jordan-curve). So $R$ is a simple region in both charts. Its positively oriented boundary $\boldsymbol{\alpha}$ is the same for both charts, since it is the curve with $\mathbf{N} \times \boldsymbol{\alpha}'$ pointing into $R$ (@sec:ggb-triangulations). For the chart $\mathbf{x}$, item 1 of @lem:ggb-index-region says that the winding number along $\boldsymbol{\beta}$ is the index computed in $\mathbf{x}$, and item 2 says that $2\pi$ times it is
$$ \oint_{\boldsymbol{\alpha}} \Big[ \frac{D\mathbf{u}}{ds} \Big] ds + \iint_R K\,dA . $$
For the chart $\mathbf{y}$ and the circle, item 2 gives $2\pi$ times the index computed in $\mathbf{y}$ as the same expression. This expression does not mention a chart. So the two indices agree.
:::

## The theorem

The sum of the indices of a field does not depend on the field. This is the **Poincaré-Hopf theorem**.

::: theorem thm:ggb-poincare-hopf (The Poincaré-Hopf theorem)
Let $S$ be a compact oriented surface, and let $\mathbf{w}$ be a vector field on $S$ whose zeros are isolated. Then $\mathbf{w}$ has finitely many zeros $\mathbf{p}_1, \dots, \mathbf{p}_k$, and
$$ \sum_{j=1}^{k} I_{\mathbf{p}_j}(\mathbf{w}) = \chi(S) . $$ {#eq:ggb-poincare-hopf}
:::

::: proof
If there were infinitely many zeros, they would have a limit point in the compact set $S$. This point is a zero, since $\mathbf{w}$ is continuous, and it is not isolated. So there are finitely many zeros.

By @thm:ggb-triangulations-exist there is a triangulation $T_1, \dots, T_F$ of $S$ in which each zero lies inside a triangle, not on an edge. Each triangle is a simple region in a positive chart, and $\mathbf{w}$ has no zero on its boundary. By @lem:ggb-index-region and @prop:ggb-index-independent,
$$ 2\pi \sum_{\mathbf{p}_j \in T_i} I_{\mathbf{p}_j}(\mathbf{w}) = \oint_{\partial T_i} \Big[ \frac{D\mathbf{u}}{ds} \Big] ds + \iint_{T_i} K\,dA $$
for each $i$, with $\mathbf{u} = \mathbf{w}/\lVert \mathbf{w} \rVert$. Add these $F$ equations. Each zero lies in exactly one triangle, so the left sides add up to $2\pi$ times the sum of all indices. Each edge lies in two triangles, which run through it in opposite directions. If $\tilde{\boldsymbol{\alpha}}(s) = \boldsymbol{\alpha}(\ell - s)$ and $\tilde{\mathbf{u}}(s) = \mathbf{u}(\ell - s)$, then $\tilde{\mathbf{u}}' = -\mathbf{u}'$ and @eq:lgb-algebraic gives $[D\tilde{\mathbf{u}}/ds] = -[D\mathbf{u}/ds]$. So the line integrals cancel in pairs. The integrals of $K$ add up to $\iint_S K\,dA$, which is $2\pi\chi(S)$ by @thm:ggb-gauss-bonnet.
:::

The proof shows how the two sides of the Gauss-Bonnet theorem meet. A vector field with no zeros on a triangle turns against the frame as the curvature inside dictates. The zeros are the places where the field is forced to make up the difference. For the plane the frame is constant, $K = 0$, and item 1 of @lem:ggb-index-region is the familiar rule that the winding number along a large curve is the sum of the indices inside.

The next theorem is called the **hairy ball theorem**: you cannot comb the hair on a ball flat without a crown, a point where the hair stands up.

::: theorem thm:ggb-hairy-ball (The hairy ball theorem)
Let $S$ be a compact oriented surface with $\chi(S) \ne 0$, for example a surface diffeomorphic to the sphere. Then every vector field on $S$ has a zero.
:::

::: proof
If $\mathbf{w}$ had no zero, its zeros would be isolated, since there are none, and @eq:ggb-poincare-hopf would read $0 = \chi(S)$.
:::

So there is always a place on the Earth with no wind, and a ball covered with hair that is combed flat has a whorl somewhere. On a compact surface of genus $g \ge 2$ we have $\chi(S) < 0$. Every field on it has zeros too, and if they are isolated, at least one of them has a negative index.

## Examples

::: example ex:ggb-sphere-field (A field on the sphere with one zero)
Let $\mathbf{x}(u, v) = (2u, \ 2v, \ 1 - u^2 - v^2)/(1 + u^2 + v^2)$ be the stereographic chart of the unit sphere from the south pole, with $\mathbf{x}(0, 0) = \mathbf{n} = (0, 0, 1)$, and let $\mathbf{y}(s, t) = (2s, \ 2t, \ s^2 + t^2 - 1)/(1 + s^2 + t^2)$ be the chart from the north pole $\mathbf{n}$. Then $\mathbf{y}(s, t) = \mathbf{x}(u, v)$ when $(u, v) = (s, t)/(s^2 + t^2)$. Let $\mathbf{w} = \mathbf{y}_s$ on $S^2 \setminus \{\mathbf{n}\}$ and $\mathbf{w}(\mathbf{n}) = \mathbf{0}$. This field has no zero other than $\mathbf{n}$, and @fig:ggb-sphere-field shows it.

By the chain rule $\mathbf{y}_s = \mathbf{x}_u \, \partial_s u + \mathbf{x}_v \, \partial_s v$, and with $\rho^2 = s^2 + t^2$ we get $\partial_s u = (t^2 - s^2)/\rho^4$ and $\partial_s v = -2st/\rho^4$. In the variables $u$, $v$, with $s = u/(u^2 + v^2)$ and $t = v/(u^2 + v^2)$, these are $v^2 - u^2$ and $-2uv$. So in the chart $\mathbf{x}$,
$$ \mathbf{w} = (v^2 - u^2)\,\mathbf{x}_u - 2uv\,\mathbf{x}_v , $$
which is smooth near $(0, 0)$, also at $\mathbf{n}$. The chart $\mathbf{x}$ is positive for the outward normal and isothermal, with $\lVert \mathbf{x}_u \rVert = \lVert \mathbf{x}_v \rVert = \lambda = 2/(1 + u^2 + v^2)$ and $\mathbf{x}_u \cdot \mathbf{x}_v = 0$ (@prop:lgb-hemisphere). So $\mathbf{e}_1 = \mathbf{x}_u/\lambda$, $\mathbf{e}_2 = \mathbf{x}_v/\lambda$, and
$$ \mathbf{c} = -\lambda\,(u^2 - v^2, \ 2uv) . $$
On the circle $(r\cos\tau, r\sin\tau)$ this is $-\lambda r^2(\cos 2\tau, \sin 2\tau) = \lambda r^2(\cos(2\tau + \pi), \sin(2\tau + \pi))$, which turns twice. So $I_{\mathbf{n}}(\mathbf{w}) = 2 = \chi(S^2)$, as @thm:ggb-poincare-hopf says.
:::

::: figure fig:ggb-sphere-field {fig=g3-ggb-sphere-field width=0.9}
The field $\mathbf{w}$ of @ex:ggb-sphere-field on the unit sphere. Its flow lines are circles through the north pole $\mathbf{n}$, all tangent there to one direction. The only zero is at $\mathbf{n}$, with the index $2$. Left: the sphere seen from the side. Right: the field near $\mathbf{n}$ in the chart $\mathbf{x}$, where it is $-(u^2 - v^2, 2uv)$ times a positive factor.
:::

::: example ex:ggb-torus-field (Fields on the torus without zeros)
On the torus of revolution $\mathbf{x}(u, v) = ((a + r\cos v)\cos u, \ (a + r\cos v)\sin u, \ r\sin v)$ the field $\mathbf{w} = \mathbf{x}_u$ is tangent to the parallels, and $\lVert \mathbf{x}_u \rVert = a + r\cos v > 0$. So it has no zeros, as @fig:ggb-torus-field shows. The field $\mathbf{x}_v$ along the meridians, with $\lVert \mathbf{x}_v \rVert = r$, has none either. This agrees with $\chi = 0$: the sum over no zeros is $0$.
:::

::: figure fig:ggb-torus-field {fig=g3-ggb-torus-field width=0.9}
Two fields on the torus of revolution without zeros: the field $\mathbf{x}_u$ along the parallels (left) and the field $\mathbf{x}_v$ along the meridians (right).
:::

::: example ex:ggb-height-gradient (The gradient of the height on the sphere)
On the unit sphere let $\mathbf{w}$ be the part of $\mathbf{e}_3 = (0, 0, 1)$ tangent to $S^2$, that is $\mathbf{w}(\mathbf{p}) = \mathbf{e}_3 - p_3\,\mathbf{p}$. It points up the sphere, toward the north pole, and its zeros are the two poles. In the chart $\mathbf{x}$ of @ex:ggb-sphere-field, the height is $z = (1 - u^2 - v^2)/(1 + u^2 + v^2)$, and $\mathbf{w} \cdot \mathbf{x}_u = \mathbf{e}_3 \cdot \mathbf{x}_u = z_u = -4u/(1 + u^2 + v^2)^2$, and in the same way for $v$. So $\mathbf{c}$ is a negative multiple of $(u, v)$, which turns once on a circle: the index at the north pole is $1$. At the south pole the field points away from the pole in every direction, and the same computation in the chart $\mathbf{y}$ with $s$ and $t$ exchanged, which makes it positive, gives $1$ again. The sum is $2 = \chi(S^2)$.
:::

::: pitfall pit:ggb-index-sink
The index tells how the field turns, not whether it points in or out. The source $(x, y)$ and the sink $(-x, -y)$ both have the index $1$: on the circle the sink is $r(\cos(t + \pi), \sin(t + \pi))$, which also turns once counterclockwise. The index $-1$ belongs to the saddle. In @ex:ggb-height-gradient the field points into the north pole and out of the south pole, and both indices are $1$.
:::

::: check chk:ggb-poincare-hopf
1. Find the index at $\mathbf{0}$ of the plane fields $(y, x)$ and $(-y, -x)$.
2. A field on a surface of genus $2$ has only zeros of index $-1$. How many are there?
3. Why does @thm:ggb-hairy-ball not apply to the torus?
:::
