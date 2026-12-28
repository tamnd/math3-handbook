---
title: Solutions
---

## Check yourself

::: answer chk:liet-opening
1. A vector $y$ with $B(1100, y) = 0$ has $y_1 = y_2$. The lines are $\{1100, 0010, 1110\}$, $\{1100, 0001, 1101\}$ and $\{1100, 0011, 1111\}$.
2. The point $1010$. We have $B(1000, 0101) = B(0010, 0101) = 1$, and so $B(1010, 0101) = 0$.
3. The group $\mathrm{GL}_4(2)$ acts on these forms, and the stabilizer of $B$ is $G$. So there are $20160/720 = 28$.
:::

::: answer chk:liet-forms
1. Here $m = 1$ and $\Delta = 4$, so we ask if $-4$ is a square, or $-1$. Over $\mathbb{F}_5$ it is, and the type is $+$. Over $\mathbb{F}_7$ it is not, and the type is $-$.
2. The type is $-$ with $m = 2$ and $q = 2$. So there are $2^3 - (2^2 - 2) = 6$ zeros, and the Witt index is 1.
3. Type $+$, by part 2 of @prop:liet-type.
:::

::: answer chk:liet-witt
1. Exactly one, the map $(x, y) \mapsto (2x, 3y)$. An isometry permutes the two lines with $xy = 0$, and here it fixes the first one, so it fixes the second one too. On the second line the factor is $2^{-1} = 3$.
2. Let $g$ be such an isometry. Then $g(f_1) = f_1 + p$ and $g(f_2) = f_2 + p'$, where $p$ and $p'$ are orthogonal to $e_1, e_2$. So they lie in the plane $\langle e_1, e_2 \rangle$. Of the 16 choices, those with $B(p, f_2) = B(p', f_1)$ keep $B(f_1, f_2) = 0$. These are 8.
3. In Step 4. For $B(p, z'') = 0$ the value of the form would be the same on all $z'' + ap$, and we could not make it 0.
:::

::: answer chk:liet-orders
1. There are $(2^3 + 1)(2^2 - 1) = 27$ isotropic vectors, so 9 points. We have $|\mathrm{SU}_3(2)| = 2^3 \cdot 3 \cdot 9 = 216$, and $|\mathrm{PSU}_3(2)| = 216/3 = 72$.
2. $|\mathrm{O}_3(3)| = 2 \cdot 3 \cdot 8 = 48$, which is twice the order $24$ of $\mathrm{PGL}_2(3)$. The reason is in @exr:liet-so3.
3. The orders are $2 \cdot 9 \cdot 8 \cdot 8 = 1152$ and $2 \cdot 9 \cdot 10 \cdot 8 = 1440$. We divide $|\mathrm{GL}_4(3)| = 24261120$ by them and get $21060$ forms of type $+$ and $16848$ of type $-$.
:::

::: answer chk:liet-symplectic
1. For $q = 2$ there is one for each of the $63$ nonzero vectors. It fixes the $2^5 = 32$ vectors of its axis.
2. No. If $g\tau_{a,1}g^{-1} = \tau_{ga,1}$ is equal to $\tau_{a,c}$, then the centers agree. So $ga = ba$ for some $b$, and $\tau_{ba,1} = \tau_{a,b^2}$ gives $c = b^2$.
3. For $q = 2$ the matrix $2bE_{11}$ is 0. The sum of the matrices $zz^T$ needs seven vectors, so $m \ge 3$. And $\mathrm{SL}_2(2)$ is not perfect.
:::

::: answer chk:liet-unitary
1. There are $(q^3 + 1)(q^2 - 1)/(q^2 - 1) = q^3 + 1$ points. Two points lie on one secant line, and a secant line has $q + 1$ points. So there are $(q^3 + 1)q^3/((q + 1)q) = q^2(q^2 - q + 1)$ secant lines.
2. They would span a totally isotropic plane, but the Witt index is 1.
3. The generation. The transvections of $\mathrm{SU}_3(2)$ generate a group of order 54, and $\mathrm{SU}_3(2)$ has order 216. The step $G' = G$ uses the generation and fails with it.
:::

::: answer chk:liet-orthogonal
1. It is $(-1)^k$. An element of $\Omega_n^\varepsilon(q)$ is a product of commutators, so its determinant is 1.
2. Those with an even number of letters in $\{1, 2, 3, 4\}$. A set with $Q = 0$ and four letters, other than the given one and its complement, has two letters on each side. There are $6 \cdot 6 = 36$ such sets, so 18 classes.
3. The proof uses $4Q(v) \ne 0$ to see that at least one of the vectors $w - v$ and $w + v$ is not isotropic. For even $q$ the two vectors are equal, and both can be isotropic. Also $\{v\}^\perp$ contains $v$, so it is not a complement of $\langle v \rangle$.
:::

::: answer chk:liet-families
1. $15 \cdot 3 = 45$. In the picture a flag is a point together with a line through it.
2. $8^2 \cdot 65 \cdot 7 = 29120$. It is not divisible by 3, because the sum of the digits is 14.
3. The numbers are 2 and 6. We expect that $W$ has order $2 \cdot 6 = 12$, and this is right: it is a dihedral group.
:::

::: answer chk:liet-computing
1. If $b_i$ is isotropic, $x = 0$ can solve the equations and has the right value. But an isometry is injective.
2. $63, 32, 15, 8, 3, 2$. The product is $1451520$.
3. Take $g$ from the algorithm and a unit vector $u$. Then compose $g$ with the isometry that multiplies $u$ by $\det(g)^{-1}$ and is the identity on $\{u\}^\perp$. Each element of $\mathrm{SU}_n(q)$ arises from $q + 1$ elements $g$, so all have the same probability.
:::

## Exercises

::: solution exr:liet-sp62
By @thm:liet-orders the order is $2^9 \cdot 3 \cdot 15 \cdot 63 = 1451520$. There are 63 points, and each is orthogonal to $32 - 2 = 30$ other points. A totally isotropic plane has three points, so it contains six ordered pairs. There are $63 \cdot 30/6 = 315$ planes.
:::

::: solution exr:liet-lines
There are $(q^4 - 1)/(q - 1) = (q + 1)(q^2 + 1)$ points, and all are isotropic. Let $x$ be one of them. The totally isotropic planes through $x$ are the planes $W$ with $x \subset W \subset x^\perp$. They correspond to the points of $x^\perp/x$, which has dimension 2, so there are $q + 1$ of them. Each plane contains $q + 1$ points. So the number of planes is $(q + 1)(q^2 + 1)(q + 1)/(q + 1)$, which is the number of points.
:::

::: solution exr:liet-dihedral
*Type $+$.* Let $Q = xy$. An isometry permutes the two lines on which $Q$ is 0. So it is $r_c \colon (x, y) \mapsto (cx, c^{-1}y)$ or $(x, y) \mapsto (cy, c^{-1}x)$. The $r_c$ form a cyclic group of order $q - 1$, isomorphic to $\mathbb{F}_q^\times$. For the second map $s$ with $c = 1$ we have $s^2 = 1$ and $sr_cs = r_c^{-1}$. So the group is dihedral of order $2(q - 1)$.

*Type $-$.* By the proof of @thm:liet-orders the isometries of $\mathbb{F}_{q^2}$ with $N$ are the maps $z \mapsto cz$ and $z \mapsto c\bar z$ with $N(c) = 1$. The first ones form a cyclic group of order $q + 1$. For $s(z) = \bar z$ we get $s(c\,s(z)) = \bar cz = c^{-1}z$.

The group $\mathrm{O}_2^+(3)$ has order 4. It is the Klein four-group, because $r_{-1}$ and $s$ commute.
:::

::: solution exr:liet-sp2
1. On $\mathbb{F}_q^2$ let $B(v, w) = \det(v\ w) = v_1w_2 - v_2w_1$. This form is alternating and nondegenerate, and $B(gv, gw) = \det(g(v\ w)) = \det(g)B(v, w)$. So $g$ keeps $B$ if and only if $\det g = 1$.
2. There are $(q^{2m} - 1)/(q - 1)$ centers, and for each one the $q - 1$ maps $\tau_{a,c}$ with $c \ne 0$. So there are $q^{2m} - 1$ symplectic transvections. For a transvection $t_{a,f}$ of $\mathrm{SL}_{2m}(q)$ we choose the center and then any $f \ne 0$ with $f(a) = 0$. This gives $(q^{2m} - 1)(q^{2m-1} - 1)/(q - 1)$. For $m = 1$ the numbers agree.
:::

::: solution exr:liet-two-squares
For even $q$ each element is a square. Moreover $x^2 + y^2 = (x + y)^2$. So $x + y$ is the square root of $c$, and there are $q$ pairs.

Let $q$ be odd. The sets $\{x^2\}$ and $\{c - y^2\}$ have $(q + 1)/2$ elements each. Their sizes have the sum $q + 1 > q$, so they meet. For the number of pairs consider the form $Q = x^2 + y^2$, with the determinant 4. If $-1$ is a square, it has type $+$, and it is isometric to $xy$. The equation $xy = c$ has $q - 1$ solutions. If $-1$ is not a square, the type is $-$, and $Q$ is isometric to $N$. The norm takes the value $c$ exactly $q + 1$ times.
:::

::: solution exr:liet-zeros
1. $R$ is a subspace, because $Q(r + s) = Q(r) + Q(s)$ on $V^\perp$. For $v \in V$ and $r \in R$ we have $Q(v + r) = Q(v)$. So $Q$ gives a quadratic form on $V/R$ with the radical $V^\perp/R$, and it is nondegenerate. If $Z$ is its number of zeros in dimension $n - k$, then $Q$ has $q^kZ$ zeros.
2. For $a \ne 0$ the form $aQ$ has the same totally isotropic subspaces as $Q$, so it has the same type. Let $g$ be a bijective linear map with $Q(gv) = aQ(v)$. It maps the solutions of $Q = c$ to those of $Q = ac$. So all values $c \ne 0$ occur equally often. By @eq:liet-zeros the number is
$$
\frac{q^{2m} - q^{2m-1} - \varepsilon(q^m - q^{m-1})}{q - 1} = q^{2m-1} - \varepsilon q^{m-1} .
$$
3. Let $d = 4 - k$ be the dimension of $V/R$. For $d = 0$ and $d = 1$ we get 16 and $8 \cdot 1 = 8$ zeros. For $d = 2$ they are $4 \cdot 3 = 12$ or $4 \cdot 1 = 4$, for $d = 3$ they are $2 \cdot 4 = 8$, and for $d = 4$ they are 10 or 6. So the numbers are $4, 6, 8, 10, 12, 16$.
:::

::: solution exr:liet-sp-polynomial
1. Let $J$ be the matrix of the form. Then $M^TJM = J$ and $\det J \ne 0$, so $(\det M)^2 = 1$. This works for a symmetric matrix $J$ too, and there reflections have the determinant $-1$. So the equation cannot decide the sign. The transvections decide it, because they generate the group and have determinant 1.
2. From $M^{-1} = J^{-1}M^TJ$ we see that $M^{-1}$ and $M^T$ are similar. So $M^{-1}$ has the characteristic polynomial $\chi$. As $\det M = 1$ and the dimension is even,
$$
\chi(X) = \det(X - M^{-1}) = \det(M^{-1})\det(XM - 1) = \det(XM - 1) = X^{2m}\det(X^{-1} - M) .
$$
3. By 2 the roots $\lambda$ and $\lambda^{-1}$ of $\chi$ in an algebraic closure have the same multiplicity. The product of all roots is $\det M = 1$. The roots other than $\pm 1$ form pairs with the product 1. If $k$ is the multiplicity of $-1$, then $(-1)^k = 1$, and $k$ is even. The number of all roots is $2m$, so the multiplicity of 1 is even too.
:::

::: solution exr:liet-rank-three
Let $x$ be a point. All points are isotropic. By @thm:liet-witt the group is transitive on the pairs $(x, y)$ of different orthogonal points, and on the pairs $(x, y)$ of points that are not orthogonal. This is in the proof of @thm:liet-sp-simple. So the stabilizer of $x$ has three orbits: $\{x\}$, the other points of $x^\perp$, and the points outside $x^\perp$. For $m \ge 2$ none of them is empty. The space $x^\perp$ has dimension $2m - 1$. So the lengths are
$$
1, \qquad \frac{q^{2m-1} - 1}{q - 1} - 1 = \frac{q(q^{2m-2} - 1)}{q - 1}, \qquad \frac{q^{2m} - q^{2m-1}}{q - 1} = q^{2m-1} .
$$
:::

::: solution exr:liet-hermitian-points
The value $B(v, v)$ lies in $\mathbb{F}_q$. We have $Q(av) = a^2Q(v)$ for $a \in \mathbb{F}_q$, and $Q(v + w) - Q(v) - Q(w) = B(v, w) + \overline{B(v, w)}$ is bilinear over $\mathbb{F}_q$. In an orthonormal basis $Q = N(z_1) + \cdots + N(z_n)$. This is an orthogonal sum of $n$ planes of type $-$. By @prop:liet-type it is nondegenerate of type $\varepsilon = (-1)^n$. In dimension $2n$ there are $(q^n - \varepsilon)(q^{n-1} + \varepsilon)$ isotropic vectors. A point over $\mathbb{F}_{q^2}$ contains $q^2 - 1$ of them. So the number of isotropic points is
$$
\frac{(q^n - (-1)^n)(q^{n-1} - (-1)^{n-1})}{q^2 - 1} .
$$
:::

::: solution exr:liet-psu32
1. There are $63/3 = 21$ points, and 9 of them are isotropic by @lem:liet-isotropic-count. So 12 are not. Let $\langle u \rangle$ be one of these. The plane $\{u\}^\perp$ is nondegenerate. It has 5 points, and $(2^2 - 1)(2 + 1)/3 = 3$ of them are isotropic. Let $y$ be one of the other two. The points of $\{u\}^\perp$ that are orthogonal to $y$ form one point, and it is not isotropic, since the plane is nondegenerate. So it is the other one. Hence $\langle u \rangle$ lies in exactly one triple, and there are $12/3 = 4$ triples.
2. The order is $216/3 = 72$. The group $G = \mathrm{SU}_3(2)$ permutes the four triples. This gives a homomorphism $G \to S_4$ with a kernel $K$. The group $K$ permutes the three points of the first triple, which gives a homomorphism $K \to S_3$. In a basis of vectors of the three points the elements of its kernel $L$ are diagonal matrices. So $L$ is abelian. The groups $S_3$ and $S_4$ and their subgroups are solvable by @thm:solv-sn and @thm:solv-closure. So $K$ and $G$ are solvable, and also the quotient $\mathrm{PSU}_3(2)$.
:::

::: solution exr:liet-o4minus
The order of $G = \mathrm{O}_4^-(2)$ is 120. There are $(2^2 + 1)(2 - 1) = 5$ isotropic vectors, and $G$ permutes them. We show that they span $V$. Let $Q = xy + N(z)$ on $\mathbb{F}_2^2 \oplus \mathbb{F}_4$. The isotropic vectors are $(1, 0, 0)$, $(0, 1, 0)$ and $(1, 1, z)$ with the three elements $z \ne 0$ of $\mathbb{F}_4$. Their span contains all $(0, 0, z)$, so it is $V$. Hence only the identity fixes all five vectors, and $G$ is isomorphic to a subgroup of $S_5$. As $120 = 5!$, it is $S_5$.
:::

::: solution exr:liet-so3
1. For $A = \begin{pmatrix} x & y \\ z & -x \end{pmatrix}$ we have $\det A = -x^2 - yz$. The matrices with $x = 0$ form a plane with a hyperbolic pair, and the form is nondegenerate on this plane and on its orthogonal line. The map $c_g \colon A \mapsto gAg^{-1}$ keeps the trace and the determinant. If $c_g = 1$ on $V$, then $g$ commutes with all $2 \times 2$ matrices, since $M_2(\mathbb{F}_q) = \langle 1 \rangle \oplus V$. So $g$ is a scalar matrix. This gives an injective homomorphism $\mathrm{PGL}_2(q) \to \mathrm{O}_3(q)$. On $M_2(\mathbb{F}_q) \cong \mathbb{F}_q^4$ the map $A \mapsto gA$ has the determinant $(\det g)^2$, and $A \mapsto Ag^{-1}$ has the determinant $(\det g)^{-2}$. So $c_g$ has determinant 1 on $M_2(\mathbb{F}_q)$. It fixes the identity matrix, so it has determinant 1 on $V$. By @thm:liet-orders $|\mathrm{O}_3(q)| = 2q(q^2 - 1)$. As $-1$ has determinant $-1$, $|\mathrm{SO}_3(q)| = q(q^2 - 1) = |\mathrm{PGL}_2(q)|$.
2. Since $\mathrm{O}_3(q) = \mathrm{SO}_3(q) \times \{1, -1\}$, the group $\Omega_3(q)$ is the derived group of $\mathrm{SO}_3(q)$. So we need the derived group of $\mathrm{PGL}_2(q)$. It lies in $\mathrm{PSL}_2(q)$, which is a normal subgroup of index 2. For $q \ge 5$ the group $\mathrm{PSL}_2(q)$ is perfect, so it is equal to the derived group. For $q = 3$ we have $\mathrm{PGL}_2(3) \cong S_4$, with the derived group $A_4 \cong \mathrm{PSL}_2(3)$, see @thm:pslq-isomorphisms.
:::

::: solution exr:liet-omega4
*The form.* The set $V$ is a space of dimension 4 over $\mathbb{F}_q$. It consists of the $X$ with $\bar X^T = X$. We have $\det X = ad - N(b)$. This is a hyperbolic plane together with the form $-N$. The form $-N$ is anisotropic, so it is isometric to $N$. So $Q = \det$ is nondegenerate of type $-$.

*The action.* For $g \in \mathrm{SL}_2(q^2)$ the matrix $gX\bar g^T$ lies in $V$ again and has the determinant $\det X$. So we get a homomorphism to $\mathrm{O}_4^-(q)$. Let $g$ be in its kernel. For $X = 1$ we get $g\bar g^T = 1$, so $\bar g^T = g^{-1}$, and then $gX = Xg$ for all $X \in V$. The space $V$ spans all $2 \times 2$ matrices over $\mathbb{F}_{q^2}$: it contains the two diagonal matrices with one entry 1, and the matrices with $a = d = 0$ and $b = 1$ or $b = \beta \notin \mathbb{F}_q$. So $g$ is a scalar, and $g = \pm 1$. Hence the image $M$ is isomorphic to $\mathrm{PSL}_2(q^2)$.

*The index.* We have $|M| = q^2(q^4 - 1)/2$ and $|\mathrm{O}_4^-(q)| = 2q^2(q^2 + 1)(q^2 - 1)$. So the index is 4.

*The derived group.* Let $G = \mathrm{O}_4^-(q)$. As $q^2 \ge 9$, the group $M$ is perfect by @thm:pslq-perfect. So $M = M' \le G'$. The subgroup $S$ of the elements with determinant 1 has index 2 in $G$. It contains $M$, because $M$ is perfect, and the index is 2. So $S/M$ is abelian and $S' \le M = M' \le S'$. Hence $M = S'$ is normal in $G$. The quotient $G/M$ of order 4 is abelian, so $G' \le M$.

*Even $q$.* Then $-1 = 1$, and $M$ has order $q^2(q^4 - 1)$ and index 2 in $G$. It is perfect, since $q^2 \ge 4$. So $M = G'$, and $\Omega_4^-(q) \cong \mathrm{PSL}_2(q^2)$ too. For $q = 2$ this is the subgroup $A_5$ of $S_5$.
:::

::: solution exr:liet-sp-forms
1. The difference $D$ of two forms with the polar form $B$ satisfies $D(v + w) = D(v) + D(w)$. So it is linear over $\mathbb{F}_2$, and $D(v) = B(a, v)$ for exactly one $a$, because $B$ is nondegenerate. Conversely, each $Q_a$ is a quadratic form with the polar form $B$, since $B(a, v) = B(a, v)^2$. Let $e_i, f_i$ be a symplectic basis and $a = \sum_i (x_ie_i + y_if_i)$. Then $B(a, e_i) = y_i$ and $B(a, f_i) = x_i$, and
$$
\sum_i Q_a(e_i)Q_a(f_i) = \sum_i Q(e_i)Q(f_i) + \sum_i \bigl(x_iQ(e_i) + y_iQ(f_i) + x_iy_i\bigr) = \sum_i Q(e_i)Q(f_i) + Q(a) .
$$
By @prop:liet-type with $D = \{0\}$ the types are equal if and only if $Q(a) = 0$. For $Q$ of type $\varepsilon$ the number of these $a$ is $2^{2m-1} + \varepsilon2^{m-1}$ by @eq:liet-zeros. This is the number of forms of type $\varepsilon$. For $m = 2$ the numbers are 10 and 6.
2. Let $G = \mathrm{Sp}_{2m}(2)$. For two forms $Q$ and $Q'$ of the same type there is an isometry $g$ with $Q'(gv) = Q(v)$. It keeps the polar form $B$, so $g \in G$. So $G$ is transitive on the forms of each type. The stabilizer of $Q$ is the orthogonal group of $Q$. For $g$ in it we have $Q_a(g^{-1}v) = Q(v) + B(ga, v) = Q_{ga}(v)$. The other forms of the same type are the $Q_a$ with $a \ne 0$ and $Q(a) = 0$. By @cor:liet-witt the orthogonal group is transitive on these $a$. So $G$ is 2-transitive.
:::

::: solution exr:liet-s8
1. Let $Y$ be a set of four letters. A division $\{Z, I \setminus Z\}$ other than the given one has $|Y \cap Z| = 2$, or $|Y \cap Z| \in \{1, 3\}$. In the first case there are $6 \cdot 6/2 = 18$ divisions, in the second one $4 \cdot 4 = 16$. The stabilizer contains all permutations that map $Y$ to itself, so it is transitive on both sets. The divisions of the first kind are the collinear ones, since $B(Y, Z) = |Y \cap Z| \bmod 2$. So the lengths are $1, 18, 16$.
2. We count the flags of an isotropic point, a totally isotropic plane and a totally isotropic subspace of dimension 3. There are 35 points $x$. The space $x^\perp/x$ belongs to $\mathrm{O}_4^+(2)$ and has 9 isotropic points. For each of these the next quotient belongs to $\mathrm{O}_2^+(2)$ and has 2 isotropic points. So there are $35 \cdot 9 \cdot 2 = 630$ flags. A space of dimension 3 over $\mathbb{F}_2$ has $7 \cdot 3 = 21$ flags. So there are $630/21 = 30$ subspaces $T$. Let $s$ be the reflection for a vector $a$ with $Q(a) = 1$, and suppose that $sT = T$. For $t \in T$ we get $B(a, t)a \in T$. As $a \notin T$, all $B(a, t)$ are 0. But then $T + \langle a \rangle$ lies in $T^\perp$, which has dimension 3 like $T$. This is a contradiction. By @thm:liet-a8 the transpositions are such reflections.
3. By @thm:liet-a8 $A_8 \cong \mathrm{SL}_4(2)$. This group acts 2-transitively on the 15 points of $\mathbb{F}_2^4$ by @lem:pslq-points. In terms of $E_8$ the set consists of 15 of the 30 subspaces, namely the $T_v = \{v \wedge w : w \in \mathbb{F}_2^4\}$.
:::

::: solution exr:liet-psp43-psu42
1. By @ex:liet-small-orders both orders are 25920. As products, $3^4(3^2 - 1)(3^4 - 1)/2$ and $2^6(2^2 - 1)(2^3 + 1)(2^4 - 1)$ are $2^6 \cdot 3^4 \cdot 5$.
2. All $(3^4 - 1)/2 = 40$ points are isotropic. By @exr:liet-lines there are $4 \cdot 10 = 40$ totally isotropic planes, each with four points, and each point lies on four of them. The group is transitive on both sets by @cor:liet-witt.
3. There are $255/3 = 85$ points, and $(2^4 - 1)(2^3 + 1)/3 = 45$ of them are isotropic. So 40 are not. For such a point $\langle u \rangle$ the space $\{u\}^\perp$ has four orthogonal triples by @exr:liet-psu32. So $\langle u \rangle$ lies in four frames, and there are $40 \cdot 4/4 = 40$ frames. By @thm:liet-witt $\mathrm{GU}_4(2)$ is transitive on the unit vectors and on the orthonormal bases. A diagonal matrix in such a basis corrects the determinant and fixes the frame. So $\mathrm{SU}_4(2)$ is transitive on both sets too.

The two geometries are in fact isomorphic, and so are the groups. We do not prove this.
:::

::: solution exr:liet-ranks
Our program takes six random isometries, lets them act on the isotropic points, and computes the orbits of the group that fixes one point. Some results are in the table.

| group | lengths | group | lengths |
| --- | --- | --- | --- |
| $\mathrm{Sp}_4(2)$ | $1, 6, 8$ | $\mathrm{O}_4^+(3)$ | $1, 6, 9$ |
| $\mathrm{Sp}_4(3)$ | $1, 12, 27$ | $\mathrm{O}_5(3)$ | $1, 12, 27$ |
| $\mathrm{Sp}_6(2)$ | $1, 30, 32$ | $\mathrm{O}_6^+(2)$ | $1, 18, 16$ |
| $\mathrm{Sp}_6(3)$ | $1, 120, 243$ | $\mathrm{O}_6^-(2)$ | $1, 10, 16$ |
| $\mathrm{GU}_4(2)$ | $1, 12, 32$ | $\mathrm{O}_6^-(3)$ | $1, 30, 81$ |
| $\mathrm{GU}_5(2)$ | $1, 36, 128$ | $\mathrm{O}_4^-(3)$ | $1, 9$ |

*Formulas.* Let $x$ be an isotropic point, and let $\ell$ be the number of elements of the field. Let $P$ be the number of isotropic points of the space $x^\perp/x$ of dimension $n - 2$. Then there are $\ell P$ points that are collinear with $x$ and different from it. In fact each totally isotropic plane through $x$ gives an isotropic point of $x^\perp/x$ and contains $\ell$ points other than $x$. Each point $y$ that is not collinear with $x = \langle e \rangle$ contains exactly one $f$ such that $(e, f)$ is a hyperbolic pair. So the number of these points is $J$ from @lem:liet-isotropic-count, that is $q^{2m-1}$ for $\mathrm{Sp}_{2m}(q)$, $q^{2n-3}$ for $\mathrm{GU}_n(q)$ and $q^{n-2}$ for the orthogonal groups. For example $\mathrm{GU}_5(2)$ gives $4 \cdot 9 = 36$ and $2^7 = 128$.

*Orbits.* By @thm:liet-witt the group is transitive on the pairs of each of the two kinds. The additional condition of the theorem holds, because a hyperbolic pair spans a plane on which $B$ has radical 0, and a totally isotropic plane meets $V^\perp$ only in 0.

*Fewer than three orbits.* This happens if $P = 0$, so if the Witt index is 1: for $\mathrm{Sp}_2(q)$, $\mathrm{GU}_2(q)$, $\mathrm{GU}_3(q)$, $\mathrm{O}_2^+(q)$, $\mathrm{O}_3(q)$ and $\mathrm{O}_4^-(q)$. Then the group is 2-transitive on the isotropic points.
:::

::: solution exr:liet-lean
```lean
import Mathlib.LinearAlgebra.SesquilinearForm.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.Tactic.Ring

theorem transvection_keeps {R V : Type*} [CommRing R]
    [AddCommGroup V] [Module R V] (B : V →ₗ[R] V →ₗ[R] R)
    (hB : B.IsAlt) (a : V) (c : R) (v w : V) :
    B (v + (c * B a v) • a) (w + (c * B a w) • a) = B v w := by
  have h : B v a = -B a v := by rw [← hB.neg a v]
  have h0 : B a a = 0 := hB a
  simp only [map_add, map_smul, LinearMap.add_apply,
    LinearMap.smul_apply, smul_eq_mul, h, h0]
  ring
```

The type of `B` says that it is linear in both variables. The assumption `hB` says `B v v = 0` for all `v`, and Mathlib derives `B v a = -B a v` from it. After `simp only` the left side is `B v w` and two more terms, which cancel in any commutative ring.
:::
