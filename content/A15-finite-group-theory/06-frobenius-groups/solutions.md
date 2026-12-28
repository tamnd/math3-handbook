---
title: Solutions
---

## Check yourself

::: answer chk:frbg-opening
1. The cube of $s + ti$ is $s - ti$. For $x = 1 - i$ we get $x^3 = 1 + i$ and $(1 + i)(1 + i) + 1 = 2i + 1 = 1 - i$. So $1 - i$ is the fixed point.
2. The common elements are the maps $x \mapsto ax + b$ with a square $a \ne 0$. There are $4 \cdot 9 = 36$ of them.
3. For odd $n$. Then each reflection fixes one corner, and only the rotations other than 1 have no fixed corner. For even $n$ the $n/2$ reflections through midpoints of sides have no fixed corner either. With the $n$ rotations they are $3n/2$ elements, and $3n/2$ does not divide $2n$.
:::

::: answer chk:frbg-descriptions
1. Only the second one. In $D_6$ the rotation of order 2 commutes with all elements, and in the product the elements of $\mathbb{Z}/3$ do. By @lem:frbg-centralizers such an element would lie in $N \cap H = 1$. The group of all maps $x \mapsto ax + b$ of $\mathbb{F}_7$ is a case of @ex:frbg-affine.
2. We have $|N||H| = 56$, and $|H|$ divides $|N| - 1$. For $|H| = 2, 4, 8, 14, 28$ this fails. So $|N| = 8$ and $|H| = 7$.
3. In the same way $|N| = 13$ and $|H| = 3$. The elements of order 3 are the elements outside $N$, so there are $39 - 13 = 26$.
:::

::: answer chk:frbg-theorem
1. For $g \notin H$ the intersection $H \cap gHg^{-1}$ is the group $V_4$ of the identity and the products of two disjoint transpositions. So the condition holds exactly if $M$ contains this group, that is, for $M = V_4$ and $M = H$.
2. The element $r^3$ is central. The three conjugates of $H$ contain two reflections each, and these are different. So the conjugates meet in $M$, and the theorem applies. The set $N$ consists of all elements other than the six reflections. It is the group $\langle r \rangle$, and $|N| = |G : H||M| = 3 \cdot 2$.
3. In Step 1 we need $hDh^{-1} = D$ for $h \in H$. In Step 3 we need the characters of the quotient $H/M$.
:::

::: answer chk:frbg-complements
1. Only $\mathbb{Z}/15$. The groups $\mathbb{Z}/4 \times \mathbb{Z}/2$ and $D_4$ contain a $V_4$, and $S_3$ is a noncyclic group of order $2 \cdot 3$. The group $\mathbb{Z}/15$ is isomorphic to $\mathbb{F}_{16}^\times$, so it is a complement by @ex:frbg-affine.
2. The number of Sylow 5-subgroups divides 9 and is 1 modulo 5, so it is 1. The number of Sylow 3-subgroups divides 5 and is 1 modulo 3, so it is 1. Hence $H$ is the direct product of its Sylow subgroups. They are cyclic by @thm:frbg-complement-sylow, and their orders are coprime. So $H$ is cyclic.
3. The even ones: 2, 4, 6 and 8.
:::

::: answer chk:frbg-automorphisms
1. For the odd $n$. An automorphism has the form $x \mapsto ax$ with a unit $a$, and it is fixed-point-free if $a - 1$ is a unit too. For odd $n$ take $a = -1$. For even $n$ the number $a$ is odd, so $a - 1$ is even and not a unit.
2. The automorphisms are the six permutations of the three elements other than 0. Three of them exchange two elements and fix the third one. So there are two fixed-point-free automorphisms, those of order 3.
3. All powers of $\alpha$ other than 1 are fixed-point-free, because 5 is a prime. So the orbits of $\langle \alpha \rangle$ on $G \setminus \{1\}$ have five elements, and $|G|$ is 1 modulo 5.
:::

::: answer chk:frbg-nilpotent
1. The vector $(1, 1, -2)$, for example.
2. Yes, for example $\mathbb{Z}/45 \rtimes \mathbb{Z}/2$ with $x \mapsto -x$. In general $|H|$ divides $9 - 1$ and $5 - 1$, so it is 2 or 4. The order 4 occurs for $N = \mathbb{F}_9 \times \mathbb{F}_5$, where a generator of $H$ multiplies by an element of order 4 in each factor.
3. In Step 2, where $Q \rtimes \langle \alpha \rangle$ must be a Frobenius group. For this all powers of $\alpha$ other than 1 have to be fixed-point-free on $Q$. In Step 1 it shows that a restriction of $\alpha$ is trivial or again of the same prime order.
:::

