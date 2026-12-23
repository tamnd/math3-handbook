---
title: The models
---

## Isometries and subspaces

By @prop:rmet-models-symmetric the groups $O(n+1)$, the isometries $x \mapsto Ax + b$ with $A \in O(n)$, and $O^+(n, 1)$ act on $S^n$, $\mathbb{R}^n$ and $\mathbb{H}^n$, and they take each orthonormal basis at a point to each other one. By @thm:rgeo-isometry-rigidity these are all isometries. Here $O^+(n, 1)$ is the group of the linear maps of $\mathbb{R}^{n,1}$ that keep the Lorentz product and the sheet $\mathbb{H}^n$. We write $M$ for the model space of curvature $1$, $0$ or $-1$, inside $\mathbb{R}^{n+1}$, $\mathbb{R}^n$ or $\mathbb{R}^{n,1}$.

::: proposition prop:scc-subspaces (Totally geodesic subspaces)
Let $1 \le m \le n$. The complete connected totally geodesic submanifolds of dimension $m$ of $M$ are

- the spheres $S^n \cap U$, with $U \subseteq \mathbb{R}^{n+1}$ linear of dimension $m + 1$;
- the affine subspaces of $\mathbb{R}^n$ of dimension $m$;
- the sets $\mathbb{H}^n \cap U$ that are not empty, with $U \subseteq \mathbb{R}^{n,1}$ linear of dimension $m + 1$.

Each is isometric to the model of dimension $m$. For $p \in M$ and a subspace $T \subseteq T_pM$ of dimension $m$ there is exactly one of them through $p$ with the tangent space $T$.
:::

::: proof
Let $N = M \cap U$ be a set of the list and $p \in N$. For $\mathbb{H}^n$ the subspace $U$ contains the timelike vector $p$, so the product is positive definite on $U^\perp$, and $\mathbb{R}^{n,1} = U \oplus U^\perp$. So there is a linear map $s$ (an affine map for $\mathbb{R}^n$) that is $1$ on $U$ and $-1$ on the orthogonal directions. It is an isometry of $M$, because it keeps the product and fixes $p$. Its fixed points are the points of $N$. An orthonormal basis of $U$ gives an isometry from $N$ to the model of dimension $m \ge 1$, so $N$ is connected. By @prop:rgeo-fixed-set $N$ is totally geodesic and closed, and by @prop:hori-submanifold it is complete.

Now let $N$ be any complete connected totally geodesic submanifold of dimension $m$, let $p \in N$ and $T = T_pN$. Its geodesics are geodesics of $M$, so $\exp_p$ of $N$ is the restriction of $\exp_p$ to $T$. By @thm:hori-hopf-rinow $N = \exp_p(T)$. So $N$ is determined by $p$ and $T$. The set of the list with $U = \mathbb{R}p \oplus T$, or $U = p + T$ for $\mathbb{R}^n$, has the same $p$ and $T$. So it is $N$.
:::

Dimension $0$ gives the points. For $m = 1$ we get the great circles, the straight lines and the hyperbolic lines, as in @prop:rgeo-model-geodesics. For $m = n - 1$ we call the subspaces *hyperplanes*.

## Triangles

Let $\mathrm{cs}_k$ be the derivative of $\mathrm{sn}_k$ (@eq:rmet-sn), that is, $\cos \sqrt{k}\,r$, $1$ and $\cosh \sqrt{-k}\,r$. Then $\mathrm{cs}_k^2 + k\,\mathrm{sn}_k^2 = 1$ and $\mathrm{cs}_k(r) = 1 - 2k\,\mathrm{sn}_k(\frac{r}{2})^2$. A triangle in $M_k^2$ has three vertices that are not on one geodesic line, and its sides are shortest geodesics. So for $k > 0$ each side is less than $\pi/\sqrt{k}$. The side $a$ is opposite to the angle $\alpha$, and so on.

