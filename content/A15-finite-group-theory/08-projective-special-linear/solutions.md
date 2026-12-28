---
title: Solutions
---

## Check yourself

::: answer chk:pslq-opening
1. There are $(25 - 1)(25 - 5)/4 = 120$ matrices. As $M$ and $-M$ give the same map, there are 60 maps.
2. Six of them, all powers other than 1. Each Sylow 7-subgroup contains six elements of order 7, and no two different ones have such an element in common. So there are $48/6 = 8$ Sylow 7-subgroups.
3. The three nonzero vectors in the kernel of $f$.
:::

::: answer chk:pslq-orders
1. For $q = 2, 3, 5, 8, 9$. The number of scalar matrices is $\gcd(3, q - 1)$, and it is 3 for $q = 4$ and $q = 7$.
2. The nonzero squares modulo 7 are 1, 2, 4. The map $x \mapsto 3x$ has the determinant 3, so it is not in $\mathrm{PSL}_2(7)$. The map $x \mapsto -1/x$ has a matrix with the rows $(0, -1)$ and $(1, 0)$ and the determinant 1, so it is.
3. It has 6 automorphisms, because $64 = 2^6$. The map $\varphi^2$ is $x \mapsto x^4$. The roots of $x^4 - x$ are the four elements of a subfield $\mathbb{F}_4$. They lie in $\mathbb{F}_{64}$, because $x^3 = 1$ has three solutions in a cyclic group of order 63.
:::

::: answer chk:pslq-transvections
1. Yes. The characteristic polynomial is $x^2 - 2x + 1 = (x - 1)^2$. So $N = M - 1 \ne 0$ satisfies $N^2 = 0$. Its image is a line $\langle a \rangle$ in its kernel, so $Nv = f(v)a$ with $f(a) = 0$.
2. For example $u_{21}(4)\,u_{12}(3)\,u_{21}(2)\,u_{12}(1)$. The product of the first two matrices has the rows $(1, 3)$, $(4, 3)$. The product of the last two has the rows $(1, 1)$, $(2, 3)$. Together they give the rows $(7, 10)$ and $(10, 13)$, which are $(2, 0)$ and $(0, 3)$ modulo 5.
3. There is no $s$ with $s^2 \ne 1$, because $1^2 = 2^2 = 1$ in $\mathbb{F}_3$.
:::

::: answer chk:pslq-iwasawa
1. The stabilizer is $S_3$, and its only abelian normal subgroup other than 1 is $A_3$. The conjugates of $A_3$ generate only $A_4$, so condition 2 fails. Condition 3 fails too, because the commutators of $S_4$ are even.
2. The linear forms $f$ with $f(a) = 0$ form a space of dimension 2. So $|A_x| = 3^2 = 9$.
3. By @thm:pslq-simple a normal subgroup is the whole group or a group of scalars. In $\mathrm{SL}_2(5)$ the scalars are $1$ and $-1$. So there are three normal subgroups, of the orders 1, 2 and 120. In $\mathrm{SL}_3(4)$ the scalars form a group of order 3. So there are three normal subgroups again, of the orders 1, 3 and 60480.
:::

::: answer chk:pslq-flags
1. There are $1 \cdot 4 \cdot 13 = 52$ flags. In $B$ there is one Sylow 3-subgroup, because $U$ is normal in $B$.
2. In column 1 the lowest entry other than 0 is in row 2, so $w(1) = 2$. Adding column 1 to column 2 gives the column $(1, 0, 0)$, so $w(2) = 1$ and $w(3) = 3$. This is a cell with 16 elements.
3. Only for $w = 1$. A subgroup contains the identity matrix, which lies in $B$, and the cells are disjoint.
:::

::: answer chk:pslq-isomorphisms
1. The stabilizer has the order $360/6 = 60$. In $A_6$ it is the group of the even permutations of the other five letters, so it is isomorphic to $A_5$.
2. In Step 1 it excludes a normal Sylow 7-subgroup, a kernel of the action other than 1, and a subgroup $G \cap A_8$ of index 2. In Step 3 it excludes a normal subgroup of index 3.
3. For a transvection $g$ the map $g - 1$ has rank 1. Here the rank is 2.
:::