::: answer chk:frbg-near-fields
1. Both $1 + i$ and $1 - i$ are nonsquares. So $(1 + i) \circ (1 - i) = (1 + i)^3(1 - i) = (1 - i)^2 = -2i = i$. In the same way $(1 - i) \circ (1 + i) = (1 + i)^2 = 2i = -i$.
2. No. The number of points of a finite sharply 2-transitive group is a prime power.
3. If $-1 = 1$, there is nothing to show. Otherwise the map $\alpha(a) = a \circ (-1)$ is an automorphism of $(K, +)$. Rule 4 gives $(-1) \circ (-1) = -(1 \circ (-1)) = 1$, so $\alpha^2 = 1$. For $a \ne 0$ the equation $a \circ (-1) = a = a \circ 1$ is false, so $\alpha$ is fixed-point-free. By @prop:frbg-order-two $\alpha(a) = -a$.
:::

::: answer chk:frbg-exceptional
1. The first two. The group $\langle (1\ 2\ 3) \rangle$ has prime order, and $V_4$ is normal. Two Sylow 2-subgroups meet in $V_4$, and such a group is its own normalizer.
2. It is $1_G + \Theta_1 - \chi_4$. On the class of $r$ its value is $1 + \varphi + 1 = 2 + \varphi$, and $1 + 1 - \chi_2(r) = 2 + \varphi$. On the class of $r^2$ both values are $3 - \varphi$. At all other classes both are 0.
3. The degree is $|G : L| = 6$. The values at the classes of 1, $r$, $r^2$, $(1\ 2)(3\ 4)$ and $(1\ 2\ 3)$ are 6, 1, 1, 2 and 0. So the norm is $(36 + 12 + 12 + 15 \cdot 4)/60 = 2$. The norm of $1_L$ is 1. The function $1_L$ is not 0 outside $A^\#$.
:::

::: answer chk:frbg-computing
1. Number the corners by $\mathbb{Z}/5$, and let $r(x) = x + 1$ and $s(x) = -x$. The stabilizer of 0 is $H = \{1, s\}$. Its other orbits are $\{1, 4\}$ and $\{2, 3\}$, with $|H|$ points each. For $y = 1$ take $u_y = r$. The coset $rH$ contains $r$ and $rs$, and $rs(x) = 1 - x$ fixes 3. So $m = r$. The group $\langle r \rangle$ is transitive, so $N = \langle r \rangle$.
2. The coset contains exactly one element of $N$, and it is not 1. The elements of $N \setminus \{1\}$ have no fixed point, and all elements outside $N$ have one.
3. Order 42: $d = 2$ with $N = \mathbb{Z}/21$, and $d = 6$ with $N = \mathbb{Z}/7$. Order 54: $d = 2$ with one of the three abelian groups of order 27.
:::

## Exercises

::: solution exr:frbg-dihedral
For odd $n$. Let $R$ be the group of rotations and $s$ a reflection. Then $sxs^{-1} = x^{-1}$ for $x \in R$. For odd $n$ no $x \ne 1$ in $R$ satisfies $x = x^{-1}$. So $D_n$ is a Frobenius group with the kernel $R$ by @prop:frbg-descriptions.

Are there other complements? By @exr:frbg-fitting each kernel contains the abelian normal subgroup $R$. A kernel is not $D_n$ itself, and $R$ has index 2. So $R$ is the only kernel, and each complement has order 2. The complements are the $n$ groups $\langle s \rangle$ with a reflection $s$.

If $n$ is even, the rotation $r^{n/2}$ commutes with all elements. By @lem:frbg-centralizers an element that commutes with all elements of a Frobenius group lies in $N \cap H = 1$. So $D_n$ is not a Frobenius group.
:::

::: solution exr:frbg-small-orders
Let $n = |N|$ and $d = |H| \ge 2$. Then $d$ divides $n - 1$ and $nd \le 21$, so $d \le 4$.

