---
title: Solutions
---

## Check yourself

::: answer chk:catz-opening
1. Let $p$ be the end of the leg $4$. The two other ends have the distance $2$, and the midpoint between them is the inner vertex. So the median is $4$. The comparison triangle has the sides $5, 5, 2$, and its median is $\sqrt{25 - 1} = 4.899$.
2. If $b, c$ are the two other sides, then @eq:catz-stewart gives $\frac{b^2 + c^2}{2} - \frac{a^2}{4} = \frac{a^2}{4}$, that is $b^2 + c^2 = a^2$. These are the triangles with a right angle at $p$.
:::

::: answer chk:catz-definition
1. The difference of the two sides is $2ac$ with $a = d(p, o)$ and $c = d(y, o) \leq d(x, o)$, as in the proof of @prop:catz-examples. It is $0$ exactly if $p = o$ or $y = o$, so if $p \in [x, y]$ or if $y \in [p, x]$. If we exchange $x$ and $y$, the case $x \in [p, y]$ is added. So there is equality exactly if the three points lie on one geodesic.
2. By @eq:catz-cn $d(p, m)^2 \leq 1.21 - 1 = 0.21$, so $d(p, m) \leq 0.458$. In the plane this value occurs.
:::

::: answer chk:catz-centres
1. The centre of the four corners is the centre of the square, and the radius is half of the diagonal. For the tripod the largest distance is $5$, between the ends of the legs $2$ and $3$. Its midpoint lies on the leg $3$ at the distance $0.5$ from the inner vertex. The end of the leg $1$ has the distance $1.5$ from it. So this point is the centre, and the radius is $2.5$.
2. The path from $x$ to any point of $C$ meets $C$ for the first time in one and the same point, and this is $\pi(x)$. For $y \in C$ we have $d(x, y) = d(x, \pi(x)) + d(\pi(x), y)$. The square of this sum is equal to the sum of the squares only for $y = \pi(x)$, since $x \neq \pi(x)$.
:::

::: answer chk:catz-link
1. Three triangles meet at a vertex, so the link is a loop of length $3 \cdot \frac\pi3 = \pi$. For other triangles the four angle sums are $4\pi$ together, and there are four vertices. So the link of at least one vertex has a length of at most $\pi$, which is less than $2\pi$.
2. The word $taTAA$ has the corners $t^+a^-$, $a^+t^+$, $t^-a^+$, $a^-a^+$ and $a^-t^-$. The loop $a^-, a^+, t^+, a^-$ has three edges. Each angle of a regular pentagon is $\frac{3\pi}{5}$, so the length is $\frac{9\pi}{5} < 2\pi$.
:::

::: answer chk:catz-isometries
1. The rotation has $\ell(g) = 0$ and $\operatorname{Min}(g) = \{ 0 \}$. The screw motion moves a point with the distance $\rho$ from the $z$-axis by $\sqrt{2\rho^2 + 1}$. So $\ell(g) = 1$, and $\operatorname{Min}(g)$ is the $z$-axis.
2. No. We have $d((z, t), g(z, t))^2 = d(z, z + 1)^2 + 1$. The infimum is $1$, by part 3 of @ex:catz-isometries. No point has this value, since $z \mapsto z + 1$ has no fixed point.
:::

::: answer chk:catz-strips
1. Let $c'$ be parallel to $c$. Geodesics in $T \times \mathbb{R}$ are unique, so both coordinates of a line have constant speed (@prop:catz-examples, @prop:catz-geodesics). So the second coordinate of $c'(t)$ is an affine function of $t$. It is bounded, so it is constant. The first coordinate is then a line in $T$ that stays near $c$. Two parallel lines in a tree have the same image. So the parallel lines are the sets $c \times \{ s \}$ with $s \in \mathbb{R}$, and $X_c$ is the plane $c \times \mathbb{R}$.
2. For $g = h$ the set $\operatorname{Min}(h)$ is one line. So $Y$ is a point, $h' = \mathrm{id}$ and $\tau(h) = 1$. The square $h^2$ is the translation by $2$, so $\operatorname{Min}(h^2)$ is the whole plane and $Y = \mathbb{R}$. Here $h'(y) = -y$ and $\tau(h) = 1$.
:::

