---
title: Solutions
---

## Check yourself

::: answer chk:hom-homomorphisms
1. Yes, since $2(a + b) = 2a + 2b$. The kernel is $\{0\}$ and the image is $2\mathbb{Z}$.
2. No. $(AB)^{\mathsf T} = B^{\mathsf T}A^{\mathsf T}$, and this differs from $A^{\mathsf T}B^{\mathsf T}$ in general. With $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $B = A^{\mathsf T}$, $(AB)^{\mathsf T} = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ but $A^{\mathsf T}B^{\mathsf T} = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$.
3. The kernel is $\{0, 6, 12\}$, and the image is all of $\mathbb{Z}/6$. Then $18 = 3 \cdot 6$.
4. By @eq:hom-count the image has order dividing 6. An onto map would have an image of order 4, which does not divide 6.
:::

::: answer chk:hom-automorphisms
1. $U(6) = \{1, 5\}$, so $\operatorname{Aut}(\mathbb{Z}/6) = \{\mu_1, \mu_5\}$: the identity and $a \mapsto -a$.
2. Replace each $i$ in $(1\ 3)$ by $\sigma(i)$ for $\sigma = (1\ 2\ 3\ 4)$: the result is $(2\ 4)$.
3. By part 3 of @prop:hom-basic, the order of $\varphi(g)$ divides the order of $g$, and applied to $\varphi^{-1}$ the order of $g$ divides the order of $\varphi(g)$.
4. $gxg^{-1} = x$ for all $g$ and $x$, so every $c_g$ is the identity, and $\operatorname{Inn}(G) = \{\mathrm{id}\}$.
:::

::: answer chk:hom-normal
1. $\langle r^2 \rangle$ is the center, so it is normal. $\langle s \rangle$ is not: $rsr^{-1} = r^2 s$.
2. It has index 2 in $Q_8$, so it is normal by @prop:hom-index-two.
3. $gNg^{-1}$ is the image of $N$ under the automorphism $c_g$, so it is a subgroup with $|N|$ elements. It must be $N$.
:::

::: answer chk:hom-quotients
1. Write $N = \{0, 4, 8\}$. The cosets $N$, $1 + N$, $2 + N$ and $3 + N$ add like $0, 1, 2, 3$ in $\mathbb{Z}/4$: for example $(3 + N) + (2 + N) = 5 + N = 1 + N$.
2. $k \cdot 0.75$ is an integer first for $k = 4$, so the order is 4. For an irrational $x$, $kx$ is never an integer when $k \neq 0$, so $x + \mathbb{Z}$ has infinite order.
3. With $N = \{1, -1\}$, $(iN)(jN) = ijN = kN$, and each coset squares to $N$, since $i^2 = j^2 = k^2 = -1$. So $Q_8/N$ is the Klein four-group.
:::

::: answer chk:hom-first-isomorphism
1. The map $z \mapsto \lvert z \rvert$ is a homomorphism from $\mathbb{C}^{\times}$ onto the positive reals, since $\lvert zw \rvert = \lvert z \rvert \lvert w \rvert$ and $\lvert r \rvert = r$ for $r > 0$. Its kernel is the circle $\{z : \lvert z \rvert = 1\}$.
2. No. The image of an abelian group is abelian, since $\varphi(a)\varphi(b) = \varphi(ab) = \varphi(ba) = \varphi(b)\varphi(a)$, and $S_3$ is not abelian.
3. The kernel is $\{(a, -a)\} = \langle (1, -1) \rangle$, and the map is onto. So $(\mathbb{Z} \times \mathbb{Z})/\langle (1, -1) \rangle \cong \mathbb{Z}$.
:::

::: answer chk:hom-correspondence
1. The subgroups $d\mathbb{Z}$ with $d \mid 12$: $\mathbb{Z}$, $2\mathbb{Z}$, $3\mathbb{Z}$, $4\mathbb{Z}$, $6\mathbb{Z}$ and $12\mathbb{Z}$. They match the subgroups $\langle d \rangle$ of $\mathbb{Z}/12$.
2. $H + N = 6\mathbb{Z} + 4\mathbb{Z} = 2\mathbb{Z}$ and $H \cap N = 12\mathbb{Z}$. The theorem gives $2\mathbb{Z}/4\mathbb{Z} \cong 6\mathbb{Z}/12\mathbb{Z}$, two groups of order 2.
3. $G/N$ has prime order 5, so its only subgroups are the trivial one and itself (@thm:cos-lagrange). So two subgroups contain $N$: $N$ and $G$.
:::

