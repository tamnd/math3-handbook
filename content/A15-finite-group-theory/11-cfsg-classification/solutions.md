---
title: Solutions
---

## Check yourself

::: answer chk:cfsg-opening
1. Its order is $127 \cdot (127^2 - 1)/2 = 1024128$, and this is larger than 1000000.
2. We have $175560 = 2^3 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 19$, so $q^N$ is $8, 3, 5, 7, 11$ or $19$. For $N = 1$ the groups $\mathrm{PSL}_2(q)$ have the orders 504, 12, 60, 168, 660 and 3420. For $N = 3$ we have $q = 2$ with $|\mathrm{PSL}_3(2)| = 168$, and the group $\mathrm{PSU}_3(2)$ of order 72 is not simple. The type ${}^2G_2$ needs a power of 3. No alternating group and no derived group of an exception has the order 175560.
3. Between $\mathrm{PSL}_2(25)$ of order $25 \cdot 624/2 = 7800$ and $\mathrm{PSL}_2(27)$ of order $27 \cdot 728/2 = 9828$.
:::

::: answer chk:cfsg-statement
1. Only $\mathrm{PSL}_4(2) \cong A_8$. The groups $A_4 \cong \mathrm{PSL}_2(3)$ and $\mathrm{Sz}(2) = {}^2B_2(2)$ are solvable, and $\mathrm{PSp}_4(2)$ has a derived group of index 2.
2. The order is $16 \cdot 20160 = 322560$. An example is $\mathrm{AGL}_4(2)$, since $\mathrm{GL}_4(2) = \mathrm{PSL}_4(2) \cong A_8$.
3. The definition does not exclude it. The simple groups of the form $H/K$ with $H \le S_{100}$ have smaller orders than $G$, so they are on the list. This is all that the word *known* asks. In the proof such a $G$ must lead to a contradiction like every other counterexample.
:::

::: answer chk:cfsg-mathieu
1. In the second case. As $G$ is 2-transitive, $G_x$ is transitive on $X \setminus \{x\}$, and so each $a \in G$ outside $G_x$ is in $G_x\,g\,G_x$. Without this the elements $hah$ could lie outside the set $D = G \cup GhG$ of the proof.
2. There are $95040/(12 \cdot 11) = 720$. They form a group isomorphic to $M_{10}$.
3. The stabilizer of a point in $M_{11}$ is $M_{10}$, and it is not simple. It has a subgroup $\mathrm{PSL}_2(9)$ of index 2.
:::

::: answer chk:cfsg-involutions
1. For example $u = (1\ 2)(3\ 4)$ and $v = (2\ 3)(4\ 5)$. Then $uv = (1\ 2\ 4\ 5\ 3)$.
2. The bound is $(8^2 - 1)! = 63!$.
3. It uses it twice. The conjugates of $u$ are involutions, so $t \ge |G|/m$. And the lemma counts products of two elements of order 2, because such elements invert their product by @eq:cfsg-invert.
:::

::: answer chk:cfsg-outline
1. The part on characteristic 2 type. For such a group of large 2-rank one shows that it is of characteristic 2 type.
2. No. The subgroup $N_G(\langle z \rangle) = C_G(z)$ is 2-local, and it has a normal subgroup $A_6$ on the letters $5, \dots, 10$. This is a component, so $F^*$ of the 2-local subgroup is not a 2-group.
3. The odd order theorem. The volumes on quasithin groups and basic facts on the sporadic groups are also right.
:::

::: answer chk:cfsg-sporadic
1. $J_4$ and $\mathrm{Ly}$.
2. The prime 19 divides $|J_1|$ and does not divide $|M_{24}|$. The order of a quotient of a subgroup divides the order of the group.
3. No. The condition on the orders is necessary and not sufficient. The order of $J_1$ also divides $|M|$, and $J_1$ is a pariah.
:::

::: answer chk:cfsg-uses
1. Only 9. By part 2 with $n = 2$ the index is $q + 1 = 9$. The group of order 504 has no other name in the parts 1 to 5.
2. Only $A_{30}$ and $S_{30}$, by @thm:cfsg-multiply.
3. In the choice of a counterexample of the smallest order. An infinite group has no such order, and a proper subgroup or quotient need not be smaller in any sense.
:::