For $d = 2$ we have $n \le 10$, and $N$ is an abelian group of odd order that $H$ inverts. This gives $\mathbb{Z}/3$, $\mathbb{Z}/5$, $\mathbb{Z}/7$, $\mathbb{Z}/9$ and $(\mathbb{Z}/3)^2$.

For $d = 3$ we have $n \le 7$, so $n = 4$ or $n = 7$. The group $\mathbb{Z}/4$ has no automorphism of order 3. For $V_4$ and $\mathbb{Z}/7$ there is one subgroup of order 3 in the automorphism group. For $d = 4$ we have $n = 5$, and $\operatorname{Aut}(\mathbb{Z}/5)$ is cyclic of order 4.

| Order | Group | $N$ | $H$ |
| --- | --- | --- | --- |
| 6 | $S_3$ | $\mathbb{Z}/3$ | $\mathbb{Z}/2$ |
| 10 | $D_5$ | $\mathbb{Z}/5$ | $\mathbb{Z}/2$ |
| 12 | $A_4$ | $(\mathbb{Z}/2)^2$ | $\mathbb{Z}/3$ |
| 14 | $D_7$ | $\mathbb{Z}/7$ | $\mathbb{Z}/2$ |
| 18 | $D_9$ | $\mathbb{Z}/9$ | $\mathbb{Z}/2$ |
| 18 | $(\mathbb{Z}/3)^2 \rtimes \mathbb{Z}/2$ | $(\mathbb{Z}/3)^2$ | $\mathbb{Z}/2$ |
| 20 | the maps $x \mapsto ax + b$ of $\mathbb{F}_5$ | $\mathbb{Z}/5$ | $\mathbb{Z}/4$ |
| 21 | the group of @fig:frbg-partition | $\mathbb{Z}/7$ | $\mathbb{Z}/3$ |

There are eight groups.
:::

::: solution exr:frbg-count
*Part 1.* The elements without a fixed point are the elements of $N \setminus \{1\}$, so there are $|N| - 1$. The identity fixes all points. The other $|G| - |N| = |N|(|H| - 1)$ elements have exactly one fixed point.

*Part 2.* We have $351 = 27 \cdot 13$. The number $|H|$ divides $|N| - 1$, so $|H| < |N|$ and $|H|$ is 3, 9 or 13. For $|H| = 3$ we have $|N| - 1 = 116$, and for $|H| = 9$ we have $|N| - 1 = 38$. Both are excluded. So $|N| = 27$ and $|H| = 13$. There are 26 elements without a fixed point and $27 \cdot 12 = 324$ with exactly one.

*Part 3.* The maps $x \mapsto ax + b$ of $\mathbb{F}_{27}$, where $a$ is one of the 13 squares other than 0.
:::

::: solution exr:frbg-a4
*Subgroup.* Let $H = \langle (1\ 2\ 3) \rangle$. It has four conjugates, one for each letter that is fixed. Two different conjugates meet in 1.

*Action.* $A_4$ acts on four letters. An element other than 1 that fixes a letter is a 3-cycle, and it fixes only one letter.

*Semidirect product.* The normal subgroup $V_4$ is a complement of $H$. A 3-cycle permutes the three elements of $V_4 \setminus \{1\}$ in a cycle. So it commutes with none of them.

*The isomorphism.* The maps $x \mapsto ax + b$ are permutations of the four elements of $\mathbb{F}_4$. The maps $x \mapsto x + b$ with $b \ne 0$ are products of two disjoint transpositions. The maps with $a \ne 1$ fix one element and have order 3, so they are 3-cycles. So all twelve maps are even permutations. If we number the elements of $\mathbb{F}_4$ from 1 to 4, we get an isomorphism to $A_4$.
:::

::: solution exr:frbg-center
*Part 1.* Let $z \in Z(G)$. Choose $n \ne 1$ in $N$ and $h \ne 1$ in $H$. By @lem:frbg-centralizers $z$ lies in $C_G(n) \cap C_G(h)$, so $z \in N \cap H = 1$.

*Part 2.* Let $h \ne 1$ be in $H$. Conjugation by $h$ is a fixed-point-free automorphism of $N$. By part 1 of @prop:frbg-automorphism each $x \in N$ has the form $n^{-1}hnh^{-1}$. This is a commutator. So $N \le G'$. Then $G'/N$ is the derived subgroup of $G/N$, and $G/N \cong H$. Hence $G/G' \cong (G/N)/(G'/N) \cong H/H'$.
:::