::: answer chk:hom-abelianization
1. $[a, b] = aba^{-1}b^{-1} = aa^{-1}bb^{-1} = e$.
2. $(1\ 2\ 3)$ is the commutator $[(1\ 2), (1\ 3)]$, and a homomorphism to an abelian group sends every commutator to the identity.
3. $Q_8/Q_8'$ is the Klein four-group $\{N, iN, jN, kN\}$. By part 3 of @prop:hom-abelianization the homomorphisms $Q_8 \to \mathbb{Z}/2$ match those from $V_4$. A homomorphism from $V_4$ to $\mathbb{Z}/2$ is fixed by the images of $iN$ and $jN$, which can be any elements, so there are 4. The nontrivial ones have the kernels $\langle i \rangle$, $\langle j \rangle$ and $\langle k \rangle$.
:::

::: answer chk:hom-linear
1. The kernel is the plane $x + y + z = 0$, and its cosets are the parallel planes $x + y + z = c$. By the first isomorphism theorem, $\mathbb{R}^3/\ker T \cong \mathbb{R}$, with the plane $x + y + z = c$ sent to $c$.
2. $8/2 = 4$ elements. It is a vector space over $\mathbb{Z}/2$, of dimension 2.
:::

## Exercises

::: solution exr:hom-test-maps
1. Yes: $3(a + b) = 3a + 3b$.
2. Yes: $\lvert xy \rvert = \lvert x \rvert \lvert y \rvert$.
3. No: $(1 + 1)^2 = 4$, but $1^2 + 1^2 = 2$.
4. No: $(AB)^{-1} = B^{-1}A^{-1}$, which differs from $A^{-1}B^{-1}$ when $A$ and $B$ do not commute, for example for the matrices of @chk:hom-homomorphisms.
5. Yes: 3 divides 6, so $a \bmod 3$ depends only on $a \bmod 6$, and reduction respects sums.
6. No: it sends $e$ to $(1\ 2)$, which violates @prop:hom-basic.
:::

::: solution exr:hom-kernels-images
1. $4x \equiv 0 \pmod 6$ exactly when $3 \mid x$, so the kernel is $3\mathbb{Z}$. The image is $\{0, 2, 4\}$.
2. The kernel is the circle $\lvert z \rvert = 1$, and the image is the positive reals.
3. The map is the quotient map $D_4 \to D_4/\langle r \rangle$ with the two cosets named $1$ and $-1$, so it is a homomorphism. The kernel is $\langle r \rangle$ and the image is $\{1, -1\}$.
4. $3x \equiv 0 \pmod{12}$ exactly when $4 \mid x$, so the kernel is $\{0, 4, 8\}$. The image is $\{0, 3, 6, 9\}$, and $12 = 3 \cdot 4$.
:::

::: solution exr:hom-normal-d4
Normal: $\{e\}$ and $D_4$; the center $\{e, r^2\}$; and the three subgroups of order 4, $\langle r \rangle$, $\{e, r^2, s, r^2 s\}$ and $\{e, r^2, rs, r^3 s\}$, which have index 2. That makes six. The four subgroups $\langle r^k s \rangle$ of order 2 are not normal, since $r(r^k s)r^{-1} = r^{k+2}s$ is another reflection.
:::

::: solution exr:hom-aut-z8
$U(8) = \{1, 3, 5, 7\}$, so the automorphisms are $\mu_1, \mu_3, \mu_5, \mu_7$, and $\mu_a \mu_b = \mu_{ab}$. Since $3^2 = 9$, $5^2 = 25$ and $7^2 = 49$ are all $1$ modulo 8, each $\mu_k$ is its own inverse. The products of two different elements of $\{\mu_3, \mu_5, \mu_7\}$ are the third: $3 \cdot 5 = 15 \equiv 7$, $3 \cdot 7 = 21 \equiv 5$, $5 \cdot 7 = 35 \equiv 3$. This is the table of $V_4$. $\mathbb{Z}/4$ has an element of order 4 and this group has none, so they are not isomorphic.
:::

::: solution exr:hom-center-dn
An element is central exactly when it commutes with the generators $r$ and $s$. A rotation $r^k$ commutes with $r$, and $sr^k = r^{-k}s$, so $r^k$ commutes with $s$ exactly when $r^{2k} = e$, that is, when $n \mid 2k$. For odd $n$ this means $r^k = e$. For even $n$ it means $k \equiv 0$ or $k \equiv n/2 \pmod n$. A reflection $r^k s$ does not commute with $r$, since $r(r^k s)r^{-1} = r^{k+2}s \neq r^k s$ for $n \geq 3$.
:::

::: solution exr:hom-z2-mod-diagonal
The map $(a, b) \mapsto a - b$ is a homomorphism from $\mathbb{Z} \times \mathbb{Z}$ onto $\mathbb{Z}$, with kernel $\{(a, a)\} = \langle (1, 1) \rangle$. The first isomorphism theorem gives the claim. For the second, $(a, b) \mapsto (a \bmod 2, b)$ is a homomorphism onto $\mathbb{Z}/2 \times \mathbb{Z}$ with kernel $\langle (2, 0) \rangle$, so the quotient is $\mathbb{Z}/2 \times \mathbb{Z}$.
:::

