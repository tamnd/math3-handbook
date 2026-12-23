---
title: Extreme points and the Krein-Milman theorem
---

A convex polygon is the convex hull of its vertices, and a disc is the convex hull of its boundary circle. In both cases the set is the convex hull of the points that are not inside a segment of the set. This section extends that description to compact convex sets in the weak and weak-star topologies.

::: definition def:wtop-extreme (Extreme point)
Let $A$ be a convex subset of a vector space. The **extreme points of a convex set** $A$ are the points $u \in A$ with this property: if $u = (1 - t) y + t z$ with $y, z \in A$ and $0 < t < 1$, then $y = z = u$. We write $\operatorname{ext} A$ for the set of the extreme points of $A$.
:::

::: lean def:wtop-extreme
:::

It is enough to test $t = \frac12$, as in @sec:bsp-isomorphism. If $u = (1 - t) y + t z$ with $y \ne z$ and $t \le \frac12$, then $u$ is the midpoint of $y$ and $y + 2t (z - y)$, which lie in the segment from $y$ to $z$. The case $t > \frac12$ is the same with $y$ and $z$ exchanged.

@fig:wtop-extreme shows three sets. The extreme points of a convex polygon are its vertices. Those of a closed disc are the points of its boundary circle. For the closed half disc $\{ x^2 + y^2 \le 1, \ y \ge 0 \}$ they are the points of the upper half circle, including the two ends $(\pm 1, 0)$. The other points of the diameter are midpoints of two points of the diameter.

::: figure fig:wtop-extreme {fig=n7-wtop-extreme width=0.95}
A convex polygon, a closed disc and a closed half disc, with their extreme points drawn thick: the five vertices, the whole circle, and the upper half circle with its two ends.
:::

The next algorithm finds the extreme points of the convex hull of a finite set of the plane. It sorts the points, and keeps a point only where the boundary turns strictly to the left.

::: algorithm alg:wtop-extreme (Extreme points of a finite set in the plane)
1. given points $p_1, \dots, p_n$ of $\mathbb{R}^2$, sorted by the first and then the second coordinate, with repeated points removed
2. for the lower chain, pass through the points in order. Before you append a point $q$, remove the last point $b$ of the chain while $a, b, q$ do not turn strictly left, that is while $(b - a) \times (q - b) \le 0$; here $a$ is the point before $b$
3. build the upper chain in the same way, with the points in the reverse order
4. return the two chains joined, without their repeated end points
:::

```go file=examples/N7/weak/weak.go region=hull
chain := func(pts []Point) []Point {
    c := make([]Point, 0, len(pts))
    for _, q := range pts {
        for len(c) >= 2 && cross(c[len(c)-2], c[len(c)-1], q) <= 0 {
            c = c[:len(c)-1]
        }
        c = append(c, q)
    }
    return c
}
lower := chain(pts)
slices.Reverse(pts)
upper := chain(pts)
hull := append(lower[:len(lower)-1], upper[:len(upper)-1]...)
```

A point that the algorithm removes lies in the triangle of three other points, or on a segment between two of them, so it is not extreme. The points it keeps are corners of the convex polygon $\operatorname{conv} \{ p_1, \dots, p_n \}$.

## The Krein-Milman theorem

The **Krein-Milman theorem** describes the compact convex sets of the weak and the weak-star topologies by their extreme points, as the pictures of @fig:wtop-extreme do in the plane.

::: theorem thm:wtop-krein-milman (Krein-Milman theorem)
Let $X$ be a normed space, and let $A$ be a nonempty convex set that is compact in $X$ with the weak topology, or in $X^*$ with the weak-star topology. Then $A$ has an extreme point, and $A$ is the closure of $\operatorname{conv}(\operatorname{ext} A)$ in the same topology.
:::

::: proof
Let $E$ be the space with the topology of the theorem, and let $\Lambda$ be $X^*$ in the first case and the set of the maps $f \mapsto f(x)$ with $x \in X$ in the second case. We use three facts.

- Each $\psi \in \Lambda$ is linear and continuous on $E$, and addition and multiplication by scalars are continuous on $E$. So the closure of a convex set is convex, as in Section 7.3, with nets in place of sequences.
- If $p \ne q$ in $E$, some $\psi \in \Lambda$ has $\psi(p) \ne \psi(q)$ (Sections 7.2 and 7.4).
- If $C \subseteq E$ is convex and closed in $E$, and $p \notin C$, some $\psi \in \Lambda$ has $\psi(p) > \sup_C \psi$. In the second case this is @eq:wtop-separation. In the first case $C$ is closed in norm, since the weak topology is coarser, and @cor:hahn-closed-convex applies. It rests on @thm:hahn-separation-strict.