::: solution exr:frbg-fitting
Since $|H| = |G : N|$ divides $|N| - 1$, the two numbers are coprime.

Let $F$ be a nilpotent normal subgroup of $G$, and suppose that $F$ is not contained in $N$. The group $F/(F \cap N) \cong FN/N$ is not trivial, and its order divides $|G : N|$. So $|F|$ has a prime divisor $r$ that divides $|G : N|$. Let $y \in F$ have order $r$. Then $y \notin N$, because $r$ does not divide $|N|$.

If $F \cap N = 1$, then $F$ and $N$ commute, because each commutator $[f, n]$ lies in $F \cap N$. So $y$ commutes with some $n \ne 1$ in $N$, against part 1 of @lem:frbg-centralizers. If $F \cap N \ne 1$, choose $n \in F \cap N$ of prime order $s$. Then $s \ne r$. In a nilpotent group two elements of different prime orders commute, because they lie in different Sylow subgroups (@thm:solv-finite-nilpotent). So $y$ commutes with $n$, again a contradiction.

So $F \le N$. By @cor:frbg-kernel $N$ is nilpotent itself. Hence it is the largest nilpotent normal subgroup.
:::

::: solution exr:frbg-normal-subgroups
Suppose that $M$ is not contained in $N$. Then $M$ contains an element outside $N$, and it is conjugate to some $h \ne 1$ in the complement $H$. Since $M$ is normal, $h \in M$. For $n \in N$ the element $nhn^{-1}$ lies in $M$. By part 3 of @lem:frbg-centralizers these elements fill the coset $Nh$. So $Nh \subseteq M$, and $N = Nh \cdot h^{-1} \subseteq M$.

In the example $N \cong \mathbb{Z}/13$ has only the subgroups 1 and $N$. So the normal subgroups are 1 and the subgroups that contain $N$. The latter correspond to the subgroups of $G/N \cong \mathbb{F}_{13}^\times$, a cyclic group of order 12. For each divisor $d$ of 12 there is one, the group of the maps with $a^d = 1$. So there are $1 + 6 = 7$ normal subgroups, of the orders 1, 13, 26, 39, 52, 78 and 156.
:::

::: solution exr:frbg-characters
*Part 1.* Suppose that conjugation by $h$ maps the class of $n \in N$ to itself. Then $hnh^{-1} = mnm^{-1}$ for some $m \in N$. So $m^{-1}h$ commutes with $n$, and it does not lie in $N$. By part 1 of @lem:frbg-centralizers $n = 1$. So only the class $\{1\}$ is fixed.

Let $X$ be the character table of $N$, as a square matrix. It is invertible by the orthogonality relations. Conjugation by $h$ permutes the rows and the columns of $X$. So there are permutation matrices $P$ and $Q$ with $PX = XQ$. Then $P = XQX^{-1}$, and $P$ and $Q$ have the same trace. The trace of a permutation matrix is the number of fixed points. So the number of irreducible characters fixed by $h$ is 1. The character $1_N$ is fixed.