::: answer chk:cfsg-research
1. The three characters of $S_3$ have $\chi(1)/\chi(1) = 1$. So there are $6 \cdot 3 = 18$ pairs. These are the pairs $(x, y)$ with $xy = yx$.
2. Three of the degrees 1, 1, 2, 3, 3 are not divisible by 3. The normalizer of a Sylow 3-subgroup is $S_3$, with the degrees 1, 1 and 2. Again there are three.
3. The numbers 1, 3 and 6. The equation $x^3 = 1$ has three solutions, and they form $A_3$. For $n = 2$ there are four solutions.
:::

::: answer chk:cfsg-computing
1. It is $\mathrm{PSL}_3(3)$. Here $q^N$ is 16, 27 or 13. For $N = 1$ the orders are 4080, 9828 and 1092. For $N = 2$ only $\mathrm{Sz}(4)$ would fit, and 4 is no odd power of 2. For $N = 3$ we have $q = 3$, and $\mathrm{PSL}_3(3)$ has the order $27 \cdot 8 \cdot 26 = 5616$. The group $\mathrm{PSU}_3(3)$ has 6048 elements, and ${}^2G_2(3)$ has 1512 and is not simple. For $N = 4$ we have $q = 2$ and the group of order 720. No $k!/2$, no sporadic group and no derived group of an exception has this order.
2. The answer "$\mathrm{PSL}_3(4)$". An element of order 15 proves the answer "$A_8$".
3. Not necessarily. The group $M_{10} \times \mathbb{Z}/11$ has $720 \cdot 11 = 7920$ elements.
:::

## Exercises

::: solution exr:cfsg-below-1000
In the table of Section 11.1 the orders below 1000 are $60$ and $360$ for $A_5$ and $A_6$, and $|\mathrm{PSL}_2(q)| = 168, 504, 660$ for $q = 7, 8, 11$. The next one is $|\mathrm{PSL}_2(13)| = 1092$. The other rows start with $|\mathrm{PSL}_3(3)| = 5616$. So there are five groups, with the orders 60, 168, 360, 504 and 660. They are the bold numbers of @eq:tnsf-survivors.

The sieve left 21 numbers. It could not say that the 16 other numbers have no simple group, and it did not say that each bold number has only one. The classification gives both. For these small orders it is not needed. They were settled by hand between 1892 and 1895, as Section 4.7 reports.
:::

::: solution exr:cfsg-alternating-names
By the table in Section 11.2 they are $A_5 \cong \mathrm{PSL}_2(4) \cong \mathrm{PSL}_2(5)$, $A_6 \cong \mathrm{PSL}_2(9)$ and $A_8 \cong \mathrm{PSL}_4(2)$.

For $A_7$ the order is $2520 = 2^3 \cdot 3^2 \cdot 5 \cdot 7$. As in @ex:cfsg-7920, $q^N$ is $8$, $9$, $5$ or $7$. For $N = 1$ we get the orders 504, 360, 60 and 168. For $N = 2$ we would need $\mathrm{Sz}(3)$, which does not exist. For $N = 3$ we have $q = 2$, with the orders 168 and 72. The simple derived groups of the exceptions have the orders 360, 6048, 504 and 17971200. So 2520 does not occur.
:::

::: solution exr:cfsg-m24-order
Since $M_{24}$ is 5-transitive, there is an element that maps the first five points to the given ones. All such elements form a coset of the subgroup that fixes $1, \dots, 5$. So there are 48. The number of ordered choices of five different points is $24 \cdot 23 \cdot 22 \cdot 21 \cdot 20 = 5100480$. Hence $|M_{24}| = 5100480 \cdot 48 = 244823040$.
:::