::: answer chk:catz-torus
1. The kernel of $\tau$ is finite. As $A$ has no torsion, it is trivial.
2. The group acts geometrically on $\mathbb{H}^2$. By @cor:catz-flat-planes a subgroup $\mathbb{Z}^2$ would give a subset of $\mathbb{H}^2$ that is isometric to $E^2$. But $\mathbb{H}^2$ contains no flat strip of positive width. Another reason is @cor:hypg-no-plane.
3. By the theorem $E^m$ contains a subset isometric to $E^n$, so $n \leq m$.
:::

::: answer chk:catz-groups
1. The first is possible. In the infinite dihedral group, which acts on $\mathbb{R}$, the translation $t \mapsto t + 1$ is conjugate to its inverse by $t \mapsto -t$. The second is not possible. From $\ell(g) = \ell(g^3) = 3\ell(g)$ we would get $\ell(g) = 0$, but $\ell(g) > 0$ by @prop:catz-geometric.
2. It contains $\langle a, t \rangle \cong \mathbb{Z}^2$, and a hyperbolic group has no such subgroup (@cor:hypg-no-plane).
:::

::: answer chk:catz-computing
1. Each of the three corners joins the end of $a$ to its start. So the graph has two vertices and three edges of length $\frac\pi3$ between them. The shortest loop has two edges and the length $\frac{2\pi}{3}$.
2. The farthest point from $0$ is $1$, so $x_2 = \frac12$. Now both points are equally far. If we take $0$, then $x_3 = \frac12 - \frac13 \cdot \frac12 = \frac13$. The farthest point from it is $1$, and $x_4 = \frac13 + \frac14 \cdot \frac23 = \frac12$. If we take $1$, then $x_3 = \frac23$ and again $x_4 = \frac12$.
:::

## Exercises

::: solution exr:catz-tripod
The ends have the distances $3$, $4$ and $5$ from each other. Let $o$ be the inner vertex.

- From the end of the leg $1$: the midpoint of the side $5$ lies on the leg $3$ at the distance $0.5$ from $o$. The median is $1.5$. In the plane it is $\sqrt{\frac{9 + 16}{2} - \frac{25}{4}} = 2.5$.
- From the end of the leg $2$: the midpoint of the side $4$ lies on the leg $3$ at the distance $1$ from $o$. The median is $3$. In the plane it is $\sqrt{\frac{9 + 25}{2} - \frac{16}{4}} = \sqrt{13} = 3.606$.
- From the end of the leg $3$: the midpoint of the side $3$ lies on the leg $2$ at the distance $0.5$ from $o$. The median is $3.5$. In the plane it is $\sqrt{\frac{16 + 25}{2} - \frac94} = \sqrt{18.25} = 4.272$.

Each median of the tripod is shorter.
:::

::: solution exr:catz-circle
Let $x$ and $y$ be opposite points, and let $m$ and $p$ be the midpoints of the two arcs between them. Both arcs are geodesics of length $\frac L2$, and $m$ is the midpoint of one of them. We have $d(p, x) = d(p, y) = \frac L4$. So the right side of @eq:catz-cn is $\frac{L^2}{16} - \frac14 \cdot \frac{L^2}{4} = 0$, but $d(p, m) = \frac L2$.
:::

::: solution exr:catz-max-norm
A midpoint $(u, s)$ of $(0, 0)$ and $(2, 0)$ satisfies $\max(|u|, |s|) \leq 1$ and $\max(|2 - u|, |s|) \leq 1$. So $u = 1$ and $|s| \leq 1$, and all these points are midpoints. The two segments from $(0, 0)$ to $(1, s)$ and from there to $(2, 0)$ form a geodesic for each $s$ with $|s| \leq 1$. So the geodesics between the two points are not unique, and the space is not CAT(0) by @prop:catz-geodesics.
:::

::: solution exr:catz-tree-lengths
The element $a$ moves the vertices $a^n$ along a line, each to the next one. So $\ell(a) = 1$ by @prop:catz-axis, and this line is the axis.

The element $ab$ has the axis through the vertices $\dots, b^{-1}, 1, a, ab, aba, abab, \dots$. It moves $1$ to $ab$, so $\ell(ab) = 2$.

The element $aba^{-1}$ is conjugate to $b$. By @eq:catz-conjugate $\ell(aba^{-1}) = \ell(b) = 1$, and the axis is the image under $a$ of the axis of $b$. It passes through the vertices $ab^n$ with $n \in \mathbb{Z}$.
:::