*Part 2.* By part 1 the characters $\lambda^h$ with $h \in H$ are all different: from $\lambda^h = \lambda^k$ it follows that $\lambda^{h'} = \lambda$ with $h' = hk^{-1}$ or $h' = k^{-1}h$, so $h' = 1$. By @def:indr-induced-character the restriction of $\operatorname{Ind}_N^G\lambda$ to $N$ is the sum of all $\lambda^h$ with $h \in H$. By @thm:indr-frobenius-reciprocity
$$
\langle \operatorname{Ind}_N^G\lambda, \operatorname{Ind}_N^G\lambda \rangle_G = \Bigl\langle \lambda, \sum_{h \in H} \lambda^h \Bigr\rangle_N = 1 .
$$
So the character is irreducible.

*Part 3.* Let $\chi$ be an irreducible character of $G$, and let $\lambda$ be an irreducible constituent of its restriction to $N$. If we can choose $\lambda \ne 1_N$, then $\langle \operatorname{Ind}_N^G\lambda, \chi \rangle = \langle \lambda, \operatorname{Res}_N^G\chi \rangle > 0$. Both characters are irreducible, so $\chi = \operatorname{Ind}_N^G\lambda$. Otherwise the restriction is $\chi(1)1_N$. Then $N$ lies in the kernel of $\chi$, and $\chi$ is a character of $G/N$.

*Part 4.* The quotient $G/N \cong \mathbb{Z}/3$ has three characters of degree 1. The six characters of $N \cong \mathbb{Z}/7$ other than $1_N$ form two orbits of three characters each. So there are two characters of degree 3. The sum of the squares is $3 \cdot 1 + 2 \cdot 9 = 21$.
:::

::: solution exr:frbg-complement-two
Let $G$ be a Frobenius group with $|H| = 2$ and $H = \langle t \rangle$. By @prop:frbg-even $t$ inverts each element of $N$, and $N$ is abelian. The number $|H| = 2$ divides $|N| - 1$, so $|N|$ is odd.

Conversely let $A \ne 1$ be abelian of odd order. Then $a \mapsto a^{-1}$ is an automorphism of $A$ of order 2. If $a = a^{-1}$, then $a^2 = 1$ and $a = 1$. So $A \rtimes \langle t \rangle$ is a Frobenius group by @prop:frbg-descriptions.

By @exr:frbg-fitting the group $A$ is determined by $G$. So we have to count the abelian groups of order $225 = 9 \cdot 25$. There are two of order 9 and two of order 25. So there are four groups of order 450.
:::

::: solution exr:frbg-order-three
*Part 1.* By part 4 of @prop:frbg-automorphism $x\alpha(x)\alpha^2(x) = 1$. So $\alpha^2(x) = \alpha(x)^{-1}x^{-1}$. For $x^{-1}$ in place of $x$ the same formula gives $x^{-1}\alpha(x)^{-1}\alpha^2(x)^{-1} = 1$. So $\alpha^2(x) = x^{-1}\alpha(x)^{-1}$. Comparing the two we get $\alpha(x)^{-1}x^{-1} = x^{-1}\alpha(x)^{-1}$. So $x^{-1}$ and $\alpha(x)^{-1}$ commute, and $x$ and $\alpha(x)$ do too.

*Part 2, reduction.* Suppose $\gamma_3(G) \ne 1$. Since $G$ is nilpotent, $\gamma_4(G) \ne \gamma_3(G)$. The group $\gamma_4(G)$ is characteristic, so $\alpha$ induces a fixed-point-free automorphism of $G/\gamma_4(G)$, by part 3 of @prop:frbg-automorphism. It is not trivial, so its order is 3. We replace $G$ by $G/\gamma_4(G)$. So $\gamma_4(G) = 1$, and $\gamma_3(G) \ne 1$ is central. By @thm:pgrp-lower-central we have $[\gamma_2(G), \gamma_2(G)] \le \gamma_4(G) = 1$.

By @lem:pgrp-commutator-rules and @thm:pgrp-lower-central the maps $b$ and $t$ are well defined and bilinear. Also $b(ax, ay) = ab(x, y)$ and $t(aw, az) = at(w, z)$, because $\alpha$ is an automorphism.

*Part 2, the map $b$.* By part 1 $b(x, ax) = 0$ for all $x \in A_1$. Put $x + y$ in place of $x$. Then $b(x, ay) + b(y, ax) = 0$, so $b(x, ay) = -b(y, ax) = b(ax, y)$. Use this rule and $a^3 = 1$:
$$
a^2b(x, y) = b(a^2x, a^2y) = b(a^4x, y) = b(ax, y) .
$$

*Part 2, the map $t$.* Let $w \in \gamma_2(G)$ and $z \in G$, and write $w' = \alpha(w)$, $z' = \alpha(z)$. By part 1 $[wz, w'z'] = 1$. We expand this with @lem:pgrp-commutator-rules. Commutators in $\gamma_3(G)$ are central, $[w, w'] = 1$ and $[z, z'] = 1$. So
$$
1 = [wz, w'z'] = [z, w'z'] \cdot [w, w'z'] = [z, w'] \cdot [w, z'] .
$$
In additive form $t(w, az) = t(aw, z)$. As for $b$ it follows that both sides are $a^2t(w, z)$.

*Part 3.* We have $T(ax, y, z) = t(a^2b(x, y), z)$. The rule for $t$ used twice gives $a^4T(x, y, z) = aT(x, y, z)$. In the same way $T(x, ay, z) = aT(x, y, z)$. Also $T(x, y, az) = a^2T(x, y, z)$.

In the identity of Hall and Witt each factor is a conjugate of an element of $\gamma_3(G)$, so the conjugation has no effect. In additive form the three factors are $-T(z, x, y)$, $-T(y, z, x)$ and $-T(x, y, z)$. Hence
$$
T(x, y, z) + T(y, z, x) + T(z, x, y) = 0 .
$$
Put $ax$ in place of $x$. The variable $x$ is in the first, the third and the second place, so
$$
aT(x, y, z) + a^2T(y, z, x) + aT(z, x, y) = 0 .
$$
Subtract $a$ times the equation before. This gives $(a^2 - a)T(y, z, x) = 0$, so the element $v = aT(y, z, x)$ satisfies $av = v$. Since $\alpha$ is fixed-point-free on $\gamma_3(G) = A_3$, we get $v = 0$ and $T(y, z, x) = 0$. But $\gamma_3(G)$ is generated by the values of $T$. So $\gamma_3(G) = 1$, a contradiction.
:::

::: solution exr:frbg-sl23
*Part 1.* We have $S^2 = U^2 = -1$ and $SU = \begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix} = -US$. So $\pm 1, \pm S, \pm U, \pm SU$ form a quaternion group. The trace of $T$ is $4 = -1$ and its determinant is $3 - 2 = 1$. So $T^2 + T + 1 = 0$, and $T^3 = 1$. A calculation gives $TST^{-1} = U$, $TUT^{-1} = SU$ and $T(SU)T^{-1} = S$. So $T$ maps $Q$ to itself.

