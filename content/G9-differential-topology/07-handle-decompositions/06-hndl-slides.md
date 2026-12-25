---
title: Slides
---

An isotopy of the attaching map does not change the manifold (@prop:hndl-isotopy). The attaching sphere of a handle can also move over another handle of the same index and come down on the other side. That is a slide. In matrices it adds one column to another.

## What a slide does

We use an ordered decomposition with the $\lambda$-handles $h_1, \dots, h_c$, $\lambda \geq 1$, attached at the same time to the upper boundary of $W_{(\lambda-1)}$ with the maps $\varphi_1, \dots, \varphi_c$. Fix $i$. Let $Y$ be $W_{(\lambda-1)}$ with all $\lambda$-handles except $h_i$, and let $N$ be the upper boundary of $Y$. It contains the belt spheres $B_j$ for $j \neq i$. Let $\varphi_i^r$, $0 \leq r \leq 1$, be an isotopy of attaching maps in $N$ that starts at $\varphi_i$ and ends at a map $\varphi_i'$ whose image does not meet the other handles. The *track* of the attaching sphere is
$$ F \colon [0, 1] \times S^{\lambda-1} \to N , \qquad F(r, u) = \varphi_i^r(u, 0) . $$ {#eq:hndl-track}
At both ends it does not meet the belt spheres. So the numbers $m_j = I(F, B_j)$ are defined, with the product orientation of $[0, 1] \times S^{\lambda-1}$, and homotopies that keep the ends fixed do not change them.

::: definition def:hndl-slide (Handle slide) {lean="none: Mathlib has no handle decompositions"}
Let the track cross the belt sphere $B_j$ in exactly one point, transversally, and no other belt sphere. Then we say that the handle $h_i'$ with the attaching map $\varphi_i'$ comes from $h_i$ by a **handle slide** over $h_j$. Its *sign* is $m_j = \pm 1$.
:::

@fig:hndl-slide shows the case $\lambda = 1$ in dimension $2$. The attaching sphere of $h_i$ is a pair of points, and one of them moves.

::: figure fig:hndl-slide {fig=g9-hndl-slide width=1.0}
A slide in a surface. (a) Two strips $h_i$ and $h_j$ on a disc. (b) One end of $h_i$ moves up along the edge of $h_j$. It crosses the belt sphere of $h_j$, which consists of the two points in the middle of its edges. (c) The end comes down beside the other foot of $h_j$.
:::

In general $\varphi_i'$ looks as follows. Shortly before the crossing a small disc of the sphere $S_i$ lies near the middle of a fibre $D^\lambda \times w_0$ of $h_j$, on one side of it. After the crossing we push it off the handle in the radial direction, as in the proof of @thm:hndl-rearrangement. Then it covers the sphere $S^{\lambda-1} \times w_0$, except for a small disc. So $S_i'$ is $S_i$, joined by a thin tube to a parallel copy of $S_j$.

::: proposition prop:hndl-slide (Slides are column operations) {lean="none: Mathlib has no handle decompositions"}
In the situation above let $E_{ji}$ be the matrix with the entry $1$ in the row $j$ and the column $i$ and $0$ elsewhere, and let
$$ P = I + \sum_{j \neq i} m_j E_{ji} . $$ {#eq:hndl-slide-matrix}

1. $W_{(\lambda)}$ is diffeomorphic to the manifold $W_{(\lambda)}'$ with $h_i'$ in the place of $h_i$. The diffeomorphism is the identity on $h_i \to h_i'$ and outside a neighbourhood of $N$. The later handles are attached to $W_{(\lambda)}'$ by the maps that correspond to the old ones, and the result is $W$.
2. The matrices of the new decomposition are
$$ D_\lambda' = D_\lambda P , \qquad D_{\lambda+1}' = P^{-1} D_{\lambda+1} , $$ {#eq:hndl-slide-action}
and the others do not change. So the column $i$ of $D_\lambda$ becomes column $i$ plus $\sum_j m_j \cdot$ column $j$, and for each $j \neq i$ the row $j$ of $D_{\lambda+1}$ becomes row $j$ minus $m_j \cdot$ row $i$.
3. Let $\gamma$ be an embedded arc in $N$ that starts on $S_i$, ends on $B_j$, meets $S_i$ and the belt spheres nowhere else, and is not tangent to $S_i$ and $B_j$ at its ends. Then there is a slide of $h_i$ over $h_j$ along $\gamma$. For $2 \leq \lambda \leq n - 2$ both signs are possible, and there is such an arc if $S_i$ and $B_j$ lie in one component of $N$.
:::

::: proof
*Part 1.* By @thm:tubn-isotopy-extension there is an ambient isotopy $\Psi_r$ of $N$ with $\varphi_i^r = \Psi_r \circ \varphi_i$. With a collar $\kappa$ of $N$ in $Y$ and a smooth $\chi$ that is $1$ near $0$ and $0$ for $s \geq \delta$ let
$$ \alpha(\kappa(p, s)) = \kappa(\Psi_{\chi(s)}(p), s) \ \text{ on } Y , \qquad \alpha = \mathrm{id} \colon h_i \to h_i' . $$
By @lem:hndl-side this is a diffeomorphism $\alpha \colon Y \cup h_i \to Y \cup h_i'$. If $\psi$ is the attaching map of a later handle, we attach it to $W_{(\lambda)}'$ by $\alpha \circ \psi$.

*Part 2, the matrix $D_\lambda$.* The track is a homotopy in $Y$. It defines a class $[F]$ in $H_\lambda(Y, W_{(\lambda-1)})$ after we push its ends into $W_{(\lambda-1)}$, and its boundary is $[S_i'] - [S_i]$, since $1$ is the end point and $0$ the starting point of $[0, 1]$. The group has the basis $e_j$, $j \neq i$. As in the proof of @thm:hndl-boundary-operator the coefficient at $e_j$ is the degree of $c_j \circ F$, where $c_j$ collapses everything outside of $h_j$, and this is $I(F, B_j) = m_j$. So $[F] = \sum_j m_j e_j$, and in $H_{\lambda-1}(W_{(\lambda-1)})$
$$ [S_i'] = [S_i] + \sum_{j \neq i} m_j [S_j] . $$ {#eq:hndl-slide-class}
The images of these classes in $C_{\lambda-1}$ are the columns of $D_\lambda'$ and $D_\lambda$.

*Part 2, the matrix $D_{\lambda+1}$.* We compare $\alpha$ with a map that does not move $Y$. Let $g \colon Y \cup h_i \to Y \cup h_i'$ be the identity on $Y$, and on $h_i$
$$ g(x, y) = (2x, y) \in h_i' \ \text{ for } |x| \leq \tfrac12 , \qquad g(x, y) = \varphi_i^{2 - 2|x|}\bigl( \tfrac{x}{|x|}, y \bigr) \in N \ \text{ for } |x| \geq \tfrac12 . $$ {#eq:hndl-slide-map}
Both formulas agree for $|x| = \frac12$, and for $|x| = 1$ we get $\varphi_i$. The maps $g$ and $\alpha$ are homotopic. For $a \in [0, 1]$ use $\kappa(p, s) \mapsto \kappa(\Psi_{a\chi(s)}(p), s)$ on $Y$. On $h_i$ let the inner part, with $|x| \leq \frac{1+a}{2}$, be mapped to $h_i'$ by a change of the radius, and the rest by $\varphi_i^{r}$ with $r$ from $1$ down to $a$. For $a = 0$ this is $g$ and for $a = 1$ it is $\alpha$.

So $\alpha$ and $g$ induce the same maps in homology. The map $g$ sends $W_{(\lambda-1)}$ to itself, $e_j$ to $e_j$ for $j \neq i$, and $e_i$ to the class of the new core together with the track, run backwards. So $g_* e_i = e_i' - \sum_j m_j e_j$. The matrix of $g_*$ in the two bases is $P^{-1}$. If $S_\beta$ is the attaching sphere of a $(\lambda+1)$-handle, the new one is $\alpha(S_\beta)$. Its class in $C_\lambda' = H_\lambda(W_{(\lambda)}', W_{(\lambda-1)})$ is $g_*$ of the old class. This is the claim for $D_{\lambda+1}'$.

*Part 3.* Choose a tube of $\gamma$, that is, coordinates $(t, v, w) \in \mathbb{R} \times \mathbb{R}^{\lambda-1} \times \mathbb{R}^{n-\lambda-1}$ near $\gamma$ with $|v|, |w| < 3$ and
$$ \gamma = \{ (t, 0, 0) : 0 \leq t \leq 1 \} , \qquad S_i = \{ t = 0, w = 0 \} , \qquad B_j = \{ t = 1, v = 0 \} . $$ {#eq:hndl-finger-chart}
Such a tube exists: the normal bundle of the arc is trivial, and at its ends we can prescribe the frame such that $v$ belongs to $S_i$ and $w$ to $B_j$. Let $\chi \colon [0, \infty) \to [0, 1]$ be smooth with $\chi(0) = 1$, $\chi(a) < 1$ for $a > 0$ and $\chi(a) = 0$ for $a \geq 1$. The isotopy
$$ (0, v, 0) \mapsto (\tfrac32 r \chi(|v|^2), v, 0) , \qquad 0 \leq r \leq 1 , $$ {#eq:hndl-finger}
of $S_i$ meets $B_j$ only for $v = 0$ and $r = \frac23$. The velocity there is a positive multiple of $\partial/\partial t$, and the directions $v$ are tangent to the moving sphere, so the crossing is transverse. By @thm:tubn-isotopy-extension the isotopy extends to $\varphi_i$. At the end the sphere does not meet the belt spheres. As in the proof of @thm:hndl-rearrangement we make the attaching map thin and push it off all handles $h_j$ without crossing a belt sphere. This gives $\varphi_i'$.

The sign is $+1$ exactly if $(\partial/\partial t, v)$ has the orientation of the core of $h_j$ at the end, where $v$ is a frame that is positive for $S_i$ at the start. Let $2 \leq \lambda \leq n - 2$. Then $v$ and $w$ have at least one coordinate each. If we change one direction of $v$ and one of $w$ at the end of $\gamma$, the frame stays in the same component of $\mathrm{GL}_{n-2}(\mathbb{R})$. So it can still be joined to the frame at the start, and the sign is the other one. The belt spheres have the codimension $\lambda \geq 2$ in $N$, and $S_i$ has the codimension $n - \lambda \geq 2$. The manifold $N$ has the dimension $n - 1 \geq 3$. Suppose that $S_i$ and $B_j$ lie in one component of $N$. Then there is a path from $S_i$ to $B_j$ whose ends are short embedded arcs that are not tangent to $S_i$ and $B_j$. Keep the path near its ends. As @prop:trnv-discs and the remark after its proof say, a small homotopy makes it an embedded arc $\gamma$ that meets $S_i$ and the belt spheres only at its ends.
:::

The condition on $N$ holds if the upper boundary of $W_{(\lambda-1)}$ is connected and $2 \leq \lambda \leq n - 2$. For attaching the handles removes tubes of spheres of codimension at least $2$ and glues in connected pieces $D^\lambda \times S^{n-\lambda-1}$. For $\lambda = 1$ the sign of a slide depends on which of the two ends of $h_i$ moves and in which direction it runs over $h_j$.

::: pitfall pit:hndl-slide-row (Which row changes?)
If $h_i$ slides over $h_j$, the column $i$ of $D_\lambda$ changes, but in $D_{\lambda+1}$ it is the row $j$ and not the row $i$. The plates that run over $h_i$ now run over $h_i'$ and must go back over $h_j$. The number of times that they run over $h_i$ stays the same.
:::

::: example ex:hndl-slide-klein (Two half turns)
Take a disc with two strips $h_1$, $h_2$ side by side, both with a half turn, and a lid. This surface is the Klein bottle, $\mathbb{R}P^2 \# \mathbb{R}P^2$. As in @ex:hndl-projective-plane the lid runs twice over each strip in the same direction, so
$$ D_1 = \begin{pmatrix} 0 & 0 \end{pmatrix} , \qquad D_2 = \begin{pmatrix} 2 \\ 2 \end{pmatrix} . $$
Slide $h_1$ over $h_2$ with the sign $+1$. Then row $2$ becomes row $2$ minus row $1$, and $D_2' = \begin{pmatrix} 2 \\ 0 \end{pmatrix}$. We read off $H_1 = \mathbb{Z}/2 \oplus \mathbb{Z}$. The new strip $h_1'$ runs through two half turns, its own one and the one of $h_2$, so it is a plain strip.
:::

## Matrices of a decomposition

Slides change the matrices by elementary column and row operations. A new numbering and a new orientation of a core permute and change signs. Let $2 \leq \lambda \leq n - 2$, and let the upper boundary of $W_{(\lambda-1)}$ be connected. Then with these steps we can multiply $D_\lambda$ from the right and $D_{\lambda+1}$ from the left by $P$ and $P^{-1}$ for each $P \in \mathrm{GL}_c(\mathbb{Z})$, since these matrices generate this group. So the steps of the Smith normal form are motions of handles. @sec:hndl-computing keeps a list of such steps.

One matrix operation is still missing. For $1 \leq \lambda \leq n - 2$ we can add to $D_{\lambda+1}$ a row and a column with an entry $1$ at the crossing and $0$ elsewhere. This is a pair of handles that cancel each other.

::: proposition prop:hndl-standard-pair (The standard pair) {lean="none: Mathlib has no Morse functions"}
Let $W$ be an $n$-manifold with compact boundary, let $q$ be a point of $\partial W$, $U$ a neighbourhood of $q$ in $W$, and $0 \leq \lambda \leq n - 1$. Then $W$ is diffeomorphic to $W \cup h \cup h'$, where $h$ is a $\lambda$-handle and $h'$ a $(\lambda+1)$-handle, both attached inside $U$. The attaching sphere of $h'$ meets the belt sphere of $h$ in exactly one point, transversally. The diffeomorphism is the identity outside of $U$.
:::

::: proof
Glue an outer collar. So we look at $N \times \mathbb{R}$ with $N = \partial W$ and the coordinate $t$, and at coordinates $z = (x, y) \in \mathbb{R}^\lambda \times \mathbb{R}^{n-1-\lambda}$ of $N$ near $q$. By a change of scale we may assume that these coordinates exist for all $|z| \leq R$, with a number $R$ that we choose below.

*A function without critical points.* Let $\rho$ be a smooth function of $|z|^2$ with $\rho = 1$ near $|z| \leq R/2$ and $\rho = 0$ near $|z| = R$, and let $F_0 = t + \rho \cdot (|y|^2 - |x|^2)$, continued by $t$. Since $\partial F_0/\partial t = 1$, there are no critical points.

*Two critical points.* Let $u \colon \mathbb{R} \to \mathbb{R}$ be a smooth function with $u(t) = t^3/3 - t$ for $|t| \leq 2$, with $u' > 0$ for $|t| > 1$, and $u(t) = t$ for $|t| \geq 3$. Let $c$ be the maximum of $|u(t) - t|$. Let $\chi$ be a smooth function of $\sigma = |z|^2$, with the values $1$ for small $\sigma$ and $0$ for $\sigma \geq R^2/4$, and with $|\chi'| \leq 8/R^2$. We choose $R$ with $8c/R^2 < 1$. Let
$$ F = F_0 + \chi(|z|^2) \cdot (u(t) - t) . $$ {#eq:hndl-pair-function}
Outside the support of $\chi$ we have $\partial F/\partial t = 1$. On the support $\rho = 1$, and with $b = \chi'(|z|^2) (u(t) - t)$, $|b| < 1$,
$$ \frac{\partial F}{\partial x} = 2(b - 1) \, x , \qquad \frac{\partial F}{\partial y} = 2(b + 1) \, y . $$
So a critical point has $z = 0$, and there $\partial F/\partial t = u'(t)$. The critical points are $p = (t, z) = (1, 0)$ and $p' = (-1, 0)$. Near them $F = u(t) - |x|^2 + |y|^2$. At $p$ the function $u$ has a minimum with the value $-\frac23$, so $p$ has the index $\lambda$. At $p'$ it has a maximum with the value $\frac23$, so $p'$ has the index $\lambda + 1$.

*The handles.* The function $F - t$ is bounded. Choose $L$ so large that all sets $\{ F = \pm L \}$ lie in the region where $\chi(u - t) = 0$. There they are graphs over $N$. So $W$ with the part $\{ F \leq -L \}$ of the outer collar $\{ t \geq -2L \}$, and also with the part $\{ F \leq L \}$, is diffeomorphic to $W$, by pushing along $\partial/\partial t$. The part between the two levels has the two critical points, and by @thm:hndl-morse the second manifold comes from the first one by a $\lambda$-handle $h$ and then a $(\lambda+1)$-handle $h'$. For $|z| \geq R$ we have $F = t$ and the field $\partial/\partial t$, so there both manifolds are $W$ with the same product collar. Pressing the collar back gives a diffeomorphism that is the identity outside of $U$.

*The crossing.* We need a gradient-like field. Near $z = 0$ take $\xi = (v(t), -x, y)$ with $v(t) u'(t) > 0$ for $t \neq \pm 1$ and with $v$ linear near $\pm 1$ in the coordinate in which $u$ is $\pm$ a square plus a constant. Elsewhere take the gradient of $F$ in these coordinates, and $\partial/\partial t$ outside, with a partition of unity in $t$ and $|z|^2$. All functions are symmetric under $\mathrm{O}(\lambda) \times \mathrm{O}(n - 1 - \lambda)$, so $\xi$ is tangent to $\{ x = 0 \}$ and to $\{ y = 0 \}$. The ascending disc of $p$ starts in the directions $t$ and $y$, so it lies in $\{ x = 0 \}$. The descending disc of $p'$ lies in $\{ y = 0 \}$ for the same reason. Their common points lie on the axis $z = 0$. On the axis $\xi$ goes down in $t$ between $p$ and $p'$, up for $t > 1$ and up for $t < -1$. So the ascending disc of $p$ contains the points with $t > -1$ of the axis, and the descending disc of $p'$ those with $t < 1$. On the level $F = 0$ exactly the point $t = 0$ is in both. Near this point the level has the coordinates $z$, the belt sphere is $\{ x = 0 \}$ and the attaching sphere $\{ y = 0 \}$. So they cross transversally.
:::

For $\lambda = 0$ this is @ex:hndl-ball-pair with a special 1-handle. The pair can be put in at any place of a decomposition. Let $1 \leq \lambda \leq n - 2$. Then we can choose the small ball away from all attaching maps of index at most $n - 1$. So for suitable orientations of the cores $D_{\lambda+1}$ gets a new row and a new column with the entry $1$ at their crossing and $0$ elsewhere. The neighbouring matrices get a column or a row of zeros. Such a pair can also be taken out again.

::: check chk:hndl-slides
1. In @fig:hndl-slide let $h_i$ be plain and $h_j$ have a half turn. What is $h_i'$?
2. Show that $D_\lambda' D_{\lambda+1}'= 0$ follows from @eq:hndl-slide-action.
3. Why can both signs occur for $2 \leq \lambda \leq n - 2$?
4. A closed manifold gets a new standard pair of the indices $1$ and $2$. How do the matrices $D_1$, $D_2$ and $D_3$ change?
:::
