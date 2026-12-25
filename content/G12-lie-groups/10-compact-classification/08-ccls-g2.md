---
title: Octonions and the group G2
---

The smallest exceptional group has the dimension $14$. We can construct it without Lie algebras: it is the group of symmetries of a multiplication on $\mathbb{R}^8$. The complex numbers are pairs of real numbers, and quaternions are pairs of complex numbers. We double once more.

::: definition def:ccls-octonions (Octonions)
The **octonions** are the real vector space $\mathbb{O} = \mathbb{H} \times \mathbb{H}$ with the product
$$ (a, b)(c, d) = (ac - \bar db, \; da + b\bar c) . $$ {#eq:ccls-octonion-product}
The conjugate of $x = (a, b)$ is $\bar x = (\bar a, -b)$, and its norm is $N(x) = |a|^2 + |b|^2$.
:::

::: lean def:ccls-octonions
:::

We write $a$ for $(a, 0)$, and $\ell = (0, 1)$. Then $(a, b) = a + b\ell$, and @eq:ccls-octonion-product says that for $a, b \in \mathbb{H}$
$$ a(b\ell) = (ba)\ell , \qquad (a\ell)b = (a\bar b)\ell , \qquad (a\ell)(b\ell) = -\bar ba . $$ {#eq:ccls-octonion-rules}
Let $e_1, e_2, e_3$ be the quaternions $i, j, k$, and let $e_4 = \ell$, $e_5 = i\ell$, $e_6 = j\ell$, $e_7 = k\ell$. Each $e_i$ has the square $-1$, and different ones anticommute. The other products are in @fig:ccls-fano.

::: figure fig:ccls-fano {fig=g12-ccls-fano width=0.6}
The products of the seven units. The seven lines, one of them drawn as a circle, are the triples $(1,2,3)$, $(1,4,5)$, $(1,7,6)$, $(2,4,6)$, $(2,5,7)$, $(3,4,7)$ and $(3,6,5)$. For two points $i$, $j$ that follow each other along the arrows, $e_ie_j$ is the third unit of the line. Against the arrows it is the negative of that unit.
:::

::: pitfall pit:ccls-not-associative (The product is not associative)
From the figure, $(e_1e_2)e_4 = e_3e_4 = e_7$, but $e_1(e_2e_4) = e_1e_6 = -e_7$. So brackets matter.
:::

A weaker rule survives. Let $\langle\ , \ \rangle$ be the standard scalar product on $\mathbb{O} = \mathbb{R}^8$, so $N(x) = \langle x, x\rangle$. An octonion is imaginary if it is orthogonal to $1$, so if $\bar x = -x$.

::: lemma lem:ccls-octonion-rules (Rules for octonions) {lean="none: this library has stated only part 1, on the norm and the conjugate of a product"}
For all $x, y, z \in \mathbb{O}$:

1. $N(xy) = N(x)N(y)$ and $\overline{xy} = \bar y\bar x$;
2. $\langle xy, z\rangle = \langle y, \bar xz\rangle$, and $\bar x(xy) = N(x)y = (yx)\bar x$;
3. if $x$ and $y$ are imaginary and orthogonal, then $xy = -yx$ is imaginary and orthogonal to $x$ and $y$, and $x(yz) = -y(xz)$.
:::

::: proof
*Part 1.* For $x = (a, b)$ and $y = (c, d)$ the mixed terms in $N(xy)$ are $-2\operatorname{Re}(ac\,\bar bd)$ and $2\operatorname{Re}(da\,c\bar b)$. The real part of a product of quaternions does not change if we move the last factor to the front. So the two terms cancel, and the rest is $(|a|^2 + |b|^2)(|c|^2 + |d|^2)$. And $\bar y\bar x = (\bar c, -d)(\bar a, -b) = (\bar c\bar a - \bar bd, -b\bar c - da) = \overline{xy}$.

*Part 2.* If we replace $x$ and $y$ in $N(xy) = N(x)N(y)$ by sums and compare the mixed terms, we get $\langle xy, x'y'\rangle + \langle x'y, xy'\rangle = 2\langle x, x'\rangle\langle y, y'\rangle$. For $x' = 1$ this is $\langle xy, y'\rangle = \langle y, (2\langle x, 1\rangle - x)y'\rangle$, and $2\langle x, 1\rangle - x = \bar x$. For $x' = x$ we get $\langle\bar x(xy), y'\rangle = \langle xy, xy'\rangle = N(x)\langle y, y'\rangle$ for all $y'$. The other equation follows by conjugation.

*Part 3.* If we replace $x$ by $x + y$ in $\bar x(xz) = N(x)z$, then the mixed terms give
$$ \bar x(yz) + \bar y(xz) = 2\langle x, y\rangle z . $$ {#eq:ccls-polar}
For orthogonal imaginary $x$ and $y$ this is $x(yz) = -y(xz)$, and $z = 1$ gives $xy = -yx$. By part 2 we have $\langle xy, 1\rangle = \langle y, \bar x\rangle = 0$ and $\langle xy, x\rangle = \langle y, N(x)\rangle = 0$, and the same holds for $y$ because $xy = -yx$.
:::

## Symmetries

An automorphism of $\mathbb{O}$ is a bijective real linear map $g$ with $g(xy) = g(x)g(y)$. How many are there? Orthonormal imaginary octonions $u$, $v$, $w$ form a basic triple if $w$ is also orthogonal to $uv$. For example $(e_1, e_2, e_4)$ is one.

::: lemma lem:ccls-basic-triples (Basic triples) {lean="none: the proof is long and is left to a later pass"}
For each basic triple $(u, v, w)$ there is exactly one automorphism $g$ of $\mathbb{O}$ with $g(e_1) = u$, $g(e_2) = v$ and $g(e_4) = w$.
:::

::: proof
Products of $e_1, e_2, e_4$ give all units, so there is at most one $g$. Let $B$ be the span of $1, u, v, uv$. By @lem:ccls-octonion-rules we have $u^2 = v^2 = (uv)^2 = -1$, $uv = -vu$, $u(uv) = -v$ and $(uv)v = -u$. These are the rules of $i, j, k$. So there is an isomorphism $a \mapsto a'$ from $\mathbb{H}$ to $B$ with $i' = u$ and $j' = v$. For $b, c \in B$ we have $\langle bw, c\rangle = \langle w, \bar bc\rangle = 0$, so $Bw$ is orthogonal to $B$. Hence $g(a + b\ell) = a' + b'w$ is a bijective linear map. It keeps products if @eq:ccls-octonion-rules holds for $w$ in the place of $\ell$, and for $a, b \in B$.

First, $wb = \bar bw$ for $b \in B$, because $w$ commutes with $1$ and anticommutes with $u, v, uv$. For the first rule let $a$ be imaginary, since the rule holds for a real $a$. By part 3 of the lemma $a(bw) = a(w\bar b) = -w(a\bar b) = -(b\bar a)w = (ba)w$. The conjugate of $bw$ is $-bw$. So conjugation turns the first rule into $(bw)\bar a = (ba)w$, which is the second rule. For the third one we use @eq:ccls-polar with $x = -aw$, $y = w$ and $z = b$. It gives $(aw)(wb) = -w((aw)b) - 2\operatorname{Re}(a)b$. By the second rule $(aw)b = (a\bar b)w = w(b\bar a)$, and $w(w(b\bar a)) = -b\bar a$. So $(aw)(wb) = b(\bar a - 2\operatorname{Re}a) = -ba$. With $\bar b$ for $b$ we get $(aw)(bw) = -\bar ba$.
:::

So the group is as large as the set of the basic triples. We can count its dimension: $u$ lies in a sphere $S^6$, then $v$ in a sphere $S^5$, and $w$ in a sphere $S^3$. This gives $6 + 5 + 3 = 14$.

::: theorem thm:ccls-g2 (The group $G_2$) {lean="none: the statement uses the Lie group structure of the automorphism group of the octonions, which this library has not defined yet"}
The group $\operatorname{Aut}(\mathbb{O})$ is a compact, connected and simply connected Lie group of dimension $14$ with a trivial center. Its root system has the type $G_2$. It acts transitively on the unit sphere $S^6$ of the imaginary octonions, and the subgroup that fixes a point of $S^6$ is isomorphic to $SU(3)$.
:::

::: proof
The plan is this. We show that the group is closed in $O(7)$, find the subgroup of a point, and read everything else from the sphere $S^6$.

*A closed subgroup of $O(7)$.* Let $x = r + y$ with $r$ real and $y$ imaginary. Then $x^2 = r^2 - N(y) + 2ry$. So $x$ is imaginary exactly if $x^2$ is a real number $\le 0$. An automorphism $g$ fixes $1$, so it keeps the space of the imaginary octonions, and there $N(y) = -y^2$. So $g$ acts on $\mathbb{R}^7$ by an orthogonal map. The equations $g(xy) = g(x)g(y)$ are closed conditions. So $G = \operatorname{Aut}(\mathbb{O})$ is a compact Lie group (@thm:gsub-closed-subgroup). Each unit vector $u \in S^6$ belongs to a basic triple, so $G$ acts transitively on $S^6$.

*The subgroup $G_u$ that fixes $u$.* Let $E$ be the space orthogonal to $1$ and $u$, of dimension $6$. By @lem:ccls-octonion-rules the map $x \mapsto ux$ keeps lengths, maps $E$ to itself, and has the square $-1$. So $E$ is a complex vector space of dimension $3$, where $i$ acts by $u$. It has the Hermitian scalar product $h(x, y) = \langle x, y\rangle + i\langle x, uy\rangle$, linear in $x$. An element of $G_u$ keeps $h$. We claim that its determinant is $1$. For $v, w \in E$ let $v \times w$ be the orthogonal projection of $vw$ to $E$. Then $v \times w = -w \times v$, and $u(vw) = -v(uw)$ shows that this product is conjugate-linear in $w$, and so in $v$. So $\omega(z, v, w) = h(z, v \times w)$ is complex linear in all three variables. It is $0$ for $v = w$. For $z = v$ it is $0$ too, because $\langle v, vw\rangle = N(v)\langle 1, w\rangle = 0$ and $\langle v, u(vw)\rangle = -N(v)\langle 1, uw\rangle = 0$. So $\omega$ is an alternating form of degree $3$ on $E \cong \mathbb{C}^3$. It is not $0$: for a basic triple $(u, v, w)$ the product $vw$ is in $E$, and $\omega(vw, v, w) = N(vw) = 1$. An element $g \in G_u$ keeps $\omega$ and multiplies it by $\det g$. So $\det g = 1$, and $G_u$ is a subgroup of $SU(E)$.

A pair $v, w$ of unit vectors in $E$ has $h(v, w) = 0$ exactly if $(u, v, w)$ is a basic triple. By @lem:ccls-basic-triples exactly one element of $G_u$ takes one such pair to another one. The same holds for $SU(E)$, because the determinant fixes the image of the third vector. As $G_u \subseteq SU(E)$, the two groups are equal.

*The topology.* By @prop:gsub-orbit $G/G_u$ is diffeomorphic to $S^6$. So $\dim G = 8 + 6 = 14$. The orbits of the identity component of $G$ on $S^6$ are open, so this component acts transitively too. Since $G_u$ is connected, $G$ is connected. The exact sequence $\pi_1(SU(3)) \to \pi_1(G) \to \pi_1(S^6)$ of @thm:gsub-exact-sequence shows that $\pi_1(G) = 0$.

*The roots.* Let $T$ be a maximal torus of $G_u \cong SU(3)$, with the weights $\theta_1, \theta_2, \theta_3$ on $E$, where $\theta_1 + \theta_2 + \theta_3 = 0$. On $\mathbb{R}^7$ only the multiples of $u$ are fixed by $T$. So an element of $G$ that commutes with $T$ takes $u$ to $\pm u$. As $Z_G(T)$ is connected (@thm:mtor-centralizer), it fixes $u$. So $Z_G(T)$ is the centralizer of $T$ in $SU(3)$, which is $T$, and $T$ is a maximal torus of $G$. The rank is $2$, and there are $14 - 2 = 12$ roots. $G$ is semisimple by @cor:ccls-semisimple. By @thm:rsys-rank-two the only root system of rank $2$ with $12$ roots is $G_2$. The center is trivial by @prop:ccls-centers.
:::

The roots are easy to write down. Six of them are the roots $\theta_j - \theta_k$ of $SU(3)$. The others are the weights of $T$ on the tangent space $E$ of $S^6$ at $u$, which are $\pm\theta_1, \pm\theta_2, \pm\theta_3$ (@fig:ccls-g2).

::: figure fig:ccls-g2 {fig=g12-ccls-g2 width=1.0}
Left: the $12$ roots of $G_2$. The six long roots are the roots of the subgroup $SU(3)$ that fixes $u$. The six short roots are the weights on the tangent space of $S^6$. Right: the seven weights $0, \pm\theta_j$ on the imaginary octonions.
:::

This proves without Serre's theorem that a simple complex Lie algebra of the type $G_2$ exists: it is $\mathfrak{g}_{\mathbb{C}}$. The Lie algebra $\mathfrak{g}$ of $\operatorname{Aut}(\mathbb{O})$ consists of the derivations of $\mathbb{O}$, the linear maps $D$ with $D(xy) = D(x)y + xD(y)$. The other exceptional groups are also related to the octonions, but in a less direct way [@baez2002].

::: check chk:ccls-g2
1. Compute $(e_2e_5)e_3$ and $e_2(e_5e_3)$.
2. Why is $\operatorname{Aut}(\mathbb{H}) \cong SO(3)$ connected? What replaces the basic triples?
3. Which subgroup of $G_2$ fixes both $e_1$ and $e_2$?
4. How many elements of $S^6$ does the maximal torus $T$ of $G_u$ fix?
:::