*Part 2.* The group $K = Q \rtimes \langle T \rangle$ has order 24. In $\mathrm{SL}_2(3)$, which also has order 24, let $Q_1$ be the Sylow 2-subgroup and $t$ an element of order 3. By the hint $Q_1$ is normal and a quaternion group. If $t$ commuted with $Q_1$, it would generate a normal subgroup of $\mathrm{SL}_2(3)$. But $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ generate different Sylow 3-subgroups, so none of them is normal. So $t$ permutes the three subgroups of order 4 of $Q_1$ without a fixed one: if it fixed one, it would fix all three, and it would commute with $Q_1$.

Let $x \in Q_1$ have order 4, and put $y = txt^{-1}$. Then $tyt^{-1} = \pm xy$. If the sign is $-1$, take $-x$ in place of $x$, where $-1$ is the element of order 2. Then $y$ becomes $-y$, and $t(-y)t^{-1} = xy = (-x)(-y)$. So we may assume $tyt^{-1} = xy$. Now $S \mapsto x$, $U \mapsto y$ and $T \mapsto t$ define an isomorphism $K \cong \mathrm{SL}_2(3)$.

*Part 3.* We have $K \le \mathrm{SL}_2(5)$, since all three determinants are 1. The order 24 is prime to 5. By the first part of @ex:frbg-sl25 $\mathbb{F}_5^2 \rtimes K$ is a Frobenius group, of order $25 \cdot 24 = 600$. The orbits of $K$ on the 24 nonzero vectors have 24 elements, so there is one orbit. So the group is 2-transitive on the 25 vectors. Its order is $25 \cdot 24$, so it is sharply 2-transitive (@lem:prim-one-point-more).

No. This near-field has a multiplicative group isomorphic to $K$. The near-field of @ex:frbg-dickson with $q = 5$ is another one. The nonzero squares in $\mathbb{F}_{25}$ form a cyclic group of order 12 under $\circ$, and $K$ has no element of order 12. Indeed the square of such an element would have order 6, and its fourth power would have order 3 and commute with an element of order 4. But an element of order 3 of $K$ permutes the subgroups of order 4 without fixing one.
:::

::: solution exr:frbg-prime-near-field
The group $(K, +)$ has prime order, so it is generated by $1 \ne 0$. For $c \in K$ the map $x \mapsto x \circ c$ is additive. Let $x = 1 + \dots + 1$ with $m$ terms. Then $x \circ c = c + \dots + c$ with $m$ terms. Let $c$ be the sum of $k$ terms 1. Then $x \circ c$ is the sum of $mk$ terms 1. So $m \mapsto 1 + \dots + 1$ defines an isomorphism $\mathbb{F}_p \to K$ for both operations.
:::