Call a nonempty closed set $F \subseteq A$ a face of $A$ if $y, z \in A$, $0 < t < 1$ and $(1 - t) y + t z \in F$ give $y, z \in F$. A face $\{ u \}$ with one point is the same as an extreme point $u$.

Step 1. Let $F$ be a face and $\psi \in \Lambda$. The closed subset $F$ of $A$ is compact, so $\psi$ has a largest value $M$ on $F$, and $F_\psi = \{ u \in F : \psi(u) = M \}$ is nonempty and closed. It is a face. If $(1 - t) y + t z \in F_\psi$ with $y, z \in A$, then $y, z \in F$, so $\psi(y), \psi(z) \le M$, and $(1 - t) \psi(y) + t \psi(z) = M$ gives $\psi(y) = \psi(z) = M$.

Step 2. Order the faces by inclusion. The intersection of a chain of faces is nonempty, by the finite intersection property of the closed sets of the compact space $A$ (@thm:tcpt-fip), and it is a face. By Zorn's lemma (@thm:cho-zorn), with the order reversed, there is a minimal face $F$. If $F$ had two points $p \ne q$, take $\psi \in \Lambda$ with $\psi(p) < \psi(q)$. The face $F_\psi$ of step 1 lies in $F$ and misses $p$, against the minimality of $F$. So $F = \{ u \}$, and $u$ is an extreme point of $A$.

Step 3. Let $A_0$ be the closure of $\operatorname{conv}(\operatorname{ext} A)$ in $E$. It is convex, and $A_0 \subseteq A$, since $A$ is convex and closed in the Hausdorff space $E$ (@thm:tcpt-compact-closed). Suppose that $p \in A \setminus A_0$, and take $\psi \in \Lambda$ with $\psi(p) > \sup_{A_0} \psi$. The face $A_\psi$ of step 1 is compact and convex. Step 2, applied to $A_\psi$ in place of $A$, gives an extreme point $u$ of $A_\psi$. It is an extreme point of $A$: if $u = (1 - t) y + t z$ with $y, z \in A$, then $y, z \in A_\psi$, since $A_\psi$ is a face of $A$, so $y = z = u$. Thus $u \in A_0$. But $\psi(u) = \max_A \psi \ge \psi(p) > \sup_{A_0} \psi$, which is false. So $A_0 = A$.
:::

::: lean thm:wtop-krein-milman
:::

@fig:wtop-krein-milman shows the steps for a set in the plane. With the Banach-Alaoglu theorem, the theorem applies to $\overline{B}_{X^*}$ for each normed space $X$. In a reflexive space it applies to $\overline{B}_X$ by @thm:wtop-reflexive-ball.

::: figure fig:wtop-krein-milman {fig=n7-wtop-krein-milman width=0.95}
Left: the convex hull $A$ of a disc and a point outside it. Its extreme points are the point and the far arc of the circle, drawn thick, and $A$ is their convex hull. Right: a functional $\psi$, its level lines, and the face $A_\psi$ where $\psi$ is largest on $A$. Here $A_\psi$ is a segment of the boundary, and its two ends are extreme points of $A$.
:::

## Extreme points of some unit balls

::: proposition prop:wtop-extreme-ck (The dual ball of $C(K)$)
Let $K$ be a compact Hausdorff space. The extreme points of $\overline{B}_{C(K)^*}$ are the measures $\delta_t$ and $-\delta_t$ for $t \in K$.
:::

::: proof
Let $\delta_t = \frac12 (\mu + \nu)$ with $|\mu|(K), |\nu|(K) \le 1$. Then $1 = \frac12 (\mu(\{t\}) + \nu(\{t\}))$ with $|\mu(\{t\})|, |\nu(\{t\})| \le 1$, so $\mu(\{t\}) = \nu(\{t\}) = 1$. Then $|\mu|(K \setminus \{t\}) \le 1 - 1 = 0$, so $\mu = \delta_t$, and in the same way $\nu = \delta_t$. So $\delta_t$ is extreme, and so is $-\delta_t$.

