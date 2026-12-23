---
title: Solutions
---

## Check yourself

::: answer chk:mint-opening
1. The curves are closed, so the number of crossings is even if there are only crossings. Either somebody miscounted, or one meeting point is a point where the curves touch, or a corner of the triangle touches the circle from one side.
2. The triangles $T_i$ and the point $\mathbf{o}$ lie in the plane, and the sum of the boundaries is $P$. On the torus the last triangle does not close: after one trip along the parallel the point $\mathbf{o}$ has moved to a different lift.
3. Each crossing in the direction of growing $x$ adds one round, so it goes round three times. The number modulo $2$ is $1$, so it cannot be moved off the meridian.
:::

::: answer chk:mint-number
1. $3 \cdot 2 - 5 \cdot 1 = 1$, so the number is $1$, and the straight loops cross once.
2. The set $Z$ is closed, and $f$ meets it only for $\mathbf{u} = \mathbf{p}$, where the tangent directions are different. So $I_2(f, Z) = 1$, and by @thm:mint-boundary $f$ does not extend to the disc. The manifold $S^1 \times \mathbb{R}$ is not compact, and this does not matter.
3. The boundary of $L$ is read off from $\partial H$. If $\partial H$ were only near $g_0$ and $g_1$, the count would give the numbers of points of other maps, and the claim is about $g_0$ and $g_1$.
:::

::: answer chk:mint-degree
1. Take $y$ on the equator, with $\varphi = 0$. Near its two preimages $f$ is smooth with an invertible derivative. So $\deg_2 f \equiv 2 \equiv 0$. The map is not smooth at the poles, but we may count with $f$ itself, since it is smooth near the preimages.
2. No. A contractible space is connected by paths: the contraction moves each point to one point.
3. The number $M \cdot \{p\} = 1$ is still true. But $\{p\} \times N$ is one point and does not have a positive dimension. The inclusion of $M \times \{q\} = M$ is the identity of a sphere, and it is not homotopic to a constant map.
:::

::: answer chk:mint-self
1. No. In the disc and a little beyond it there is a curve that runs beside the circle, for example a circle a little larger, and does not meet it. So $C \cdot C = 0$, and $C$ is two-sided.
2. No. If they are transverse, the number of common points is odd by @prop:mint-bezout, since $3 \cdot 3 = 9$.
3. Take $t \mapsto [t, 1]$ for $0 \leq t \leq 4\pi$. It closes after two rounds, and it does not meet the core, since $v = 1 \neq 0$. The field $\partial/\partial v$ along the curve keeps its sign after two rounds, so the curve is two-sided. If it bounded a disc in $E_1$, it would be homotopic to a constant loop. But its projection to the core is $z \mapsto z^2$, whose class in $\pi_1(S^1) = \mathbb{Z}$ is $2$. So it is not homotopic to a constant map.
:::

::: answer chk:mint-separation
1. The map $z \mapsto z^2$ has degree $0$ modulo $2$, so $W_2 = 0$ at $\mathbf{0}$. But $\mathbf{0}$ lies in the bounded component. So $W_2 = 0$ does not say that a point is outside.
2. No. By @prop:mint-sphere the number of a loop and the torus is $0$.
3. The step "at least two". A loop that crosses $L$ once exists, but $\mathbb{R}P^2$ is not simply connected, so the loop need not be homotopic to a constant map. The step "at most two" holds.
:::

::: answer chk:mint-borsuk-ulam
1. The first does not exist by @thm:mint-odd-map. The second does: the inclusion of the equator.
2. We assume that the surface of the earth is a sphere in the sense of topology, with its antipodal map, and that temperature and air pressure are continuous functions of the place. Then the claim is part 3 of @cor:mint-common-zero for $n = 2$.
3. If the derivative of $\varphi$ is $0$ at a zero, $\varphi$ need not change its sign there. For example $\varphi$ could come down from $1$, touch $0$, go up, and then go through $0$ to $-1$. This gives two zeros.
:::

::: answer chk:mint-computing
1. The mesh is not closed, so @prop:mint-mesh does not apply. But the ray leaves in a direction near $(1, 0, 0)$. It does not go through the open top, so the answer is the same as for the closed cube. If the open face is the one on the side of growing $x$, the ray from each inside point goes through it, and the answer "outside" is wrong.
2. None. Each edge belongs to twice as many triangles as before, so the list is a closed mesh. Each ray meets an even number of triangles.
3. $\mathbf{n} = (0 \cdot 1 - 0 \cdot 0, \ 0 \cdot 2 - 1 \cdot 1, \ 0) = (0, -1, 0)$, so the sign is that of $-\varepsilon$, which is $-1$.
:::