::: solution exr:frbg-sharply-three
*Part 1.* Let $(y_1, y_2)$ and $(z_1, z_2)$ be pairs of different points of $X \setminus \{x\}$. There is exactly one $g \in G$ with $gx = x$, $gy_1 = z_1$ and $gy_2 = z_2$. It lies in the stabilizer of $x$.

*Part 2.* By part 1 and @thm:frbg-sharply, $|X| - 1$ is a prime power. (For $|X| = 3$ it is 2.) If $|X| - 1 = q$ is a prime power, then $\mathrm{PGL}_2(q)$ is sharply 3-transitive on $q + 1$ points by @prop:prim-pgl2. So the sizes are those with $q \in \{2, 3, 4, 5, 7, 8, 9, 11\}$, that is, 3, 4, 5, 6, 8, 9, 10 and 12.
:::

::: solution exr:frbg-conjugate-complements
Let $N_i$ be the kernel that belongs to $H_i$. By @exr:frbg-fitting both $N_1$ and $N_2$ are the largest nilpotent normal subgroup of $G$. So $N_1 = N_2 = N$. Both $H_1$ and $H_2$ are complements of $N$ in $G$. The orders $|N|$ and $|G : N|$ are coprime. The group $N$ is nilpotent by @cor:frbg-kernel, so it is solvable. By @thm:schz-conjugacy $H_2 = nH_1n^{-1}$ for some $n \in N$.
:::

::: solution exr:frbg-partitions
*Part 1.* Let $G$ be a Frobenius group with the kernel $N$ and the complement $H$. The subgroups $N$ and $gHg^{-1}$ are not 1. By the definition of the kernel each element outside $N$ lies in a conjugate of $H$, and $N \cap gHg^{-1} = 1$. Two different conjugates of $H$ meet in 1.

*Part 2.* Take the three cyclic groups generated by a 4-cycle, the four groups of order 3 and the six groups generated by a transposition. Each product of two disjoint transpositions, for example $(1\ 3)(2\ 4) = (1\ 2\ 3\ 4)^2$, is the square of a 4-cycle, and it lies in only one of the cyclic groups of order 4. The subgroups contain $3 \cdot 3 + 4 \cdot 2 + 6 \cdot 1 = 23$ different elements other than 1. So they form a partition, with the orders 4, 3 and 2.

*Part 3.* Let $x$ and $y$ be elements other than 1 that lie in different subgroups $U_1$ and $U_2$ of the partition. Let $m$ be the order of $x$. Then $xy$ lies in neither $U_1$ nor $U_2$, so it lies in a third subgroup $U_3$. Since $U$ is abelian, $(xy)^m = x^my^m = y^m$. This element lies in $U_3 \cap U_2 = 1$. So $y^m = 1$, and the order of $y$ divides the order of $x$. By symmetry the two orders are equal.

Two elements $x, x' \ne 1$ of the same subgroup have the same order as an element $y \ne 1$ of another one. So all elements other than 1 have the same order. Each element other than 1 has a power of prime order, so this order is a prime $p$.
:::

::: solution exr:frbg-self-centralizing
Let $L = N_G(A)$. The group $L/A$ acts faithfully on $A$, because $C_G(A) = A$. It has order 2, and $\operatorname{Aut}(A)$ is cyclic of order 4. So its element of order 2 inverts $A$, and $L \cong D_5$. The group $A$ has prime order, so it is a TI subgroup. We use $\alpha = \chi_1 - \chi_2$ and $\beta = 1_L + \lambda - \chi_1$ on $L$. Both are 0 outside $A^\#$.

*Part 1.* By @prop:frbg-exceptional $\operatorname{Ind}\alpha = \Theta_1 - \Theta_2$ for two different irreducible characters of the same degree $f$. By reciprocity $\langle \operatorname{Ind}\alpha, 1_G \rangle = \langle \alpha, 1_L \rangle = 0$, so neither of them is $1_G$. The degree $f$ is not 1, because $G$ is simple and nonabelian, and so $1_G$ is its only character of degree 1.