::: solution exr:cfsg-an-involution
In $S_n$ the conjugates of $z$ are the products of two disjoint transpositions. There are $\frac12\binom{n}{2}\binom{n-2}{2} = \frac{n!}{8\,(n-4)!}$ of them, so $|C_{S_n}(z)| = 8\,(n - 4)!$. The odd permutation $(1\ 2)$ commutes with $z$. So half of $C_{S_n}(z)$ is in $A_n$, and $|C_{A_n}(z)| = 4\,(n - 4)!$. The number of conjugates in $A_n$ is $\frac{n!/2}{4(n-4)!}$, which is the same as in $S_n$.

The order $4\,(n-4)!$ is smallest for $n = 5$ only, where it is 4. For $n = 6$ it is 8.
:::

::: solution exr:cfsg-psl2-centralizer
*Even $q$.* Then $G = \mathrm{SL}_2(q)$ and $u$ is a matrix $A \ne 1$ with $(A - 1)^2 = 0$. In a suitable basis of $\mathbb{F}_q^2$ the matrix is $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. The matrices that commute with it are the matrices $\begin{pmatrix} a & s \\ 0 & a \end{pmatrix}$. The determinant 1 means $a^2 = 1$, so $a = 1$. The $q$ matrices with $a = 1$ form a group isomorphic to the additive group of $\mathbb{F}_q$.

*Odd $q$.* Let $u$ be the image of $A \in \mathrm{SL}_2(q)$. Then $A^2 = \pm 1$ and $A \ne \pm 1$. If $A^2 = 1$, then $A$ has the eigenvalues $1$ and $-1$, and the determinant is $-1$. So $A^2 = -1$. The matrix $A$ is not a scalar $c$, because then $c^2 = -1$ and the determinant $c^2$ is not 1. So the characteristic polynomial of $A$ is $y^2 + 1$. An element $B \in \mathrm{SL}_2(q)$ gives an element of $C_G(u)$ if and only if $BA = AB$ or $BA = -AB$.

First let $BA = AB$. As $A$ is not a scalar matrix, $B = c + dA$ with $c, d \in \mathbb{F}_q$, and $\det B = c^2 + d^2$. Let $K$ be the group of these $B$ with $c^2 + d^2 = 1$.

- If $q \equiv 1 \pmod 4$, there is an $i \in \mathbb{F}_q$ with $i^2 = -1$. Then $c^2 + d^2 = (c + id)(c - id)$. So $B \mapsto c + id$ is an isomorphism from $K$ to $\mathbb{F}_q^{*}$, and $|K| = q - 1$.
- If $q \equiv 3 \pmod 4$, the matrices $c + dA$ form a field with $q^2$ elements, in which $A$ has the square $-1$. There $B^q = c - dA$, so $\det B = B^{q+1}$. Hence $K$ is the subgroup of order $q + 1$ of a cyclic group of order $q^2 - 1$.

In both cases $K$ is cyclic. It contains $-1$. Its image in $G$ is cyclic of order $n = (q \mp 1)/2$ and contains $u$.

Now let $BA = -AB$. The matrices $A$ and $-A$ have the same characteristic polynomial and are not scalar, so there is an invertible $B_0$ with $B_0AB_0^{-1} = -A$. The matrices $c + dA$ have every nonzero element of $\mathbb{F}_q$ as a determinant: in the first case this is clear from the product, and in the second one $B^{q+1}$ takes all values of $\mathbb{F}_q^{*}$. So we can multiply $B_0$ by such a matrix and get $B_1$ with $\det B_1 = 1$ and $B_1A = -AB_1$. All such $B$ form the coset $KB_1$. For $k = c + dA \in K$ we have $B_1kB_1^{-1} = c - dA = k^{-1}$. The matrix $B_1^2$ commutes with $A$, so $B_1^2 = c + dA$. It commutes with $B_1$ too, so $c + dA = c - dA$, and $B_1^2 = c$ with $c^2 = 1$. Hence the image of $B_1$ in $G$ has order 2. So $C_G(u)$ is a cyclic group of order $n$ together with an involution outside of it that inverts it. This is the dihedral group of order $2n = q \mp 1$. For $q = 5$ we have $n = 2$, and the group is $V_4$.
:::

::: solution exr:cfsg-dihedral
Let $x = uv$ and $H = \langle u, v \rangle = \langle x, u \rangle$. By @eq:cfsg-invert $uxu^{-1} = x^{-1}$. So $\langle x \rangle$ is normal in $H$, and $H = \langle x \rangle \cup \langle x \rangle u$.

