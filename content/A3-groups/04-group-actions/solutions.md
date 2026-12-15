---
title: Solutions
---

## Check yourself

::: answer chk:act-actions
1. Not in general. It gives $g \cdot (h \cdot x) = g^{-1}h^{-1}x = (hg)^{-1}x$, while $(gh) \cdot x = (gh)^{-1} x = h^{-1}g^{-1}x$. The two agree for all $g$ and $h$ only when $G$ is abelian.
2. $0 \cdot x = x$, and $j \cdot (k \cdot x) = x + k + j = (j + k) \cdot x$. Only $k = 0$ fixes every $x$, so the kernel is $\{0\}$.
3. $r \mapsto (1\ 2\ 3\ 4)$ and $s \mapsto (2\ 4)$.
4. The diagonals are $\{1, 3\}$ and $\{2, 4\}$. The rotation $r$ swaps them, and $r^2$, $s = (2\ 4)$ and $r^2 s = (1\ 3)$ keep each of them. So the kernel is $\{e, r^2, s, r^2 s\}$, of order 4.
:::

::: answer chk:act-orbits
1. $\{1, 3\}$, $\{2, 4, 5\}$ and $\{6\}$.
2. Each of the two diagonal reflections fixes two opposite corners, so $G_1 = \{e, s\}$ with $s = (2\ 4)$, and $G_2 = \{e, r^2 s\}$ with $r^2 s = (1\ 3)$. Since $r \cdot 1 = 2$, part 2 says $G_2 = r G_1 r^{-1} = \{e, rsr^{-1}\}$, and indeed $rsr^{-1} = r^2 s$.
3. Yes: the powers of $r$ already take 1 to every corner. The action of $\langle r^2 \rangle$ is not transitive; its orbits are $\{1, 3\}$ and $\{2, 4\}$.
:::

::: answer chk:act-orbit-stabilizer
1. $12/4 = 3$.
2. The orbit is the set of all 3 axes, since the quarter turns about the other axes move the vertical axis to each horizontal one. The stabilizer has the 4 turns about the vertical axis, the 2 half turns about the horizontal face axes and the 2 half turns about the horizontal edge axes, so 8 elements, and $24 = 3 \cdot 8$.
3. No. The orbit would have 6 points, and 6 does not divide 8 (@cor:act-orbit-divides).
:::

::: answer chk:act-cayley
1. Adding 2 sends $0, 1, 2, 3$ to $2, 3, 0, 1$, so it is $(1\ 3)(2\ 4)$.
2. The kernel is the intersection of the conjugates of $H$. They are $\langle (1\ 2) \rangle$, $\langle (1\ 3) \rangle$ and $\langle (2\ 3) \rangle$, which meet in $\{e\}$. So the action is faithful, and $S_3$ acts on its three cosets as all of $S_3$.
3. Index 2 is the smallest prime that divides 10, so @cor:act-smallest-prime-index (or @prop:hom-index-two) applies. A subgroup of index 5 has order 2, and in $D_5$ the subgroup $\{e, s\}$ is not normal, since $rsr^{-1} = r^2 s \neq s$.
:::

::: answer chk:act-class-equation
1. $Z(Q_8) = \{1, -1\}$, and the other classes are $\{i, -i\}$, $\{j, -j\}$ and $\{k, -k\}$. So $8 = 2 + 2 + 2 + 2$.
2. $C_{D_4}(s) = \{e, r^2, s, r^2 s\}$, of index 2, and the class of $s$ is $\{s, r^2 s\}$.
3. No. Then $G/Z(G)$ would have order 3, so it would be cyclic, and $G$ would be abelian (@exr:hom-center-cyclic-quotient). But then $Z(G) = G$ has order 27.
4. The size of every class divides the order of the group, by @prop:act-class-size, and 3 does not divide 10.
:::

::: answer chk:act-counting
1. $(16 + 2 + 4 + 2)/4 = 6$. It is the same count as for the grid, since a quarter turn of the grid moves the four cells in one 4-cycle, like the turn of a necklace.
2. $(81 + 3 + 9 + 3)/4 = 96/4 = 24$.
3. The identity has 4 cycles on the faces. The 8 turns by a third about an axis through a corner and the opposite face have 2 cycles. The 3 half turns about axes through the midpoints of opposite edges have 2 cycles. So the count is $(16 + 8 \cdot 4 + 3 \cdot 4)/12 = 60/12 = 5$: the number of red faces, from 0 to 4, decides the colouring.
:::

::: answer chk:act-cauchy
1. Yes, by Cauchy's theorem, since 7 divides 35. Cauchy's theorem does not decide the question for 35, which is not prime. Chapter 5 shows that every group of order 35 is cyclic, so the answer is yes.
2. An orbit of size 2 is $\{(a, a^{-1}), (a^{-1}, a)\}$ for an element $a$ with $a \neq a^{-1}$, that is, an element of order greater than 2.
3. An odd number, since the count is congruent to $-1$ modulo 2. The cyclic group $\mathbb{Z}/10$ has 1 element of order 2, and $D_5$ has 5.
:::

