---
title: Transitive and regular actions
---

A transitive action hides a subgroup, the stabilizer of a point. This section shows that the subgroup determines the action. Then it asks a question about symmetry of a second kind: which permutations of $X$ commute with every element of $G$?

## An action is a subgroup

The group $S_3$ acts on the three points $1, 2, 3$. It also acts on its three transpositions by conjugation. Send the point $k$ to the transposition that fixes $k$. This map is a bijection, and it turns the first action into the second one: if $g$ moves $k$ to $l$, then $g$ conjugates the transposition that fixes $k$ into the one that fixes $l$. So the two actions differ only in the names of the points.

::: definition def:prim-equivalent (Equivalent actions) {lean="none: Mathlib has equivariant bijections, and no separate word for equivalent actions"}
Two actions of a group $G$ on sets $X$ and $Y$ are *equivalent* if there is a bijection $f \colon X \to Y$ with $f(gx) = g f(x)$ for all $g \in G$ and all $x \in X$.
:::

An equivalence keeps every number that an action has: the lengths of orbits, the fixed points of each element, the order of each stabilizer. In fact $G_x = G_{f(x)}$, because $gx = x$ says the same as $gf(x) = f(x)$.

::: proposition prop:prim-cosets (Transitive actions and subgroups) {lean="none: Mathlib has the map of part 1 as an equivalence from the quotient to the orbit"}
Let $G$ be a group.

1. If $G$ acts transitively on $X$ and $x \in X$, then the map $gG_x \mapsto gx$ is an equivalence from the action on the cosets $G/G_x$ to the action on $X$.
2. For subgroups $H$ and $K$ of $G$, the actions on $G/H$ and on $G/K$ are equivalent if and only if $H$ and $K$ are conjugate in $G$.
:::

::: proof
For 1, we have $gx = hx$ if and only if $h^{-1}g \in G_x$, and this says $gG_x = hG_x$. So the map is well defined and injective. It is onto since the action is transitive. The element $a$ sends $gG_x$ to $agG_x$, whose image is $agx = a(gx)$.

For 2, let $f \colon G/H \to G/K$ be an equivalence, and let $f(H) = aK$. The stabilizer of the coset $H$ is $H$. The stabilizer of $aK$ is $aKa^{-1}$, by @lem:prim-transitive. An equivalence keeps stabilizers, so $H = aKa^{-1}$. Conversely, let $H = aKa^{-1}$ and define $f(gH) = gaK$. If $h \in H$, then $h = aka^{-1}$ with $k \in K$, and $gha K = gakK = gaK$. So $f$ is well defined. The map $gK \mapsto ga^{-1}H$ is well defined for the same reason, and it is the inverse of $f$. Finally, $f(b \cdot gH) = bgaK = b f(gH)$.
:::

So the transitive actions of $G$, up to equivalence, correspond to the conjugacy classes of subgroups of $G$. To list the first ones, list the second ones. The group $S_3$ has four classes of subgroups, of the orders 1, 2, 3 and 6. It has four transitive actions, on 6, 3, 2 and 1 points.

::: pitfall pit:prim-same-size (Two actions on sets of the same size)
Transitive actions of one group on sets of the same size need not be equivalent. Let $V = \{1, a, b, c\}$ be the Klein four-group. It acts on the cosets of $\langle a \rangle$ and on the cosets of $\langle b \rangle$, two points each time. In the first action $a$ fixes both points, and in the second one it moves them. The subgroups $\langle a \rangle$ and $\langle b \rangle$ are different, and in an abelian group different subgroups are never conjugate.
:::

## Actions without fixed points

The six rotations of a regular hexagon act on its corners, and for each two corners there is exactly one rotation from the first to the second. The two rotations by $0$ and $180$ degrees also have a clear action: every point moves, unless every point stays.

::: definition def:prim-regular (Semiregular and regular actions) {lean="none: Mathlib has free actions, for which it uses another name"}
An action of $G$ on $X$ is a **semiregular action** if $G_x = 1$ for every $x \in X$. It is a **regular action** if it is semiregular and transitive.
:::

In words, an action is semiregular if no element other than 1 has a fixed point. By the orbit-stabilizer theorem every orbit of a semiregular action has $|G|$ points, so $|G|$ divides $|X|$. If the action is regular, then $|G| = |X|$. More precisely: a transitive action is regular if and only if $|G| = |X|$, and a semiregular action is regular if and only if $|G| = |X|$. Both statements are used often. The action of $D_6$ on the corners of a hexagon is not semiregular, since a reflection through two corners fixes both.

By @prop:prim-cosets every regular action of $G$ is equivalent to one model, the action on the cosets of the trivial subgroup. This is the action of $G$ on itself. There are two natural ways to write it. For $a, b \in G$ let

