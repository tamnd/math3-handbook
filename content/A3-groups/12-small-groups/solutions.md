---
title: Solutions
---

## Check yourself

::: answer chk:cls-tools
1. In $\mathbb{Z}/6$, $0$ has order 1, $3$ has order 2, $2$ and $4$ have order 3, and $1$ and $5$ have order 6. The profile is $1{:}1 \ 2{:}1 \ 3{:}2 \ 6{:}2$. In $S_3$ the three transpositions have order 2 and the two 3-cycles have order 3, so the profile is $1{:}1 \ 2{:}3 \ 3{:}2$.
2. Every element other than $0$ has order 2, so the profile is $1{:}1 \ 2{:}7$.
3. For $8 = 2^3$ there are $p(3) = 3$ groups: $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$ and $(\mathbb{Z}/2)^3$. For $12 = 2^2 \cdot 3$ there are $p(2) \cdot p(1) = 2$ groups: $\mathbb{Z}/4 \times \mathbb{Z}/3 \cong \mathbb{Z}/12$ and $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/3 \cong \mathbb{Z}/2 \times \mathbb{Z}/6$.
:::

::: answer chk:cls-prime-squares
1. In $\mathbb{Z}/25$ the four multiples $5, 10, 15, 20$ have order 5, and the other 20 elements other than $0$ have order 25. The profile is $1{:}1 \ 5{:}4 \ 25{:}20$. In $\mathbb{Z}/5 \times \mathbb{Z}/5$ every element other than $0$ has order 5, so the profile is $1{:}1 \ 5{:}24$.
2. $U(10) = \{1, 3, 7, 9\}$ and $3^2 = 9$, $3^4 = 81 = 1$, so $3$ has order 4 and $U(10) \cong \mathbb{Z}/4$. In $U(12) = \{1, 5, 7, 11\}$ the squares $25$, $49$ and $121$ are all $1$, so $U(12) \cong \mathbb{Z}/2 \times \mathbb{Z}/2$.
3. There are $p^2 - 1$ elements of order $p$, and each subgroup of order $p$ contains $p - 1$ of them. Two different subgroups of order $p$ meet only in $0$. So there are $(p^2 - 1)/(p - 1) = p + 1$ subgroups.
:::

::: answer chk:cls-pq
1. $21 = 3 \cdot 7$ with $3 \mid 6$, $39 = 3 \cdot 13$ with $3 \mid 12$, and $55 = 5 \cdot 11$ with $5 \mid 10$ have a group that is not abelian. For $15$, $33$ and $35$ we have $3 \nmid 4$, $3 \nmid 10$ and $5 \nmid 6$, so every group of these orders is cyclic.
2. $s r s^{-1} = r^{-1} = r^4$, so $k = -1$, or $k = 4$.
3. $U(11)$ is cyclic of order 10. The element of order 2 is $10 = -1$. The elements of order 5 are $3, 4, 5, 9$: for example $3^5 = 243 = 22 \cdot 11 + 1$.
:::

::: answer chk:cls-order-eight
1. The identity has order 1, the half turn and the four reflections have order 2, and the quarter turns by $90^\circ$ and $270^\circ$ have order 4. The profile is $1{:}1 \ 2{:}5 \ 4{:}2$.
2. $(i j)^2 = k^2 = -1$. $i j i^{-1} = k (-i) = -k i = -j$. $k j = -i$.
3. $U(24) = \{1, 5, 7, 11, 13, 17, 19, 23\}$. Each square is $1$ modulo 24: $25 = 24 + 1$, $49 = 2 \cdot 24 + 1$, $121 = 5 \cdot 24 + 1$, $169 = 7 \cdot 24 + 1$, $289 = 12 \cdot 24 + 1$, $361 = 15 \cdot 24 + 1$ and $529 = 22 \cdot 24 + 1$. So the profile is $1{:}1 \ 2{:}7$, and $U(24) \cong (\mathbb{Z}/2)^3$.
:::

::: answer chk:cls-order-twelve
1. The turn $r$ by $60^\circ$ has order 6. The rotations have the orders $1, 6, 3, 2, 3, 6$, and the six reflections have order 2. So no element has order 4.
2. $(b y)^2 = b (y b y^{-1}) y^2 = b b^{-1} y^2 = y^2$. As $y^2$ has order 2, $b y$ has order 4.
3. In $\mathbb{Z}/12$ and $\mathbb{Z}/2 \times \mathbb{Z}/6$ every subgroup is normal. In $A_4$ the Sylow 2-subgroup is normal, as @sec:cls-order-twelve shows. In $D_6$ there are three Sylow 2-subgroups $\{e, r^3, s r^i, s r^{i+3}\}$ for $i = 0, 1, 2$. In $\mathrm{Dic}_3$, $b y b^{-1} = b^2 y$ is not in $\langle y \rangle$. So the answer is $\mathbb{Z}/12$, $\mathbb{Z}/2 \times \mathbb{Z}/6$ and $A_4$.
:::