## Exercises

::: solution exr:act-orbits-examples
1. The orbits are $\{1, 2, 3\}$, $\{4, 5\}$ and $\{6\}$. The group has order 6, and $g^k$ fixes 1 exactly when $3 \mid k$, so the stabilizer is $\{e, g^3\} = \{e, (4\ 5)\}$. Then $6 = 3 \cdot 2$.
2. The orbits are the circles about the origin and the origin itself. The stabilizer of $(1, 0)$ is the identity only.
3. The orbits are $\{0\}$ and $\mathbb{R}^2 \setminus \{0\}$. The stabilizer of $(1, 0)$ is the set of the invertible matrices $\begin{pmatrix} 1 & b \\ 0 & d \end{pmatrix}$ with $d \neq 0$.
4. One orbit, all four edges. The stabilizer of the top edge is the identity and the reflection in the vertical axis, and $8 = 4 \cdot 2$.
:::

::: solution exr:act-classes-d4
$C_{D_4}(r) = \langle r \rangle$, of index 2; the class of $r$ is $\{r, r^3\}$. $C_{D_4}(r^2) = D_4$, of index 1, since $r^2$ is in the center. $C_{D_4}(s) = \{e, r^2, s, r^2 s\}$, of index 2; the class of $s$ is $\{s, r^2 s\}$.
:::

::: solution exr:act-tetrahedron
On the corners: the orbit has 4 points. The stabilizer of a corner is the 3 turns about the axis through that corner and the centre of the opposite face, so the order is $4 \cdot 3 = 12$. On the faces the count is the same, with the same axes. On the edges: the orbit has 6 points. The stabilizer of an edge is the identity and the half turn about the axis through its midpoint and the midpoint of the opposite edge. So the order is $6 \cdot 2 = 12$.
:::

::: solution exr:act-check-action
1. An action: $eA = A$ and $g(hA) = (gh)A$.
2. An action, as in @pit:act-right-multiplication.
3. An action: $0$ moves nothing, and moving by $t$ and then by $s$ moves by $s + t$.
4. An action: $s \cdot (t \cdot (x, y)) = (x + ty + sy, y) = (s + t) \cdot (x, y)$. Each $t$ acts by a shear.
5. An action, since $a^2 b^2 x = (ab)^2 x$ and $1^2 x = x$. It is not faithful: $-1$ acts as the identity, and the kernel is $\{1, -1\}$.
:::

::: solution exr:act-necklaces-count
$N(5, 3) = (3^5 + 4 \cdot 3)/5 = 255/5 = 51$, which is the prime formula $(k^p + (p - 1)k)/p$. $N(6, 3) = (3^6 + 3 + 3^2 + 3^3 + 3^2 + 3)/6 = 780/6 = 130$.
:::

::: solution exr:act-cube-faces
1. A rotation other than the identity moves some face, so it fixes no colouring with six different colours. Burnside gives $6!/24 = 720/24 = 30$.
2. The identity fixes $\binom{6}{3} = 20$ colourings. A fixed colouring is a union of cycles, with 3 faces in all. The quarter turns have cycles of sizes $1, 1, 4$: none. The half turns about face axes have $1, 1, 2, 2$: 4 each, 12 in all. The turns about corner axes have $3, 3$: 2 each, 16 in all. The half turns about edge axes have $2, 2, 2$: none. So the count is $(20 + 12 + 16)/24 = 2$: either the three red faces meet at a corner, or two of them are opposite.
:::