::: solution exr:catz-convex-subset
Let $C \subseteq X$ be convex. For $x, y \in C$ the geodesic $[x, y]$ of $X$ lies in $C$. So $C$ is a geodesic space, and its triangles are triangles of $X$ with the same distances and the same comparison triangles. So they are thin.

The plane without an open disc of radius $r$ is not a CAT(0) space. Let $x$ and $y$ be opposite points of the boundary circle. Each path from $x$ to $y$ outside the disc has at least the length $\pi r$, since the nearest point map to the closed disc does not make a path longer. Both half circles have this length. So there are two geodesics from $x$ to $y$.
:::

::: solution exr:catz-limit
Let $a_n = d(x, g^nx)$. Then $a_{n+k} \leq a_n + a_k$, since $d(g^nx, g^{n+k}x) = a_k$. Fix $k \geq 1$, and write $n = qk + r$ with $0 \leq r < k$. Then $a_n \leq qa_k + a_r$. Divide by $n$ and let $n \to \infty$. We see that no limit point of the numbers $\frac{a_n}{n}$ is larger than $\frac{a_k}{k}$. This holds for each $k$, so the limit $L = \inf_k \frac{a_k}{k}$ exists.

*$L \leq \ell(g)$.* For $y \in X$ the numbers $d(y, g^ny)$ and $a_n$ differ by at most $2d(x, y)$. So $y$ gives the same limit $L$, and $L \leq d(y, gy)$. Take the infimum over $y$.

*$\ell(g) \leq L$.* Let $m$ be the midpoint of $[x, gx]$. Then $gm$ is the midpoint of $[gx, g^2x]$. The two geodesics have the common end $gx$, so @eq:catz-convex gives $d(m, gm) \leq \frac12 d(x, g^2x)$. So $\ell(g) \leq \frac12 d(x, g^2x)$ for each $x$, and hence $\ell(g) \leq \frac12 \ell(g^2)$. By induction
$$ \ell(g) \leq 2^{-k}\ell(g^{2^k}) \leq 2^{-k}d(x, g^{2^k}x) . $$
The right side tends to $L$ for $k \to \infty$.
:::

::: solution exr:catz-convex-distance
Let $w$ be the point at the fraction $t$ of the diagonal $[x, y']$. The geodesics $[x, y]$ and $[x, y']$ start in the same point, so $d(z, w) \leq t\,d(y, y')$ by the first part of the proof of @prop:catz-geodesics. The geodesics $[x, y']$ and $[x', y']$ end in the same point. Run through backwards, they give $d(w, z') \leq (1 - t)\,d(x, x')$. The sum of the two inequalities is @eq:catz-convex.