::: answer chk:cls-table
1. $D_5$, with profile $1{:}1 \ 2{:}5 \ 5{:}4$.
2. Among the groups of order 12, only $\mathbb{Z}/12$ and $\mathrm{Dic}_3$ have one element of order 2, and only $\mathbb{Z}/12$ has an element of order 12. So the group is $\mathrm{Dic}_3$.
3. $D_3$, $D_5$, $D_7$ and $A_4$.
:::

::: answer chk:cls-beyond
1. For $32 = 2^5$ there are $p(5) = 7$ abelian groups. For $24 = 2^3 \cdot 3$ there are $p(3) \cdot p(1) = 3$.
2. $y x y^{-1} = x^{-1}$, and $x^{-1} \neq x$ since $x$ has order 4. So $y x \neq x y$.
3. By the binomial theorem, $(1 + p)^k = 1 + k p + \binom{k}{2} p^2 + \dots \equiv 1 + k p \pmod{p^2}$. This is $1$ modulo $p^2$ exactly when $p \mid k$, so the order of $1 + p$ is $p$.
:::

## Exercises

::: solution exr:cls-name-units
1. In $U(7)$, $6$ has order 2, $2$ and $4$ have order 3, and $3$ and $5$ have order 6. In $U(9) = \{1, 2, 4, 5, 7, 8\}$, $8$ has order 2, $4$ and $7$ have order 3, and $2$ and $5$ have order 6. Both have the profile $1{:}1 \ 2{:}1 \ 3{:}2 \ 6{:}2$, so both are $\mathbb{Z}/6$.
2. In $U(15)$, the elements $4, 11, 14$ have order 2, and $2, 7, 8, 13$ have order 4. In $U(16)$, the elements $7, 9, 15$ have order 2, and $3, 5, 11, 13$ have order 4. Both have the profile $1{:}1 \ 2{:}3 \ 4{:}4$, so both are $\mathbb{Z}/4 \times \mathbb{Z}/2$.
:::

::: solution exr:cls-name-shapes
1. The rotations are the identity and the half turns about the three axes through the centres of opposite faces. The half turns have order 2, so the group is $\mathbb{Z}/2 \times \mathbb{Z}/2$.
2. Let $r = (1\ 2\ 3\ 4)$ and $s = (1\ 3)$. Then $s r s^{-1} = (3\ 2\ 1\ 4) = r^{-1}$, and $s \notin \langle r \rangle$. So the group is $\{r^i s^j\}$, of order 8, and not abelian. It has the elements $s$ and $r^2$ of order 2, so it is not $Q_8$, and it is $D_4$ by @thm:cls-order-eight.
3. The first column of an invertible matrix is one of the 3 vectors other than $0$, and the second column is one of the 2 vectors outside the span of the first. So the group has 6 elements. The matrices $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ do not commute, so the group is $D_3 \cong S_3$ by @prop:cls-2p.
:::

::: solution exr:cls-profiles-ten
$D_5$ has the profile $1{:}1 \ 2{:}5 \ 5{:}4$, and $\mathbb{Z}/10$ has $1{:}1 \ 2{:}1 \ 5{:}4 \ 10{:}4$. In $\mathbb{Z}/2 \times \mathbb{Z}/5$, the order of $(a, b)$ is the least common multiple of the orders of $a$ and $b$. So $(1, 0)$ has order 2, the four $(0, b)$ with $b \neq 0$ have order 5, and the four $(1, b)$ with $b \neq 0$ have order 10. The profile is that of $\mathbb{Z}/10$, and $(1, 1)$ generates, so $\mathbb{Z}/2 \times \mathbb{Z}/5 \cong \mathbb{Z}/10$.
:::

::: solution exr:cls-count-orders
Orders 22 and 26 have two groups each, $\mathbb{Z}/2p$ and $D_p$, by @prop:cls-2p. Order 25 has two, $\mathbb{Z}/25$ and $\mathbb{Z}/5 \times \mathbb{Z}/5$, by @prop:cls-p-squared. Orders 33 and 35 have one each, by part 1 of @thm:cls-pq, since $3 \nmid 10$ and $5 \nmid 6$. Order 39 has two, by part 2, since $3 \mid 12$.
:::

