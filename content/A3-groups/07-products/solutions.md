---
title: Solutions
---

## Check yourself

::: answer chk:sdp-external
1. In $\mathbb{Z}/4$ the element $2$ has order 2, and in $\mathbb{Z}/6$ the element $3$ has order 2, so $(2, 3)$ has order $\operatorname{lcm}(2, 2) = 2$. The pair $((1\ 2\ 3), (1\ 2))$ has order $\operatorname{lcm}(3, 2) = 6$.
2. $\gcd(6, 35) = 1$, so $\mathbb{Z}/6 \times \mathbb{Z}/35 \cong \mathbb{Z}/210$ is cyclic. $\gcd(6, 15) = 3$, so every element of $\mathbb{Z}/6 \times \mathbb{Z}/15$ has order dividing $\operatorname{lcm}(6, 15) = 30 < 90$, and the group is not cyclic.
3. We need $k \equiv 2 \pmod 3$ and $k \equiv 3 \pmod 4$. The numbers $3, 7, 11$ are $3$ modulo 4, and of these only $11$ is $2$ modulo 3. So $k = 11$.
:::

::: answer chk:sdp-internal
1. $\langle 4 \rangle = \{0, 4, 8\}$ and $\langle 3 \rangle = \{0, 3, 6, 9\}$ are normal, since $\mathbb{Z}/12$ is abelian. They meet only in $0$, so their sum has $3 \cdot 4 = 12$ elements and is all of $\mathbb{Z}/12$. The product is $\mathbb{Z}/3 \times \mathbb{Z}/4$.
2. $U(8) = \langle 3 \rangle \times \langle 5 \rangle$, since $\langle 3 \rangle = \{1, 3\}$ and $\langle 5 \rangle = \{1, 5\}$ meet only in $1$ and $3 \cdot 5 = 15 \equiv 7$. The pair $\langle 3 \rangle$ and $\langle 7 \rangle$ also works.
3. A group of order 4 is abelian by @cor:act-order-p-squared, and a group of order 2 is cyclic. So $H \times K$ is abelian, while $D_4$ is not, since $s r s^{-1} = r^{-1} \neq r$.
:::

::: answer chk:sdp-semidirect
1. $(1, 1)(3, 1) = (1 + 2 \cdot 3, 2) = (0, 2)$ and $(3, 1)(1, 1) = (3 + 2 \cdot 1, 2) = (5, 2)$. The two products differ, so the group is not abelian.
2. From $y = 2x + 1$ we get $x = 3(y - 1) = 3y + 2$, since $3 \cdot 2 = 6 \equiv 1$ modulo 5. So the inverse is $x \mapsto 3x + 2$.
3. We need $a^3 \equiv 1$ modulo 9. Since $4^3 = 64 = 63 + 1$ and $7^3 = 343 = 342 + 1$, and the other units $2, 5, 8$ have cubes $8, 8, 8$ modulo 9, the answer is $a \in \{1, 4, 7\}$.
:::

::: answer chk:sdp-classify
1. $3^3 = 27 \equiv 1$ and $9^3 = 729 \equiv 1$ modulo 13, so $a \in \{1, 3, 9\}$. Since $9 = 3^2$, the units $3$ and $9$ give isomorphic products. The unit $1$ gives the cyclic group $\mathbb{Z}/39$.
2. For $15 = 3 \cdot 5$, $3$ does not divide $5 - 1 = 4$, so there is one group, $\mathbb{Z}/15$. For $57 = 3 \cdot 19$, $3$ divides $18$, so there are two groups.
3. $(1, 1)^2 = (1 + 7 \cdot 1, 0) = (0, 0)$. Since $(0, 1)^{-1} = (0, 1)$, we get $(0, 1)(1, 0)(0, 1) = (7, 1)(0, 1) = (7, 0)$. So conjugation by $(0, 1)$ inverts $(1, 0)$.
:::