Now let $x, y \in X$, let $z$ be the point at the fraction $t$ of $[x, y]$, and let $\epsilon > 0$. Write $d(\cdot, C)$ for the distance from $C$. Choose $x', y' \in C$ with $d(x, x') \leq d(x, C) + \epsilon$ and $d(y, y') \leq d(y, C) + \epsilon$. The point $z'$ at the fraction $t$ of $[x', y']$ lies in $C$. So
$$ d(z, C) \leq d(z, z') \leq (1 - t)\,d(x, C) + t\,d(y, C) + \epsilon . $$
This holds for each $\epsilon > 0$.
:::

::: solution exr:catz-genus-two
The first word gives $p = aba^{-1}$ and the third one $q = cdc^{-1}$. Glue the three squares along $p$ and $q$. The result is an octagon with the word
$$ aba^{-1}b^{-1}cdc^{-1}d^{-1} . $$
By @prop:svk-surfaces this is the surface of genus $2$, and all corners of the octagon become one point. The four ends of $p$ and $q$ are corners of the octagon too, so the surface has one vertex. The three squares have $12$ corners there. So the link is one loop of the length $12 \cdot \frac\pi2 = 6\pi$.

Let a closed surface of genus $g$ have $F$ squares, $V$ vertices and $E = 2F$ edges. Then $V - E + F = V - F = 2 - 2g$. If at least five squares meet at each vertex, then $4F \geq 5V$. So $4(V + 2g - 2) \geq 5V$, that is $V \leq 8(g - 1)$. For genus $2$ there are at most $8$ vertices.

The number is attained. For genus $2$ glue ten squares along the words $abcd$, $AeCf$, $ghij$, $kHIl$, $mnop$, $FLqr$, $RMNs$, $OtGD$, $PEJT$ and $KBSQ$, where a capital letter is the inverse of the small one. There are $8$ vertices with five squares at each. A connected covering with $g - 1$ sheets is a surface of genus $g$ with $8(g - 1)$ vertices.
:::

::: solution exr:catz-two-trees
The action of $F$ on $T$ is geometric. For compact $K$ with $FK = T$ the set $K \times K$ is compact, and its images cover $T \times T$. A ball of $T \times T$ lies in a product $B \times B'$ of balls. If $(u, v)$ moves $B \times B'$ to a set that meets it, then $uB \cap B \neq \emptyset$ and $vB' \cap B' \neq \emptyset$. This holds for only finitely many pairs $(u, v)$.

Such a subgroup exists exactly if $c$ and $c'$ are axes of elements $w, w' \in F$.

- If they are, then $\langle w \rangle \times \langle w' \rangle \cong \mathbb{Z}^2$ acts on $c \times c'$ by translations in the two directions. The quotient is a torus.
- Let $A$ act on $c \times c'$ with a compact quotient, and let $U$ be the projection of $A$ to the first factor. Each $u \in U$ maps $c$ to itself, and $U$ has a compact quotient on $c$. So $U$ contains some $u \neq 1$. As $F$ acts freely on $T$, $u$ has no fixed point on $c$. So it is not a reflection of $c$ but a translation, and $c$ is the axis of $u$. The same holds for $c'$.

The group $F$ is countable, so only countably many lines are axes. But there are uncountably many lines through the vertex $1$. So most of the planes $c \times c'$ belong to no subgroup $\mathbb{Z}^2$.
:::

::: solution exr:catz-central
Let $G$ act geometrically on the CAT(0) space $X$. By @prop:catz-geometric $z$ is hyperbolic. All $g \in G$ commute with $z$. By @cor:catz-min $\operatorname{Min}(z) = Y \times \mathbb{R}$ and $g(y, t) = (g'(y), t + \tau(g))$ for all $g \in G$. So $\tau \colon G \to \mathbb{R}$ is a homomorphism with $\tau(z) = \ell(z) > 0$.

The group $G$ is finitely generated, so $\tau(G)$ is a finitely generated subgroup of $\mathbb{R}$. It has no torsion, so it is isomorphic to $\mathbb{Z}^m$ (@thm:fab-structure). One of the $m$ coordinates of $\tau(z)$ is not $0$. This coordinate is a homomorphism $\varphi \colon G \to \mathbb{Z}$ with $k = \varphi(z) \neq 0$.

Let $N$ be the kernel of $\varphi$ and $H = \varphi^{-1}(k\mathbb{Z})$. The index of $H$ in $G$ is at most $|k|$. If $h \in H$ with $\varphi(h) = jk$, then $hz^{-j} \in N$. Also $N \cap \langle z \rangle = 1$, and $z$ commutes with $N$. So $H = N \times \langle z \rangle$.

In the Heisenberg group $z = [x, y]$ is central of infinite order. Each homomorphism to $\mathbb{Z}$ maps a commutator to $0$. So this group is not a CAT(0) group.
:::

::: solution exr:catz-braids
*The presentation.* In $B_3$ let $x = \sigma_1\sigma_2\sigma_1$ and $y = \sigma_1\sigma_2$. Then
$$ y^3 = \sigma_1\sigma_2\sigma_1(\sigma_2\sigma_1\sigma_2) = \sigma_1\sigma_2\sigma_1(\sigma_1\sigma_2\sigma_1) = x^2 . $$
Conversely, in the group $\langle x, y \mid x^2 = y^3 \rangle$ put $\sigma_1 = y^{-1}x$ and $\sigma_2 = x^{-1}y^2$. Then $\sigma_1\sigma_2 = y$ and $\sigma_1\sigma_2\sigma_1 = x$, and also $\sigma_2\sigma_1\sigma_2 = x^{-1}y^2 \cdot y = x^{-1}x^2 = x$. So the two maps are homomorphisms, and they are inverse to each other.

*The complex.* Take six unit squares in a row, and glue the first to the last to get a band of length $6$ and width $1$. Glue its lower side twice around a circle with $3$ edges, and its upper side three times around a circle with $2$ edges. Call the result $K$. By @thm:svk-van-kampen, applied to neighbourhoods of the two circles, $\pi_1(K) = \langle x, y \mid x^2 = y^3 \rangle = B_3$.

At a vertex of the lower circle two horizontal ends and two vertical ends meet, and each horizontal end is joined to each vertical one. At a vertex of the upper circle there are two horizontal and three vertical ends, joined in the same way. All edges of the links have the length $\frac\pi2$, and each injective loop has at least four of them. So $K$ satisfies the link condition. By @cor:catz-complexes $B_3$ acts geometrically on the CAT(0) space $\widetilde K$.

*The product.* The element $z = x^2 = y^3$ commutes with $x$ and $y$, so it is central. Each point of $K$ lies on a closed horizontal path of length $6$, which runs through the band once, or twice around the lower circle, or three times around the upper one. All these paths are homotopic to each other. So $z$ moves each point of $\widetilde K$ along a horizontal path of length $6$, and $d(p, zp) \leq 6$ for all $p$. The horizontal line in the middle of a band is a local geodesic, so it is a geodesic line by @prop:catz-geodesics. By @prop:catz-axis $\ell(z) = 6$. So $\operatorname{Min}(z) = \widetilde K$, and @cor:catz-min gives $\widetilde K = Y \times \mathbb{R}$, where the lines $\{ y \} \times \mathbb{R}$ are the horizontal lines.

Each band of $\widetilde K$ gives an edge of length $1$ in $Y$, and each line over a circle gives a vertex. So $Y$ is a graph. It is a CAT(0) space, so it is contractible, and a contractible graph is a tree.
:::

::: solution exr:catz-solvable
Let $G$ act geometrically on the CAT(0) space $X$, let $K$ be compact with $GK = X$, and call a group virtually abelian if it has an abelian subgroup of finite index. A finitely generated group of this kind has a subgroup $\mathbb{Z}^n$ of finite index, by @thm:wmet-finite-index and @thm:fab-structure. The number $n$ is its rank. We follow [@bridsonhaefliger1999, Section II.7].

*1. The rank is bounded.* Let $\mathbb{Z}^n \subseteq G$. By @cor:catz-flat-planes $X$ contains a set isometric to $E^n$, and we can move it such that its origin lies in $K$. The $2n$ points $\pm e_i$ have distances of at least $\sqrt2$ from each other, and they lie in a ball that does not depend on $n$. This ball is compact, so $n$ is bounded.

*2. Increasing sequences.* Let $H_1 \subseteq H_2 \subseteq \dots$ be finitely generated virtually abelian subgroups of $G$. The ranks increase and are bounded, so we may assume that all are equal to $n$. Let $A \cong \mathbb{Z}^n$ have finite index in $H_1$. If $A_i \cong \mathbb{Z}^n$ has finite index in $H_i$, then $A \cap A_i$ has finite index in $A$. So it has the rank $n$ and finite index in $A_i$. Hence $A$ has finite index in each $H_i$. We show that these indices are bounded. Then the sequence stops.

Fix $i$. The subgroup $A$ has only finitely many conjugates in $H_i$. Their intersection $N$ is normal in $H_i$ and has finite index. By @thm:catz-flat-torus the intersection $M$ of the sets $\operatorname{Min}(a)$ for $a \in N$ is $Y \times E^n$, and $N$ acts on $E^n$ as a lattice. (For $n = 0$ let $M = Y = X$.) By @eq:catz-conjugate each $h \in H_i$ maps $M$ to itself. The set $\{ y \} \times E^n$ is the smallest convex set that contains an orbit of $N$ in it, and $h$ maps orbits of $N$ to orbits of $N$. So $h$ maps the sets $\{ y \} \times E^n$ to each other, and $H_i$ acts by isometries on the space $Y$ of these sets. The subgroup $N$ fixes each point of $Y$, so the finite group $H_i/N$ acts. By @thm:catz-fixed-point it fixes some $y$. So $H_i$ keeps the flat space $\Phi = \{ y \} \times E^n$.

Each $a \in A$ commutes with the lattice $N$ of translations of $\Phi$. So the linear part of $a$ on $\Phi$ fixes a basis, and $a$ is a translation, by a vector of length $\ell(a)$ (@prop:catz-axis). Let $a_1, \dots, a_n$ be a basis of $A$ and $D = \ell(a_1) + \dots + \ell(a_n)$. Let $p \in \Phi$. Each point of $\Phi$ has a distance of at most $D$ from the orbit $Ap$. So for each $h \in H_i$ there is $a \in A$ with $d(p, a^{-1}hp) \leq D$. Hence each coset $Ah$ contains an element that moves $p$ by at most $D$. The number $D$ does not depend on $i$. For $p \in K$ the number of $g \in G$ with $d(p, gp) \leq D$ is at most a constant $C$, since the action is geometric. Each $p \in X$ is of the form $gq$ with $q \in K$, so the same $C$ works for it. So the index of $A$ in $H_i$ is at most $C$.

*3. A consequence.* Let $S \subseteq G$ be a subgroup such that all its finitely generated subgroups are virtually abelian. The group $G$ is countable, so $S$ is the union of an increasing sequence of finitely generated subgroups. The sequence stops, so $S$ itself is finitely generated and virtually abelian. In particular all virtually abelian subgroups of $G$ are finitely generated, and step 2 holds for them.

*4. Solvable groups.* We use induction on the derived length of $S$. The trivial group is clear. By step 3 we may assume that $S$ is finitely generated. By induction the commutator subgroup $S'$ is finitely generated and virtually abelian. Let $\mathbb{Z}^n$ have the index $k$ in $S'$, and let $A$ be the intersection of all subgroups of index $k$ in $S'$. They are finitely many (@lem:wmet-finitely-many). So $A \cong \mathbb{Z}^n$ has finite index in $S'$, and each automorphism of $S'$ maps $A$ to itself. So $A$ is normal in $S$.

For $s \in S$ and $a \in A$ we have $\ell(sas^{-1}) = \ell(a) = |\tau(a)|$ with the lattice $\tau(A)$ of @thm:catz-flat-torus. Only finitely many elements of $A$ have a given translation length. So conjugation maps a basis of $A$ to only finitely many other ones, and the centralizer $S_0$ of $A$ in $S$ has finite index. As in step 2, $S_0$ maps $Y \times E^n$ to itself and permutes the sets $\{ y \} \times E^n$. The nearest point to $(y, w)$ in $\{ y' \} \times E^n$ is $(y', w)$. So each $s \in S_0$ acts on $E^n$ in the same way for all $y$, and this map is a translation, since it commutes with a lattice. We get a homomorphism $S_0 \to \mathbb{R}^n$ that is injective on $A$. The commutator subgroup $S_0'$ lies in its kernel, so $S_0' \cap A = 1$. But $S_0' \subseteq S'$, and $A$ has finite index in $S'$. So $S_0'$ is finite.

For $x, s \in S_0$ we have $sxs^{-1} \in S_0'x$. So $x$ has only finitely many conjugates in $S_0$, and its centralizer has finite index. The group $S_0$ is finitely generated (@thm:wmet-finite-index), and its centre is the intersection of the centralizers of finitely many generators. So the centre is an abelian subgroup of finite index in $S_0$ and in $S$.
:::

::: solution exr:catz-random-centre
The file `centre.go` in `examples/G17/catzero` has both spaces, and the test `TestCentre` computes these numbers.

| Space | Circumradius | Half of the largest distance |
|---|---|---|
| random tree | $15$ | $15$ |
| $\mathbb{H}^2$ | $2.998$ | $2.996$ |

In the tree the two numbers are equal, as shown in Section 9.9. In $\mathbb{H}^2$ the point $x$ comes from @alg:catz-centre with $10{,}000$ steps for the points near the rim, and $R(x) = 2.9981$. The radius is at least half of the largest distance, which is $2.9963$. So the circumradius lies between these two numbers. With $10^6$ steps $R(x) = 2.9979$.
:::

::: solution exr:catz-lean-cn
The parallelogram law for the vectors $p - x$ and $p - y$ is the claim: their sum is $2(p - m)$, and their difference is $-(x - y)$.

```lean
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (p x y : E) :
    ‖p - midpoint ℝ x y‖ ^ 2 = ‖p - x‖ ^ 2 / 2 + ‖p - y‖ ^ 2 / 2 - ‖x - y‖ ^ 2 / 4 := by
  have h := parallelogram_law_with_norm ℝ (p - x) (p - y)
  have h1 : (p - x) + (p - y) = (2 : ℝ) • (p - midpoint ℝ x y) := by
    rw [midpoint_eq_smul_add, smul_sub, smul_smul]
    norm_num [two_smul]
    abel
  have h2 : (p - x) - (p - y) = -(x - y) := by abel
  rw [h1, h2, norm_smul, norm_neg, Real.norm_ofNat] at h
  linarith
```
:::