::: solution exr:cls-order-nine
Every element other than $e$ has order 3, so $H = \langle a \rangle$ has order 3 and index 3. The prime 3 is the smallest prime that divides 9, so $H$ is normal by @cor:act-smallest-prime-index. For $b \in G$, the map $c_b(h) = b h b^{-1}$ is then an automorphism of $H$. As $b^3 = e$, we get $c_b^3 = c_{b^3} = \mathrm{id}$, so the order of $c_b$ divides 3. An automorphism of $H \cong \mathbb{Z}/3$ sends a generator to a generator, so $\operatorname{Aut}(H)$ has the two elements $x \mapsto x$ and $x \mapsto -x$ (@prop:hom-aut-cyclic). The order of $c_b$ divides both 2 and 3, so $c_b$ is the identity, and $b a = a b$. As $a$ and $b$ are arbitrary, $G$ is abelian.
:::

::: solution exr:cls-order-21
In $G$ the product is $(a, i)(c, j) = (a + 2^i c, \ i + j)$.

1. $2^3 = 8 = 1$ in $U(7)$ and $2 \neq 1$, so $2$ has order 3, and $j \mapsto (x \mapsto 2^j x)$ is a homomorphism from $\mathbb{Z}/3$ to $\operatorname{Aut}(\mathbb{Z}/7)$. $G$ is not abelian, since $(0, 1)(1, 0) = (2, 1)$ and $(1, 0)(0, 1) = (1, 1)$.
2. Let $k = 2^j$. Then $(a, j)^3 = ((1 + k + k^2) a, \ 3j) = ((1 + k + k^2) a, 0)$. If $j \neq 0$, then $k \neq 1$ and $(k - 1)(1 + k + k^2) = k^3 - 1 = 0$ in $\mathbb{Z}/7$, so $1 + k + k^2 = 0$, and $(a, j)$ has order 3. The six elements $(a, 0)$ with $a \neq 0$ have order 7. The profile is $1{:}1 \ 3{:}14 \ 7{:}6$.
3. In $G'$ the product is $(a, i)(c, j) = (a + 4^i c, \ i + j)$. Let $f(a, j) = (a, 2j)$. Then $f(a, i) f(c, j) = (a + 2^{2i} c, \ 2i + 2j) = f(a + 4^i c, \ i + j)$, so $f$ is a homomorphism. It is a bijection, since $2$ is invertible modulo 3. So $G' \cong G$.
:::

::: solution exr:cls-tell-twelve
$D_6$ has 7 elements of order 2 (the half turn and six reflections), 2 of order 3, and the center $\{e, r^3\}$. $A_4$ has 3 elements of order 2, 8 of order 3, and the center $\{e\}$. $\mathrm{Dic}_3$ has 1 element of order 2, 2 of order 3, and the center $\{e, y^2\}$. The number of elements of order 2 tells all three apart. The number of elements of order 3 and the center only separate $A_4$ from the other two.
:::

::: solution exr:cls-two-p
An element of order 2 generates a subgroup of order 2, which is a Sylow 2-subgroup, and each such subgroup contains exactly one element of order 2. So the number of elements of order 2 is $n_2$. By @thm:syl-third, $n_2$ divides $p$, so $n_2 = 1$ or $n_2 = p$.

Let $t$ be the only element of order 2. For each $g$, the element $g t g^{-1}$ has order 2, so it is $t$, and $t$ lies in the center. By @thm:act-cauchy there is an element $r$ of order $p$. Then $(r t)^j = r^j t^j$, which is $e$ only when $p \mid j$ and $2 \mid j$. So $r t$ has order $2p$, and $G$ is cyclic.
:::

::: solution exr:cls-matrices
1. $A$ is the turn by $90^\circ$ and $B$ is the reflection in the first axis. $B A B^{-1} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} = A^{-1}$, so the group is $\{A^i B^j\}$ with 8 elements, the symmetries of a square. It is $D_4$, with profile $1{:}1 \ 2{:}5 \ 4{:}2$: $A^2$, $B$, $AB$, $A^2 B$ and $A^3 B$ have order 2, and $A$ and $A^3$ have order 4.
2. $I^2 = J^2 = -1$, $I J = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$ with $(I J)^2 = -1$, and $J I J^{-1} = I^{-1}$. So the group is $\{\pm 1, \pm I, \pm J, \pm I J\}$, with one element $-1$ of order 2 and six of order 4. The profile is $1{:}1 \ 2{:}1 \ 4{:}6$, and the group is $Q_8$.
:::

