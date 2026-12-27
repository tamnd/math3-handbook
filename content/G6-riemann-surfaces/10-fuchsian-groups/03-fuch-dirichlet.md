---
title: Dirichlet domains
---

A tile of a Fuchsian group can be built from distances only. Take a point $p$ and all its images, and give to each image the points of $H$ that are nearest to it.

## The domain of a point

Let $\Gamma$ be a Fuchsian group. We call a closed set $F \subset H$ a *fundamental domain* of $\Gamma$ if the sets $gF$ with $g \in \Gamma$ cover $H$ and their interiors are pairwise disjoint.

::: definition def:fuch-dirichlet-domain (Dirichlet domain)
Let $p \in H$ be a point with $\Gamma_p = \{ 1 \}$. The **Dirichlet domain** of $\Gamma$ with centre $p$ is
$$ D_p = \{ z \in H : d(z, p) \leq d(z, gp) \text{ for all } g \in \Gamma \} . $$
:::

::: lean def:fuch-dirichlet-domain
:::

There are such points $p$. By @thm:fuch-discrete only finitely many elliptic points lie in each compact set. The points with $d(z, p) = d(z, q)$, for $p \neq q$, form the *bisector* of $p$ and $q$.

::: lemma lem:fuch-bisector (Bisectors) {lean="none: a bisector is a geodesic, and Mathlib has no geodesics in the upper half-plane"}
The bisector of two points $p \neq q$ of $H$ is a geodesic. The set of the points $z$ with $d(z, p) \leq d(z, q)$ is one of its two sides, and it is convex.
:::

::: proof
An automorphism moves the geodesic through $p$ and $q$ to the unit circle and the midpoint between them to $i$. Then $q = - \bar{p}$, and we may assume $\operatorname{Re} p > 0$. By @eq:unfm-cosh $d(z, p) \leq d(z, q)$ means $|z - p| \leq |z + \bar{p}|$, that is, $\operatorname{Re} z \geq 0$. The boundary is the geodesic $\operatorname{Re} z = 0$. On a half circle or a vertical line $\operatorname{Re} z$ is monotone. So a segment with both ends in $\operatorname{Re} z \geq 0$ stays there.
:::

::: theorem thm:fuch-dirichlet (Dirichlet domains) {lean="none: the sides of a Dirichlet domain are bisectors, which are geodesics, and Mathlib has no geodesics in the upper half-plane"}
Let $\Gamma$ be a Fuchsian group and $D = D_p$ a Dirichlet domain.

1. $D$ is closed and convex. In each closed disc round $p$ it is bounded by finitely many bisectors of $p$ and points $gp$.
2. $D$ is a fundamental domain of $\Gamma$, and each compact set meets only finitely many of the sets $gD$.
3. $D$ is compact if and only if $H/\Gamma$ is compact.
:::

::: proof
1. By @lem:fuch-bisector $D$ is an intersection of closed convex sets. Let $d(z, p) \leq R$. If $d(z, gp) \leq d(z, p)$, then $d(p, gp) \leq 2R$. By @thm:fuch-discrete this holds for finitely many $g$ only.
2. The orbit $\Gamma p$ has no limit point in $H$, so for each $z$ there is a nearest point $gp$. Then $d(z, gp) \leq d(z, hp)$ for all $h$, so $g^{-1} z \in D$. So the sets $gD$ cover $H$. Let $z$ be an interior point of $D$ and $g \neq 1$. Then $d(z, p) < d(z, gp)$, since on a bisector there are points close to $z$ that are nearer to $gp$. An interior point of $D$ and of $gD$ would satisfy this inequality and, by the same argument for $gD$, the opposite one. If $gD$ contains $z$ with $d(z, p) \leq R$, then $d(z, gp) \leq d(z, p) \leq R$ and $d(p, gp) \leq 2R$, so there are finitely many such $g$.
3. $D$ is mapped onto $H/\Gamma$, so one direction is clear. If $H/\Gamma$ is compact, it is covered by the images of finitely many of the open discs $\{ d(z, p) < n \}$, so by one of them with radius $R$. For $z \in D$ there is then a $g$ with $d(z, gp) < R$, so $d(z, p) < R$. So $D$ is closed and bounded.
:::

@fig:fuch-dirichlet shows that the shape depends on $p$. Section 10.5 proves that the area does not.

::: figure fig:fuch-dirichlet {fig=g6-fuch-dirichlet width=0.95}
Dirichlet domains in the disc for the octagon group of Section 10.1. The points are images of the centre $p$, and the thin curves are bisectors of $p$ and its nearest images. (a) $p = 0$ gives the regular octagon. (b) Another centre $p$ gives a polygon with more sides and the same area.
:::

## Sides and pairings

Let $g \neq 1$. The set $D \cap gD$ lies in the bisector of $p$ and $gp$, and it is convex. So it is empty, a point or a geodesic segment, which may have infinite length. In the last case it is a *side* of $D$. A set $D \cap gD$ that is a point gives a vertex, and so does each end in $H$ of a side.

