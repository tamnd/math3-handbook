---
title: A pair that cancels
---

A valley and a pass beside it can disappear together. Fill the valley with sand up to the pass, and the ground is a plain slope again. For handles this is the only way in which we remove anything in this chapter.

::: example ex:hcob-birth (Two critical points that meet)
For a real number $t$ let $u_t(x) = x^3 - 3tx$. Then $u_t'(x) = 3(x^2 - t)$.

- For $t = 1$ there is a local maximum at $x = -1$ with the value $2$ and a local minimum at $x = 1$ with the value $-2$.
- For $t = 0$ both have come together in $x = 0$. This critical point is degenerate.
- For $t = -1$ we have $u_t' \geq 3$, and there is no critical point.

Now add a square: $f_t(x, y) = x^3 - 3tx + y^2$ on $\mathbb{R}^2$. For $t = 1$ the point $(1, 0)$ has the index $0$ and $(-1, 0)$ has the index $1$. The lower row of @fig:hcob-birth shows the sets $\{ f_1 \leq c \}$. For $c = -3$ we see a region with one boundary line on the left. At $c = -2$ a disc appears, a 0-handle. At $c = 2$ a strip joins the disc to the region on the left, a 1-handle. The result looks like the set for $c = -3$. So the two handles together change nothing, and for $t = -1$ they are not there.
:::

::: figure fig:hcob-birth {fig=g9-hcob-birth width=1.0}
Upper row: the graph of $x^3 - 3tx$ for $t = 1$, $t = 0$ and $t = -1$. The two critical points meet and disappear. Lower row: the sets $x^3 - 3x + y^2 \leq c$ for $c = -3$, $c = 0$ and $c = 3$. First there is one region, then a disc comes in, then a strip joins both.
:::

Between the two critical points of $f_1$ there is exactly one line of the gradient. This is the condition for the general case. In the language of handles the line is a point in which the attaching sphere of the upper handle meets the belt sphere of the lower handle.

## The theorem

::: theorem thm:hcob-first-cancellation (First cancellation theorem) {lean="none: Mathlib has no gluing of manifolds along a boundary and no handles"}
Let $Y$ be an $n$-manifold with compact boundary, and let $N$ be a union of components of $\partial Y$. Attach a $\lambda$-handle $h$ to $Y$ along $N$, and then a $(\lambda+1)$-handle $h'$ to $Y \cup h$ along the new boundary, $0 \leq \lambda \leq n - 1$. Suppose that the attaching sphere $S$ of $h'$ meets the belt sphere $B$ of $h$ in exactly one point, and that the two spheres are transverse there. Then
$$ Y \cup h \cup h' \cong Y $$ {#eq:hcob-first}
by a diffeomorphism that is the identity outside a given neighbourhood of $N$ in $Y$.
:::

We call this a **cancellation of handles**. @fig:hcob-field shows how it looks for a gradient-like field $\xi$. There is one flow line from the lower critical point $p$ up to the higher one $p'$. Near this line we change the field such that the flow runs through and does not stop. No second line from $p$ to $p'$ exists that could form a loop with the changed part. So all lines run from the bottom to the top, and the manifold between is a product. The proof below does the same work with attaching maps. It has the advantage that all the tools are in Chapters 5 and 7.

::: figure fig:hcob-field {fig=g9-hcob-field width=1.0}
A gradient-like field near the one flow line between two critical points of the indices $0$ and $1$. (a) Before. The points $p'$ and $p$ are zeros of the field, and one line leads from $p$ to $p'$. (b) After a change inside the dashed curve. The field has no zero, and each line leaves the picture.
:::

::: proof
*Plan.* For $\lambda = 0$ this is @ex:hndl-ball-pair, since a 1-handle whose attaching sphere has one point on the sphere $\partial h$ has the other one on $N$. Let $\lambda \geq 1$, so $n \geq 2$, and let $k = n - 1 - \lambda$. We show that isotopies bring every such pair into a normal form that depends only on one embedded ball in $N$. The disc theorem moves all such balls into each other. The standard pair of @prop:hndl-standard-pair is one of them, and it changes nothing. On a first reading take Steps 1, 3 and 6 and believe that the parametrizations and frames fit.

