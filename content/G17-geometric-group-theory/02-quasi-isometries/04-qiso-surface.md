---
title: Surface groups
---

The closed orientable surface $M_g$ of genus $g$ is a $4g$-gon with its sides glued in pairs (@prop:svk-surfaces). For $g = 1$ a square with angles $\frac{\pi}{2}$ works: its copies fill the plane, four at each corner. For $g \geq 2$ all $4g$ corners become one point, so $4g$ copies must meet at a corner, with angles that add up to $2\pi$. The plane has no regular octagon with angles $\frac{\pi}{4}$. The hyperbolic plane has one.

## Distances in the hyperbolic plane

Let $\mathbb{H}^2$ be the upper half-plane with the metric $\frac{dx^2 + dy^2}{y^2}$ and with $d(z, w)$, the infimum of the lengths of the piecewise smooth curves from $z$ to $w$. Let $\mathbb{D}$ be the open unit disc.

::: proposition prop:qiso-hyperbolic (Distance, disc and law of cosines)
1. Any two points of $\mathbb{H}^2$ are joined by a segment of a vertical line or of a half-circle with its centre on the real axis. This segment is the shortest curve between them. $\mathbb{H}^2$ is a proper geodesic space, and
$$ \cosh d(z, w) = 1 + \frac{|z - w|^2}{2 \operatorname{Im} z \operatorname{Im} w} . $$ {#eq:qiso-half-plane}
2. The map $z \mapsto \frac{z - i}{z + i}$ from $\mathbb{H}^2$ to $\mathbb{D}$ keeps angles and carries the distance to
$$ \cosh d(z, w) = 1 + \frac{2|z - w|^2}{(1 - |z|^2)(1 - |w|^2)} . $$ {#eq:qiso-disc}
In particular $d(0, w) = r$ exactly if $|w| = \tanh \frac{r}{2}$.
3. In a triangle with the sides $a, b, c$ and the angle $\gamma$ opposite to $c$,
$$ \cosh c = \cosh a \cosh b - \sinh a \sinh b \cos\gamma . $$ {#eq:qiso-cosine}
:::

::: proof
1. A curve $x(t) + iy(t)$ from $ia$ to $ib$ has the length $\int \frac{\sqrt{x'^2 + y'^2}}{y} dt \geq \int \frac{|y'|}{y} dt \geq |\log \frac{b}{a}|$, with equality only if it runs on the vertical line and does not turn back. Now let $z, w$ be any two points. If $\operatorname{Re} z = \operatorname{Re} w$, translate them to the imaginary axis. If not, take the half-circle through $z$ and $w$ with its centre on the real axis. Translate one of its ends to $0$. The isometry $z \mapsto \frac{z}{|z|^2}$ (@thm:ccs-hyperbolic-curvature) maps it to a vertical line, and a second translation to the imaginary axis. So the segment is the shortest curve.

The right side of @eq:qiso-half-plane does not change under translations. It does not change under $z \mapsto \frac{z}{|z|^2}$, since this map divides $|z - w|$ by $|z||w|$ and $\operatorname{Im} z$ by $|z|^2$. For $ia$ and $ib$ it is $\frac{a^2 + b^2}{2ab} = \cosh \log \frac{b}{a}$. This proves the formula. By the formula, $d$ gives the usual topology. On a ball around $z$, $|\log \frac{\operatorname{Im} w}{\operatorname{Im} z}|$ and then $|z - w|$ are bounded, so a closed ball is a closed bounded set at a positive distance from the real axis, and it is compact.

2. Let $z' = \frac{z - i}{z + i}$. Then $1 - |z'|^2 = \frac{4 \operatorname{Im} z}{|z + i|^2}$ and $z' - w' = \frac{2i(z - w)}{(z + i)(w + i)}$. Put this in the right side of @eq:qiso-disc and compare with @eq:qiso-half-plane. The map has a complex derivative that is not $0$, so it keeps angles. For $z = 0$ we get $\cosh d = \frac{1 + |w|^2}{1 - |w|^2}$, which is $\cosh r$ for $|w| = \tanh \frac{r}{2}$.

3. The isometries $z \mapsto \lambda z + t$ of $\mathbb{H}^2$ with $\lambda > 0$ move each point to $i$. So we may use $\mathbb{D}$ and put the corner with the angle $\gamma$ at $0$. The rotations around $0$ are isometries by @eq:qiso-disc, and the imaginary axis of $\mathbb{H}^2$ goes to a diameter. So the shortest curves from $0$ are the radii. The two other corners are $p$ and $s e^{i\gamma}$ with $p = \tanh \frac{a}{2}$ and $s = \tanh \frac{b}{2}$. Then @eq:qiso-disc gives
$$ \cosh c = 1 + \frac{2(p^2 + s^2 - 2ps\cos\gamma)}{(1 - p^2)(1 - s^2)} = \frac{(1 + p^2)(1 + s^2) - 4ps\cos\gamma}{(1 - p^2)(1 - s^2)} . $$
Now $\cosh a = \frac{1 + p^2}{1 - p^2}$ and $\sinh a = \frac{2p}{1 - p^2}$, and the same for $b$ and $s$.
:::

::: example ex:qiso-modular (An action that is not cocompact)
A matrix with the rows $(a, b)$ and $(c, d)$ in $SL(2, \mathbb{Z})$ acts on $\mathbb{H}^2$ by $\gamma z = \frac{az + b}{cz + d}$. By @eq:qiso-half-plane, $2\cosh d(i, \gamma i) = a^2 + b^2 + c^2 + d^2$. So only finitely many $\gamma$ move $i$ by at most a given $r$, and property 2 of @def:qiso-geometric-action holds. But $\operatorname{Im} \gamma i = \frac{1}{c^2 + d^2} \leq 1$, so the point $ie^r$ has a distance of at least $r$ from the orbit of $i$, for each $r$. Property 3 fails, and @thm:qiso-svarc-milnor says nothing. In fact $SL(2, \mathbb{Z})$ has a free subgroup of finite index, as Chapter 6 shows, and is not quasi-isometric to $\mathbb{H}^2$ (@exr:qiso-tree-plane).
:::

## The octagon and its motions

A right triangle with the legs $a, b$, the hypotenuse $c$ and the angles $\alpha, \beta$ opposite to $a, b$ satisfies $\cosh c = \cosh a \cosh b$. The law of cosines at the two other corners gives $\cos\alpha = \frac{\cosh a \sinh b}{\sinh c}$ and $\cos\beta = \frac{\cosh b \sinh a}{\sinh c}$. From $1 - \cos^2\beta$ we get $\sin\beta = \frac{\sinh b}{\sinh c}$. Hence
$$ \cosh a = \frac{\cos\alpha}{\sin\beta} , \qquad \cosh c = \cot\alpha \cot\beta . $$ {#eq:qiso-right-triangle}

Take a right triangle with two legs of length $r$. Its two acute angles are equal, and by @eq:qiso-right-triangle they are $\frac{\pi}{4g}$ if $\cosh r = \cot \frac{\pi}{4g}$. Such an $r > 0$ exists for $g \geq 2$. Put $8g$ copies of this triangle around the point $0$, each the mirror image of the next. They form a regular $4g$-gon $P$ with the angles $2 \cdot \frac{\pi}{4g} = \frac{\pi}{2g}$ (@fig:qiso-octagon).

Number the sides $0, 1, \dots, 4g - 1$ in the positive direction, and let $v_k$ be the corner between the sides $k - 1$ and $k$. The side $j(k)$ is the partner of side $k$, with $j(k) = k + 2$ if $k$ has the rest $0$ or $1$ modulo $4$, and $j(k) = k - 2$ if not. Let $t_k$ be the motion of $\mathbb{H}^2$ that keeps the orientation, maps the side $j(k)$ to the side $k$ with its ends in reverse order, and so maps $P$ to the other side of side $k$. Then $t_{j(k)} = t_k^{-1}$.

::: figure fig:qiso-octagon {fig=g17-qiso-octagon width=1.0}
The octagon $P$ for $g = 2$ in the disc. (a) One of the $16$ triangles, with the inradius $r = 1.5286$, the circumradius $R = 2.4485$ and the angles $\frac{\pi}{8}$. (b) The side pairing. The motion $t_k$ maps the side at the tail of an arrow to side $k$ at its head. Equal colours are partners.
:::

::: theorem thm:qiso-octagon (Surface groups act on the hyperbolic plane)
Let $g \geq 2$, and let $\Gamma$ be the group of isometries of $\mathbb{H}^2$ that $t_0, \dots, t_{4g-1}$ generate.

1. The polygons $\gamma P$ with $\gamma \in \Gamma$ cover $\mathbb{H}^2$, and different ones have no common interior point.
2. The defining relations of $\Gamma$ are $t_{j(k)} = t_k^{-1}$ and
$$ [t_0, t_1^{-1}] \, [t_4, t_5^{-1}] \cdots [t_{4g-4}, t_{4g-3}^{-1}] = 1 . $$ {#eq:qiso-surface-relation}
So $\Gamma \cong \pi_1(M_g)$.
3. $\Gamma$ acts freely and geometrically on $\mathbb{H}^2$, so $\pi_1(M_g)$ is quasi-isometric to $\mathbb{H}^2$.
:::

::: proof
*The relation.* We walk around the corner $v_0$. Side $k$ runs from $v_k$ to $v_{k+1}$, and $t_k$ maps $v_{j(k)+1}$ to $v_k$. So if we stand in the polygon $\gamma P$ at $\gamma v_k$ and cross its side $\gamma(\text{side } k)$, we come to $\gamma t_k P$ and stand at its corner $\gamma t_k v_{j(k)+1}$. The next side there is the one with the number $j(k) + 1$. From $k = 0$ we get the numbers $0, 3, 2, 1, 4, 7, 6, 5, 8, \dots$ and after $4g$ steps $0$ again, so all corners occur. The angles add up to $4g \cdot \frac{\pi}{2g} = 2\pi$. So $t_0 t_3 t_2 t_1 t_4 t_7 t_6 t_5 \cdots$ fixes $v_0$ and the direction of side $0$ there, and it is $1$. With $t_3 = t_1^{-1}$, $t_2 = t_0^{-1}$ and so on this is @eq:qiso-surface-relation.

*A space of polygons.* Let $\hat\Gamma$ be the abstract group with these generators and relations, and let $\rho \colon \hat\Gamma \to \Gamma$ be the projection. Glue the copies $\{h\} \times P$, $h \in \hat\Gamma$, along their sides: the point $(h, t_k x)$ is glued to $(h t_k, x)$ for each $k$ and each $x$ in side $j(k)$. Let $X$ be the quotient, with $\hat\Gamma$ acting from the left. The map $\delta \colon X \to \mathbb{H}^2$, $\delta[h, x] = \rho(h)x$, is well defined and continuous. We show that $\delta$ is a homeomorphism.

A point $[h, x]$ has one representative if $x$ is an interior point of $P$, two if $x$ lies inside a side, and $4g$ if $x$ is a corner, since the walk around the corner closes in $\hat\Gamma$. In each case no two representatives have the same second entry. For small $s$ let $U_s[h, x]$ be the set of all points $[h', x'']$ such that $d(x', x'') < s$ for a representative $(h', x')$ of $[h, x]$. The pieces that make up $U_s$ are one disc, two half-discs or $4g$ sectors with the total angle $2\pi$. They are glued along their radii as their images lie in $\mathbb{H}^2$. So $U_s$ is open, and $\delta$ maps it homeomorphically onto the open disc of radius $s$ around $\delta[h, x]$.

How small must $s$ be? By the action of $\hat\Gamma$ this depends only on $x \in P$. For each $x$ take a radius $s_x$ that works. Finitely many discs with the centres $x_i$ and the radii $\frac12 s_{x_i}$ cover the compact set $P$. Let $\epsilon$ be the least of these radii. Then each $\xi \in X$ has an open neighbourhood $V_\xi$ that $\delta$ maps homeomorphically onto the disc of radius $\epsilon$ around $\delta(\xi)$.

$X$ is a Hausdorff space. Let $\xi \neq \eta$. If $\delta(\xi) \neq \delta(\eta)$, take the preimages of disjoint discs. If $\delta(\xi) = \delta(\eta)$ and the open set $U_s(\xi) \cap U_s(\eta)$ is not empty, then it contains a point $[h, z]$ with $z$ in the interior of $P$. So $\xi = [h, x]$ and $\eta = [h, y]$ with $\rho(h)x = \rho(h)y$. So $x = y$ and $\xi = \eta$, a contradiction.

$\delta$ is a covering map. Its image is open. It is closed too: if $p$ is a limit of points of the image, then some $\delta(\eta)$ has a distance less than $\epsilon$ from $p$, so $p \in \delta(V_\eta)$. So $\delta$ is onto. Let $p \in \mathbb{H}^2$, and let $E$ be the disc of radius $\frac{\epsilon}{2}$ around $p$. For $\delta(\xi) = p$ let $V'_\xi$ be the part of $V_\xi$ over $E$. If $\delta(\eta) \in E$, then the segment from $\delta(\eta)$ to $p$ has a lift in $V_\eta$ that starts at $\eta$ and ends at a point $\xi$ over $p$. In a Hausdorff space a local homeomorphism has at most one lift of a segment with a given start. So $\eta \in V'_\xi$, for this $\xi$ and no other. The preimage of $E$ is the disjoint union of the sets $V'_\xi$.

$X$ is path-connected, since the $t_k$ generate $\hat\Gamma$, and $\mathbb{H}^2$ is simply connected. By the lifting of homotopies (@thm:covr-homotopy-lifting) two points over $p$ are equal, so $\delta$ is injective.

*Conclusion.* Let $\rho(h)$ fix a point $\delta[h', x]$. Then $[hh', x] = [h', x]$, so $hh' = h'$ and $h = 1$. So $\rho$ is an isomorphism and $\Gamma$ acts freely. Parts 1 and 2 follow, with the presentation of $\pi_1(M_g)$ in @prop:svk-surfaces for $a_i = t_{4i-4}$ and $b_i = t_{4i-3}^{-1}$. For part 3, the compact set $P$ meets each orbit. Let $B$ be a ball. The compact set $\delta^{-1}(B)$ is covered by finitely many of the open sets $U_s$, and each of them meets at most $4g$ polygons. So $B$ meets only finitely many polygons, say $\gamma P$ with $\gamma \in F$. If $p$ and $\gamma p$ are in $B$ and $p \in \gamma' P$, then $\gamma'$ and $\gamma\gamma'$ are in $F$, so there are finitely many such $\gamma$. Now use @prop:qiso-hyperbolic and @thm:qiso-svarc-milnor.
:::

The quotient $\mathbb{H}^2 / \Gamma$ is $P$ with its sides glued, so it is the surface $M_g$ with a metric of curvature $-1$. The theorem says that this group and the plane $\mathbb{H}^2$ have the same large shape. @fig:qiso-tiling shows both.

::: figure fig:qiso-tiling {fig=g17-qiso-tiling width=1.0}
(a) The octagon $P$ and all $\gamma P$ for $\gamma$ of length at most $3$ in the eight generators. (b) The centres of the octagons for length at most $2$ with an edge between two octagons that have a common side. This is a part of the Cayley graph of $\pi_1(M_2)$. All octagons of (a) are congruent in $\mathbb{H}^2$.
:::

::: example ex:qiso-octagon-numbers (Numbers for genus 2)
Here $\cosh r = \cot \frac{\pi}{8} = 1 + \sqrt2$, so $r = 1.5286$, and $\cosh R = \cot^2 \frac{\pi}{8} = 3 + 2\sqrt2$, so $R = 2.4485$. Both legs of the triangle have the length $r$, so the side of $P$ is $2r = 3.0571$. This is also the distance of the centres of two neighbours. The area is $16$ triangles times $\pi - \frac{\pi}{2} - \frac{\pi}{8} - \frac{\pi}{8} = \frac{\pi}{4}$ (@prop:ccs-hyperbolic-area), together $4\pi = 12.5664$. For genus $g$ it is $4\pi(g - 1)$.
:::

## The orbit by a program

An isometry of $\mathbb{D}$ that keeps the orientation has the form $z \mapsto \frac{Az + B}{\bar{B}z + \bar{A}}$ with $|A|^2 - |B|^2 = 1$. The product of two such maps is again a matrix product.

::: algorithm alg:qiso-octagon (Side pairings and the orbit)
1. input: the genus $g$ and a word length $n$
2. set $r = \operatorname{arcosh} \cot \frac{\pi}{4g}$. For each $k$ let $t_k$ be the turn by $\pi - \frac{2\pi j(k)}{4g}$, then the shift by $2r$ along the real axis, then the turn by $\frac{2\pi k}{4g}$
3. start with the list of the identity
4. $n$ times: multiply each new element of the list by each $t_k$ from the right, and add the products that move $0$ to a new point
5. return the list with the word lengths
:::

Step 4 compares points up to a small tolerance. This is safe, since two centres have a distance of at least $2r$. The numbers of elements of length $0, 1, 2, 3, 4$ are $1, 8, 56, 392, 2736$.

::: algorithm alg:qiso-constants (The best factor for a given error)
1. input: finitely many pairs $(a, b)$ of distances, $a = d(x, x')$ and $b = d(f(x), f(x'))$, and a number $C \geq 0$
2. set $L = 1$
3. for each pair with $a > 0$ replace $L$ by the largest of $L$, $\frac{b - C}{a}$ and $\frac{a}{b + C}$
4. return $L$
:::

```go file=examples/G17/quasiisometry/constants.go region=best

// BestL returns the least L >= 1 with a/L - c <= b <= La + c for each pair (a, b) with a > 0. It returns +Inf when
// c = 0 and two different points have the same image.
func BestL(pairs []Pair, c float64) float64 {
	l := 1.0
	for _, p := range pairs {
		if p.A > 0 {
			l = math.Max(l, math.Max((p.B-c)/p.A, p.A/(p.B+c)))
		}
	}
	return l
}
```

For the orbit of $0$ and all elements of length at most $4$, the distances $d(0, \gamma 0)$ lie between $3.0571$ and $12.2286$. The upper bound $d(0, \gamma 0) \leq 2r|\gamma|$ is an equality for some elements of each length, so no $C$ allows an $L$ below $2r = 3.0571$ for the whole group (@exr:qiso-orbit-constants).

::: check chk:qiso-surface
1. Let $\gamma = \frac{\pi}{2}$ in @eq:qiso-cosine. Compare $c$ with $a + b$ for large $a = b$.
2. For $g = 3$, in which order do we cross the sides around a corner?
3. Why is the side of the regular $4g$-gon with the angles $\frac{\pi}{2g}$ equal to twice its inradius for each $g$?
:::