## Exercises

::: solution exr:mint-great-circles
1. The planes $E_1 \neq E_2$ of the circles meet in a line through $\mathbf{0}$, which cuts $S^2$ in two antipodal points $\pm\mathbf{u}$. The tangent line of $C_i$ at $\mathbf{u}$ is $E_i \cap \mathbf{u}^\perp$. These two lines are different, since $E_i$ is spanned by $\mathbf{u}$ and this line. So the circles are transverse, and $C_1 \cdot C_2 = 0$. A great circle is homotopic to another one by a rotation, so $C_1 \cdot C_1 = C_1 \cdot C_2 = 0$ too.
2. The points $\mathbf{u}$ and $-\mathbf{u}$ are the same point of $\mathbb{R}P^2$. So the two lines meet once, and the number is $1$. @prop:mint-sphere speaks of $S^2$ only. In $\mathbb{R}P^2$ its proof fails, because $\mathbb{R}P^2$ without a point is a Möbius band and not contractible.
:::

::: solution exr:mint-circle-plane
Let $E$ be the plane and $F$ the plane of the circle. If $F = E$, all points are common. If $F$ and $E$ are parallel and different, there is none. Otherwise $F \cap E$ is a line in $F$, and the circle meets it in $0$, $1$ or $2$ points. The circle is transverse to $E$ at a common point exactly if its tangent line there does not lie in $E$. The tangent line lies in $F$, so this says that it is not the line $F \cap E$. So the circle and the plane are transverse exactly if they have $0$ or $2$ common points. This agrees with the example: a transverse number is even. For one common point the circle touches the plane, and a small move gives $0$ or $2$ points.
:::

::: solution exr:mint-torus-self
1. The formula of @prop:mint-torus-loops gives $2 \cdot 1 - 1 \cdot 2 = 0$. Let $f(t) = t(2, 1)$ and move it by $(0, \frac14)$. A common point of the two curves would give $r(2, 1) + (0, \frac14) \in \mathbb{Z}^2$ for some real $r$. Then $2r = k$ is an integer, and $r + \frac14 = \frac{2k + 1}{4}$ is one too. But $2k + 1$ is odd. So the moved curve does not meet $f$.
2. By the same formula the number is $2d - c$ modulo $2$. So it is $1$ exactly if $c$ is odd.
3. A loop of the class $(a, b)$ has the number $-b \equiv b$ with $(1, 0)$ and $a$ with $(0, 1)$. If both are $0$ modulo $2$, then $a$ and $b$ are even. In this case $ad - bc$ is even for all $c$ and $d$. So these are exactly the loops with $a$ and $b$ even.
:::

::: solution exr:mint-two-colours
*Rule.* Colour the point $\mathbf{y}$ red if $W_2(f, \mathbf{y}) = 1$ and blue if it is $0$. By @prop:mint-winding this is constant on each region.