By @thm:frbg-isometry $\operatorname{Ind}\beta$ has the norm 3, and $\langle \operatorname{Ind}\alpha, \operatorname{Ind}\beta \rangle = \langle \alpha, \beta \rangle = -1$. Also $\langle \operatorname{Ind}\beta, 1_G \rangle = \langle \beta, 1_L \rangle = 1$. So $\operatorname{Ind}\beta$ is a sum of $1_G$ and two other irreducible characters with signs. Let $u$ and $v$ be the coefficients of $\Theta_1$ and $\Theta_2$ in it. They are $0$, $1$ or $-1$, and $u - v = -1$. So $(u, v) = (0, 1)$ or $(u, v) = (-1, 0)$. Hence
$$
\operatorname{Ind}\beta = 1_G + \Theta_2 + \delta\Psi \quad \text{or} \quad \operatorname{Ind}\beta = 1_G - \Theta_1 + \delta\Psi
$$
with $\delta = \pm 1$ and an irreducible character $\Psi$ different from $1_G$, $\Theta_1$ and $\Theta_2$. The value at 1 is 0. In the first case $1 + f + \delta\Psi(1) = 0$, so $\delta = -1$ and $\Psi(1) = f + 1$. In the second case $\delta\Psi(1) = f - 1 > 0$, so $\delta = 1$ and $\Psi(1) = f - 1$.

*Part 2.* Let $\Phi$ be an irreducible character of $G$, and consider its restriction to $L$. Let $m_1$ and $m_2$ be the multiplicities of $\chi_1$ and $\chi_2$, and let $k$ be the sum of the multiplicities of $1_L$ and $\lambda$. By reciprocity
$$
\langle \Phi, \operatorname{Ind}\alpha \rangle = m_1 - m_2, \qquad \langle \Phi, \operatorname{Ind}\beta \rangle = k - m_1 .
$$
If $\Phi$ is not one of the four characters, both numbers are 0. So $m_1 = m_2 = k$, and $\Phi(1) = 2m_1 + 2m_2 + k = 5k$.

*Part 3.* For $\Phi = \Psi$ we have $m_1 = m_2$ and $k = m_1 + \delta$. So $\Psi(1) = 5m_1 + \delta$. In the first case $f = \Psi(1) - 1 = 5m_1 - 2$, which is 3 modulo 5. In the second case $f = \Psi(1) + 1 = 5m_1 + 2$.

For $A_5$ we have $f = 3$ and $\Psi(1) = 4$, and the remaining degree is 5.
:::

::: solution exr:frbg-dickson-tables
The program is in `examples/A15/frobenius`. The function `Dickson(p)` builds the table from the field with $p^2$ elements, and `Check` tests all rules on all triples. The number of elements of each order is as follows.

| Order | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $q = 5$ | 1 | 1 | 2 | 2 | 2 | 12 | 4 | 0 |
| $q = 7$ | 1 | 1 | 2 | 10 | 2 | 4 | 20 | 8 |
| $K$ of @exr:frbg-sl23 | 1 | 1 | 8 | 6 | 8 | 0 | 0 | 0 |

The left distributive law fails for 8640 of the 15625 triples if $q = 5$, and for 72576 of the 117649 triples if $q = 7$. The elements $c$ in part 4 are the elements of the prime field $\mathbb{F}_q$. For them $c \circ x = cx$ for all $x$, because $c^q = c$. The program shows that there are no others.
:::

::: solution exr:frbg-lean-inverts
```lean
import Mathlib.GroupTheory.FixedPointFree

variable {G : Type*} [Group G] [Finite G] (φ : G →* G)

theorem inverts (h1 : ∀ g, φ g = g → g = 1) (h2 : ∀ g, φ (φ g) = g) (g : G) :
    φ g = g⁻¹ := by
  -- write g as x / φ x
  obtain ⟨x, hx⟩ := MonoidHom.FixedPointFree.commutatorMap_surjective (φ := φ) h1 g
  rw [MonoidHom.commutatorMap_apply] at hx
  rw [← hx, map_div, h2, inv_div]

theorem commutes (h1 : ∀ g, φ g = g → g = 1) (h2 : ∀ g, φ (φ g) = g) (a b : G) :
    a * b = b * a := by
  -- compare the images of a⁻¹ and b⁻¹
  have h := map_mul φ a⁻¹ b⁻¹
  rw [inverts φ h1 h2, inverts φ h1 h2, inverts φ h1 h2] at h
  rw [mul_inv_rev, inv_inv, inv_inv] at h
  exact h.symm
```

The first theorem uses the bijection $x \mapsto x\varphi(x)^{-1}$. If $g = x\varphi(x)^{-1}$, then $\varphi(g) = \varphi(x)x^{-1} = g^{-1}$.
:::