::: answer chk:sdp-extensions
1. The only subgroup of order 3 in $\mathbb{Z}/9$ is $\langle 3 \rangle$. A complement would be a subgroup of order 3 that meets $\langle 3 \rangle$ only in $0$, and there is none.
2. Yes. $V$ is normal in $S_4$, and $H \cong S_3$ has order 6. Every element of $V$ other than $e$ moves 4, so $V \cap H = \{e\}$, and $|VH| = 4 \cdot 6 = 24$. So $H$ is a complement and $S_4 \cong V \rtimes S_3$.
3. None of them. In each case $|N| = 4$ and $[G : N] = 2$ have the common factor 2.
:::

::: answer chk:sdp-wreath
1. $|S_3 \wr S_2| = 6^2 \cdot 2 = 72$ and $|\mathbb{Z}/3 \wr S_8| = 3^8 \cdot 8! = 6561 \cdot 40320 = 264\,539\,520$.
2. The quarter turn sends $e_1 \mapsto e_2$ and $e_2 \mapsto -e_1$, with the matrix $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. The reflection in $y = x$ exchanges $e_1$ and $e_2$, with the matrix $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
3. With $\sigma = (1\ 2\ 3)$, @eq:sdp-shuffle gives $\varphi_\sigma(1, 1, 0) = (0, 1, 1)$, since place $\sigma(i)$ gets the entry of place $i$. So the product is $\big((1, 0, 0) + (0, 1, 1), \ \sigma\big) = \big((1, 1, 1), (1\ 2\ 3)\big)$.
:::

## Exercises

::: solution exr:sdp-orders
1. By @prop:sdp-order-lcm, $(1, 1)$ has order $\operatorname{lcm}(4, 6) = 12$, $(2, 3)$ has order $\operatorname{lcm}(2, 2) = 2$, and $(3, 2)$ has order $\operatorname{lcm}(4, 3) = 12$. The largest order is $12$, since every order divides $\operatorname{lcm}(4, 6)$.
2. No: every element of $\mathbb{Z}/2 \times \mathbb{Z}/4$ has order at most 4. Yes: $\gcd(4, 9) = 1$, so $\mathbb{Z}/4 \times \mathbb{Z}/9 \cong \mathbb{Z}/36$ by @thm:sdp-crt.
3. $((1\ 2\ 3), 1)$ has order $\operatorname{lcm}(3, 2) = 6$.
:::

::: solution exr:sdp-recognise
1. Yes. $\langle 2 \rangle$ has order 5 and $\langle 5 \rangle$ has order 2, both are normal, they meet in $0$, and their sum has 10 elements. So $\mathbb{Z}/10 \cong \mathbb{Z}/5 \times \mathbb{Z}/2$.
2. No. $K = \{0, 4\} \subseteq H$, so $H \cap K = K$, and $H + K = H \neq G$.
3. No. $H \cap K = \{e\}$ and $HK = S_3$, but $K$ is not normal: $(1\ 3)(1\ 2)(1\ 3) = (2\ 3) \notin K$.
4. Yes. $V_4$ is abelian, so both subgroups are normal, they meet only in $e$, and $HK$ has 4 elements.
:::

::: solution exr:sdp-small-semidirect
1. $(1, 1)(2, 1) = (1 + 2 \cdot 2, 2) = (0, 2)$ and $(2, 1)(1, 1) = (2 + 2 \cdot 1, 2) = (4, 2)$.
2. $(0, 1)^k = (0, k)$, so $(0, 1)$ has order 4. For $(1, 1)$: $(1, 1)^2 = (1 + 2, 2) = (3, 2)$, $(1, 1)^3 = (3 + 4, 3) = (2, 3)$ and $(1, 1)^4 = (2 + 8, 0) = (0, 0)$. So $(1, 1)$ has order 4.
3. $(1, 1)^{-1} = (1, 1)^3 = (2, 3)$. As a test, $(1, 1)(2, 3) = (1 + 2 \cdot 2, 0) = (0, 0)$.
:::