::: solution exr:act-normalizers-s4
$N(\langle (1\ 2\ 3) \rangle)$ is the group of the permutations of $\{1, 2, 3\}$, of order 6, so there are $24/6 = 4$ conjugates; they hold the 8 three-cycles, two each. $N(\langle (1\ 2\ 3\ 4) \rangle)$ is the copy of $D_4$ generated by $(1\ 2\ 3\ 4)$ and $(1\ 3)$, of order 8, so there are 3 conjugates, which hold the 6 four-cycles. $C((1\ 2)) = \{e, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$, of order 4, so there are $24/4 = 6$ conjugates of $\langle (1\ 2) \rangle$, one for each transposition. For a subgroup of order 2 the normalizer is the centralizer of its generator.
:::

::: solution exr:act-order-p-cubed
1. By @prop:act-p-group-center, $|Z(G)|$ is $p$, $p^2$ or $p^3$. It is not $p^3$, since $G$ is not abelian. If it were $p^2$, then $G/Z(G)$ would have order $p$ and be cyclic, and $G$ would be abelian by @exr:hom-center-cyclic-quotient.
2. $G/Z(G)$ has order $p^2$, so it is abelian by @cor:act-order-p-squared, and it is not cyclic by @exr:hom-center-cyclic-quotient. So every element other than the identity has order $p$. Pick $a \neq e$ and $b \notin \langle a \rangle$. The two subgroups $\langle a \rangle$ and $\langle b \rangle$ of order $p$ meet only in $e$, so $(i, j) \mapsto a^i b^j$ is a homomorphism $\mathbb{Z}/p \times \mathbb{Z}/p \to G/Z(G)$ with trivial kernel. Both sides have $p^2$ elements, so it is an isomorphism.
3. $Z(D_4) = \{e, r^2\}$, and $D_4/Z(D_4)$ has four elements of order at most 2. $Z(Q_8) = \{1, -1\}$, and $Q_8/\{1, -1\}$ is the Klein four-group (@chk:hom-quotients).
:::

::: solution exr:act-heisenberg
Write $M(a, b, c)$ for the matrix. Multiplying out gives $M(a, b, c) M(a', b', c') = M(a + a', b + b', c + c' + ab')$.

1. There are $p$ choices for each of $a$, $b$, $c$. $M(1, 0, 0) M(0, 1, 0) = M(1, 1, 1)$, but $M(0, 1, 0) M(1, 0, 0) = M(1, 1, 0)$.
2. The product formula shows that $M(a, b, c)$ commutes with $M(x, y, z)$ exactly when $ay = xb$. This holds for all $x, y$ exactly when $a = b = 0$.
3. A computation gives $M(x, y, z) M(a, b, c) M(x, y, z)^{-1} = M(a, b, c + xb - ya)$. If $(a, b) \neq (0, 0)$, then $xb - ya$ takes every value in $\mathbb{Z}/p$, so the class of $M(a, b, c)$ is the set of the $p$ matrices $M(a, b, c')$. There are $p^2 - 1$ such classes, and $p^3 = p + (p^2 - 1) p$.
4. For $p = 2$: $8 = 2 + 2 + 2 + 2$, the same as $D_4$, which is $8 = 1 + 1 + 2 + 2 + 2$ with the two central classes taken together. In fact $H \cong D_4$ for $p = 2$.
:::

::: solution exr:act-cube-axes-s3
1. A quarter turn about the vertical axis swaps the two horizontal axes and fixes the vertical one, so the image has a transposition. A turn by a third about a corner axis permutes the three axes in a 3-cycle. A transposition and a 3-cycle generate $S_3$.
2. By the first isomorphism theorem the kernel has $24/6 = 4$ elements. The identity and the three half turns about the face axes keep each axis, so they are the kernel.
3. On the four diagonals the three half turns about face axes act as the products of two disjoint transpositions, by @ex:act-cube-s4. So the kernel is the normal subgroup $V$, and $S_4/V \cong S_3$, as in @ex:hom-s4-mod-v.
:::

::: solution exr:act-necklaces-compute
1. For $n = 1, \dots, 12$ the counts are $2, 3, 4, 6, 8, 14, 20, 36, 60, 108, 188, 352$, and they agree with @eq:act-necklaces. Generate $\mathbb{Z}/n$ by the turn $i \mapsto i + 1 \bmod n$, take `Elements`, apply `Induced` with $k = 2$ to each element, and call `CountOrbits`.
2. Add the reflection $i \mapsto -i \bmod n$ as a second generator. There are 13 bracelets. The necklaces of the strings $001011$ and $001101$, with three dark beads that are not evenly spread, are mirror images of each other and become one bracelet. Every other necklace is its own mirror image.
:::

::: solution exr:act-smallest-prime-proof
1. $K \subseteq H$, so $[G : K] = [G : H][H : K] = p \, [H : K]$. The group $G/K$ is isomorphic to a subgroup of $S_p$, so $[G : K]$ divides $p!$ by Lagrange's theorem.
2. Divide by $p$: $[H : K]$ divides $(p - 1)!$. And $[H : K]$ divides $|H|$, which divides $|G|$.
3. A prime that divides $[H : K]$ divides $(p - 1)!$, so it is less than $p$, and it divides $|G|$. No such prime exists, since $p$ is the smallest prime that divides $|G|$. So $[H : K] = 1$ and $H = K$, which is normal as a kernel.
:::

::: solution exr:act-index-two-odd
1. Let $\lambda_t$ be the permutation $x \mapsto tx$. It has no fixed point, since $tx = x$ gives $t = e$, and $\lambda_t^2 = \lambda_{t^2}$ is the identity. So it swaps the $2m$ elements in $m$ pairs $\{x, tx\}$, and it is a product of $m$ disjoint transpositions.
2. Its sign is $(-1)^m = -1$. So $\operatorname{sgn} \circ \lambda : G \to \{1, -1\}$ is a homomorphism onto, and its kernel is normal of index 2.
3. For $m > 1$ the kernel has order $m$, with $1 < m < 2m$, so it is a normal subgroup other than $\{e\}$ and $G$. In $D_5$ it is the group of rotations.
:::

::: solution exr:act-cauchy-count
In the proof the fixed tuples are $(a, \dots, a)$ with $a^p = e$. Their number is congruent to 0 modulo $p$. One of them is $(e, \dots, e)$, and the rest are the elements of order $p$, so their number is congruent to $-1$. Each subgroup of order $p$ holds $p - 1$ elements of order $p$, and two such subgroups meet only in $e$. With $s$ subgroups, $s(p - 1) \equiv -1$, so $-s \equiv -1$ and $s \equiv 1 \pmod p$. In $S_4$ there are $6 + 3 = 9$ elements of order 2 in 9 subgroups, and $9 \equiv 1 \pmod 2$. There are 8 elements of order 3 in 4 subgroups, and $8 \equiv -1$, $4 \equiv 1 \pmod 3$.
:::

::: solution exr:act-union-conjugates
Let $m = [G : H] \geq 2$. By @prop:act-class-size, $H$ has $[G : N_G(H)]$ conjugates, and this is at most $m$, since $H \subseteq N_G(H)$. Each conjugate has $|H|$ elements, and all of them contain $e$. So the union has at most $m(|H| - 1) + 1 = |G| - m + 1 < |G|$ elements.
:::

::: solution exr:act-stabilizer-conjugate
1. If $h \in G_x$, then $(ghg^{-1}) \cdot (g \cdot x) = g \cdot (h \cdot x) = g \cdot x$, so $g G_x g^{-1} \subseteq G_{g \cdot x}$. Apply this to $g^{-1}$ and the point $g \cdot x$ to get the other inclusion.
2. If $g \cdot x = x$, then $(hgh^{-1}) \cdot (h \cdot x) = h \cdot x$. So $h \cdot X^g \subseteq X^{hgh^{-1}}$, and the other inclusion follows with $h^{-1}$. The map $x \mapsto h \cdot x$ is a bijection, so the two sets have the same size.
3. The kernel is the intersection of all the stabilizers $G_y$. When the action is transitive, every $y$ is $g \cdot x$ for some $g$, and $G_{g \cdot x} = g G_x g^{-1}$ by part 1.
:::

::: solution exr:act-polya
1. A colouring is fixed by $g$ exactly when it is constant on each cycle of $g$, so $g$ fixes $k^{c_1(g) + c_2(g) + \cdots}$ colourings. That is the term for $g$ with every $x_i = k$. Apply Burnside's lemma.
2. From the list in @ex:act-cube-colourings:
$$ Z = \tfrac{1}{24} \left( x_1^6 + 6 x_1^2 x_4 + 3 x_1^2 x_2^2 + 8 x_3^2 + 6 x_2^3 \right) . $$
3. The coefficients of $r^3 b^3$ in the five terms are $20$, $0$, $4$, $2$ and $0$. So the coefficient is $(20 + 3 \cdot 4 + 8 \cdot 2)/24 = 48/24 = 2$, the answer of @exr:act-cube-faces.
4. The set $X_j$ of colourings with $j$ red faces is kept by every rotation. A colouring in $X_j$ fixed by $g$ is red on some cycles of $g$ and blue on the others, with $j$ red faces. In $\prod_i (r^i + b^i)^{c_i(g)}$ each factor is one cycle, and choosing $r^i$ or $b^i$ colours it red or blue. So the coefficient of $r^j b^{n - j}$ is $|X_j^g|$. Average over $g$ and apply Burnside's lemma to $X_j$.
:::

::: solution exr:act-commuting-probability
1. For $G$ acting on itself by conjugation, the orbits are the $k$ classes and the fixed points of $x$ form $C_G(x)$. Burnside's lemma gives $\sum_x |C_G(x)| = k \, |G|$. The sum counts the commuting pairs, so the probability is $k/|G|$.
2. $G/Z(G)$ is not cyclic, by @exr:hom-center-cyclic-quotient. So its order is not 1 and not a prime (@cor:cos-prime-order), and it is at least 4.
3. There are $|Z(G)|$ classes of size 1, and the other classes have at least 2 elements each, so there are at most $(|G| - |Z(G)|)/2$ of them. Thus
$$ \frac{k}{|G|} \leq \frac{1}{2} + \frac{|Z(G)|}{2 |G|} \leq \frac{1}{2} + \frac{1}{8} = \frac{5}{8} . $$
4. $D_4$ and $Q_8$ have order 8 and 5 classes, so the probability is $5/8$. $S_3$ has 3 classes, giving $3/6 = 1/2$, and $S_4$ has 5, giving $5/24$.
:::