*Coordinates.* Write the points of $D^{n-\lambda}$ as $(a, v)$ with $a \in \mathbb{R}$ and $v \in \mathbb{R}^k$. Let $\varphi$ be the attaching map of $h$, extended to an embedding of $S^{\lambda-1} \times \{ |y| < 1 + 2\beta \}$ as in @eq:hndl-edge-tube, and let $N'$ be the new boundary. After a rotation of $D^{n-\lambda}$ the common point of $S$ and $B$ is $(0, w_0)$ with $w_0 = (1, 0)$. Let
$$ c \colon \{ |x| < 1 + 2\beta \} \times S^k \to N' , \qquad c(x, w) = \begin{cases} (x, w) \in h & \text{for } |x| \leq 1 , \\ \varphi( x/|x| , |x| w ) & \text{for } |x| \geq 1 . \end{cases} $$ {#eq:hcob-new-boundary}
This is a smooth embedding. For in the chart of $N'$ at the edge $|x| = 1$ both formulas have the coordinate $|x|^2 - 1$.

*Step 1. The sphere $S$ runs straight across $h$.* Since $S$ is transverse to $B = \{ x = 0 \}$ at $(0, w_0)$, the projection to $x$ is a local diffeomorphism of $S$ there. And $S$ is compact and meets $B$ nowhere else. So for a small $\delta > 0$ the part of $S$ with $|x| < \delta$ is a graph $\{ c(x, g(x)) \}$ with $g(0) = w_0$. In a chart of $S^k$ that sends $w_0$ to $0$ we multiply $g(x)$ by $1 - r\chi(|x|)$, where $\chi$ is $1$ for $|x| \leq \delta/3$ and $0$ for $|x| \geq \delta/2$. For $0 \leq r \leq 1$ this is an isotopy of $S$, since a graph stays a graph. At its end $S$ is $\{ w = w_0 \}$ for $|x| \leq \delta/3$. Then we follow the flow of a field $\chi_1(|x|) \, x \, \partial/\partial x$ on $N'$, as in the proof of @thm:hndl-rearrangement. It keeps $w$, and it carries the points with $|x| = \delta/3$ to points with $|x| = 1 + \beta$. By @thm:tubn-isotopy-extension both isotopies move the attaching map $\psi$ of $h'$, and by @prop:hndl-isotopy the result stays the same. Now
$$ S \cap c\bigl( \{ |x| \leq 1 + \beta \} \times S^k \bigr) = c\bigl( \{ |x| \leq 1 + \beta \} \times w_0 \bigr) . $$ {#eq:hcob-straight}

*Step 2. The parametrization.* Let $\sigma \colon \mathbb{R}^\lambda \to S^\lambda$, $\sigma(x) = \frac{1}{1 + |x|^2} (2x, |x|^2 - 1)$, be the inverse of the stereographic projection. It maps $D^\lambda$ onto the lower half of the sphere. By @eq:hcob-straight there is an embedding $j$ of $\{ |x| \leq 1 + \beta \}$ into $S^\lambda$ with $\psi(j(x), 0) = c(x, w_0)$. By @thm:tubn-disc in $S^\lambda$ there is a diffeomorphism $\Theta$ of $S^\lambda$ with $\Theta \circ \sigma = j$ on this disc, and $\Theta$ is isotopic to the identity or to a reflection. Replace $\psi$ by $\psi \circ (\Theta \times \mathrm{id})$. An isotopy of $S^\lambda$ gives an isotopy of attaching maps, and a reflection extends to the brick $h'$. So the result stays the same, and now
$$ \psi(\sigma(x), 0) = c(x, w_0) \qquad \text{for } |x| \leq 1 + \beta . $$ {#eq:hcob-core-parameter}

*Step 3. A disc in $N$.* The rest of $S$ lies in $N$ and is a disc whose boundary is $\varphi(S^{\lambda-1} \times w_0)$. The radial piece between this sphere and the attaching sphere $\varphi(S^{\lambda-1} \times 0)$ makes it larger. Let $r(s)$ be a smooth function with $r' < 0$, with $r(s) = 1/s$ for $\frac{1}{1+\beta} \leq s \leq 1$ and $r(s) = 2 - s$ for $\frac32 \leq s < 3$. Put
$$ d(z) = \psi\bigl( \sigma( z/|z|^2 ), 0 \bigr) \ \text{ for } |z| \leq 1 , \qquad d(z) = \varphi\bigl( z/|z| , \, r(|z|) \, w_0 \bigr) \ \text{ for } \tfrac{1}{1 + \beta} \leq |z| < 3 . $$ {#eq:hcob-disc-map}
For $z = 0$ the first formula means the north pole. It is smooth there, since $\sigma(z/|z|^2) = \frac{1}{1 + |z|^2} (2z, 1 - |z|^2)$. Both formulas agree where both are defined, by @eq:hcob-core-parameter. So $d$ is an embedding of the open disc $|z| < 3$ in $N$, and $d(2u) = \varphi(u, 0)$ for $u \in S^{\lambda-1}$. The attaching sphere of $h$ bounds the disc $d(\{ |z| \leq 2 \})$, as in @fig:hcob-normal-form.

*Step 4. The frames.* Let $k \geq 1$. Along the sphere $w = w_0$ in $c$ the derivatives of $c$ in the directions $v_1, \dots, v_k$ of $T_{w_0}S^k$ form a frame $e$ of the normal bundle of $S$. The attaching map $\psi$ gives another frame $f$ of this bundle on all of $S$. For $|x| \leq 1 + \beta$ we have $f = e M(x)$ with $M(x) \in \mathrm{GL}_k(\mathbb{R})$. A reflection of the second factor of $h'$ makes $\det M(0) > 0$. The path $M(rx)$, $0 \leq r \leq 1$, and a path from $M(0)$ to $I$ in $\mathrm{GL}_k(\mathbb{R})$ deform $M$ to the constant $I$. With a cutoff in $|x|$ we get a homotopy of the frame $f$ that is constant for $|x| \geq 1 + \beta$. It ends with a frame that is equal to $e$ for $|x| \leq 1 + \beta/2$. By part 2 of @prop:hndl-isotopy we may assume that $\psi$ defines this frame. On the disc $d$ we now have a frame $F_1, \dots, F_k$ of the normal bundle: for $|z| \leq 1$ it is the frame of $\psi$, and for $|z| \geq 1$ it is $\partial\varphi/\partial v_i$ times a positive function of $|z|$. The two fit smoothly.

*Step 5. The ball.* Let $K = \{ (z, v) \in \mathbb{R}^\lambda \times \mathbb{R}^k : \frac{4}{25}|z|^2 + |v|^2 \leq 1 \}$, an ellipsoid of dimension $n - 1$. We look for $\theta > 0$ and an embedding $e \colon K \to N$ with
$$ e(z, 0) = d(z) , \qquad e(su, v) = \varphi\bigl( u, (2 - s, \theta v) \bigr) \ \text{ for } u \in S^{\lambda-1} , \ s \geq \tfrac32 , $$ {#eq:hcob-ball}
such that $\partial e/\partial v_i$ at $(z, 0)$ is a positive multiple of $F_i(z)$ modulo the tangent space of $d$. Let $N \subseteq \mathbb{R}^m$, with a smooth retraction $\rho$ of a neighbourhood onto $N$ (@lem:trnv-retraction). Put $E_1(z, v) = \varphi(z/|z|, (r(|z|), v))$ for $|z| \geq 1$ and $E_2(z, v) = \rho( d(z) + \sum v_i F_i(z) )$. Take $\chi_2(|z|)$ with the values $0$ for $|z| \leq 1$ and $1$ for $|z| \geq \frac32$. The map $E = \rho( \chi_2 E_1 + (1 - \chi_2) E_2 )$ satisfies $E(z, 0) = d(z)$, and its derivatives in the directions $v_i$ are as wanted. So $E$ is an embedding on $\{ |z| \leq \frac52, |v| \leq \theta \}$ for a small $\theta$, and $e(z, v) = E(z, \theta v)$ is the map that we look for.

*The normal form.* The linear map $\Lambda(a, v) = (\frac14 a, \frac\theta4 v)$ makes $\varphi$ thin:
$$ \varphi\bigl( u, \Lambda(a, v) \bigr) = e\bigl( (2 - \tfrac14 a) u , \tfrac14 v \bigr) =: \varphi_e(u, (a, v)) . $$ {#eq:hcob-thin}
There is a diffeomorphism $\alpha$ of $N$ of the form $\alpha(\varphi(u, y)) = \varphi(u, m(y))$, with $m = \Lambda$ near $|y| \leq 1$ and $m = \mathrm{id}$ for $|y| \geq 1 + \beta$. We take for $m$ the flow, after the time $1$, of the field $-\chi_3(|y|)( a \log 4, \, v \log \frac{4}{\theta} )$ with a cutoff function $\chi_3$. It maps the axis $v = 0$ to itself, by a function that depends only on $\chi_3$. Extend $\alpha$ to $Y$ with a collar of $N$, and to $h$ by the identity. Then $Y \cup_\varphi h$ becomes $Y \cup_{\varphi_e} h$. The new attaching sphere of $h'$ consists of $D^\lambda \times w_0$ and of points of the disc $e(\{ v = 0 \})$. It has the parametrization
$$ \sigma(x) \mapsto (x, w_0) , \qquad \sigma\bigl( z/|z|^2 \bigr) \mapsto e\bigl( \mu(|z|) \, z/|z| , 0 \bigr) \qquad (|x| \leq 1 , \ |z| \leq 1) , $$ {#eq:hcob-normal-core}
with a function $\mu$ from $[0, 1]$ onto $[0, \frac74]$ that depends only on $\beta$, $r$ and $\chi_3$. Its frame is $\partial/\partial v_i$ on the handle and $\partial e/\partial v_i$ on the disc, up to positive factors. We may choose $\beta$ as small as we like, so we take the same $\beta$, $r$ and $\chi_3$ for any two pairs that we compare. Then by @prop:hndl-isotopy the result depends only on $e$, up to diffeomorphism. We call it $Y_e$.

*Step 6. All balls give the same result.* We have two rules.

1. Let $\Psi$ be a diffeomorphism of $N$ that is isotopic to the identity, and let $e' = \Psi \circ e$. Extend $\Psi$ to $Y$ with a collar and to $h$ by the identity. This carries @eq:hcob-thin and @eq:hcob-normal-core for $e$ to the same formulas for $e'$. So $Y_e \cong Y_{e'}$.
2. Let $R$ be the reflection $z_1 \mapsto -z_1$ of $K$. The identity of $Y$ and the map $x \mapsto Rx$ on $h$ carry the formulas for $e \circ R$ to those for $e$, with a reflection of $S^\lambda$. The latter extends to $h'$. So $Y_{e \circ R} \cong Y_e$.

Let $N_1$ be the component of $N$ that contains $e(K)$. Choose a small neighbourhood $U$ in $Y$ of a point of $N_1$. By @prop:hndl-standard-pair there is a pair $h_0$, $h_0'$ of the same indices, attached inside $U$, with $Y \cup h_0 \cup h_0' \cong Y$. It satisfies the assumptions of the theorem. So Steps 1 to 5 give an embedding $e_0 \colon K \to N$ with $Y \cup h_0 \cup h_0' \cong Y_{e_0}$. The set $e_0(K)$ is connected and contains the attaching sphere of $h_0$, so it lies in $N_1$. The ellipsoid $K$ is a linear image of the ball $D^{n-1}$. By @thm:tubn-disc there is a diffeomorphism $\Psi$ of $N_1$, isotopic to the identity, with $\Psi \circ e = e_0$ or $\Psi \circ e \circ R = e_0$. Hence
$$ Y \cup h \cup h' \cong Y_e \cong Y_{e_0} \cong Y \cup h_0 \cup h_0' \cong Y . $$ {#eq:hcob-first-chain}
Each of these maps is the identity on $Y$ outside a neighbourhood of $N$ that we can choose as small as we like, by part 4 of @lem:hndl-side.
:::

::: figure fig:hcob-normal-form {fig=g9-hcob-normal-form width=1.0}
The normal form for $\lambda = 1$ in dimension $3$, seen in the surface $N$. (a) The two feet of the 1-handle $h$ and the arc in which the attaching circle of $h'$ runs through $N$. (b) The radial pieces make the arc longer up to the two attaching points $d(\pm 2)$. The ball $K$ around it contains everything that matters.
:::

In the last step we compare with a pair that we know. So the theorem says that there is only one such pair in each component, up to a diffeomorphism. The point of $S \cap B$ decides everything, and the framing of $h'$ has no influence.

::: example ex:hcob-solid-torus (A curve on the solid torus)
Attach a 1-handle to $D^3$. The result is the solid torus $D^2 \times S^1$, and the belt sphere of the handle is the circle $B = \partial D^2 \times 1$. For an integer $m$ let $S_m$ be the curve $z \mapsto (z^m, z)$ on the torus. It meets $B$ exactly for $z = 1$, and there its last coordinate has the speed $1$, so the crossing is transverse. By @thm:hcob-first-cancellation a 2-handle along $S_m$ gives the ball $D^3$, for each $m$. The curve $z \mapsto (z^m, z^p)$ with $p \geq 2$ and $m$ prime to $p$ meets $B$ in $p$ points, all with the same sign. Then the 2-handle gives a lens space without a ball, with $H_1 = \mathbb{Z}/p$, and nothing cancels.
:::

## The later handles

In a decomposition of $W$ there are more handles. What happens to them?

::: corollary cor:hcob-remove-pair (A pair less) {lean="none: Mathlib has no handle decompositions"}
Let $W$ have an ordered decomposition relative to $V$ with $c_\mu$ handles of index $\mu$. Suppose that the attaching sphere of a $(\lambda+1)$-handle $h_\beta$ meets the belt sphere of a $\lambda$-handle $h_\alpha$ in exactly one point, transversally. Then $W$ has an ordered decomposition relative to $V$ with $c_\lambda - 1$ handles of index $\lambda$, with $c_{\lambda+1} - 1$ handles of index $\lambda + 1$, and with $c_\mu$ handles of each other index.
:::

::: proof
Let $Y$ be $W_{(\lambda-1)}$ with all $\lambda$-handles except $h_\alpha$. All $\lambda$-handles are attached at the same time, so $W_{(\lambda)} = Y \cup h_\alpha$. All $(\lambda+1)$-handles are attached at the same time, so we may attach $h_\beta$ first. By @thm:hcob-first-cancellation there is a diffeomorphism $\Omega \colon Y \cup h_\alpha \cup h_\beta \to Y$ that is the identity near $V$. If $\psi$ is the attaching map of the next handle, then attach a handle to $Y$ by $\Omega \circ \psi$, and so on. Part 3 of @lem:hndl-side extends $\Omega$ to all later handles. So $W$ is $Y$ with the other handles of index $\lambda + 1$ and more.
:::

The sphere $S_\beta$ may meet the belt spheres of other $\lambda$-handles in any way. These handles belong to $Y$, and the theorem asks nothing about them. But the other handles of index $\lambda + 1$ may run over $h_\alpha$. After the cancellation they lie somewhere else, and their intersection numbers can change.

::: pitfall pit:hcob-number-and-point (One point is more than the number 1)
The theorem needs one point of intersection. The matrix $D_{\lambda+1}$ gives only the sum of the signs. Three points with the signs $+$, $+$, $-$ have the sum $1$ too, and the theorem does not apply. In dimension $3$ this makes a difference. Take a closed 3-manifold with the homology of $S^3$ that is not simply connected, and remove a ball. The matrix $D_2$ of its 1-handles and 2-handles has the determinant $\pm 1$. But the handles cannot all cancel, since the result would be a ball. The next section removes the additional points, and it needs room for that.
:::

::: check chk:hcob-first
1. In @fig:hcob-birth, where is the belt sphere of the 0-handle, and in which point does the attaching sphere of the 1-handle meet it?
2. A 0-handle and a 1-handle have the matrix $D_1 = (1)$ or $D_1 = (-1)$. Why does the first cancellation theorem always apply when the other end of the 1-handle lies on $V$?
3. Where does Step 1 of the proof use that $S$ and $B$ are transverse?
4. In @cor:hcob-remove-pair, why do we attach $h_\beta$ before the other $(\lambda+1)$-handles?
:::