::: solution exr:sdp-split-or-not
1. Splits, with the complement $\langle 3 \rangle = \{0, 3\}$.
2. Splits, with the complement $\langle (0, 1) \rangle$.
3. Does not split. A complement would have order 4. The cyclic subgroups of order 4 are generated by $(1, 0)$, $(3, 0)$, $(1, 1)$ or $(3, 1)$, and each of these squares to $(2, 0)$. The only other subgroup of order 4 is $\{(0, 0), (2, 0), (0, 1), (2, 1)\}$. All of them contain $(2, 0)$.
4. Does not split. The only subgroup of order 4 is $\langle 2 \rangle$, which contains $4$.
:::

::: solution exr:sdp-units-16
1. $U(16) = \{1, 3, 5, 7, 9, 11, 13, 15\}$. The powers of 5 are $5, 9, 13, 1$, so $\langle 5 \rangle$ has order 4, and $-1 = 15 \notin \langle 5 \rangle$. The group is abelian, so both subgroups are normal, they meet only in $1$, and their product has $2 \cdot 4 = 8$ elements.
2. $U(20) \cong U(4) \times U(5) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$, since $U(4) = \{1, 3\}$ and $U(5)$ is cyclic of order 4, generated by 2.
3. Yes. $U(15) \cong U(3) \times U(5) \cong \mathbb{Z}/2 \times \mathbb{Z}/4 \cong U(16)$.
:::

::: solution exr:sdp-dihedral-product
1. $r^2$ has order $m$, and $H = \{r^{2i}, r^{2i} s : 0 \leq i < m\}$ has $2m$ elements. The subgroup $\langle r^2 \rangle$ has index 2 in $H$, and $s r^2 s^{-1} = r^{-2}$. So $H = \langle r^2 \rangle \rtimes \langle s \rangle$ with $s$ acting by inversion, and $H \cong D_m$ by @prop:sdp-dihedral and @thm:sdp-internal-semidirect.
2. $H$ has index 2, so it is normal by @prop:hom-index-two. The element $r^m$ commutes with $r$, and $s r^m s^{-1} = r^{-m} = r^m$ since $r^{2m} = e$. So $K$ is central, hence normal. If $r^m = r^{2i}$, then $2m$ divides $m - 2i$, which is odd. So $r^m \notin H$ and $H \cap K = \{e\}$.
3. $|HK| = 2m \cdot 2 = |D_n|$, so $D_n$ is the internal direct product of $H$ and $K$, and @thm:sdp-internal-direct gives $D_n \cong D_m \times \mathbb{Z}/2$. When $m$ is even, $r^m$ is an even power of $r$, so $K \subseteq H$.
:::

::: solution exr:sdp-compute
1. The test `TestTwelve` finds one element of order 1, one of order 2, two of order 3, six of order 4 and two of order 6. The center is $\{(0, 0), (0, 2)\}$, of order 2.
2. $\mathbb{Z}/12$ has an element of order 12. $\mathbb{Z}/6 \times \mathbb{Z}/2$ has three elements of order 2. $D_6$ has seven elements of order 2. $A_4$ has three elements of order 2 and eight of order 3. $G$ has one element of order 2, so it is none of them.
3. $(0, 1)^k = (0, k)$, so $(0, 1)$ has order 4. For any $(n, h)$, $(n, h)(0, 2) = (n, h + 2)$ and $(0, 2)(n, h) = ((-1)^2 n, h + 2) = (n, h + 2)$.
:::