Suppose that $u \in \langle x \rangle$. Then $u$ commutes with $x$, so $x = x^{-1}$ and $x^2 = 1$. As $u \ne 1$, this means $u = x = uv$ and $v = 1$, which is false. So $u \notin \langle x \rangle$ and $|H| = 2n$. Since $u \ne v$, we have $n \ge 2$. The elements of $H$ are $x^k$ and $x^ku$ with $0 \le k < n$, and they multiply by the rules $x^n = u^2 = 1$ and $uxu = x^{-1}$. For $n \ge 3$ these are the rules of @prop:grp-dihedral-relations, so $H \cong D_n$. For $n = 2$ the group has order 4 and three involutions, so it is $V_4$.

We have $x^kux^{-k} = x^{2k}u$ and $v = u^{-1}x = ux = x^{-1}u$. Conjugation by $x^ku$ gives $x^{2k}u$ again. So $v$ is conjugate to $u$ if and only if $2k \equiv -1 \pmod n$ has a solution. This is true exactly for odd $n$.
:::

::: solution exr:cfsg-centralizer-two
Here $m = 2$, and @thm:cfsg-brauer-fowler gives $|G| \le 3! = 6$. Groups of order at most 5 are abelian. A group of order 6 has a subgroup of order 3, which is normal because its index is 2. So no such group is nonabelian and simple.

*Second proof.* Let $P$ be a Sylow 2-subgroup that contains $u$. The center of $P$ contains an involution $w$, and $\langle u, w \rangle \subseteq C_G(u)$. So $w = u$, and $P \subseteq C_G(u)$. Hence $|P| = 2$. By @cor:tnsf-smallest-prime a finite group with a cyclic Sylow 2-subgroup $P \ne 1$ has a normal subgroup of index $|P|$. So $G$ has a normal subgroup of index 2. As $G$ is simple, $|G| = 2$, and $G$ is abelian.
:::

::: solution exr:cfsg-m11-involutions
1. There is exactly one $g \in M_{11}$ with $g(a) = b$, $g(b) = a$, $g(c) = d$ and $g(d) = c$. The element $g^2$ fixes the four points, so $g^2 = 1$.
2. An element other than $1$ fixes at most three points. So an involution moves at least 8 of the 11 points, and the number of moved points is even. It has four or five cycles of length 2. The even permutations in $M_{11}$ form a normal subgroup of index 1 or 2. As $M_{11}$ is simple of order larger than 2, all its elements are even. So there are four cycles.
3. There are $\binom{11}{4} \cdot 3 = 990$ ways to write $(a\ b)(c\ d)$. By part 1 each of them belongs to one involution, and by part 2 each involution contains $\binom{4}{2} = 6$ of them. So there are $990/6 = 165$ involutions. Let $u$ and $u'$ be two of them, with the cycles $(a\ b)(c\ d)$ and $(a'\ b')(c'\ d')$. Take $g$ with $g(a) = a'$, $g(b) = b'$, $g(c) = c'$ and $g(d) = d'$. Then $gug^{-1}$ has the cycles $(a'\ b')(c'\ d')$, so it is $u'$ by part 1. Hence all involutions are conjugate, and $|C(u)| = 7920/165 = 48$.
:::

::: solution exr:cfsg-m11-twice
1. After the change of names $\langle a, b, b' \rangle$ is a subgroup of $M_{12}$ with 95040 elements, so it is $M_{12}$. Both $a$ and $b$ fix the point 12. So $\langle a, b \rangle$ lies in the stabilizer of a point. This stabilizer has $95040/12 = 7920$ elements, and it is equal to $\langle a, b \rangle$. All point stabilizers of the transitive group $M_{12}$ are conjugate, and one of them is $M_{11}$.
2. The first entries of the pairs in $D$ form the group $\langle a, b \rangle$, and the second entries form $\langle a^{-1}, b' \rangle = \langle a, b' \rangle$. Both projections are homomorphisms from $D$ onto a group with 7920 elements. As $|D| = 7920$, both are isomorphisms. So $\langle a, b' \rangle \cong \langle a, b \rangle \cong M_{11}$. The element $a$ moves the points $1, \dots, 11$ in one cycle, and $b'$ moves 12 to 1. So $\langle a, b' \rangle$ is transitive. A conjugate of $\langle a, b \rangle$ fixes a point, so the two groups are not conjugate.