::: solution exr:hom-center-cyclic-quotient
Let $Z = Z(G)$ and let $gZ$ generate $G/Z$. Every element of $G$ lies in some coset $g^k Z$, so it is $g^k z$ with $z$ in $Z$. Two such elements commute: $g^k z \, g^l w = g^{k+l} zw = g^l w \, g^k z$, since $z$ and $w$ commute with everything. If $|G| = 8$ and $|Z| = 4$, then $G/Z$ has order 2 and is cyclic, so $G$ is abelian and $Z = G$ has order 8, which is a contradiction.
:::

::: solution exr:hom-commutator-dn
By @ex:hom-commutators, $D_n'$ contains $r^2$, so it contains $\langle r^2 \rangle$. Conversely, $\langle r^2 \rangle$ is normal: it is a subgroup of the cyclic group $\langle r \rangle$, and $s r^{2} s^{-1} = r^{-2}$. In the quotient the cosets of $r$ and $s$ commute, since $rs = sr^{-1} = sr \cdot r^{-2}$. They generate the quotient, so the quotient is abelian, and $D_n' \subseteq \langle r^2 \rangle$ by @prop:hom-abelianization. For odd $n$, $r^2$ generates $\langle r \rangle$, so $D_n/D_n'$ has order 2. For even $n$, $\langle r^2 \rangle$ has order $n/2$, and $D_n/D_n'$ has order 4.
:::

::: solution exr:hom-homs-z6-z4
1. A homomorphism $\varphi$ is fixed by $x = \varphi(1)$, and $6x = \varphi(6 \cdot 1) = 0$ in $\mathbb{Z}/4$. So $x$ is $0$ or $2$. Both work, by part 2.
2. A homomorphism is fixed by $x = \varphi(1)$, and $x$ must satisfy $mx \equiv 0 \pmod n$. Conversely, such an $x$ gives the well defined map $a \mapsto ax$, since $a \equiv a' \pmod m$ gives $ax \equiv a'x \pmod n$. Let $d = \gcd(m, n)$. Then $n \mid mx$ exactly when $n/d$ divides $(m/d)x$, that is, when $n/d$ divides $x$, since $m/d$ and $n/d$ are coprime. There are $d$ multiples of $n/d$ in $\mathbb{Z}/n$.
:::

::: solution exr:hom-quotient-table
1. Build the table with `cayley.Closure`, the subgroup with `subgroups.Generated`, and call `quotient.Table`. It returns 6 cosets of 4 elements. The table is not symmetric, so $S_4/V$ is not abelian; the tests of the package check this.
2. By @ex:hom-s4-mod-v each coset contains exactly one permutation that fixes 4, and the coset of $\sigma$ has the order of $\sigma$ in $S_3$. So the orders are $1, 2, 2, 2, 3, 3$. A nonabelian group of order 6 with these orders is $S_3$, and @ex:hom-s4-mod-v proves it.
3. $\langle r \rangle$ has index 2, so the quotient has two cosets, the rotations and the reflections, with the table of $\mathbb{Z}/2$.
:::

::: solution exr:hom-correspondence-proof
Let $H \supseteq N$ be a subgroup. Then $\pi(H)$ is a subgroup, as the image of a homomorphism restricted to $H$ (@prop:hom-kernel-image). Let $\bar H \le G/N$. If $\pi(a)$ and $\pi(b)$ lie in $\bar H$, so does $\pi(ab^{-1}) = \pi(a)\pi(b)^{-1}$. So $\pi^{-1}(\bar H)$ is a subgroup, and it contains $N = \pi^{-1}(\{N\})$.

The maps are inverse. Since $\pi$ is onto, $\pi(\pi^{-1}(\bar H)) = \bar H$. In the other order, $\pi^{-1}(\pi(H))$ is the set of $a$ with $aN = hN$ for some $h$ in $H$, which is $HN = H$, since $N \subseteq H$. Both maps keep inclusion, by their definitions.

For the index, send the coset $aH$ to the coset $\pi(a)\pi(H)$ of $H/N$ in $G/N$. Now $aH = bH$ exactly when $a^{-1}b \in H$, exactly when $\pi(a^{-1}b) \in \pi(H)$, since $H = \pi^{-1}(\pi(H))$. So the map is well defined and one to one, and it is onto since $\pi$ is onto.

For normality: if $H$ is normal, then $\pi(g)\pi(h)\pi(g)^{-1} = \pi(ghg^{-1}) \in \pi(H)$. Conversely, if $\pi(H)$ is normal, then $\pi(ghg^{-1}) \in \pi(H)$, so $ghg^{-1} \in \pi^{-1}(\pi(H)) = H$.
:::