*Proof.* Let $\mathbf{p}$ be a point of an arc, not a crossing. Near $\mathbf{p}$ the image of $f$ is one smooth arc $\alpha$. This holds because $f$ has only one preimage $x_0$ of $\mathbf{p}$ and $f' \neq \mathbf{0}$, and the image of the rest of the circle is a compact set that does not contain $\mathbf{p}$. Choose a small disc $D$ around $\mathbf{p}$ that $\alpha$ cuts into two parts. Choose a point $\mathbf{y}$ in one part such that the segment from $\mathbf{y}$ to $\mathbf{p}$ crosses $\alpha$ in $\mathbf{p}$, not along the tangent. For all directions $\mathbf{v}$ near that of $\mathbf{p} - \mathbf{y}$ the ray from $\mathbf{y}$ meets $\alpha \cap D$ once and transversally. By part 2 of @prop:mint-winding we can choose $\mathbf{v}$ such that the ray $R$ is transverse to $f$. Let $\mathbf{y}'$ be a point of $R \cap D$ on the other side of $\alpha$. The ray $R'$ from $\mathbf{y}'$ in the direction $\mathbf{v}$ is a part of $R$, so it is transverse to $f$, and it has exactly one crossing less. So $W_2(f, \mathbf{y}') \neq W_2(f, \mathbf{y})$. The regions of $\mathbf{y}$ and $\mathbf{y}'$ are the two regions along the arc at $\mathbf{p}$.
:::

::: solution exr:mint-lean-parity
1. Under the hypothesis a vertex has the degree $1$ exactly if its degree is odd, and Mathlib knows that the number of vertices of odd degree is even. This is the discrete form of @prop:pou-one-manifolds: a graph with degrees $1$ and $2$ consists of paths and cycles.
2. No left end point is a right end point: if $a_i = b_j$, the point lies in both intervals, so $i = j$, against $a_i < b_i$. In the same way the $a_i$ are different, and the $b_i$ too. So there are $n + n$ end points.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Order.Interval.Set.Basic

example {V : Type*} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (h : ∀ v, G.degree v = 1 ∨ G.degree v = 2) :
    Even (Finset.univ.filter fun v => G.degree v = 1).card := by
  classical
  have key : (Finset.univ.filter fun v => G.degree v = 1)
      = Finset.univ.filter fun v => Odd (G.degree v) := by
    ext v
    rcases h v with hv | hv <;> simp [hv]
  rw [key]
  exact G.even_card_odd_degree_vertices

example {n : ℕ} (a b : Fin n → ℝ) (hab : ∀ i, a i < b i)
    (hd : Pairwise fun i j => Disjoint (Set.Icc (a i) (b i)) (Set.Icc (a j) (b j))) :
    Even (Finset.univ.image a ∪ Finset.univ.image b).card := by
  have ha i : a i ∈ Set.Icc (a i) (b i) := ⟨le_refl _, (hab i).le⟩
  have hb i : b i ∈ Set.Icc (a i) (b i) := ⟨(hab i).le, le_refl _⟩
  have eq_of {i j : Fin n} {x : ℝ} (hi : x ∈ Set.Icc (a i) (b i))
      (hj : x ∈ Set.Icc (a j) (b j)) : i = j := by
    by_contra hne
    exact Set.disjoint_left.mp (hd hne) hi hj
  have inja : Function.Injective a := fun i j h => eq_of (ha i) (h ▸ ha j)
  have injb : Function.Injective b := fun i j h => eq_of (hb i) (h ▸ hb j)
  have hdis : Disjoint (Finset.univ.image a) (Finset.univ.image b) := by
    rw [Finset.disjoint_left]
    intro x hxa hxb
    obtain ⟨i, -, rfl⟩ := Finset.mem_image.mp hxa
    obtain ⟨j, -, hj⟩ := Finset.mem_image.mp hxb
    have hij : j = i := eq_of (hb j) (hj ▸ ha i)
    subst hij
    exact absurd hj (hab j).ne'
  rw [Finset.card_union_of_disjoint hdis, Finset.card_image_of_injective _ inja,
    Finset.card_image_of_injective _ injb]
  exact ⟨_, rfl⟩
```
:::

::: solution exr:mint-homotopy-point
1. By @lem:pou-stack, for $g_0$ and for $g_1$, there is an open neighbourhood $V$ of $y$ such that each $z \in V$ is a regular value of both maps, with $\# g_i^{-1}(z) = \# g_i^{-1}(y)$. By @cor:trnv-smooth-homotopy there is a smooth homotopy $G \colon X \times [0, 1] \to N$ from $g_0$ to $g_1$. By Sard's theorem there is a $z \in V$ that is a regular value of $G$. It is also a regular value of $\partial G$, which consists of $g_0$ and $g_1$. By @thm:trnv-preimage-boundary $G^{-1}(z)$ is a compact manifold of dimension $1$ whose boundary points are those of $g_0^{-1}(z)$ and $g_1^{-1}(z)$. So $\# g_0^{-1}(y) + \# g_1^{-1}(y) = \# g_0^{-1}(z) + \# g_1^{-1}(z)$ is even.
2. Let $G(\theta, t) = (4t - 2)\sin\theta$. Then $g_0 = -2\sin\theta$ and $g_1 = 2\sin\theta$ have the simple zeros $0$ and $\pi$. But $G^{-1}(0)$ is the union of the circle $t = \frac12$ and the two segments $\theta = 0$ and $\theta = \pi$. Near $(0, \frac12)$ this is a cross, which is not a manifold: without its centre, a small connected neighbourhood of the centre has four components and not two.
:::

::: solution exr:mint-core-complement
1. In $E_1$ we have $[t, v] = [t + 2\pi, -v]$. So each point outside the core is $[t, v]$ with $v > 0$: if $v < 0$, use the other name. The set $\mathbb{R} \times (0, \infty)$ is connected, and its image under the continuous map $(t, v) \mapsto [t, v]$ is the whole complement.
2. By @prop:mint-one-sided $C$ has an open neighbourhood $U$ that is diffeomorphic to $E_1$, with $C$ as the core. So $U \setminus C$ is connected by part 1. Let $D$ be a component of $N \setminus C$. The closure of $D$ meets $C$, for otherwise $D$ would be open and closed in $N$. So $D$ meets the open set $U$, and hence $U \setminus C$. Since $U \setminus C$ is connected, $U \setminus C \subset D$. This holds for each component, and different components are disjoint. So there is one component only.
:::

::: solution exr:mint-mobius-sphere
1. Let $\gamma$ be a parametrization of $C$ with period $2\pi$, and choose a metric on $S^3$. Along $C$ there are three line bundles: the tangent bundle $TC$, the normal bundle $\nu$ of $C$ in $S$, and the restriction $\lambda$ of the normal bundle of $S$ in $S^3$. Their sum is the restriction of $TS^3$. Choose an orientation of $S^3$. Let $\mathbf{n}(t)$ and $\mathbf{m}(t)$ be continuous unit vectors in $\nu$ and $\lambda$ at $\gamma(t)$. The basis $\gamma'(t), \mathbf{n}(t), \mathbf{m}(t)$ keeps its orientation. After one round $\gamma'$ comes back to itself, and $\mathbf{n}$ becomes $-\mathbf{n}$, since $C$ is one-sided. So $\mathbf{m}(t + 2\pi) = -\mathbf{m}(t)$.

By @lem:trnv-compact-tube there are $c > 0$ and a diffeomorphism $e$ from the normal vectors of $S$ shorter than $c$ onto a neighbourhood of $S$. The loop
$$ \beta(t) = e \left( \tfrac{c}{2} \cos (t/2) \, \mathbf{m}(t) \right) $$
is well defined, since both factors change the sign after one round. It meets $S$ only for $\cos(t/2) = 0$, so once in a period, at $t = \pi$. There it is transverse to $S$, since the derivative of $\cos (t/2)$ is $-\frac12$. So $I_2(\beta, S) = 1$. This contradicts @prop:mint-sphere.

2. Let
$$ F(t, \varphi) = \left( e^{it}, \ \cos\varphi \, \mathbf{e}_3 + \sin\varphi \, (\cos (t/2)\,\mathbf{e}_1 + \sin (t/2)\,\mathbf{e}_2) \right) \in S^1 \times S^2 . $$
Then $F(t, \varphi + 2\pi) = F(t, \varphi)$ and $F(t + 2\pi, -\varphi) = F(t, \varphi)$. Let $F(t, \varphi) = F(t', \varphi')$. Then $t' = t + 2\pi k$, and the second components give $\cos\varphi' = \cos\varphi$ and $(-1)^k \sin\varphi' = \sin\varphi$. So $(t', \varphi')$ comes from $(t, \varphi)$ by these two moves. With $x = \varphi/2\pi$ and $y = t/2\pi$ the moves are the maps $a$ and $b$ of @ex:covr-klein. So $F$ gives an injective map of the Klein bottle. It is an immersion: the derivative with respect to $\varphi$ is a unit vector tangent to $S^2$, and the derivative with respect to $t$ has a component in the direction of $S^1$. The Klein bottle is compact, so $F$ is an embedding. There is no contradiction to @thm:mint-separation, because $S^1 \times S^2$ is not simply connected.
:::

::: solution exr:mint-loops
1. By @prop:mint-symmetry we may exchange $f$ and $g$. So suppose that $f$ is homotopic to a constant map. Let $g$ be smooth, by a homotopy. The image of $g$ has measure zero in $N$. So $f$ is also homotopic to a constant map whose value $q$ is not in $g(S^1)$: move the constant along a path in a small connected neighbourhood. Then the images of $f$ and $g$ are disjoint, $f \times g$ does not meet the diagonal, and $I_2(f, g) = 0$.
2. Let $q(z) = z^2$, and suppose that $f$ is homotopic to $h \circ q$. Let $\Phi \colon S^1 \times S^1 \to N \times N$ be smooth, transverse to $\Delta$ and homotopic to $h \times g$. The map $Q(z, w) = (z^2, w)$ is a local diffeomorphism of $S^1 \times S^1$ in which each point has two preimages. So $\Phi \circ Q$ is transverse to $\Delta$ and has $2 \cdot \# \Phi^{-1}(\Delta)$ points over $\Delta$. It is homotopic to $(h \times g) \circ Q = (h \circ q) \times g$, and so to $f \times g$. Hence $I_2(f, g) = 0$, against the hypothesis.
:::

::: solution exr:mint-no-antipode
Suppose that $(1 - t)f(\mathbf{x}) + t\mathbf{x} = \mathbf{0}$ for some $t \in [0, 1]$. Then $(1 - t)f(\mathbf{x}) = -t\mathbf{x}$, and the lengths give $1 - t = t$. So $f(\mathbf{x}) = -\mathbf{x}$, which is excluded. Hence
$$ H(\mathbf{x}, t) = \frac{(1 - t)f(\mathbf{x}) + t\mathbf{x}}{|(1 - t)f(\mathbf{x}) + t\mathbf{x}|} $$
is a homotopy from $f$ to the identity, and $\deg_2 f = \deg_2 \operatorname{id} = 1$.

The converse is false. For $n = 1$ the map $f(z) = z^3$ has degree $1$, and $f(i) = -i$.
:::

::: solution exr:mint-antipodal
The antipodal map $\alpha$ is a diffeomorphism. So each point is a regular value with one preimage, and $\deg_2 \alpha = 1$. A constant map has degree $0$ by @lem:mint-constant, so $\alpha$ is not homotopic to a constant map.

Let $\deg_2 f = 0$. If $f(\mathbf{x}) \neq -\mathbf{x}$ for all $\mathbf{x}$, then $\deg_2 f = 1$ by @exr:mint-no-antipode, a contradiction. If $f(\mathbf{x}) \neq \mathbf{x}$ for all $\mathbf{x}$, then $\alpha \circ f$ has $\alpha(f(\mathbf{x})) \neq -\mathbf{x}$ for all $\mathbf{x}$. So $\alpha \circ f$ is homotopic to the identity, and $f = \alpha \circ \alpha \circ f$ is homotopic to $\alpha$. Then $\deg_2 f = 1$, again a contradiction.
:::

::: solution exr:mint-square-root
Let $q(z) = z^m$. We first show that $\deg_2 (q \circ s) = \deg_2 q \cdot \deg_2 s$. Let $s$ be smooth, by a homotopy, and let $y$ be a regular value of $q \circ s$. The map $q$ is a local diffeomorphism, and $q^{-1}(y)$ has $m$ points $w_1, \dots, w_m$. Each $w_j$ is a regular value of $s$, by the chain rule. So the number of points of $q \circ s$ over $y$ is $\sum_j \# s^{-1}(w_j) \equiv m \deg_2 s$.

If $q \circ s = \operatorname{id}$, then $1 = \deg_2 \operatorname{id} \equiv m \deg_2 s$. For even $m$ this is impossible. For $m = 3$ we get only $\deg_2 s = 1$, which is no contradiction. The degree modulo $2$ cannot exclude a cube root on the circle. The integer degree does this, since $1 = 3 \deg s$ has no integer solution.
:::

::: solution exr:mint-ray-torus
1. The program `examples/G9/intersection` gives the following numbers, for one choice of random points and coordinates in units of $2^{-16}$.

| mesh | triangles | $\delta$ | mesh: inside | within $\delta$ of $T$ | different answers | largest distance of these |
| --- | --- | --- | --- | --- | --- | --- |
| $12 \times 6$ | 144 | 0.3770 | 3113 | 5536 | 852 | 0.2134 |
| $24 \times 12$ | 576 | 0.0943 | 3743 | 1552 | 208 | 0.0556 |
| $48 \times 24$ | 2304 | 0.0236 | 3933 | 364 | 63 | 0.0125 |

All different answers belong to points near $T$. If both numbers of the mesh are doubled, $\delta$ is divided by $4$, and the largest distance falls by nearly the same factor.

2. Let $f(u, v) = ((2 + \cos v)\cos u, (2 + \cos v)\sin u, \sin v)$ be the parametrization by the angles, and let $f_M$ be the map that is affine on each triangle in the $(u, v)$-plane and agrees with $f$ at the corners. The rectangles have the sides $h = 2\pi/n$ and $l = 2\pi/k$. We claim that
$$ |f_M - f| \leq \delta = \tfrac18 (3h^2 + 2hl + l^2) . $$
The second derivatives satisfy $|f_{uu}| \leq 3$, $|f_{uv}| \leq 1$ and $|f_{vv}| \leq 1$. Let $\mathbf{q} = \sum \lambda_i \mathbf{q}_i$ be a point of a triangle with the corners $\mathbf{q}_i$ and $\lambda_i \geq 0$, $\sum \lambda_i = 1$. Let $\mathbf{q}_i - \mathbf{q} = (\xi_i, \eta_i)$. Taylor's formula at $\mathbf{q}$ gives $f(\mathbf{q}_i)$ up to an error of at most $\frac12 (3\xi_i^2 + 2|\xi_i\eta_i| + \eta_i^2)$. The linear terms cancel in the sum with the weights $\lambda_i$. The first coordinates of the $\mathbf{q}_i$ have two values at the distance $h$, so $\sum \lambda_i \xi_i^2 = \lambda(1 - \lambda)h^2 \leq h^2/4$ with some $\lambda$. In the same way $\sum \lambda_i\eta_i^2 \leq l^2/4$, and the inequality of Cauchy and Schwarz gives $\sum \lambda_i|\xi_i\eta_i| \leq hl/4$. This proves the claim. The program rounds the corners to units of $2^{-16}$, which adds less than $2^{-16}$ to $\delta$.

Let the distance from $\mathbf{y}$ to $T$ be more than $\delta$. Then no segment from $f(u, v)$ to $f_M(u, v)$ contains $\mathbf{y}$. So $f$ and $f_M$ are homotopic in $\mathbb{R}^3 \setminus \{\mathbf{y}\}$, and $W_2(f, \mathbf{y}) = W_2(f_M, \mathbf{y})$. The second number is the answer of the ray test, by @prop:mint-mesh. The first one is $1$ inside $T$ and $0$ outside. For outside is the unbounded component of the complement. From an inside point with $\sqrt{x^2 + y^2} = 2$, $z = 0$ the vertical ray crosses $T$ once and transversally, and the inside is connected. So the two answers agree at $\mathbf{y}$.
:::

::: solution exr:mint-diagonal-euler
*The number as a count of zeros.* The normal bundle of $\Delta$ in $M \times M$ is isomorphic to $TM$: the map $(u, w) \mapsto w - u$ from $T_pM \oplus T_pM$ onto $T_pM$ has the kernel $T_{(p,p)}\Delta$. By @lem:mint-sections $\Delta \cdot \Delta$ is the number $I_2(s, B_0)$ for each continuous vector field $s$ on $M$.

*Dimension 1.* Each component of $M$ is a circle and has a vector field without zeros. So $\Delta \cdot \Delta = 0$, and $\chi(M) = 0$.

*Isolated zeros.* Let $\dim M = 2$ and let $s$ be a continuous vector field with finitely many zeros. In a chart around a zero $p$ the field is a continuous map $s \colon D \to \mathbb{R}^2$ on a closed disc $D$, with the only zero $p$. Let $D' \subset D$ be a smaller disc around $p$, and let $m > 0$ be the minimum of $|s|$ outside the interior of $D'$. There is a smooth $g \colon D \to \mathbb{R}^2$ with $|g - s| < m$ that has $\mathbf{0}$ as a regular value: approximate $s$, and subtract a small regular value. Let $\rho$ be a continuous function that is $1$ on $D'$ and $0$ near $\partial D$. Replace $s$ in $D$ by $s + \rho(g - s)$. This has no zero outside $D'$, since $|g - s| < m \leq |s|$ there. In $D'$ it is $g$ and has only nondegenerate zeros. By part 3 of @prop:mint-winding their number is congruent to $W_2(g|_{\partial D'}, \mathbf{0}) = W_2(s|_{\partial D'}, \mathbf{0})$. This is the degree of $s/|s|$ on $\partial D'$, and also on each smaller circle around $p$. So $\Delta \cdot \Delta$ is the sum of these degrees over all zeros of $s$.

*The field.* By @thm:pou-triangulation $M$ has a smooth triangulation, with $V$ vertices, $E$ edges and $F$ triangles. Let $\sigma = b_0^2 + b_1^2 + b_2^2$ and $\dot b_i = b_i(b_i - \sigma)$. The sum of the $\dot b_i$ is $\sigma - \sigma = 0$, so this is a vector field on the triangle. On the side $b_2 = 0$ we have $\dot b_2 = 0$, so the field is tangent to the side, and it depends only on $b_0$ and $b_1$. Hence the fields of two triangles agree on their common edge, and they give a continuous vector field $s$ on $M$. At a zero all $b_i$ that are not $0$ are equal to $\sigma$. So the zeros are the vertices, the midpoints of the edges and the centres of the triangles.

*Centres.* At $b_i = \frac13$ the derivative of $\dot b_i$ is $\delta b_i (b_i - \sigma) + b_i(\delta b_i - 2 \sum_j b_j \delta b_j) = \frac13 \delta b_i$, since $\sum_j \delta b_j = 0$. This is invertible, so the degree is $1$.

*Vertices.* Near $b_0 = 1$ we have $\dot b_1 = -b_1 + \dots$ and $\dot b_2 = -b_2 + \dots$, up to terms of higher order. In a chart of $M$ around the vertex $\mathbf{0}$, each triangle at the vertex is the image of a flat triangle under a map with an injective differential. So in each triangle $s(\mathbf{x}) = -\mathbf{x} + o(|\mathbf{x}|)$. On a small circle $s$ is never a positive multiple of $\mathbf{x}$. So $s/|s|$ is homotopic to the antipodal map and has the degree $1$.

*Midpoints.* Let $b_2 = 0$ and $b_0 = b_1 = \frac12$. With $d = b_0 - b_1$ the linear part is $\dot d = \frac12 d$ and $\dot b_2 = -\frac12 b_2$. Take a chart of $M$ in which the edge is the $x$-axis and the midpoint is $\mathbf{0}$. In the upper half plane the linear part has the eigenvector $\mathbf{e}_1$ with the eigenvalue $\frac12$ and an eigenvector $\mathbf{u}$ in the open upper half plane with the eigenvalue $-\frac12$. So this linear map $L$ sends the open upper half plane onto the open lower half plane. Each direction in the lower half plane comes from exactly one direction in the upper one. In the same way the lower half plane goes onto the upper one. Both linear maps agree on the $x$-axis. So on a small circle the direction of $L$ takes each value off the $x$-axis exactly once, and it is regular there. The degree is $1$. The terms of higher order do not change it on a small circle, since $|L(\mathbf{x})| \geq c|\mathbf{x}|$ with some $c > 0$.

So $\Delta \cdot \Delta \equiv V + E + F \equiv V - E + F = \chi(M) \pmod 2$. The proof did not use an orientation, and it covers surfaces with several components.
:::

::: solution exr:mint-projective-boundary
Let $n$ be even and suppose that $W$ is a compact manifold with $\partial W = \mathbb{R}P^n$. Its dimension is $n + 1$. Let $D$ be the union of two copies $W_1$ and $W_2$ of $W$, glued along the boundary by the identity.

*$D$ is a closed manifold.* Let $\varphi$ be a chart of $W$ near a boundary point, with values in the half-space $x_1 \geq 0$. Use $\varphi$ on $W_1$ and $\varphi$ followed by $x_1 \mapsto -x_1$ on $W_2$. The two maps agree on the boundary, and together they are a homeomorphism onto an open subset of $\mathbb{R}^{n+1}$. So $D$ is a compact topological manifold without boundary.

*The Euler characteristic of $D$.* The boundary has a collar in $W$, an open neighbourhood homeomorphic to $\partial W \times [0, 1)$. To get one, use a partition of unity to make a vector field on $W$ that points inward along $\partial W$. Move along it from the points of the compact $\partial W$ for a short time. So $W_1$, $W_2$ and $W_1 \cap W_2 = \partial W$ are deformation retracts of open sets as in part 2 of @thm:exc-mayer-vietoris. The groups $H_k(W; \mathbb{Z}/2)$ are finite, because folding $D$ onto $W_1$ is a retraction, so they are summands of the finite groups $H_k(D; \mathbb{Z}/2)$. The alternating sum of the dimensions in the exact Mayer-Vietoris sequence is $0$, so
$$ \chi(D) = 2\chi(W) - \chi(\mathbb{R}P^n) . $$
Now $D$ is a closed manifold of the odd dimension $n + 1$, so $\chi(D) = 0$ by @prop:pdual-odd-euler. Hence $\chi(\mathbb{R}P^n)$ is even. But $\mathbb{R}P^n$ has one cell in each dimension $0, \dots, n$ (@prop:cell-rpn), so $\chi(\mathbb{R}P^n) = 1$ for even $n$. This is a contradiction.

*$n = 1$ and $n = 3$.* $\mathbb{R}P^1$ is a circle, the boundary of $D^2$. $\mathbb{R}P^3$ is a boundary too. It is diffeomorphic to the group $SO(3)$, and this is the set of the unit tangent vectors of $S^2$: a rotation with the columns $\mathbf{a}, \mathbf{b}, \mathbf{c}$ corresponds to the vector $\mathbf{b}$ at the point $\mathbf{a}$. So it is the boundary of the compact manifold of all tangent vectors of $S^2$ of length at most $1$.
:::

::: solution exr:mint-odd-polynomial
1. Let $q(x) = a_d x^d + \dots + a_0$ with $d$ odd and $a_d \neq 0$. Put $p(x, z) = z^d q(x/z) = a_d x^d + a_{d-1}x^{d-1}z + \dots + a_0 z^d$, a homogeneous polynomial of degree $d$ in two variables. Suppose that $q$ has no real root. Then $p$ has no zero in $\mathbb{R}P^1$: for $z \neq 0$ we have $p(x, z) = z^d q(x/z) \neq 0$, and $p(x, 0) = a_d x^d \neq 0$ for $x \neq 0$. So the condition of @prop:mint-bezout holds, since there is no common zero to check. The proposition says that the number $0$ of zeros is congruent to $d$, but $d$ is odd.

2. Let $p_i(x_1, \dots, x_n, z) = z^{d_i} q_i(x_1/z, \dots, x_n/z)$. For $z = 0$ this is the homogeneous part of the highest degree of $q_i$. By hypothesis these parts have no common zero except $\mathbf{0}$, so $p_1, \dots, p_n$ have no common zero in $\mathbb{R}P^n$ with $z = 0$. If $q_1, \dots, q_n$ had no common zero in $\mathbb{R}^n$, then $p_1, \dots, p_n$ would have none in $\mathbb{R}P^n$. By @prop:mint-bezout then $0 \equiv d_1 \cdots d_n$, but this product is odd.

3. For $n = 2$ take $q_1 = x$ and $q_2 = x + 1$. The degrees are $1$, and there is no common zero. The highest parts are both $x$, with the common zero $(0, 1)$. The two lines are parallel, and they meet at infinity.
:::

::: solution exr:mint-lusternik
1. We prove the statement for $S^n$, with $n \geq 1$: if $S^n = F_1 \cup \dots \cup F_{n+1}$ with closed sets, then some $F_i$ contains two antipodal points. If $F_i = \emptyset$, put $d_i = 1$, and otherwise let $d_i(\mathbf{x})$ be the distance from $\mathbf{x}$ to $F_i$. The functions $d_i$ are continuous, and $d_i(\mathbf{x}) = 0$ exactly if $\mathbf{x} \in F_i$, since $F_i$ is closed. The $n$ functions $d_i(\mathbf{x}) - d_i(-\mathbf{x})$, $i = 1, \dots, n$, are odd. By @cor:mint-common-zero there is an $\mathbf{x}$ with $d_i(\mathbf{x}) = d_i(-\mathbf{x})$ for $i \leq n$. If one of these numbers is $0$, then $\mathbf{x}$ and $-\mathbf{x}$ both lie in $F_i$. If none is $0$, neither $\mathbf{x}$ nor $-\mathbf{x}$ lies in $F_1 \cup \dots \cup F_n$. So both lie in $F_{n+1}$. For $n = 2$ this is the claim for three sets.

2. Take a regular tetrahedron with the centre $\mathbf{0}$ and project its four closed faces from $\mathbf{0}$ to $S^2$. The images are closed and cover $S^2$. A face lies in a plane $\mathbf{a} \cdot \mathbf{x} = c$ with $c > 0$, so its projection lies in the open half sphere $\mathbf{a} \cdot \mathbf{x} > 0$, which contains no two antipodal points.
:::

::: solution exr:mint-necklace
*Cuts through beads.* Let the necklace have $N$ beads. Bead $k$ is the interval $[k - 1, k]$, and $C_i \subset [0, N]$ is the union of the beads of the colour $i$, of length $a_i$, an even number. For $\mathbf{x} = (x_0, \dots, x_m) \in S^m$ divide $[0, N]$ from left to right into the intervals $I_0, \dots, I_m$ of the lengths $N x_0^2, \dots, N x_m^2$. The first thief gets $I_j$ if $x_j > 0$, and the second if $x_j < 0$. Let
$$ f_i(\mathbf{x}) = \sum_{j = 0}^{m} \operatorname{sign}(x_j) \, |I_j \cap C_i| , \qquad i = 1, \dots, m , $$
where $|\cdot|$ is the length and $\operatorname{sign}(0) = 0$. The ends of $I_j$ depend continuously on $\mathbf{x}$, so $|I_j \cap C_i|$ is continuous. It tends to $0$ if $x_j \to 0$, so $f_i$ is continuous too. The point $-\mathbf{x}$ gives the same intervals with the owners exchanged, so $f_i$ is odd. By @cor:mint-common-zero there is an $\mathbf{x}$ with $f_1 = \dots = f_m = 0$. So both thieves get the length $a_i/2$ of each colour, with at most $m$ cuts.

*Cuts between beads.* Consider all fair divisions with at most $m$ cuts, where a cut is a point at which the owner changes. Choose one with the least number of cuts inside beads. Suppose that this number is not $0$, and let $t$ be a cut inside a bead of the colour $i$. The first thief has the integer length $a_i/2$ of this colour. The beads of the colour $i$ without a cut inside give an integer. If $t$ were the only cut inside a bead of the colour $i$, that bead would give a length that is not an integer. So there is a second cut $t'$ inside a bead of the colour $i$, maybe the same bead.

Move $t$ to the right with speed $1$, and move $t'$ with speed $1$ in the direction for which the length of the colour $i$ of the first thief stays constant. The other colours do not change as long as both cuts stay inside their beads. Stop when one of the two cuts comes to an end of its bead, or when it meets another cut. In the first case there are fewer cuts inside beads. In the second case the interval between the two cuts has disappeared, and its neighbours have the same owner. So two cuts disappear, and again there are fewer cuts inside beads. The division is still fair. This contradicts the choice. So all cuts lie between beads.
:::