`TestTwoEleven` does the computations.
:::

::: solution exr:cfsg-m22-pairs
Let the two points be $p$ and $q$. The group $H$ permutes them, and this gives a homomorphism $H \to S_2$. The kernel is the subgroup that fixes $p$ and $q$, and this is a conjugate of $M_{22}$ by @thm:cfsg-mathieu. As $M_{24}$ is 2-transitive, some element exchanges $p$ and $q$. So the index is 2, and $|H| = 2 \cdot 443520 = 887040$. The group $M_{24}$ is transitive on the sets of two points, so the index of $H$ is $\binom{24}{2} = 276$.
:::

::: solution exr:cfsg-four-three
Let $G$ be nonabelian, finite and simple. Then $G' = G \ne 1$, so $G$ is not solvable. By the odd order theorem $|G|$ is even. By @cor:tnsf-eight-or-twelve $|G|$ is divisible by 8 or by 12, so it is divisible by 4. If at most two primes divide $|G|$, then $|G| = p^aq^b$, and $G$ is solvable by Burnside's theorem (@thm:bpq-burnside). This is a contradiction. So we use one result of A8 and one of Chapter 4. Only the first claim needs the odd order theorem.
:::

::: solution exr:cfsg-solvable-maximal
No. Let $G = A_5$, and let $M = A_4$ be the stabilizer of the letter 5. It is solvable, and it is maximal because its index 5 is a prime. But $A_5$ is not solvable.

In @thm:cfsg-two-generated the condition is on *all* pairs of $G$. The pairs in $M$ generate solvable subgroups, but other pairs, for example $(1\ 2\ 3)$ and $(3\ 4\ 5)$, generate $A_5$.
:::

::: solution exr:cfsg-agl-no-extension
1. By a translation we may assume that one of the three vectors is $0$. The other two, $v$ and $w$, are different and not $0$, so they are independent over $\mathbb{F}_2$. An affine map that fixes $0$ is linear. If it fixes $v$ and $w$, it fixes the four vectors $0, v, w, v + w$. Let $y$ be another vector. Then $v, w, y$ is a basis, and the linear map that fixes $v$ and $w$ and sends $y$ to $y + v$ is in the subgroup. So no other vector is fixed.
2. By @lem:prim-one-point-more $G$ is 4-transitive. So the subgroup $G_{(Y)}$ for a set $Y$ of four points is conjugate to the subgroup that fixes $\infty$ and three vectors. It has order 4, and it fixes exactly $\infty$ and four vectors by part 1. So $G_{(Y)}$ has a set $Y'$ of exactly five fixed points, and $Y \subset Y'$. Let $Z$ be a set of four points in $Y'$. Then $G_{(Y)} \subseteq G_{(Z)}$, and both have order 4. So they are equal, and $Z' = Y'$. Hence $Z$ lies in only one of the sets of five points, namely in $Z'$.
3. Each set of four points lies in exactly one of the sets of five points, and each of these contains five sets of four points. So their number is $\binom{9}{4}/5 = 126/5$. This is not an integer, a contradiction.
:::