::: answer chk:pslq-subgroups
1. Here $q = 9$ and $d = 2$, so $5 = (q + 1)/d$. These groups are of the third kind, and there are $9 \cdot 8/2 = 36$ of them.
2. Yes. $\mathrm{PSL}_2(2) \cong S_3$ contains $A_3$ with index 2, and $\mathrm{PSL}_2(3) \cong A_4$ contains $V_4$ with index 3.
3. It gives the order $N = (p^2 - 1)/2$ of $H$. This is larger than $(p + 1)/2$, the bound for the stabilizers, and it is not divisible by $p$.
:::

::: answer chk:pslq-automorphisms
1. For $q = 8$ we have $d = 1$ and $f = 3$, so the order is $3 \cdot 504 = 1512$. Each automorphism is inner exactly if $d = f = 1$. This happens only for $q = 2$.
2. Let $a$ be a column and $f$ a row. Then $g = 1 + af$, and $(g^T)^{-1} = 1 - f^Ta^T$. So the center is $\langle f^T \rangle$, and the axis consists of the vectors $v$ with $a^Tv = 0$. The point and the hyperplane have changed their roles.
3. It does not respect sums. For example $\tau(1 + 1) = 32 = 4$, but $\tau(1) + \tau(1) = 2$. So $\tau$ does not normalize the group of the translations.
:::

::: answer chk:pslq-computing
1. There are $(3^4 - 1)/2 = 40$ points and $80$ nonzero vectors. The quotient is the number of scalar matrices in $\mathrm{SL}_4(3)$, which is $\gcd(4, 2) = 2$.
2. Divide by the last nonzero coordinate. This gives $(1, 2, 0) \cdot 3 = (3, 1, 0)$, and $(3, 1, 0)$ stays as it is. So the two vectors belong to the same point.
3. $(1 - 0.907)^2 \approx 0.0086$.
:::

## Exercises

::: solution exr:pslq-psl33
By @thm:pslq-orders the order is $3^3(3^2 - 1)(3^3 - 1) = 27 \cdot 8 \cdot 26 = 5616$, since $\gcd(3, 2) = 1$. For alternating groups we have $7!/2 = 2520$ and $8!/2 = 20160$, so 5616 is not one of their orders. For $\mathrm{PSL}_2(q)$ the orders with odd $q$ are $q(q^2 - 1)/2$. This grows with $q$, and it is $3420$ for $q = 19$ and $6072$ for $q = 23$. There is no odd prime power between 19 and 23. For even $q$ the order is $4080$ for $q = 16$ and $32736$ for $q = 32$.
:::

::: solution exr:pslq-center-sl45
By @lem:pslq-points the center consists of the matrices $\lambda 1$ with $\lambda^4 = 1$. In $\mathbb{F}_5$ all four nonzero elements satisfy this. So the center is $\{\lambda 1 : \lambda = 1, 2, 3, 4\}$, and it is cyclic of order 4, generated by $2 \cdot 1$. Hence $|\mathrm{SL}_4(5)| = 4\,|\mathrm{PSL}_4(5)|$.
:::

::: solution exr:pslq-transvection-inverse
1. By @eq:pslq-rules $t_{a,f}\,t_{a,-f} = t_{a,0} = 1$. In the same way $t_{a,f}^k = t_{a,kf}$. This is 1 if and only if $kf = 0$, so if and only if $p$ divides $k$.
2. Suppose that $f(v)a = g(v)b$ for all $v$. As $f \ne 0$, there is a $v$ with $f(v) \ne 0$, and then $a$ is a multiple of $b$. So $b = ca$ with $c \ne 0$, and $f(v) = cg(v)$ for all $v$. Hence the condition is $b = ca$ and $g = c^{-1}f$ for some $c \in \mathbb{F}_q^\times$. Conversely these pairs give the same map.
:::

::: solution exr:pslq-lines
There are $(q^3 - 1)/(q - 1) = q^2 + q + 1$ subspaces $L$ of dimension 1. Each of them has $q^3/q = q^2$ different cosets $v + L$. So there are $q^2 + q + 1$ lines through 0 and $q^2(q^2 + q + 1)$ lines in all. For $q = 2$ this gives 7 and 28. For $q = 3$ it gives 13 and 117.
:::