$$
\lambda_a(x) = ax, \qquad \rho_b(x) = xb^{-1} \qquad (x \in G) .
$$ {#eq:prim-translations}

The *left translations* $\lambda_a$ form the permutation group $\lambda(G)$, and the *right translations* $\rho_b$ form $\rho(G)$. The inverse in $\rho_b$ is necessary for $\rho_b \rho_c = \rho_{bc}$. Both groups are regular on $G$. They commute, since $a(xb^{-1}) = (ax)b^{-1}$. @fig:prim-regular shows them for $S_3$.

::: figure fig:prim-regular {fig=a15-prim-regular width=0.95}
The group $S_3$ as a Cayley graph for $a = (1\ 2\ 3)$, solid arrows from $x$ to $xa$, and $b = (1\ 2)$, dashed lines from $x$ to $xb$. Left: the thick arrows show the left translation $x \mapsto bx$. It carries the whole graph to itself and exchanges the two triangles. Right: the thick arrows show the right translation $x \mapsto xb$. It moves each point along its dashed line, and it turns the solid arrows of a triangle round.
:::

A left translation $\lambda_g$ respects the arrows of the Cayley graph (@def:cos-cayley-graph), because it sends the arrow from $x$ to $xs$ to the arrow from $gx$ to $gxs$. The arrows are nothing but right translations drawn on paper. So the picture shows why permutations that commute with a group are its symmetries of a second kind. The next theorem finds all of them for any transitive group.

## The permutations that commute with a transitive group

::: theorem thm:prim-centralizer (The centralizer of a transitive group) {lean="none: not in Mathlib in this form"}
Let $G$ be a transitive subgroup of $\operatorname{Sym}(X)$, let $C$ be the centralizer of $G$ in $\operatorname{Sym}(X)$, and let $x \in X$. Then $C$ is semiregular, and $C \cong N_G(G_x)/G_x$.
:::

::: proof
Let $c \in C$ fix a point $y$. For each $g \in G$ we get $c(gy) = g(cy) = gy$. Since $G$ is transitive, $c$ fixes every point, and $c = 1$. So $C$ is semiregular.

Now we build a homomorphism from $N = N_G(G_x)$ onto $C$. An element $c \in C$ is determined by the image of $x$, and this image must be $n^{-1}x$ for some $n \in G$. For $n \in N$ we try
$$
c_n(gx) = g n^{-1} x \qquad (g \in G) .
$$ {#eq:prim-centralizer-map}
Is this well defined? If $gx = hx$, then $h = gk$ with $k \in G_x$. Then $hn^{-1}x = g n^{-1} (nkn^{-1}) x = gn^{-1}x$, because $nkn^{-1} \in G_x$. This is the place where $n$ must normalize $G_x$. The map $c_n$ commutes with $G$, as $c_n(agx) = agn^{-1}x = a \, c_n(gx)$. Next, $c_n(c_m(gx)) = c_n(gm^{-1}x) = gm^{-1}n^{-1}x = c_{nm}(gx)$. Hence $c_n c_{n^{-1}} = c_1 = 1$, so each $c_n$ is a permutation, and $n \mapsto c_n$ is a homomorphism $N \to C$. Its kernel has the $n \in N$ with $n^{-1}x = x$, and this is $G_x$.

It remains to show that every $c \in C$ is some $c_n$. Choose $n \in G$ with $cx = n^{-1}x$. For $k \in G_x$ we have $kn^{-1}x = kcx = ckx = cx = n^{-1}x$. So $nkn^{-1}$ fixes $x$. This shows $nG_xn^{-1} \subseteq G_x$, and both sides have the same order, so $n \in N$. Finally $c(gx) = gcx = gn^{-1}x = c_n(gx)$ for all $g$. The first isomorphism theorem gives $N/G_x \cong C$.
:::

Which points can be the image of $x$ under $C$? The proof says: the points $n^{-1}x$ with $n \in N_G(G_x)$. These are exactly the points that $G_x$ fixes, since $G_x \le G_{gx} = gG_xg^{-1}$ means that $g$ normalizes $G_x$. As $C$ is semiregular, its order is the number of points that $G_x$ fixes.

::: example ex:prim-hexagon-centralizer (The hexagon)
Let $D_6$ act on the corners $0, 1, \dots, 5$ of a hexagon. The stabilizer of the corner 0 has order 2 and contains the reflection $t \mapsto -t$. It fixes 0 and 3. So the centralizer of $D_6$ in $S_6$ has two elements, the identity and one that exchanges 0 and 3. It is the rotation $t \mapsto t + 3$. For $S_n$ with $n \ge 3$ the stabilizer of a point fixes no other point, and only the identity commutes with all of $S_n$. For the shuffle group of Section 1.1 the same argument gives the trivial centralizer.
:::

If $G$ is regular, then $G_x = 1$ and $N_G(G_x) = G$. So the centralizer of $\lambda(G)$ in $\operatorname{Sym}(G)$ has the order $|G|$. It contains $\rho(G)$, which has the same order. Hence the permutations that commute with all left translations are the right translations, and no others.

## The holomorph

We go one step further and ask for the permutations of $G$ that normalize $\lambda(G)$. Among them are the elements of $\operatorname{Aut}(G)$, since for $\alpha \in \operatorname{Aut}(G)$

$$
\alpha \lambda_a \alpha^{-1}(x) = \alpha(a \, \alpha^{-1}(x)) = \alpha(a) x = \lambda_{\alpha(a)}(x) .
$$ {#eq:prim-aut-normalizes}

::: definition def:prim-holomorph (Holomorph) {lean="none: Mathlib has the semidirect product and no name for this one"}
The **holomorph** of a group $G$ is the semidirect product $\operatorname{Hol}(G) = G \rtimes \operatorname{Aut}(G)$, in which $\alpha \in \operatorname{Aut}(G)$ acts on $G$ by $g \mapsto \alpha(g)$.
:::

::: theorem thm:prim-holomorph (The holomorph as a normalizer) {lean="none: not in Mathlib"}
Let $M$ be the normalizer of $\lambda(G)$ in $\operatorname{Sym}(G)$. Then $M = \{\lambda_a \alpha : a \in G, \ \alpha \in \operatorname{Aut}(G)\}$. The stabilizer of the point $1$ in $M$ is $\operatorname{Aut}(G)$, and $M \cong \operatorname{Hol}(G)$. The group $M$ contains $\rho(G)$.
:::

::: proof
By @eq:prim-aut-normalizes every product $\lambda_a \alpha$ normalizes $\lambda(G)$. Conversely, let $f \in M$ and $a = f(1)$. Then $h = \lambda_a^{-1} f$ lies in $M$ and fixes 1. We show that $h$ is an automorphism of $G$. For $b \in G$ the permutation $h \lambda_b h^{-1}$ is a left translation, say $\lambda_{\beta(b)}$. Conjugation by $h$ is an automorphism of $\lambda(G)$, so $\beta \in \operatorname{Aut}(G)$. Apply $h\lambda_b = \lambda_{\beta(b)}h$ to the point 1. Since $h(1) = 1$, this gives $h(b) = \beta(b)$. So $h = \beta$ is an automorphism, and $f = \lambda_a h$ has the required form.

An element $\lambda_a \alpha$ sends 1 to $a$. So the stabilizer of 1 in $M$ is $\operatorname{Aut}(G)$, and $\lambda(G) \cap \operatorname{Aut}(G) = 1$. Hence $\operatorname{Aut}(G)$ is a complement of the normal subgroup $\lambda(G)$ in $M$. With @eq:prim-aut-normalizes and @thm:sdp-internal-semidirect we get $M \cong G \rtimes \operatorname{Aut}(G)$.

Let $c_b(x) = bxb^{-1}$. Then $\lambda_{b^{-1}} c_b (x) = xb^{-1} = \rho_b(x)$, so $\rho(G) \le M$.
:::

::: example ex:prim-holomorph-cyclic (Affine maps)
For $G = \mathbb{Z}/n$ the automorphisms are the maps $x \mapsto ux$ with $u \in U(n)$, by @prop:hom-aut-cyclic. So the holomorph consists of the maps $x \mapsto ux + b$, and it has $n\varphi(n)$ elements. For $n = 7$ these are 42 maps. For $n = 6$ we get only 12 maps, $x \mapsto \pm x + b$, and this is $D_6$ on the corners of the hexagon.

For $V = \mathbb{Z}/2 \times \mathbb{Z}/2$ every permutation of the three nonzero elements is an automorphism. So $|\operatorname{Hol}(V)| = 4 \cdot 6 = 24$, and $\operatorname{Hol}(V)$ is all of $\operatorname{Sym}(V) \cong S_4$.
:::

::: check chk:prim-actions
1. How many transitive actions has the cyclic group of order 12, up to equivalence? Which of them are faithful?
2. The dihedral group $D_5$ acts on the corners of a pentagon. Find its centralizer in $S_5$.
3. A permutation $f$ of $\mathbb{Z}/5$ satisfies $f(x + 1) = f(x) + 2$ for all $x$. What is $f$, and why does it lie in the holomorph?
:::