::: solution exr:cfsg-m11-twelve
1. By the chain $H$ is transitive. The stabilizer of one point is transitive on the 11 others, and the stabilizer of two points is transitive on the 10 others. So $H$ is 3-transitive by @lem:prim-one-point-more. Its order is $12 \cdot 11 \cdot 10 \cdot 6 = 7920$, and $|S| = 7920/12 = 660$.
2. The group $S$ is 2-transitive on 11 points, so it is primitive. Let $P = \langle a \rangle$. As in the proof of @thm:cfsg-mathieu, $C_S(P) = P$, and $|N_S(P)|$ divides 110. The number of Sylow 11-subgroups divides 60 and is $\equiv 1$ modulo 11, so it is 1 or 12. If it is 1, then $|N_S(P)| = 660$, which is false. So it is 12. Let $N \ne 1$ be a normal subgroup of $S$. It is transitive on the 11 points (@thm:prim-normal-transitive), so 11 divides $|N|$. So $N$ contains one Sylow 11-subgroup of $S$, and then all 12 of them. Their number divides $|N|$. Hence $132$ divides $|N|$, and $|N|$ is 132 or 660. Suppose that it is 132. Then $N$ has $12 \cdot 10 = 120$ elements of order 11 and 12 others. For each of the 11 points $y$ the stabilizer $N_y$ has $132/11 = 12$ elements, none of order 11. So $N_y$ is the same set for each $y$, and $N_y = 1$, a contradiction. Hence $N = S$.
3. The maps $a'$ and $v'$ have the matrices $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 0 & -3 \\ 1 & 0 \end{pmatrix}$. The second determinant is $3 = 5^2$, a square. So both maps lie in $\mathrm{PSL}_2(11)$, which has 660 elements. The group of the pairs maps onto $\langle a, v \rangle = S$ with 660 elements, so this projection is an isomorphism. The other projection has a kernel, which is a normal subgroup. As $S$ is simple and $a' \ne 1$, this kernel is $1$. So $\langle a', v' \rangle$ has 660 elements, and it is $\mathrm{PSL}_2(11)$.
4. The group $H$ is 2-transitive, so it is primitive. A regular normal subgroup of a 2-transitive group has a prime power as its order (@thm:prim-regular-normal), and 12 is none. The stabilizer $S$ is simple. So $H$ is simple.
:::

::: solution exr:cfsg-blocks
1. All five maps are in $M_{12}$, and they map $B$ to itself. The formulas of @ex:cfsg-small-chain show how they permute $B$. The map $1/y$ fixes $1$ and $-1$, and so do $L$ and $y^3$. So $h_1$, $h_2$ and $h_3$ induce the transpositions $(0\ \infty_1)$, $(\infty_1\ \infty_2)$ and $(\infty_2\ \infty_3)$. The map $y \mapsto -y$ induces $(1\ {-1})$, and $y \mapsto y + 1$ induces the 3-cycle $(0\ 1\ {-1})$, since $1 + 1 = -1$. The conjugates of $(1\ {-1})$ by the 3-cycle are $(0\ 1)$ and $(0\ {-1})$. So we have transpositions that join all six points in one tree, and they generate $\operatorname{Sym}(B)$.
2. Let $K$ be the subgroup of the elements that map $B$ to itself. An element of $K$ that fixes all points of $B$ fixes more than five points, so it is $1$, because $M_{12}$ is sharply 5-transitive. So $|K| = 6! = 720$, and the number of blocks is $95040/720 = 132$.
3. The group is 5-transitive and maps blocks to blocks. So each set of five points lies in the same number $\lambda$ of blocks. We count the pairs of a block and five points in it. Their number is $132 \cdot 6 = 792$, and it is also $\lambda\binom{12}{5} = 792\,\lambda$. So $\lambda = 1$.
:::

::: solution exr:cfsg-small-index
Let $n$ be the smallest index of a proper subgroup of $G$. For $x \ne 1$ let $C^{*}(x)$ be the subgroup of the exercise. It contains $C_G(x)$, with index 1 or 2. It is a proper subgroup. Otherwise $C_G(x)$ would have index at most 2 in $G$, so it would be normal and equal to $G$. But the center of $G$ is trivial.

Let $K$ be one of the $k$ classes of @lem:cfsg-pairs, and $x \in K$. If $x$ is an involution, then $|K| = |G : C_G(x)| \ge n$. If not, then $x$ is a product of two involutions, and one of them inverts $x$ by @eq:cfsg-invert. As $x \ne x^{-1}$, the index of $C_G(x)$ in $C^{*}(x)$ is 2. So $|K| = 2\,|G : C^{*}(x)| \ge 2n$.