::: proposition prop:scc-cosine (Two laws of cosines)
For each triangle in $M_k^2$ and each $k \in \mathbb{R}$
$$ \mathrm{sn}_k\big(\tfrac{c}{2}\big)^2 = \mathrm{sn}_k\big(\tfrac{a - b}{2}\big)^2 + \mathrm{sn}_k(a)\,\mathrm{sn}_k(b) \sin^2 \tfrac{\gamma}{2} , $$ {#eq:scc-side-law}
$$ \cos \gamma = -\cos\alpha \cos\beta + \sin\alpha \sin\beta \ \mathrm{cs}_k(c) . $$ {#eq:scc-angle-law}
For $k \ne 0$ the first law is equivalent to $\mathrm{cs}_k(c) = \mathrm{cs}_k(a)\,\mathrm{cs}_k(b) + k\,\mathrm{sn}_k(a)\,\mathrm{sn}_k(b)\cos\gamma$.
:::

::: proof
The equivalence comes from $\mathrm{cs}_k(a - b) = \mathrm{cs}_k(a)\,\mathrm{cs}_k(b) + k\,\mathrm{sn}_k(a)\,\mathrm{sn}_k(b)$, $\mathrm{cs}_k(r) = 1 - 2k\,\mathrm{sn}_k(\frac{r}{2})^2$ and $\cos\gamma = 1 - 2\sin^2\frac{\gamma}{2}$.

*First law.* For $k = 0$ it is $c^2 = (a - b)^2 + 4ab\sin^2\frac{\gamma}{2} = a^2 + b^2 - 2ab\cos\gamma$, divided by $4$. For $k = 1$ let $p$ be the vertex with the angle $\gamma$, and let $u$, $v$ be the directions of the sides there. By @eq:rgeo-models the other vertices are $\cos a\,p + \sin a\,u$ and $\cos b\,p + \sin b\,v$. Their product is $\cos c = \cos a\cos b + \sin a\sin b\cos\gamma$. For $k = -1$ the hyperboloid gives the law in the same way (@exr:scc-hyperboloid). For other $k$ multiply the metric by $1/|k|$. The lengths are divided by $\sqrt{|k|}$, the angles stay, and each term of @eq:scc-side-law is divided by $|k|$.

*Second law.* For $k = 0$ it says $\cos\gamma = -\cos(\alpha + \beta)$, which is true since $\alpha + \beta + \gamma = \pi$. Let $k \ne 0$, and write $A$, $B$, $C$ for $\mathrm{cs}_k$ of $a$, $b$, $c$ and $s_a$, $s_b$, $s_c$ for $\mathrm{sn}_k$. By the first law
$$ \cos\alpha = \frac{A - BC}{k\,s_b s_c} , \qquad \cos\beta = \frac{B - AC}{k\,s_a s_c} , \qquad \cos\gamma = \frac{C - AB}{k\,s_a s_b} . $$
Since $k\,s_a^2 = 1 - A^2$, we get $k^2 s_a^2 s_b^2 \sin^2\gamma = (1 - A^2)(1 - B^2) - (C - AB)^2 = \Delta$ with $\Delta = 1 - A^2 - B^2 - C^2 + 2ABC$, which is symmetric in the three letters. Sines of angles of a triangle are positive, so $\sin\alpha\sin\beta = \Delta / (k^2 s_a s_b s_c^2)$. An expansion of both sides shows $\Delta C - (A - BC)(B - AC) = (1 - C^2)(C - AB)$. So
$$ \sin\alpha\sin\beta\,C - \cos\alpha\cos\beta = \frac{(1 - C^2)(C - AB)}{k^2 s_a s_b s_c^2} = \frac{C - AB}{k\,s_a s_b} = \cos\gamma . $$
:::

In a program the first law with $a - b$ keeps its digits for small triangles too, as in @eq:chad-half. In the plane the second law says only that the angles have the sum $\pi$. The first law is also @eq:rtop-half. The proof above makes this chapter independent of Chapter 9. For $k \ne 0$ the three angles determine the sides, so there are no similar triangles.

By @thm:lgb-angle-sum the angles of a triangle have the sum $\pi + k \cdot \text{area}$ (@fig:scc-models).

::: figure fig:scc-models {fig=g8-scc-models width=1.0}
Three equilateral triangles of area $1$, in $S^2$, $\mathbb{R}^2$ and $\mathbb{H}^2$. Each is drawn in the projection from its centre in which angles at the centre are true and distances from the centre are true. The angles are $79.1°$, $60°$ and $40.9°$. The angle sum minus $\pi$ is $1$, $0$ and $-1$: it is $k$ times the area.
:::

::: example ex:scc-regular (Regular polygons)
Let a regular polygon with $N$ sides in $M_k^2$, $k \ne 0$, have the angle $\theta$, the circumradius $R$, the inradius $r$ and the side $s$. The centre, a vertex and the midpoint of a side form a triangle with the angles $\frac{\pi}{N}$, $\frac{\theta}{2}$ and $\frac{\pi}{2}$. Three times @eq:scc-angle-law:
$$ \mathrm{cs}_k(R) = \cot\frac{\pi}{N}\cot\frac{\theta}{2} , \qquad \mathrm{cs}_k(r) = \frac{\cos\frac{\theta}{2}}{\sin\frac{\pi}{N}} , \qquad \mathrm{cs}_k\big(\tfrac{s}{2}\big) = \frac{\cos\frac{\pi}{N}}{\sin\frac{\theta}{2}} . $$ {#eq:scc-regular}
Let $k = -1$ and $0 < \theta < \pi - \frac{2\pi}{N}$. Then $\cot\frac{\pi}{N}\cot\frac{\theta}{2} > 1$, so there is an $R$ with this value of $\cosh R$. Take $N$ points at the distance $R$ from a point, in directions with equal steps. They form a regular polygon, and by the same formula its angle is $\theta$. For $N = 8$ and $\theta = \frac{\pi}{4}$ we get $\cosh R = (1 + \sqrt{2})^2$, so $R = 2.44845$. Also $\cosh r = \cosh\frac{s}{2} = 1 + \sqrt{2}$, so $s = 2r = 3.05714$. By @thm:lgb-angle-sum the area is $6\pi - 8 \cdot \frac{\pi}{4} = 4\pi$.
:::

::: check chk:scc-models
1. How many hyperplanes of $\mathbb{H}^3$ contain a given hyperbolic line?
2. Put $\gamma = \frac{\pi}{2}$ in the first law for $k = 1$. Which formula do you get?
3. An equilateral triangle in $\mathbb{H}^2$ has the angles $\frac{\pi}{4}$. Find $\cosh$ of its side.
:::