::: solution exr:pslq-sl23
1. If $M^2 = 1$, then $(M - 1)(M + 1) = 0$. As $1 \ne -1$ in $\mathbb{F}_3$, the space is the direct sum of the eigenspaces for $1$ and $-1$. The determinant is 1, so both dimensions cannot be 1. Hence $M = 1$ or $M = -1$.
2. The preimage $Q$ has order 8 and contains $-1$. Let $M \in Q$ with $M \ne 1, -1$. Its image has order 2, so $M^2 = 1$ or $M^2 = -1$, and by part 1 $M^2 = -1$. The matrices
$$
I = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad J = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}
$$
have determinant 1, and $I^2 = J^2 = -1$. So their images are two different elements of order 2 in $A_4$, and they lie in the normal subgroup of order 4. Hence $I, J \in Q$. We compute $IJ = \begin{pmatrix} -1 & 1 \\ 1 & 1 \end{pmatrix}$ and $JI = -IJ$. These are the relations of $Q_8$, and $Q = \{1, -1, I, -I, J, -J, IJ, -IJ\}$.
3. The group $G/Q$ has order 3, so it is abelian, and $G' \le Q$. The commutator of $I$ and $J$ is $-1$, so $-1 \in G'$. The image of $G'$ in $A_4$ is the commutator subgroup of $A_4$, which has order 4. So $|G'| = 8$, and $G' = Q$.
:::

::: solution exr:pslq-transvection-classes
For $n = 2$ the axis of a transvection contains its center, and both have dimension 1. So they are equal. By @eq:pslq-rules the transvections with the center $\langle a \rangle$ and 1 form a group. Its elements are given by the linear forms $f$ with $f(a) = 0$, so its order is $q$. There are $q + 1$ centers, so there are $(q + 1)(q - 1) = q^2 - 1$ transvections.