Conversely, let $\mu$ be extreme. If $|\mu|(K) < 1$, then $\mu$ is the midpoint of $\mu \pm \varepsilon \delta_s$ for any $s \in K$ and $\varepsilon = 1 - |\mu|(K)$. So $|\mu|(K) = 1$. Let $U$ be open, and suppose that $a = |\mu|(U)$ has $0 < a < 1$. Let $\mu_U(D) = \mu(D \cap U)$ for the Borel sets $D$, and define $\mu_{K \setminus U}$ in the same way. Then
$$ \mu = a \, \frac{\mu_U}{a} + (1 - a) \, \frac{\mu_{K \setminus U}}{1 - a} , $$
and the two measures on the right have norm $1$ and are different. So each open set has $|\mu|(U) \in \{ 0, 1 \}$. If each point of $K$ had an open neighbourhood $U$ with $|\mu|(U) = 0$, finitely many of them would cover $K$, and $|\mu|(K) = 0$. So some $t$ has $|\mu|(U) = 1$ for each open $U \ni t$. The measure $|\mu|$ is outer regular (@def:rmk-radon), so $|\mu|(\{t\}) = 1$ and $|\mu|(K \setminus \{t\}) = 0$. Hence $\mu = \mu(\{t\}) \, \delta_t$ with $|\mu(\{t\})| = 1$.
:::

::: lean prop:wtop-extreme-ck
:::

For complex scalars the same proof shows that the extreme points are the measures $a \, \delta_t$ with $t \in K$, $a \in \mathbb{C}$ and $|a| = 1$. In the first part, $1$ is an extreme point of the closed unit disc of $\mathbb{C}$, so again $\mu(\{t\}) = \nu(\{t\}) = 1$.

By @thm:wtop-alaoglu and @thm:wtop-krein-milman, $\overline{B}_{C(K)^*}$ is the weak-star closure of the combinations $\sum_i b_i \delta_{t_i}$ with $\sum_i |b_i| \le 1$. So each signed measure of total variation at most $1$ is a weak-star limit of a net of measures with finitely many atoms, as the Riemann sums of Section 7.4 are for Lebesgue measure.

::: proposition prop:wtop-c0-not-dual (Spaces that are not duals)
1. For each normed space $Y$, the ball $\overline{B}_{Y^*}$ has an extreme point.
2. The closed unit balls of $c_0$ and of $L^1[0, 1]$ have no extreme points.
3. Neither $c_0$ nor $L^1[0, 1]$ is isometrically isomorphic to the dual of a normed space.
:::

::: proof
Part 1 follows from @thm:wtop-alaoglu and @thm:wtop-krein-milman. For $c_0$, part 2 is proved in @sec:bsp-isomorphism, and @fig:wtop-ball-c0 recalls the argument. In $L^1[0, 1]$, let $\lVert f \rVert_1 < 1$. Then $f$ is the midpoint of the functions $f + \varepsilon$ and $f - \varepsilon$, with the constant $\varepsilon = 1 - \lVert f \rVert_1$. Let $\lVert f \rVert_1 = 1$. The function $I(s) = \int_0^s |f|$ is continuous, with $I(0) = 0$ and $I(1) = 1$, so $I(s) = \frac12$ for some $s$. Let $f_1 = 2 f \mathbb{1}_{[0, s]}$ and $f_2 = 2 f \mathbb{1}_{(s, 1]}$, with the indicator functions of the two intervals. Then $\lVert f_1 \rVert_1 = \lVert f_2 \rVert_1 = 1$, $f_1 \ne f_2$, and $f = \frac12 (f_1 + f_2)$.

For part 3, an isometric isomorphism $V$ of $Z$ onto $Y^*$ maps $\overline{B}_Z$ onto $\overline{B}_{Y^*}$ and keeps convex combinations. So it maps extreme points to extreme points, and parts 1 and 2 show that $Z$ is neither $c_0$ nor $L^1[0, 1]$.
:::

::: lean prop:wtop-c0-not-dual
:::

::: figure fig:wtop-ball-c0 {fig=n7-wtop-ball-c0 width=0.95}
A point $x$ of the unit ball of $c_0$, drawn by its first twelve coordinates, which tend to $0$. At a place $N$ with $|x_N| < \frac12$, the points $x + \frac12 e_N$ and $x - \frac12 e_N$ differ from $x$ only in the coordinate $N$, and they stay in the ball. So $x$ is the midpoint of a segment in the ball.
:::