::: solution exr:sdp-aut-v4
1. An automorphism keeps orders, so it maps the three elements of order 2 to themselves. It is determined by these images, so $\operatorname{Aut}(V_4)$ embeds in $S_3$. Conversely, the product of two different elements of $\{a, b, c\}$ is the third one. A permutation $\pi$ of $\{a, b, c\}$ with $\pi(e) = e$ keeps this rule, so it is a homomorphism. Hence $\operatorname{Aut}(V_4) \cong S_3$.
2. By @chk:sdp-extensions, $S_4 \cong V \rtimes_\varphi H$ with $H$ the stabilizer of 4, acting by conjugation. If $h \in H$ commutes with $(1\ 2)(3\ 4)$, then $(h(1)\ h(2))(h(3)\ 4) = (1\ 2)(3\ 4)$, so $h(3) = 3$. In the same way $h$ fixes 2 and 1, so $h = e$. Hence $H \to \operatorname{Aut}(V)$ is injective, and it is onto since both groups have order 6.
:::

::: solution exr:sdp-wreath-action
1. The identity $(e, e)$ fixes every point. For two elements,
$$ (g, \sigma) \cdot \big((g', \tau) \cdot (i, x)\big) = (g, \sigma) \cdot (\tau(i), g'_{\tau(i)} x) = (\sigma\tau(i), \ g_{\sigma\tau(i)} \, g'_{\tau(i)} x) . $$
The product $(g \, \varphi_\sigma(g'), \sigma\tau)$ has entry $g_{\sigma\tau(i)} \, g'_{\sigma^{-1}\sigma\tau(i)} = g_{\sigma\tau(i)} \, g'_{\tau(i)}$ in place $\sigma\tau(i)$, so it gives the same point.
2. If $(g, \sigma)$ fixes every point, then $\sigma(i) = i$ for all $i$, so $\sigma = e$, and $g_i x = x$ for all $x$, so $g_i = e$ when $G$ acts faithfully.
3. $\mathbb{Z}/2 = S_2$ acts faithfully on two points, so $\mathbb{Z}/2 \wr S_n$ acts faithfully on $2n$ points. In `TestHyperoctahedral` copy $i$ is the pair $\{e_i, -e_i\}$.
:::

::: solution exr:sdp-normal-sylow
Let $Q$ be a Sylow $q$-subgroup, of order $q^b$. By Lagrange's theorem $|P \cap Q|$ divides both $|P|$ and $q^b$, so $P \cap Q = \{e\}$. Since $P$ is normal, $PQ$ is a subgroup, of order $|P||Q| = |G|$ by @prop:cos-product-formula. So $Q$ is a complement. For $|G| = p^a q$, $G \cong P \rtimes \mathbb{Z}/q$.
:::

::: solution exr:sdp-cube-rotations
1. $-I$ commutes with every matrix, and $\det(-I) = (-1)^3 = -1$.
2. $R$ is the kernel of $\det \colon B_3 \to \{\pm 1\}$, so it is normal of index 2. The subgroup $\{I, -I\}$ is central, so it is normal. It meets $R$ only in $I$, since $\det(-I) = -1$. So $|R \{\pm I\}| = 24 \cdot 2 = 48 = |B_3|$, and @def:sdp-internal-direct holds.
3. By @thm:sdp-internal-direct, $B_3 \cong R \times \mathbb{Z}/2 \cong S_4 \times \mathbb{Z}/2$.
:::

::: solution exr:sdp-rubik-positions
1. Yes: the twists sum to $3 \equiv 0$, and nothing else changes.
2. Yes: the flips sum to $12 \equiv 0$ modulo 2. This position is known as the superflip.
3. No: the corner permutation is odd and the edge permutation is even.
4. Yes: both permutations are odd, and the twists and flips are 0.
:::

::: solution exr:sdp-coprime-split
1. $G$ is abelian, so $(gh)^m = g^m h^m$, and $H$ is closed under products and inverses; so is $K$. If $g \in H \cap K$, the order of $g$ divides $\gcd(m, n) = 1$, so $g = e$.
2. $g = g^{um + vn} = g^{um} g^{vn}$. Since $(g^{um})^n = (g^{mn})^u = e$ and $(g^{vn})^m = e$ by @prop:grp-order-divides, $g^{um} \in K$ and $g^{vn} \in H$.
3. If a prime $p$ divides $|H|$, Cauchy's theorem gives $h \in H$ of order $p$. Then $p$ divides $m$. So $|H|$ has only prime factors of $m$, and $|K|$ only prime factors of $n$. Since $H \cap K = \{e\}$ and $HK = G$, $|H||K| = mn$, and so $|H| = m$ and $|K| = n$.
:::

::: solution exr:sdp-projection
For $n \in N$ and $h \in H$,
$$ (n, e)(e, h)(n, e)^{-1} = (n, h)(n^{-1}, e) = (n \, \varphi_h(n)^{-1}, h) . $$
This lies in $\{(e, h)\}$ exactly when $\varphi_h(n) = n$. So 2 implies 1. If $\varphi$ is trivial, the product is taken place by place, and $(n, k)(e, h)(n, k)^{-1} = (e, khk^{-1})$, so 1 implies 2. For the projection, $(n_1, h_1)(n_2, h_2) = (n_1 \varphi_{h_1}(n_2), h_1 h_2)$, and its image $n_1 \varphi_{h_1}(n_2)$ equals $n_1 n_2$ for all choices exactly when $\varphi$ is trivial. So 1 and 3 are equivalent. The copy of $N$ is always normal, the two copies meet in $(e, e)$, and their product is $G$. By @def:sdp-internal-direct, $G$ is their internal direct product exactly when the copy of $H$ is normal, that is, when $\varphi$ is trivial.
:::

::: solution exr:sdp-eight-by-two
1. $(n, 1)(n, 1) = (n + a n, 1 + 1) = ((1 + a)n, 0)$.
2. In $N$ the only element of order 2 is $(4, 0)$. An element $(n, 1)$ has order 2 when $(1 + a)n \equiv 0$ modulo 8. For $a = 1$ and $a = 5$ this means $2n \equiv 0$ or $6n \equiv 0$, so $n \in \{0, 4\}$. For $a = 3$ it means $4n \equiv 0$, so $n$ is even. For $a = 7$ it holds for all 8 values of $n$. The counts are $3, 5, 3, 9$.
3. For $a = 1$ the group is abelian, and the center has 16 elements. Let $a \neq 1$. Then $(m, 1)(1, 0) = (m + a, 1)$ and $(1, 0)(m, 1) = (1 + m, 1)$ differ, so no $(m, 1)$ is central. The element $(m, 0)$ commutes with $N$, and $(0, 1)(m, 0) = (am, 1)$, while $(m, 0)(0, 1) = (m, 1)$. So $(m, 0)$ is central when $(a - 1)m \equiv 0$ modulo 8. This gives 2 elements for $a = 3$, 4 for $a = 5$ and 2 for $a = 7$.
4. The pairs (center, elements of order 2) are $(16, 3)$, $(2, 5)$, $(4, 3)$ and $(2, 9)$, all different.
:::

::: solution exr:sdp-many-factors
For $i \neq j$, $H_i \cap H_j$ lies in $H_i \cap \prod_{l \neq i} H_l = \{e\}$, so elements of $H_i$ and $H_j$ commute by @lem:sdp-commute. Hence the map is a homomorphism, and it is onto since $G = H_1 \cdots H_k$. If $h_1 \cdots h_k = e$, then $h_i^{-1} = \prod_{l \neq i} h_l$, after moving $h_i$ to the front. So $h_i \in H_i \cap \prod_{l \neq i} H_l$, and $h_i = e$. The kernel is trivial. In $V_4 = \{e, a, b, c\}$ the three subgroups $\langle a \rangle$, $\langle b \rangle$ and $\langle c \rangle$ meet pairwise in $e$, but $\langle a \rangle \times \langle b \rangle \times \langle c \rangle$ has 8 elements and $V_4$ has 4.
:::

::: solution exr:sdp-sylow-symmetric
1. Conjugation renames the points: $d a d^{-1} = (d(1)\ d(2)\ d(3)) = (4\ 5\ 6) = b$, and in the same way $d b d^{-1} = c$ and $d c d^{-1} = a$. The 3-cycles $a$, $b$, $c$ are disjoint, so $N = \langle a, b, c \rangle \cong (\mathbb{Z}/3)^3$, and $d$ normalizes $N$. Elements of $N$ keep each block, while $d$ and $d^2$ move the blocks, so $N \cap \langle d \rangle = \{e\}$. Conjugation by $d$ moves the coordinates along the 3-cycle of the blocks, as in @eq:sdp-shuffle. By @thm:sdp-internal-semidirect, $P \cong \mathbb{Z}/3 \wr \mathbb{Z}/3$.
2. $|P| = 3^3 \cdot 3 = 81$. In $9!$ the factors $3$ and $6$ give one 3 each and $9$ gives two, so $3^4$ is the largest power of 3 dividing $9!$.
3. Apply $d$ first and then $a$: $1 \mapsto 4 \mapsto 7 \mapsto 2 \mapsto 5 \mapsto 8 \mapsto 3 \mapsto 6 \mapsto 9 \mapsto 1$. So $ad = (1\ 4\ 7\ 2\ 5\ 8\ 3\ 6\ 9)$.
4. An element $(t, e)$ of $N$ commutes with $d$ exactly when the shuffle fixes $t$, that is, when $t = (i, i, i)$; these are the powers of $abc$. An element $(t, \sigma)$ with $\sigma \neq e$ is not central: $(t, \sigma)(s, e) = (t + \varphi_\sigma(s), \sigma)$ and $(s, e)(t, \sigma) = (s + t, \sigma)$ differ when $\varphi_\sigma(s) \neq s$, for example for $s = (1, 0, 0)$.
:::

::: solution exr:sdp-order-eight
1. If every $x$ has $x^2 = e$, then $xy = (xy)^{-1} = y^{-1} x^{-1} = yx$, so $G$ is abelian. Then $G$ is a vector space over $\mathbb{Z}/2$ of dimension 3, so $G \cong (\mathbb{Z}/2)^3$.
2. $N = \langle a \rangle$ has index 2, so it is normal, and $G = N \cup bN$. Conjugation by $b$ maps $a$ to an element of order 4 in $N$, which is $a$ or $a^{-1}$. Since $G/N$ has order 2, $b^2 \in N$. If $b^2 = a^{\pm 1}$, then $b$ has order 8, the case already done. So $b^2 \in \{e, a^2\}$.
3. If $bab^{-1} = a$ and $b^2 = e$, then $G = \langle a \rangle \times \langle b \rangle \cong \mathbb{Z}/4 \times \mathbb{Z}/2$. If $bab^{-1} = a$ and $b^2 = a^2$, then $G$ is abelian and $(ab)^2 = a^2 b^2 = a^4 = e$, so $ab$ is a new choice of $b$ in the first case. If $bab^{-1} = a^{-1}$ and $b^2 = e$, then $G \cong \mathbb{Z}/4 \rtimes \mathbb{Z}/2 \cong D_4$ by @prop:sdp-dihedral. If $bab^{-1} = a^{-1}$ and $b^2 = a^2$, then $a \mapsto i$, $b \mapsto j$ gives an isomorphism to $Q_8$, since $j i j^{-1} = -i$ and $j^2 = -1 = i^2$.
:::

::: solution exr:sdp-schur-zassenhaus-abelian
1. $s_Q t_Q^{-1}$ lies in $N$, since $s_Q$ and $t_Q$ lie in the same coset. As $N$ is abelian, $\prod_Q s_Q t_Q^{-1} \cdot \prod_Q t_Q u_Q^{-1} = \prod_Q s_Q u_Q^{-1}$. The set $nS$ has the element $n s_Q$ in the coset $n s_Q N = Q$, since $N$ is normal, so $d(nS, S) = \prod_Q n = n^k$.
2. The coset $gQ$ contains $g s_Q$, so $gS$ is a transversal. Then $d(gS, gT) = \prod_Q g s_Q t_Q^{-1} g^{-1} = g \, d(S, T) \, g^{-1}$, since conjugation by $g$ is an automorphism of $N$. By part 1 the relation is an equivalence, and $g$ maps equivalent transversals to equivalent ones.
3. The map $n \mapsto n^k$ is a homomorphism of the abelian group $N$. If $n^k = e$, then the order of $n$ divides $\gcd(k, m) = 1$. So it is a bijection of $N$. For transversals $S$ and $T$, $d(nS, T) = n^k d(S, T)$, which is $e$ for exactly one $n$. So exactly one $n$ maps the class of $S$ to the class of $T$.
4. By part 3 there are $|N| = m$ classes, and $G$ acts transitively on them. The stabilizer $H$ of a class has order $|G|/m = k$ by the orbit-stabilizer theorem, and $H \cap N = \{e\}$ since $N$ acts freely. So $|HN| = km = |G|$, and $H$ is a complement of $N$.
:::

::: solution exr:sdp-order-twelve
1. The four groups of @ex:sdp-order-12 differ. $\mathbb{Z}/12$ is cyclic, and $\mathbb{Z}/6 \times \mathbb{Z}/2$ is abelian and not cyclic. $D_6$ is not abelian and has no element of order 4, while $\mathbb{Z}/3 \rtimes \mathbb{Z}/4$ has six elements of order 4.
2. By @thm:syl-third the number of Sylow 3-subgroups is 1 or 4. If it is 4, they meet pairwise in $e$ and give 8 elements of order 3. A Sylow 2-subgroup has 4 elements, none of order 3, so it consists of the 4 remaining elements. So it is unique and normal; call it $V$. A Sylow 3-subgroup is a complement, so $G \cong V \rtimes \mathbb{Z}/3$. If the action were trivial, $G$ would be a direct product and its Sylow 3-subgroup would be normal, against the assumption. The group $\operatorname{Aut}(\mathbb{Z}/4) \cong U(4)$ has order 2, so it has no element of order 3. Hence $V \cong V_4$.
3. By @exr:sdp-aut-v4, $\operatorname{Aut}(V_4) \cong S_3$, which has two elements of order 3, inverse to each other. So an action that is not trivial sends the generator to one of two 3-cycles, and the inversion $\alpha(h) = -h$ of $\mathbb{Z}/3$ exchanges the two choices. By @prop:sdp-isomorphic-twists they give isomorphic groups. In $A_4$ the subgroup $V$ is normal with the complement $\langle (1\ 2\ 3) \rangle$, and $A_4$ is not abelian, so $A_4$ is this group.
:::

::: solution exr:sdp-sylow-iterated
1. $|P_k| = |P_{k-1}|^p \cdot p$. If $|P_{k-1}| = p^{e}$ with $e = 1 + \dots + p^{k-2}$, then $|P_k| = p^{pe + 1}$ and $pe + 1 = 1 + p + \dots + p^{k-1}$.
2. Among $1, \dots, p^k$ there are $p^{k-i}$ multiples of $p^i$. A number divisible by exactly $p^j$ is counted for $i = 1, \dots, j$. So the exponent of $p$ in $(p^k)!$ is $p^{k-1} + \dots + p + 1$. By @exr:sdp-wreath-action, $P_k$ acts faithfully on $p^k$ points, so it is a subgroup of $S_{p^k}$ of this order.
3. In the same way the exponent of $p$ in $n!$ is $\sum_{i \geq 1} \lfloor n / p^i \rfloor$, and $\lfloor n / p^i \rfloor = \sum_{j \geq i} a_j p^{j - i}$. Summing over $i$ gives $\sum_j a_j (1 + p + \dots + p^{j-1})$. The product of the $P_j$ uses $\sum_j a_j p^j = n$ points and has exactly this order.
:::