Let $j$ of the classes consist of involutions and let $l$ be the number of the others. The first ones have $t$ elements together, and the others have at most $|G| - 1 - t$. So $jn \le t$ and $2ln \le |G| - 1 - t$. This gives
$$
j + l \le \frac{2t + |G| - 1 - t}{2n} = \frac{|G| + t - 1}{2n} < \frac{|G| + t}{2n} .
$$
With part 3 of the lemma, $t(t + 1) \le (j + l)\,|G|$. Let $r = |G|/t$. Then
$$
n < \frac{|G|\,(|G| + t)}{2t(t + 1)} = \frac{r(r + 1)}{2} \cdot \frac{t}{t + 1} < \frac{r(r + 1)}{2} \le \frac{m(m + 1)}{2} ,
$$
because $r \le m$ as in the proof of the theorem.

For $A_5$ we have $m = 4$. The theorem gives an index of at most 15, and the exercise gives one of at most 9. The smallest index is 5.
:::

::: solution exr:cfsg-orders-computed
For each type of @thm:liet-table let $q$ run through the powers of primes as long as the order is below $10^8$. Then add the alternating groups, the sporadic groups and the Tits group. Leave out the second names of Section 11.2. The function `Below` of the package does this.

There are 161 groups with 160 different orders. The only order that belongs to two groups is 20160, for $A_8$ and $\mathrm{PSL}_3(4)$. This agrees with @thm:cfsg-orders, because the smallest pair of part 2 has the order 4585351680. The groups $\mathrm{PSL}_2(q)$ are most of the list. There are 123 of them, with $A_5$ and $A_6$, and 38 other groups. Eight of these 38 are sporadic, and one is the Tits group.
:::

::: solution exr:cfsg-lean-dihedral
The proof defines a homomorphism $f$ from the dihedral group by $r^i \mapsto (uv)^i$ and $sr^i \mapsto u(uv)^i$. The rule $u(uv)^iu = (uv)^{-i}$ shows that it respects products. It is injective: if $u(uv)^k = 1$, then $u$ is a power of $uv$ and commutes with it, and this leads to $u = 1$ or $v = 1$ as in @exr:cfsg-dihedral. The case $u = v$ is included, with $n = 1$.