## De Branges's proof of the Stone-Weierstrass theorem

N3 proved the Stone-Weierstrass theorem with polynomial approximations of the square root (@thm:sw-stone-weierstrass). De Branges found in 1959 a proof by the measures that vanish on the algebra [@debranges1959].

::: theorem thm:wtop-de-branges (Stone-Weierstrass by extreme points)
Let $K$ be a compact Hausdorff space, and let $\mathcal{A}$ be a subalgebra of $C(K)$ that contains the constants and separates the points of $K$. Then $\mathcal{A}$ is dense in $C(K)$.
:::

::: proof
Let $W$ be the set of the $\mu \in \overline{B}_{C(K)^*}$ with $\int g \, d\mu = 0$ for each $g \in \mathcal{A}$. It is convex and weak-star closed, so it is weak-star compact by @thm:wtop-alaoglu. Suppose that $\mathcal{A}$ is not dense, and let $u \notin \overline{\mathcal{A}}$. By @cor:hahn-closed-convex there is an $f \in C(K)^*$ with $\sup_{\overline{\mathcal{A}}} f < f(u)$. Since $\overline{\mathcal{A}}$ is a subspace, $f = 0$ on it, so $f / \lVert f \rVert$ is a point of $W$ other than $0$. By @thm:wtop-krein-milman, $W$ is not the closure of $\operatorname{conv} \{ 0 \}$, so $W$ has an extreme point $\mu \ne 0$. Then $|\mu|(K) = 1$, since otherwise $\mu$ lies inside the segment from $0$ to $\mu / |\mu|(K)$ in $W$.

Let $h \in \mathcal{A}$ with $\lVert h \rVert_\infty \le 1$, and let $g = \frac14 (h + 2)$, so $g \in \mathcal{A}$ and $\frac14 \le g \le \frac34$. Let $a = \int g \, d|\mu|$, so $\frac14 \le a \le \frac34$. The measures $\mu_1 = g \mu / a$ and $\mu_2 = (1 - g) \mu / (1 - a)$ have norm $1$, by @prop:radn-density-parts. They lie in $W$, since $\int v g \, d\mu = 0$ for $v \in \mathcal{A}$, as $v g \in \mathcal{A}$. And $\mu = a \mu_1 + (1 - a) \mu_2$. Since $\mu$ is extreme, $\mu_1 = \mu$, so $(g - a) \mu = 0$ and $\int |g - a| \, d|\mu| = 0$. Thus $|\mu|$ is $0$ on the open set $\{ g \ne a \}$, where $h$ differs from the constant $4 a - 2$.

For each such $h$, let $r_h = 4 a - 2$, and let $P$ be the set of the points $t$ with $h(t) = r_h$ for each such $h$. The complement of $P$ is a union of open sets of $|\mu|$-measure $0$. Each compact subset of the complement lies in the union of finitely many of them, so it has measure $0$, and $|\mu|(K \setminus P) = 0$ by inner regularity (@def:rmk-radon). So $P$ is not empty. Each $h$ is constant on $P$, and $\mathcal{A}$ separates points, so $P = \{ t \}$ for one point $t$. Then $|\mu| = \delta_t$, and $\mu = \pm \delta_t$. But $1 \in \mathcal{A}$ and $\int 1 \, d\mu = \pm 1 \ne 0$. This contradiction shows that $\mathcal{A}$ is dense.
:::

::: lean thm:wtop-de-branges
:::

The proof finds no approximation. It shows that a functional that vanishes on $\mathcal{A}$ vanishes on $C(K)$, and the extreme points make the measure simple enough to see this. N3 needed a compact metric space, and this proof works on each compact Hausdorff space.

::: check chk:wtop-krein-milman
1. Find the extreme points of the triangle with the vertices $(0, 0)$, $(1, 0)$, $(0, 1)$, and of the square $[0, 1]^2$.
2. Is the open disc in $\mathbb{R}^2$ the convex hull of its extreme points? Which hypothesis of @thm:wtop-krein-milman fails?
3. Let $K = \{ 1, 2 \}$. Then $C(K)^* = \mathbb{R}^2$ with the norm $|\nu_1| + |\nu_2|$. Draw its unit ball and check @prop:wtop-extreme-ck.
:::