::: solution exr:cls-compute
A loop over `All()` prints the 28 rows. Each profile, center and number of subgroups agrees with the table, for example `Dic_3` gives `1:1 2:1 3:2 4:6 6:2`, center 2 and 8 subgroups. The test `TestPairwise` of the package runs `Isomorphism` on the pairs of the same order, and it finds no isomorphism. For part 3, list the 12 elements of $U(21)$ as $0, \dots, 11$ and fill in the table by multiplying modulo 21. `Isomorphism` finds a map to $\mathbb{Z}/2 \times \mathbb{Z}/6$ and none to $\mathbb{Z}/12$. This agrees with $U(21) \cong U(3) \times U(7) \cong \mathbb{Z}/2 \times \mathbb{Z}/6$ and with the profile $1{:}1 \ 2{:}3 \ 3{:}2 \ 6{:}6$.
:::

::: solution exr:cls-pq-choice
$U(q)$ is cyclic of order $q - 1$ by @prop:fab-field-cyclic, so it has exactly one subgroup of order $p$ (@thm:cos-cyclic-subgroups). That subgroup is $\langle b \rangle$, and it contains $c$, so $c = b^j$ with $1 \leq j < p$. Let $G_b$ and $G_c$ be the two groups. Define $f : G_c \to G_b$ by $f(a, s) = (a, j s)$. In $G_c$, $(a, s)(a', t) = (a + c^s a', \ s + t)$. Then
$$ f(a, s) f(a', t) = (a + b^{j s} a', \ j s + j t) = (a + c^s a', \ j (s + t)) = f((a, s)(a', t)) . $$
So $f$ is a homomorphism, and it is a bijection, since $j$ is invertible modulo $p$.
:::

::: solution exr:cls-abelian-p-cubed
In $\mathbb{Z}/p^3$ the solutions of $p x = 0$ are the $p$ multiples of $p^2$. In $\mathbb{Z}/p^2 \times \mathbb{Z}/p$ they are the pairs $(u, v)$ with $u$ a multiple of $p$, which gives $p \cdot p = p^2$ elements. In $(\mathbb{Z}/p)^3$ every element is a solution, so there are $p^3$. An isomorphism sends solutions of $p x = 0$ to solutions, so the three groups are pairwise not isomorphic. By @thm:fab-structure, an abelian group of order $p^3$ is a product of cyclic groups of prime power order. Their orders are powers of $p$ with product $p^3$, so the exponents form one of the partitions $3$, $2 + 1$ and $1 + 1 + 1$, which give the three groups.
:::

::: solution exr:cls-dic3-order
The relation $x a x^{-1} = a^{-1}$ gives $x a^m = a^{-m} x$, so you can move every $x$ in a word to the right of every $a$. Also $x^4 = a^6 = e$, so $x^{-1} = x^3$, and $x^2 = a^3$ reduces each power of $x$ to $a^{3m} x^n$ with $n \leq 1$. Then $a^6 = e$ reduces the power of $a$. So every element is $a^m x^n$ with $0 \leq m < 6$ and $n \leq 1$, and $|G| \leq 12$. By @sec:cls-order-twelve, von Dyck's theorem gives a homomorphism from $G$ to $\mathrm{Dic}_3$ with $a \mapsto b y^2$ and $x \mapsto y$. Its image contains $y$ and $b = (b y^2) y^{-2}$, so it is onto, and $|G| \geq 12$. So $|G| = 12$, and the homomorphism is an isomorphism.
:::

::: solution exr:cls-twelve-no-six
1. Each of the four Sylow 3-subgroups has two elements of order 3, and two of them meet only in $e$. So there are 8 elements of order 3 in them, and every element of order 3 generates a Sylow 3-subgroup.
2. A Sylow 2-subgroup has 4 elements, and none of them has order 3. So it consists of the four elements whose order is not 3. Each Sylow 2-subgroup is this set, so $n_2 = 1$, and it is normal.
3. Let $g$ have order 6 and $P = \langle g^2 \rangle$, of order 3. The element $g$ commutes with $g^2$, so $\langle g \rangle \subseteq N_G(P)$, and $|N_G(P)| \geq 6$. But $|N_G(P)| = 12 / n_3 = 3$ by @thm:syl-third. This is a contradiction.
:::