::: solution exr:hom-second-proof
$HN$ is a subgroup: it contains $e$; a product is $hn \cdot h'n' = hh' \cdot (h'^{-1}nh')n'$, which lies in $HN$ since $N$ is normal; and an inverse is $(hn)^{-1} = h^{-1} \cdot (hn^{-1}h^{-1})$, which lies in $HN$. $N$ is normal in $HN$ because it is normal in $G$. Let $\psi : H \to HN/N$, $\psi(h) = hN$. It is a homomorphism, the quotient map restricted to $H$. It is onto, since $hnN = hN$. Its kernel is $\{h \in H : h \in N\} = H \cap N$, which is therefore normal in $H$. The first isomorphism theorem gives $H/(H \cap N) \cong HN/N$.
:::

::: solution exr:hom-inner-center
The map $g \mapsto c_g$ is a homomorphism from $G$ onto $\operatorname{Inn}(G)$, and its kernel is $Z(G)$ by @sec:hom-automorphisms. The first isomorphism theorem gives $G/Z(G) \cong \operatorname{Inn}(G)$. So $\operatorname{Inn}(D_4) \cong D_4/\{e, r^2\}$, the Klein four-group, by @ex:hom-quotients, and $\operatorname{Inn}(S_3) \cong S_3/\{e\} \cong S_3$.
:::

::: solution exr:hom-aut-cyclic-proof
Each $\mu_k$ is a homomorphism, since $k(a + b) = ka + kb$. If $k$ is a unit with inverse $l$, then $\mu_l$ is the inverse of $\mu_k$, so $\mu_k$ is an automorphism. Moreover $\mu_k \mu_l = \mu_{kl}$, so $k \mapsto \mu_k$ is a homomorphism from $U(n)$ to $\operatorname{Aut}(\mathbb{Z}/n)$. It is one to one, since $\mu_k(1) = k$. It is onto: let $\varphi$ be an automorphism and $k = \varphi(1)$. Then $\varphi(a) = \varphi(a \cdot 1) = ak$ by @prop:hom-basic, so $\varphi = \mu_k$. Since $\varphi$ is onto, $k$ generates $\mathbb{Z}/n$, so $\gcd(k, n) = 1$ by @cor:cos-generators, and $k$ is a unit.
:::

::: solution exr:hom-no-onto-q8-z4
Suppose $\varphi : Q_8 \to \mathbb{Z}/4$ is onto. By @eq:hom-count the kernel has order 2. The only element of order 2 in $Q_8$ is $-1$, so the kernel is $\{1, -1\}$. Then $\mathbb{Z}/4 \cong Q_8/\{1, -1\}$ by the first isomorphism theorem. But every element of $Q_8/\{1, -1\}$ squares to the identity (@chk:hom-quotients), and $1$ in $\mathbb{Z}/4$ does not. This is a contradiction.
:::

::: solution exr:hom-squares
A conjugate of a square is a square: $gx^2g^{-1} = (gxg^{-1})^2$. So conjugation by $g$ sends the generators of $G^2$ into $G^2$, and $G^2$ is normal, as in the proof of @prop:hom-abelianization. In $G/G^2$, $(aG^2)^2 = a^2G^2 = G^2$, so every element is its own inverse. A group in which every element is its own inverse is abelian: $ab = (ab)^{-1} = b^{-1}a^{-1} = ba$. So $G/G^2$ is abelian, and $G' \subseteq G^2$ by @prop:hom-abelianization.
:::

::: solution exr:hom-noether-operators
1. If $x + N = x' + N$, then $x - x' \in N$, so $\omega x - \omega x' = \omega(x - x') \in \omega N \subseteq N$.
2. If $\varphi(x) = 0$, then $\varphi(\omega x) = \omega\varphi(x) = \omega 0 = 0$. If $y = \varphi(x)$, then $\omega y = \varphi(\omega x)$ lies in the image. The isomorphism $\bar\varphi$ satisfies $\bar\varphi(\omega(x + K)) = \bar\varphi(\omega x + K) = \varphi(\omega x) = \omega\varphi(x)$, where $K = \ker \varphi$.
3. For $\Omega$-subgroups $H$ and $N$, the sum $H + N$ and the intersection $H \cap N$ are $\Omega$-subgroups, and the map $H \to (H + N)/N$ of @exr:hom-second-proof is an $\Omega$-map. For $K \subseteq N$, the map $M/K \to M/N$ of @thm:hom-third-isomorphism is an $\Omega$-map. In each case part 2 makes the isomorphism an $\Omega$-map.
4. For $\Omega$ empty, all subgroups. For a field $F$ acting on $V$, the subspaces, and the theorems become those of A2, Chapter 2. For $\Omega = \{T\}$, the subspaces $W$ with $T(W) \subseteq W$, the invariant subspaces of A2, Chapter 4.
:::