The group $\mathrm{SL}_2(q)$ is transitive on the points, so each transvection is conjugate to some $u_{12}(c)$ with $c \ne 0$. Suppose that $hu_{12}(c)h^{-1} = u_{12}(c')$. Then $h$ fixes the center $\langle e_1 \rangle$, so $h$ is upper triangular with diagonal entries $s, s^{-1}$. As in @eq:pslq-commutator-two we get $c' = s^2c$. Conversely $h(s)$ conjugates $u_{12}(c)$ to $u_{12}(s^2c)$. So $u_{12}(c)$ and $u_{12}(c')$ are conjugate if and only if $c'/c$ is a square.

If $q$ is even, each element is a square, and there is one class. If $q$ is odd, there are two classes. Each of them contains $(q - 1)/2$ elements for each of the $q + 1$ centers.
:::

::: solution exr:pslq-two-transitive
1. Let $\langle a \rangle \ne \langle b \rangle$. Extend $a, b$ to a basis. The matrix with these columns sends $\langle e_1 \rangle, \langle e_2 \rangle$ to $\langle a \rangle, \langle b \rangle$. Now let $n = 2$ and let $\langle c \rangle$ be a third point. Then $c = \alpha a + \beta b$ with $\alpha, \beta \ne 0$. The matrix with the columns $\alpha a$ and $\beta b$ sends $\langle e_1 \rangle, \langle e_2 \rangle, \langle e_1 + e_2 \rangle$ to the three given points.
2. The subspace that is spanned by three different points has dimension 2 or 3, and each group element preserves this dimension. If it is 3, then vectors $a, b, c$ of the points can be extended to a basis. So all these triples are in one orbit. If it is 2, then again $c = \alpha a + \beta b$ with $\alpha, \beta \ne 0$. Extend $\alpha a, \beta b$ to a basis of $\mathbb{F}_q^n$. The matrix with these columns sends the triple $\langle e_1 \rangle, \langle e_2 \rangle, \langle e_1 + e_2 \rangle$ to the given one. So these triples form one orbit too. The first kind exists because $n \ge 3$. The orbits differ in whether the points lie on a line of the projective space.
:::

::: solution exr:pslq-two-point
1. As $G$ is 2-transitive, each stabilizer of two points is conjugate to $G_{0,\infty}$. By @eq:pslq-stabilizers this is the group of the maps $x \mapsto sx$ with $s \in S$. It is isomorphic to $S$. The squares form the image of the map $s \mapsto s^2$ of the cyclic group $\mathbb{F}_q^\times$, whose kernel has $d$ elements. So $S$ is cyclic of order $(q - 1)/d$.
2. Each triple can be moved to a triple $(\infty, 0, x)$ with $x \in \mathbb{F}_q^\times$. Two such triples are in the same orbit if and only if an element of $G_{0,\infty}$ maps one to the other. This means that their numbers $x$ lie in the same coset of $S$ in $\mathbb{F}_q^\times$. There are $d$ cosets. So $G$ is 3-transitive if and only if $d = 1$, that is, for even $q$.
:::

::: solution exr:pslq-sylow-count
1. We use induction on $n$. For $n = 1$ there is only the empty flag. Let $W_1$ be the first space of a complete flag that $U$ fixes. The group $U$ acts on the $q - 1$ nonzero vectors of $W_1$ by scalars. The scalars form a group whose order divides $q - 1$, but $|U|$ is a power of $p$. So $U$ fixes each vector $v \in W_1$. If $v$ has a coordinate $v_j \ne 0$ with $j \ge 2$, then $u_{1j}(1)v = v + v_je_1 \ne v$. So $W_1 = \langle e_1 \rangle = V_1$. On $V/V_1$ the group $U$ acts as the full group of the unitriangular matrices of size $n - 1$. So by induction the other spaces are $V_2, \dots, V_{n-1}$.
2. The group $U$ is normal in $B$, because it is the kernel of the homomorphism from $B$ to $T$ that keeps only the diagonal. Conversely let $gUg^{-1} = U$, and let $F$ be the standard flag. Then $gF$ is fixed by $gUg^{-1} = U$. By part 1 $gF = F$, so $g \in B$. Hence the number of Sylow $p$-subgroups is $|\mathrm{GL}_n(q) : B|$. This is the number of complete flags in @eq:pslq-flag-count.
:::

::: solution exr:pslq-unipotent
1. If $g - 1$ is nilpotent, then $(g - 1)^4 = g^4 - 1 = 0$, so the order of $g$ divides 4. Conversely, if $g^4 = 1$, then $(g - 1)^4 = 0$. So the unipotent elements are the elements of order 1, 2 and 4. By @ex:pslq-gl3 there are $1 + 21 + 42 = 64$ of them.
2. The Sylow 2-subgroups are the conjugates of $U = B$. By @exr:pslq-sylow-count they correspond to the 21 flags, and $g$ lies in the group of a flag if and only if $g$ fixes this flag. Put $N = g - 1$. A flag is a pair $V_1 \subset W$ of a point and a plane.

    *Order 4.* Now $N^2 \ne 0$, so $N$ has rank 2, and its kernel has dimension 1. The nonzero vector of a fixed point lies in $\ker N$, so there is one fixed point. If $W$ is a fixed plane, then $g$ acts on $\mathbb{F}_2^3/W$, a space with one nonzero vector, as the identity. So the image of $N$ lies in $W$, and as both have dimension 2, they are equal. So $g$ fixes at most one flag. It fixes at least one, because it lies in some Sylow 2-subgroup.

    *Order 2.* Now $g(v) = v + f(v)a$. The fixed points are the three vectors in $\ker f$. The fixed planes are the ones that contain $a$, and there are three of them. The point $\langle a \rangle$ lies in all three planes. Another fixed point $\langle b \rangle$ lies in one of them, the plane $\langle a, b \rangle = \ker f$. So there are $3 + 1 + 1 = 5$ flags.

    *The pairs.* Each of the 21 Sylow 2-subgroups has 8 elements, which gives $21 \cdot 8 = 168$ pairs. The other count is $1 \cdot 21 + 21 \cdot 5 + 42 \cdot 1 = 168$.
:::

::: solution exr:pslq-a5-iwasawa
The group $A_5$ is 2-transitive on five points, so it is primitive by @prop:prim-two-transitive, and the action is faithful. The stabilizer of a point is $A_4$, with the abelian normal subgroup $V_4$.

*Condition 2.* The conjugates of $V_4$ contain all products of two disjoint transpositions. We have $(1\,2)(3\,4) \cdot (1\,2)(3\,5) = (3\,4)(3\,5)$, and this is a 3-cycle. In the same way we get all 3-cycles, and they generate $A_5$.

*Condition 3.* Let $x = (1\,2\,3)$ and $y = (1\,2)(3\,4)$. Then $xyx^{-1} = (2\,3)(1\,4) \ne y$. So the commutator $[x, y] = xyx^{-1}y^{-1}$ is an element of $V_4$ other than 1. The commutator subgroup is normal, so it contains all conjugates of this element. These are all products of two disjoint transpositions, since they are conjugate in $A_5$. By condition 2 they generate $A_5$.

By @lem:pslq-iwasawa $A_5$ is simple.

For $A_4$ the stabilizer of a point is $A_3$, which is abelian, and its conjugates generate $A_4$. But $A_4$ is not perfect, so condition 3 fails. For $A_6$ the stabilizer of a point is $A_5$. It is simple, so it has no abelian normal subgroup other than 1. The lemma does not apply to this action. With the action on ten points in the proof of @thm:pslq-isomorphisms it does.
:::

::: solution exr:pslq-involutions
*Even q.* The cyclic groups in @thm:pslq-partition have the odd orders $q - 1$ and $q + 1$. So the elements of order 2 are the elements of the groups $U_x$ other than 1. So there are $(q + 1)(q - 1) = q^2 - 1$ involutions. They are the images of the transvections, and these are conjugate by @exr:pslq-transvection-classes.

*Odd q, one class.* Let $M \in \mathrm{SL}_2(q)$ have an involution as its image. Then $M^2 = 1$ or $M^2 = -1$. In the first case $M$ would be $1$ or $-1$, as in @exr:pslq-sl23. So $M^2 = -1$. As $M$ is not scalar, there is a vector $v$ such that $v, Mv$ is a basis. Let $\beta(v)$ be the determinant of the matrix with the columns $v, Mv$. For $v' = av + bMv$ we have $Mv' = aMv - bv$, so
$$
\beta(v') = (a^2 + b^2)\beta(v) .
$$
We choose $a, b$ with $a^2 + b^2 = \beta(v)^{-1} = c$. This is possible: the sets $\{a^2\}$ and $\{c - b^2\}$ have $(q + 1)/2$ elements each, and together this is more than $q$. So they meet. Then $h = (v', Mv')$ has determinant 1, and $h^{-1}Mh$ is the matrix with the columns $e_2, -e_1$. So all these matrices $M$ are conjugate in $\mathrm{SL}_2(q)$.

*Odd q, the number.* A cyclic group of even order has one element of order 2. If $q \equiv 1 \pmod 4$, then $(q - 1)/2$ is even and $(q + 1)/2$ is odd. So there is one involution for each of the $q(q + 1)/2$ stabilizers of two points. If $q \equiv 3 \pmod 4$, then $(q + 1)/2$ is even and $(q - 1)/2$ is odd. So there are $q(q - 1)/2$ involutions. For $q = 7$ this is 21.
:::

::: solution exr:pslq-sylow-dihedral
Let $G = \mathrm{PSL}_2(q)$, and let $\varepsilon = \pm 1$ with $q \equiv \varepsilon \pmod 4$. Put $m = (q - \varepsilon)/2$, which is even. Then $|G| = q \cdot (q + \varepsilon)/2 \cdot 2m$, and the factors $q$ and $(q + \varepsilon)/2$ are odd. So it is enough to find a dihedral subgroup $D$ of order $2m$ in $G$. For then a Sylow 2-subgroup of $D$ is one of $G$. If $D = \langle r, s \rangle$ with $r^m = s^2 = 1$ and $srs^{-1} = r^{-1}$, and $2^k$ is the largest power of 2 that divides $m$, then $\langle r^{m/2^k}, s \rangle$ is dihedral of order $2 \cdot 2^k \ge 4$. All Sylow 2-subgroups are conjugate.

*The case* $\varepsilon = 1$. The cyclic group $G_{0,\infty}$ has order $m = (q - 1)/2$ and consists of the maps $r(x) = ax$ with $a \in S$. Let $s(x) = -1/x$, which is in $G$ and has order 2. Then $srs^{-1}(x) = s(-a/x) = x/a$. So $s$ inverts $G_{0,\infty}$, and together they generate a dihedral group of order $2m$.

*The case* $\varepsilon = -1$. Let $K$ be one of the fields with $q^2$ elements in the proof of @thm:pslq-partition. Its elements act on $\mathbb{F}_q^2$. Choose a nonzero vector $v$. The map $k \mapsto kv$ is linear over $\mathbb{F}_q$ and injective, so it is bijective. So we may take $K$ itself as our space, and $k \in K$ acts by multiplication. Let $\sigma(x) = x^q$. This is a linear map over $\mathbb{F}_q$ with $\sigma^2 = 1$, and $\sigma k\sigma^{-1} = k^q$. It fixes the elements of $\mathbb{F}_q$, and $\sigma \ne 1$. So it has the eigenvalues $1$ and $-1$, and $\det \sigma = -1$.

By the same proof $\det k = k^{q+1}$. The homomorphism $k \mapsto k^{q+1}$ from $K^\times$ to $\mathbb{F}_q^\times$ has a kernel of order $q + 1$, so its image has order $q - 1$. It is surjective. Choose $k_0 \in K$ with $k_0^{q+1} = -1$, and let $s = k_0\sigma$. Then $\det s = (-1)(-1) = 1$. For $k \in K$ with $k^{q+1} = 1$ we have $sks^{-1} = k^q = k^{-1}$, because the elements of $K$ commute. Moreover $s^2 = k_0\sigma k_0\sigma = k_0k_0^q = -1$. So in $G$ the image of $s$ has order 2, and it inverts the cyclic group $C_K$ of order $m = (q + 1)/2$. It does not lie in $C_K$, because $\sigma \notin K$. Together they generate a dihedral group of order $2m$.
:::

::: solution exr:pslq-inverse-transpose
1. Let $g$ have the rows $(a, b)$ and $(c, d)$ with $ad - bc = 1$. Then $g^{-1}$ has the rows $(d, -b)$ and $(-c, a)$, so $(g^T)^{-1}$ has the rows $(d, -c)$ and $(-b, a)$. On the other side $Jg$ has the rows $(c, d)$ and $(-a, -b)$. The matrix $J^{-1}$ has the rows $(0, -1)$ and $(1, 0)$. So $JgJ^{-1}$ has the rows $(d, -c)$ and $(-b, a)$.
2. Suppose that there is such a $\tau$. Let $P$ be the stabilizer of the point $\langle e_1 \rangle$ in $\mathrm{PSL}_n(q)$. Then $\alpha(P) = \tau P\tau^{-1}$ fixes the point $\tau\langle e_1 \rangle$. We show that $\alpha(P)$ fixes no point. The elements of $P$ come from the matrices of determinant 1 whose first column is a multiple of $e_1$. So the elements of $\alpha(P)$ come from all matrices of determinant 1 whose first row is a multiple of $(1, 0, \dots, 0)$.

    These matrices include $u_{j1}(1)$ for $j \ge 2$. If $v$ is a vector with $v_1 \ne 0$, then $u_{j1}(1)v = v + v_1e_j$ has the same first coordinate as $v$, and it is different from $v$. So it is not a multiple of $v$, and $\langle v \rangle$ is not fixed. The matrices also include the ones with a block of $\mathrm{SL}_{n-1}(q)$ in the rows and columns $2, \dots, n$. As $n - 1 \ge 2$, this group is transitive on the points of $\langle e_2, \dots, e_n \rangle$ by @lem:pslq-points, and there are at least three of them. So no point with $v_1 = 0$ is fixed either.

    Inner, diagonal and field automorphisms come from permutations of the points. A product of them has this form too, so $\alpha$ is not such a product.
:::

::: solution exr:pslq-m10
Let $G = \mathrm{PSL}_2(9)$.

1. Let $K$ be a field with 81 elements inside the ring of the $2 \times 2$ matrices over $\mathbb{F}_9$, as in the proof of @thm:pslq-partition. The group $K^\times$ is cyclic of order 80, and it contains the 8 nonzero scalars. So its image in $\mathrm{PGL}_2(9)$ is cyclic of order 10.
2. An element of $M_{10}$ outside $G$ has the form $h = g\varphi$, where $g$ comes from a matrix $M$ whose determinant $\Delta$ is not a square. Let $\bar{M}$ be the matrix with the third powers of the entries. Then $h^2$ comes from $M\bar{M}$. Suppose that $h^2 = 1$, so $M\bar{M} = \lambda 1$. The determinant is $\Delta^4 = \lambda^2$. As $\Delta$ is an odd power of the generator $\zeta$ of order 8, $\Delta^4 = \zeta^4 = -1$. So $\lambda^2 = -1$. On the other hand $\bar{M} = \lambda M^{-1}$, so $\bar{M}M = \lambda 1$ too. If we take third powers of all entries in $M\bar{M} = \lambda 1$, we get $\bar{M}M = \lambda^3 1$. So $\lambda^3 = \lambda$ and $\lambda^2 = 1$, a contradiction.
3. The group $S_6$ has no element of order 10, because this needs a 5-cycle and a 2-cycle, so at least 7 letters. Suppose that $h \in M_{10}$ has order 10. An element of $G$ has the order 1, 2, 3, 4 or 5 by @thm:pslq-partition, so $h \notin G$. Then $h^5$ is an element of order 2 outside $G$, against part 2. So $\mathrm{PGL}_2(9)$ is isomorphic to neither of the other two groups. Finally all elements of order 2 of $M_{10}$ lie in the subgroup $G \ne M_{10}$. The group $S_6$ is generated by its transpositions, so by elements of order 2. So $S_6 \not\cong M_{10}$.
:::

::: solution exr:pslq-subgroups-seven
Let $G = \mathrm{GL}_3(2)$, and let $H$ be a subgroup.

*Case 1: 7 divides $|H|$.* If $H$ has only one Sylow 7-subgroup $P$, then $P \le H \le N_G(P)$, and $N_G(P)$ has order 21. So $H = P$ or $H = N_G(P)$. Otherwise $H$ has 8 Sylow 7-subgroups, and 8 divides $|H|$. So $|H| = 56$ or $168$. A subgroup of index 3 would give a nontrivial homomorphism from the simple group $G$ to $S_3$, and this does not exist. So $H = G$. The groups $P$ are conjugate, and so are their normalizers. There are 8 of each.

*Case 2: 7 does not divide $|H|$.* Then $|H|$ divides 24. We look at the orbits of $H$ on the seven nonzero vectors. Their lengths divide 24 and are not 7. Suppose that $H$ fixes no nonzero vector. The sum of the lengths is 7, so some length is odd, and it must be 3. Let $\{a, b, c\}$ be this orbit. Then $H$ fixes $a + b + c$, so $a + b + c = 0$. Hence $\{0, a, b, c\}$ is a plane that $H$ fixes.

So $H$ lies in the stabilizer $G_W$ of a plane or in the stabilizer $G_v$ of a vector. Both have order $168/7 = 24$. The group $G_W$ permutes the four vectors outside $W$. They span the space, so the action is faithful, and $G_W \cong S_4$. The automorphism $g \mapsto (g^T)^{-1}$ exchanges the two kinds of stabilizers, so $G_v \cong S_4$ too.

*The classes in case 2.* The subgroups of $S_4$ are of the types $1$, $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/4$, $V_4$, $S_3$, $D_4$, $A_4$, $S_4$. We go through them.

1. There is one trivial subgroup. The 21 involutions are transvections, and they are conjugate by @thm:pslq-perfect. So there is one class of 21 groups $\mathbb{Z}/2$.
2. The groups $\mathbb{Z}/3$ are the Sylow 3-subgroups. They are conjugate, and there are $56/2 = 28$. So a normalizer has order $168/28 = 6$. A subgroup $S_3$ lies in the normalizer of its subgroup of order 3, so it is equal to this normalizer. The groups $G_W \cong S_4$ contain such subgroups, so all 28 normalizers are groups $S_3$. Hence there is one class of 28 groups $S_3$.
3. An element $g$ of order 4 is given by a basis $v, Nv, N^2v$ with $N = g - 1$, see @ex:pslq-gl3. Any two bases are related by an element of $G$. So the 42 elements of order 4 are conjugate, and there is one class of $42/2 = 21$ groups $\mathbb{Z}/4$.
4. The groups $D_4$ are the Sylow 2-subgroups. There is one class of 21 groups.
5. Each group $V_4$ lies in a Sylow 2-subgroup, so up to conjugacy in $U$. The group $U \cong D_4$ has two subgroups $V_4$. One consists of 1 and the transvections with the center $V_1$, the other one of 1 and the transvections with the axis $V_2$. The first group fixes only one nonzero vector, and the second one fixes the three nonzero vectors of $V_2$. So they are not conjugate. The first kind belongs to the 7 vectors and the second kind to the 7 planes. So there are two classes with 7 groups each.
6. Let $H$ be a subgroup $A_4$ or $S_4$, and let $V_4 \le H$ be its normal subgroup of order 4. Then $H$ fixes the vector or the plane that belongs to $V_4$. So $H$ lies in $G_v$ or $G_W$, a group $S_4$. It is this group or its only subgroup $A_4$. So there are two classes of groups $S_4$ and two classes of groups $A_4$, with 7 groups in each class.

| type | $1$ | $\mathbb{Z}/2$ | $\mathbb{Z}/3$ | $\mathbb{Z}/4$ | $V_4$ | $S_3$ | $\mathbb{Z}/7$ | $D_4$ | $A_4$ | order 21 | $S_4$ | $G$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| classes | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 2 | 1 |
| groups | 1 | 21 | 28 | 21 | 14 | 28 | 8 | 21 | 14 | 8 | 14 | 1 |

There are 15 classes and 179 subgroups. A program of this chapter finds the same numbers.
:::

::: solution exr:pslq-generating
1. If $g' = kgk^{-1}$, then $(g, h) \mapsto (g', khk^{-1})$ is a bijection between the generating pairs that begin with $g$ and with $g'$. So we take one $g$ from each class, count the $h$, and multiply by the size of the class. In the same way the centralizer of $g$ acts on the elements $h$. So we test only one $h$ from each of its orbits, and multiply by the length of the orbit.

    | $p$ | 2 | 3 | 5 | 7 | 11 | 13 |
    | --- | --- | --- | --- | --- | --- | --- |
    | $m(p)$ | 18 | 96 | 2280 | 19152 | 335280 | 1081080 |
    | $\pi(p)$ | 0.5000 | 0.6667 | 0.6333 | 0.6786 | 0.7697 | 0.9066 |

    | $p$ | 17 | 19 | 23 | 29 | 31 |
    | --- | --- | --- | --- | --- | --- |
    | $m(p)$ | 5542272 | 10738800 | 34986864 | 141897000 | 212337600 |
    | $\pi(p)$ | 0.9248 | 0.9181 | 0.9489 | 0.9565 | 0.9590 |

2. An automorphism that fixes $g$ and $h$ fixes each element of the group that they generate. So an automorphism other than 1 moves each generating pair, and all orbits of $\operatorname{Aut}(G)$ on the generating pairs have $|\operatorname{Aut}(G)|$ elements. By @thm:pslq-aut-two with $f = 1$ this number is $p(p^2 - 1)$ for each prime $p$. The quotients for $p = 5, 7, 11, 13$ are $19, 57, 254, 495$.
3. By part 2 the number of classes is $2280/120 = 19$ for $A_5 \cong \mathrm{PSL}_2(5)$.
:::

::: solution exr:pslq-lean-card
```lean
import Mathlib.LinearAlgebra.Matrix.SpecialLinearGroup
import Mathlib.Data.ZMod.Basic

open Matrix

theorem card_sl23 :
    Fintype.card (SpecialLinearGroup (Fin 2) (ZMod 3)) = 24 := by
  decide +kernel
```

The type is a subtype of the type of the $3^4 = 81$ matrices, and Lean goes through them and evaluates the determinants. With `+kernel` the kernel of Lean does this computation directly. For larger fields the count of all matrices becomes slow, and the formula of @thm:pslq-orders is the better way.
:::