::: solution exr:cls-abelianization
For the abelian groups $\mathbb{Z}/12$ and $\mathbb{Z}/2 \times \mathbb{Z}/6$, $G' = \{e\}$ and $G/G' = G$.

For $A_4$, the quotient by $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ has order 3, so it is abelian, and $A_4' \subseteq V$ by @prop:hom-abelianization. $A_4'$ is normal and not $\{e\}$. Conjugation by $(1\ 2\ 3)$ moves the three elements of order 2 of $V$ in a cycle, so no subgroup of order 2 is normal. So $A_4' = V$ and $A_4 / A_4' \cong \mathbb{Z}/3$.

For $D_6$, $s r s^{-1} r^{-1} = r^{-2}$, so $\langle r^2 \rangle \subseteq D_6'$. In $D_6 / \langle r^2 \rangle$ the images of $r$ and $s$ have order 2 and commute, since $s r s^{-1} = r^{-1} = r \cdot r^{-2}$. So the quotient is abelian, $D_6' = \langle r^2 \rangle$ of order 3, and $D_6 / D_6' \cong \mathbb{Z}/2 \times \mathbb{Z}/2$.

For $\mathrm{Dic}_3$, $y b y^{-1} b^{-1} = b^{-2} = b$, so $\langle b \rangle \subseteq \mathrm{Dic}_3'$. The quotient by $\langle b \rangle$ is the image of $\langle y \rangle$, which is $\mathbb{Z}/4$ and abelian. So $\mathrm{Dic}_3' = \langle b \rangle$ and $\mathrm{Dic}_3 / \mathrm{Dic}_3' \cong \mathbb{Z}/4$.

The quotients $\mathbb{Z}/3$, $\mathbb{Z}/2 \times \mathbb{Z}/2$ and $\mathbb{Z}/4$ are pairwise not isomorphic, so they tell $A_4$, $D_6$ and $\mathrm{Dic}_3$ apart.
:::

::: solution exr:cls-sixteen-compute
The profiles are:

| group | profile | center | subgroups |
| --- | --- | --- | --- |
| $\mathbb{Z}/16$ | $1{:}1 \ 2{:}1 \ 4{:}2 \ 8{:}4 \ 16{:}8$ | 16 | 5 |
| $\mathbb{Z}/8 \times \mathbb{Z}/2$ | $1{:}1 \ 2{:}3 \ 4{:}4 \ 8{:}8$ | 16 | 11 |
| $\mathbb{Z}/4 \times \mathbb{Z}/4$ | $1{:}1 \ 2{:}3 \ 4{:}12$ | 16 | 15 |
| $\mathbb{Z}/4 \times (\mathbb{Z}/2)^2$ | $1{:}1 \ 2{:}7 \ 4{:}8$ | 16 | 27 |
| $(\mathbb{Z}/2)^4$ | $1{:}1 \ 2{:}15$ | 16 | 67 |
| $D_4 \times \mathbb{Z}/2$ | $1{:}1 \ 2{:}11 \ 4{:}4$ | 4 | 35 |
| $Q_8 \times \mathbb{Z}/2$ | $1{:}1 \ 2{:}3 \ 4{:}12$ | 4 | 19 |
| `Twist(8, 2, 3)` | $1{:}1 \ 2{:}5 \ 4{:}6 \ 8{:}4$ | 2 | 15 |
| `Twist(8, 2, 5)` | $1{:}1 \ 2{:}3 \ 4{:}4 \ 8{:}8$ | 4 | 11 |
| `Twist(8, 2, 7)` $= D_8$ | $1{:}1 \ 2{:}9 \ 4{:}2 \ 8{:}4$ | 2 | 19 |
| `Twist(4, 4, 3)` | $1{:}1 \ 2{:}3 \ 4{:}12$ | 4 | 15 |

1. There are eight different profiles. $\mathbb{Z}/8 \times \mathbb{Z}/2$ and `Twist(8, 2, 5)` share one. $\mathbb{Z}/4 \times \mathbb{Z}/4$, $Q_8 \times \mathbb{Z}/2$ and `Twist(4, 4, 3)` share another.
2. In the first pair the centers have 16 and 4 elements. In the triple, $\mathbb{Z}/4 \times \mathbb{Z}/4$ has a center of 16 elements and the other two have 4, and $Q_8 \times \mathbb{Z}/2$ has 19 subgroups against 15 for `Twist(4, 4, 3)`. So the eleven groups are pairwise not isomorphic. Three more groups complete the fourteen of order 16.
:::