If $s = D \cap gD$ is a side, then $g^{-1} s = g^{-1} D \cap D$ is a side too. The map $g_s = g^{-1}$ moves $s$ to a side $s'$, and $g_{s'} = g = g_s^{-1}$. It can happen that $s' = s$. Then $s$ lies on the bisectors of $p, gp$ and of $p, g^{-1} p$. So $gp = g^{-1} p$, and $g^2 = 1$. For $z \in s$ the midpoint of $z$ and $gz$ is in $s$ and is fixed by $g$. So $g$ is elliptic of order $2$ and fixes the midpoint of $s$. In this case we add the midpoint as a vertex with the angle $\pi$, and $g_s$ exchanges the two halves. After this, no side is paired with itself.

::: definition def:fuch-side-pairing (Side pairing) {lean="none: the definition uses the sides of a Dirichlet domain, which are geodesics, and Mathlib has no geodesics in the upper half-plane"}
Let $P$ be a geodesic polygon. A **side pairing** of $P$ gives to each side $s$ a side $s' \neq s$ and an automorphism $g_s$ of $H$ with $g_s(s) = s'$, such that $s'' = s$, $g_{s'} = g_s^{-1}$, and $P$ and $g_s P$ lie on different sides of $s'$.
:::

So a Dirichlet domain that is a geodesic polygon has a side pairing by elements of $\Gamma$. These elements are enough.

::: proposition prop:fuch-pairings-generate (The pairings generate the group) {lean="none: the statement uses the side pairings of a Dirichlet domain, which need geodesics that Mathlib does not have"}
Let $D$ be a Dirichlet domain of $\Gamma$. The elements $g_s$, for the sides $s$ of $D$, generate $\Gamma$.
:::

::: proof
Let $\Gamma'$ be the subgroup that they generate. Let $N$ be the set of the points that lie in at least three of the sets $gD$. If $z \in D \cap gD \cap hD$ with distinct $1, g, h$, then $z$ is on the bisectors of $p, gp$ and of $p, hp$. These are two geodesics, since $gp$ is the mirror image of $p$ in the first one. They meet in at most one point. By part 2 of @thm:fuch-dirichlet each compact set contains only finitely many points of $N$. So $H \setminus N$ is connected.

Let $A$ be the union of the sets $gD$ with $g \in \Gamma'$ and $B$ the union of the others. Both are closed, since each compact set meets only finitely many of these sets, and $A \cup B = H$. Assume that $B$ is not empty. Then $A \setminus N$ and $B \setminus N$ are not empty, and there is a point $z \in A \cap B$ outside of $N$. So $z$ lies in exactly two sets, $gD$ with $g \in \Gamma'$ and $hD$ with $h \notin \Gamma'$. A small disc $U$ round $z$ is covered by these two. Both have interior points in $U$, since they are convex sets with interior points. If $gD \cap hD \cap U$ were $\{ z \}$, then the connected set $U \setminus \{ z \}$ would be the union of two disjoint closed sets that are not empty. So $gD \cap hD$ is a segment, and $D \cap g^{-1} h D$ is a side. So $g^{-1} h \in \Gamma'$ and $h \in \Gamma'$, a contradiction.
:::

## The modular group

Let $S(z) = - 1/z$ and $T(z) = z + 1$. N5 shows that each point of $H$ has an image in $F = \{ z \in H : |\operatorname{Re} z| \leq \frac{1}{2}, \, |z| \geq 1 \}$ (@prop:ell-fundamental-domain). It does not prove in full that $F$ has no smaller part with this property. We put $\rho = e^{2 \pi i/3}$.

::: proposition prop:fuch-modular-domain (The modular domain) {lean="none: Lean proves only that S and T generate the group and that each point has a translate in F; that F is the Dirichlet domain with centre 2i and the elliptic points are missing"}
$F$ is the Dirichlet domain of $\operatorname{PSL}(2, \mathbb{Z})$ with centre $2i$, and $S$ and $T$ generate $\operatorname{PSL}(2, \mathbb{Z})$. In $F$ the elliptic points are $i$, of order $2$, and $\rho$ and $\rho + 1$, of order $3$.
:::

::: proof
If $M$ fixes $2i$, then $4c^2 + d^2 = 1$ by @eq:fuch-imaginary-part. So $c = 0$, and $M$ is a translation with a fixed point, so $M = 1$. The bisectors of $2i$ and $2i \pm 1$ are the lines $\operatorname{Re} z = \pm \frac{1}{2}$. The map $z \mapsto 1/\bar{z}$ keeps $m_H$, exchanges $2i$ and $S(2i) = \frac{i}{2}$, and fixes the unit circle. So the unit circle is their bisector. So $D_{2i} \subset F$.

For $z \in F$ and integers $c, d$ we have
$$ |cz + d|^2 = c^2 |z|^2 + 2cd \operatorname{Re} z + d^2 \geq c^2 - |cd| + d^2 , $$ {#eq:fuch-modular-estimate}
and this is at least $1$ if $(c, d) \neq (0, 0)$, since $c^2 - |cd| + d^2$ is then a positive integer. If $z$ is an interior point of $F$ and $c \neq 0$, the inequality is strict. Assume that $D_{2i} \neq F$. Then there is an interior point $z$ of $F$ that is not in $D_{2i}$. Some $M \neq 1$ moves it into $D_{2i} \subset F$. If $c \neq 0$, then $\operatorname{Im} Mz < \operatorname{Im} z$. But @eq:fuch-modular-estimate for $M^{-1}$ and $Mz \in F$ gives $\operatorname{Im} z \leq \operatorname{Im} Mz$. If $c = 0$, then $M$ is a translation by an integer $b \neq 0$, and $|\operatorname{Re} Mz| > \frac{1}{2}$. Both are impossible. So $D_{2i} = F$. Each side of $F$ lies on the bisector of $2i$ and one of $2i \pm 1$ and $S(2i)$, so the pairings are $T^{\pm 1}$ and $S$. They generate the group by @prop:fuch-pairings-generate.

Let $M \neq 1$ fix $z \in F$. Then $c \neq 0$ and $|cz + d| = 1$, so there is equality in @eq:fuch-modular-estimate and $c^2 - |cd| + d^2 = 1$. So $|z| = 1$, and $(c, d) = \pm (1, 0)$, or $\pm (1, \pm 1)$ and then $|\operatorname{Re} z| = \frac{1}{2}$. In the first case $Mz = a - 1/z = a - \bar{z}$, so $a = 2 \operatorname{Re} z$ and $z$ is $i$, $\rho$ or $\rho + 1$. At $i$ only $\pm (c, d) = (1, 0), (0, 1)$ satisfy $|ci + d| = 1$, and at $\rho$ only $(1, 0), (0, 1), (1, 1)$. Each pair belongs to at most one element of the stabilizer. So the orders are at most $2$ and $3$. The elements $S$ and $ST$ fix $i$ and $\rho$ and have these orders, and $T \rho = \rho + 1$.
:::

@fig:fuch-modular shows some of the images. The point $i$ is the midpoint of the arc of $F$, where $S$ pairs the arc with itself.

::: figure fig:fuch-modular {fig=g6-fuch-modular width=0.95}
The modular domain $F$ (shaded) and its images under short words in $S$ and $T$. The thick curves bound $F$. The point $2i$ is the centre, $i$ has order $2$, and $\rho$ and $\rho + 1$ have order $3$.
:::

::: algorithm alg:fuch-reduce (Reduction to the modular domain)
Input: a point $z \in H$.

Output: a point $w \in F$ and a matrix $M \in \operatorname{SL}_2(\mathbb{Z})$ with $w = Mz$.
1. Let $w = z$ and $M = I$.
2. Let $n$ be an integer nearest to $\operatorname{Re} w$. Replace $w$ by $w - n$ and $M$ by $T^{-n} M$.
3. If $|w| \geq 1$, return $w$ and $M$. Otherwise replace $w$ by $- 1/w$ and $M$ by $SM$, and go to step 2.
:::

::: lean alg:fuch-reduce
:::

The algorithm stops. In step 3 the imaginary part of $w$ is divided by $|w|^2 < 1$, so it grows. All its values are $\operatorname{Im} z / |cz + d|^2$ with integers $c$, $d$. Only finitely many pairs $(c, d)$ satisfy $|cz + d| \leq 1$.

```go file=examples/G6/fuchsian/fuchsian.go region=reduce
// Reduce moves z into the modular domain F. It returns the image w and the
// matrix [a, b, c, d] with w = (az + b)/(cz + d). The tolerance is for
// rounding errors on the boundary arc of F.
func Reduce(z complex128) (complex128, [4]int) {
    w, m := z, [4]int{1, 0, 0, 1}
    for {
        n := int(math.Round(real(w)))
        w -= complex(float64(n), 0)
        m[0], m[1] = m[0]-n*m[2], m[1]-n*m[3]
        if cmplx.Abs(w) >= 1-1e-12 {
            return w, m
        }
        w = -1 / w
        m = [4]int{-m[2], -m[3], m[0], m[1]}
    }
}
```

For $z = 0.3 + 0.1i$ step 2 does nothing, and $|z|^2 = 0.1$. Then $S(z) = - \bar{z}/|z|^2 = - 3 + i$, and $T^3$ moves this to $i$ (@fig:fuch-reduction). So $z$ is an elliptic point of order $2$.

::: figure fig:fuch-reduction {fig=g6-fuch-reduction width=0.9}
The reduction of $z = 0.3 + 0.1i$. The solid arrow is $S$ and moves $z$ to $-3 + i$. The dashed arrow is $T^3$ and moves this point to $i$ on the boundary of $F$ (shaded).
:::

::: check chk:fuch-dirichlet
1. Find the Dirichlet domain of the group generated by $z \mapsto 4z$, with centre $i$.
2. Which element of $\operatorname{PSL}(2, \mathbb{Z})$ gives the bisector $|z - 1| = 1$ of $2i$ and an image of $2i$? Is it needed for $F$?
3. Reduce $z = \frac{2 + i}{5}$.
:::