```lean
import Mathlib

/-- Two involutions generate a dihedral group. If `u * v` has infinite order,
then `orderOf (u * v) = 0`, and `DihedralGroup 0` is the infinite one. -/
theorem dihedral_of_involutions {G : Type*} [Group G] {u v : G}
    (hu : orderOf u = 2) (hv : orderOf v = 2) :
    Nonempty (DihedralGroup (orderOf (u * v)) ≃* Subgroup.closure {u, v}) := by
  have u1 : u ≠ 1 := fun h => by simp [h] at hu
  have v1 : v ≠ 1 := fun h => by simp [h] at hv
  have uu : u * u = 1 := by rw [← sq, ← hu, pow_orderOf_eq_one]
  have vv : v * v = 1 := by rw [← sq, ← hv, pow_orderOf_eq_one]
  -- The powers of `u * v`, with exponents in `ZMod n`.
  let p : ZMod (orderOf (u * v)) →+ Additive G :=
    ZMod.lift _ ⟨zmultiplesHom _ (Additive.ofMul (u * v)), by
      change (orderOf (u * v) : ℤ) • Additive.ofMul (u * v) = 0
      rw [natCast_zsmul, ← ofMul_pow, pow_orderOf_eq_one, ofMul_one]⟩
  let x (i : ZMod (orderOf (u * v))) : G := (p i).toMul
  have x_int (k : ℤ) : x k = (u * v) ^ k := by simp [x, p]
  have x_add (i j) : x (i + j) = x i * x j := by simp [x]
  have x_neg (i) : x (-i) = (x i)⁻¹ := by simp [x]
  have x_inj : Function.Injective x := by
    intro i j h
    obtain ⟨a, rfl⟩ := ZMod.intCast_surjective i
    obtain ⟨b, rfl⟩ := ZMod.intCast_surjective j
    rw [x_int, x_int, zpow_eq_zpow_iff_modEq] at h
    exact (ZMod.intCast_eq_intCast_iff _ _ _).2 h
  -- `u` inverts each power.
  have flip (i) : u * x i * u = (x i)⁻¹ := by
    obtain ⟨k, rfl⟩ := ZMod.intCast_surjective i
    have ui : u⁻¹ = u := inv_eq_of_mul_eq_one_left uu
    have vi : v⁻¹ = v := inv_eq_of_mul_eq_one_left vv
    have h : u * (u * v) * u⁻¹ = (u * v)⁻¹ := by
      rw [mul_inv_rev, ui, vi, ← mul_assoc, uu, one_mul]
    calc u * x k * u = u * (u * v) ^ k * u⁻¹ := by rw [x_int, ui]
      _ = (x k)⁻¹ := by rw [← conj_zpow, h, inv_zpow, x_int]
  have swap (i) : x i * u = u * (x i)⁻¹ := by
    rw [← flip i, ← mul_assoc, ← mul_assoc, uu, one_mul]
  let f : DihedralGroup (orderOf (u * v)) →* G := MonoidHom.mk'
    (fun | .r i => x i | .sr i => u * x i) (by
      rintro (i | i) (j | j)
      · simp [x_add]
      · simp only [DihedralGroup.r_mul_sr, sub_eq_neg_add, x_add, x_neg]
        rw [← mul_assoc, ← mul_assoc, swap]
      · simp [x_add, mul_assoc]
      · simp only [DihedralGroup.sr_mul_sr, sub_eq_neg_add, x_add, x_neg]
        rw [← flip i, mul_assoc, mul_assoc])
  -- No reflection goes to 1: else `u` is a power of `u * v` and inverts itself.
  have f_inj : Function.Injective f := by
    refine (injective_iff_map_eq_one f).2 ?_
    rintro (i | i) h
    · have : x i = x 0 := by rw [show x 0 = 1 by simp [x]]; exact h
      rw [x_inj this]; rfl
    · exfalso
      obtain ⟨k, rfl⟩ := ZMod.intCast_surjective i
      have hk : (u * v) ^ k = u := by
        have h' : u * (u * v) ^ k = 1 := by rw [← x_int]; exact h
        rw [← one_mul ((u * v) ^ k), ← uu, mul_assoc, h', mul_one]
      have c : Commute (u * v) ((u * v) ^ k) := Commute.self_zpow _ _
      rw [hk] at c
      have e : u * v * u = v := by rw [c.eq, ← mul_assoc, uu, one_mul]
      have two : (u * v) ^ (2 : ℤ) = 1 := by
        rw [zpow_two, ← mul_assoc, e, vv]
      obtain ⟨m, rfl | rfl⟩ := k.even_or_odd'
      · rw [zpow_mul, two, one_zpow] at hk
        exact u1 hk.symm
      · rw [zpow_add, zpow_mul, two, one_zpow, one_mul, zpow_one] at hk
        exact v1 (by simpa using hk)
  have f_range : f.range = Subgroup.closure {u, v} := by
    have x_one : x 1 = u * v := by simpa using x_int 1
    apply le_antisymm
    · have hu' : u ∈ Subgroup.closure {u, v} := Subgroup.subset_closure (by simp)
      have hv' : v ∈ Subgroup.closure {u, v} := Subgroup.subset_closure (by simp)
      have hx (i) : x i ∈ Subgroup.closure {u, v} := by
        obtain ⟨k, rfl⟩ := ZMod.intCast_surjective i
        rw [x_int]
        exact Subgroup.zpow_mem _ (Subgroup.mul_mem _ hu' hv') k
      rintro _ ⟨i | i, rfl⟩
      · exact hx i
      · exact Subgroup.mul_mem _ hu' (hx i)
    · rw [Subgroup.closure_le]
      rintro _ (rfl | rfl)
      · exact ⟨.sr 0, by simp [f, x]⟩
      · exact ⟨.sr 1, by change u * x 1 = _; rw [x_one, ← mul_assoc, uu, one_mul]⟩
  exact ⟨(MonoidHom.ofInjective f_inj).trans (MulEquiv.subgroupCongr f_range)⟩
```
:::