::: solution exr:cls-p-cubed
1. $Z(G) \neq \{e\}$ by @prop:act-p-group-center, and $Z(G) \neq G$. If $|Z(G)| = p^2$, then $G/Z(G)$ has order $p$, so it is cyclic, and $G$ is abelian by @exr:hom-center-cyclic-quotient. So $|Z(G)| = p$. Then $G/Z(G)$ has order $p^2$ and is not cyclic, so it is $\mathbb{Z}/p \times \mathbb{Z}/p$ by @prop:cls-p-squared.
2. $G/Z(G)$ is abelian, so $[x, y]$ maps to the identity and lies in $Z(G)$. Let $c = [y, x]$, so that $y x y^{-1} = c x$ and $y^n x = c^n x y^n$. By induction, $(x y)^{n+1} = x^n y^n c^{n(n-1)/2} x y = x^{n+1} y^{n+1} c^{n(n+1)/2}$. For $n = p$, $c^p = e$ and $p$ divides $p(p - 1)/2$, since $p - 1$ is even. So $(x y)^p = x^p y^p$. As $G/Z(G)$ has exponent $p$, $x^p \in Z(G)$, so $x \mapsto x^p$ is a homomorphism to $Z(G)$.
3. Let $z = [x, y]$. If $z = e$, then $x$ and $y$ commute, and $G$, generated by $x$, $y$ and $Z(G)$, is abelian. So $z \neq e$ and $Z(G) = \langle z \rangle$. Then $\langle x, y \rangle$ contains $Z(G)$ and maps onto $G/Z(G)$, so it is $G$. The relations $x^p = y^p = z^p = e$, $z = x y x^{-1} y^{-1}$ and $z$ central let you write every word as $x^a y^b z^c$, so the presented group has at most $p^3$ elements. In $U_3(\mathbb{F}_p)$, the matrices $X$ with $a = 1$ and $Y$ with $b = 1$ have the commutator $Z$ with $c = 1$, and they satisfy the same relations (@exr:act-heisenberg). By von Dyck's theorem, the presented group maps onto $G$ and onto $U_3(\mathbb{F}_p)$, both of order $p^3$. So both maps are isomorphisms, and $G \cong U_3(\mathbb{F}_p)$.
4. Some $a$ has $a^p \neq e$, and $a$ has order $p^2$, since $G$ is not cyclic. $N = \langle a \rangle$ has index $p$, so it is normal. The image of $x \mapsto x^p$ contains $a^p \neq e$, so it is $Z(G) = \langle a^p \rangle$, and the kernel $K$ has order $p^2$. $K \cap N = \langle a^p \rangle$ has order $p$, so there is $b \in K$ with $b \notin N$, and $b$ has order $p$. Then $N \cap \langle b \rangle = \{e\}$ and $G = N \rtimes \langle b \rangle$ (@thm:sdp-internal-semidirect). As $[b, a] \in Z(G) = \langle a^p \rangle$, $b a b^{-1} = a^{1 + jp}$, with $j \not\equiv 0 \pmod p$ since $G$ is not abelian. Choose $m$ with $m j \equiv 1 \pmod p$. Then $b^m a b^{-m} = a^{(1 + jp)^m} = a^{1 + p}$, as in @chk:cls-beyond, and $b^m$ also lies in $K$ and not in $N$. So $G \cong \mathbb{Z}/p^2 \rtimes_\varphi \mathbb{Z}/p$ with $\varphi_1(x) = (1 + p) x$.
5. In the group of part 3 every element except $e$ has order $p$. The group of part 4 has the element $a$ of order $p^2$.
:::

::: solution exr:cls-abelian-counts
1. $1024 = 2^{10}$ gives $p(10) = 42$. $1728 = 2^6 \cdot 3^3$ gives $p(6) \cdot p(3) = 11 \cdot 3 = 33$. $2000 = 2^4 \cdot 5^3$ gives $p(4) \cdot p(3) = 5 \cdot 3 = 15$.
2. Factor $n = p_1^{e_1} \cdots p_r^{e_r}$ and multiply $p(e_1) \cdots p(e_r)$. The order with the most abelian groups is 1024, with 42. Next come 1728 with 33, and 512, 1152 and 1536 with 30 each. The count is 1 exactly when every $e_i = 1$, that is when $n$ is squarefree, and this happens for 1215 orders $n \leq 2000$, counting $n = 1$.
3. The share is about $42 / (4.9 \cdot 10^{10}) \approx 8.6 \cdot 10^{-10}$, less than one in a billion.
:::
