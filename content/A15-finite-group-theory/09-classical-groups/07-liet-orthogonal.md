---
title: Orthogonal groups
---

In Section 9.4 the numbers $6!$ and $8!$ appeared as orders of a symplectic and an orthogonal group. We begin with the explanation. It gives a good example of an orthogonal group, and we also need it in the proof of the general theorem on reflections.

## Even subsets

Let $n \ge 6$ be even, and let $I$ be a set of $n$ letters. The even subsets of $I$ are those with an even number of letters. With the sum $Y + Z = (Y \cup Z) \setminus (Y \cap Z)$ they form a space over $\mathbb{F}_2$ with $2^{n-1}$ elements. Let $E_n$ be its quotient by $\{\varnothing, I\}$. So an element of $E_n$ is an even subset, and a subset and its complement count as the same. The dimension of $E_n$ is $n - 2$. The rule
$$
B(Y, Z) = |Y \cap Z| \bmod 2
$$
does not change if we replace $Y$ by its complement, since $|Z|$ is even. It is bilinear, and $B(Y, Y) = 0$. If $B(Y, \{i, j\}) = 0$ for all pairs of letters, then $Y$ contains both or none of each two letters, so $Y$ is $\varnothing$ or $I$. Hence $B$ is a nondegenerate alternating form on $E_n$. The symmetric group $S_n$ acts on $E_n$ and keeps $B$. The action is faithful: a permutation that fixes the class of each pair of letters fixes each pair, because the complement has more than two letters. So it fixes each letter.

::: theorem thm:liet-sp42 (The symplectic group on six letters) {lean="none: not in Mathlib"}
$\mathrm{Sp}_4(2) \cong S_6$. The derived group of $\mathrm{Sp}_4(2)$ is isomorphic to $A_6$. It is simple and has order 360.
:::

::: proof
The space $E_6$ has dimension 4. So $S_6$ is isomorphic to a subgroup of $\mathrm{Sp}_4(2)$, and both groups have order 720. The derived group of $S_6$ is $A_6$, which is simple by @thm:alt-an-simple.
:::

The 15 nonzero elements of $E_6$ are the 15 pairs of letters. Let us send $\{1,2\}, \{2,3\}, \{4,5\}, \{5,6\}$ to $1000, 0100, 0010, 0001$. Then $B$ becomes the form @eq:liet-b, and disjoint pairs become points on a common line. This is the map that we promised in Section 9.1.

For eight letters there is more. Then $|Y|/2$ and $|I \setminus Y|/2 = 4 - |Y|/2$ have the same parity. So
$$
Q(Y) = \tfrac{1}{2}|Y| \bmod 2
$$ {#eq:liet-even-q}
is defined on $E_8$. From $|Y + Z| = |Y| + |Z| - 2|Y \cap Z|$ we see that it is a quadratic form with the polar form $B$.

::: example ex:liet-even-subsets (Sixty-four classes)
The 64 elements of $E_8$ are of three kinds: the zero element, the $\binom{8}{2} = 28$ pairs with their complements, and the $\frac{1}{2}\binom{8}{4} = 35$ divisions of the letters into two sets of four. The form $Q$ is 1 on the pairs and 0 on the others. So it has 36 zeros. As $36 = 2^5 + 2^2$, its type is $+$ by @eq:liet-zeros. The 28 pairs are the nonisotropic vectors, and the 35 divisions are the isotropic points, see @fig:liet-even-subsets.
:::

::: figure fig:liet-even-subsets {fig=a15-liet-even-subsets width=0.95}
The nonzero elements of $E_8$. Left: the 28 pairs of the eight letters as segments, with $Q = 1$. Right: the 35 divisions of the letters into two sets of four, with $Q = 0$. The full and the empty points show the two sets.
:::

::: theorem thm:liet-a8 (Eight letters) {lean="none: not in Mathlib"}
1. $\mathrm{O}_6^+(2) \cong S_8$. The transpositions of letters act on $E_8$ as the maps $Y \mapsto Y + B(a, Y)a$ with $Q(a) = 1$.
2. $\mathrm{SL}_4(2) \cong A_8$.
:::

::: proof
For 1, the group $S_8$ keeps $Q$ and acts faithfully on $E_8$. By the example $Q$ has type $+$, and $|\mathrm{O}_6^+(2)| = 40320 = |S_8|$. So the two groups are isomorphic. Let $a = \{i, j\}$. If $Y$ contains exactly one of the letters $i, j$, then $Y + a$ arises from $Y$ if we exchange $i$ and $j$. Otherwise $B(a, Y) = 0$, and the exchange does not change $Y$.

For 2, @thm:liet-klein below says that $\mathrm{SL}_4(2) = \mathrm{PSL}_4(2)$ is isomorphic to the derived group of $\mathrm{O}_6^+(2)$. By part 1 this is the derived group of $S_8$, which is $A_8$.
:::

## Reflections

Let $V$ be a space of dimension $n$ over $\mathbb{F}_q$ with a nondegenerate quadratic form $Q$, and suppose that $q$ is odd or $n$ is even. Then $V^\perp = 0$ by @lem:liet-hyperbolic. For $a \in V$ with $Q(a) \ne 0$ the *reflection* $s_a$ is the map
$$
s_a(v) = v - B(a, v)Q(a)^{-1}a .
$$ {#eq:liet-reflection}
It is an isometry, because $Q(v - \lambda a) = Q(v) - \lambda B(a, v) + \lambda^2Q(a)$, and for $\lambda = B(a, v)Q(a)^{-1}$ the last two terms cancel. We have $s_a(a) = -a$ and $s_a^2 = 1$. For odd $q$ this is a reflection in the usual sense, with the mirror $\{a\}^\perp$ and determinant $-1$. For even $q$ it is a symplectic transvection for $B$. The maps in @thm:liet-a8 are reflections.

If $v$ and $w$ have the same value $Q(v) = Q(w)$, then $B(w - v, v) = B(w, v) - 2Q(v) = -Q(w - v)$. So
$$
s_{w - v}(v) = w \qquad \text{if } Q(w - v) \ne 0 .
$$ {#eq:liet-reflection-move}
This one line carries the proof of the next theorem.

::: theorem thm:liet-reflections (Reflections generate) {lean="none: Mathlib has the theorem of Cartan and Dieudonné for real inner product spaces only"}
Let $q$ be odd or $n$ even. Then the orthogonal group of $V$ is generated by its reflections, except for $\mathrm{O}_4^+(2)$.
:::

::: proof
Let $R$ be the group that the reflections generate. A reflection of a subspace $W$ with $V = W \oplus W^\perp$ is also a reflection of $V$, and it is the identity on $W^\perp$.

*Odd $q$.* We use induction on $n$. Let $g$ be an isometry. Take $v$ with $Q(v) \ne 0$ and let $w = gv$. Then $Q(w - v) + Q(w + v) = 2Q(v) + 2Q(w) = 4Q(v) \ne 0$. If $Q(w - v) \ne 0$, then $s_{w-v}(v) = w$. If not, then $s_{w+v}(v) = -w$ by @eq:liet-reflection-move, and $s_ws_{w+v}(v) = w$. So there is an $h \in R$ with $h^{-1}gv = v$. For $n = 1$ this means $h^{-1}g = 1$. For $n > 1$ the map $h^{-1}g$ keeps $\{v\}^\perp$, and by induction it lies in $R$.

*Even $q$, $n = 2$.* For type $-$ let $V = \mathbb{F}_{q^2}$ with $Q = N$. By the proof of @thm:liet-orders the isometries are the maps $z \mapsto cz$ and $z \mapsto c\bar z$ with $N(c) = 1$. We have
$$
s_b(z) = z - \frac{\bar bz + b\bar z}{b\bar b}\,b = -\frac{b}{\bar b}\,\bar z .
$$
The elements $b/\bar b = b^{1-q}$ are all elements of norm 1, as in the proof of @thm:liet-su-simple. So the reflections are all maps $z \mapsto c\bar z$, and their products give the others. For type $+$ let $Q = xy$. The isometries permute the two lines with $xy = 0$. So they are the maps $(x, y) \mapsto (cx, c^{-1}y)$ and $(x, y) \mapsto (cy, c^{-1}x)$. For $a = (1, t)$ we get $s_a(x, y) = (-t^{-1}y, -tx)$. So the reflections are all maps of the second kind, and again their products give the others.

*Even $q$, $n \ge 4$: isotropic vectors.* We show that $R$ is transitive on the isotropic vectors. Let $v \ne w$ be isotropic. If $B(v, w) \ne 0$, then $Q(w - v) = -B(v, w) \ne 0$, and $s_{w-v}(v) = w$. If $B(v, w) = 0$, we find an isotropic $z$ with $B(v, z) \ne 0$ and $B(w, z) \ne 0$, and move $v$ to $z$ and $z$ to $w$. If $w$ is a multiple of $v$, let $(v, z)$ be a hyperbolic pair. Otherwise $\langle v, w \rangle$ is totally isotropic, and we take $z = f_1 + f_2$ from @lem:liet-hyperbolic with $e_1 = v$, $e_2 = w$.

*Even $q$, $n \ge 4$: hyperbolic pairs.* Let $(e, f)$ be a hyperbolic pair and $Y = \{e, f\}^\perp$. The vectors $f'$ such that $(e, f')$ is a hyperbolic pair are the
$$
f_y = f + y - Q(y)e \qquad \text{with } y \in Y, \qquad\text{and}\qquad Q(f_z - f_y) = -B(f_y, f_z) = Q(z - y) .
$$
If $Q(z - y) \ne 0$, then the reflection for $f_z - f_y$ moves $f_y$ to $f_z$. It fixes $e$, because $B(e, f_z - f_y) = 0$. So from $f = f_0$ we reach $f_y$ if $y$ is a sum of nonisotropic vectors of $Y$. Let $y \in Y$ be isotropic, and let $(y, y')$ be a hyperbolic pair in $Y$. If $q \ge 4$, choose $c \in \mathbb{F}_q$ other than $0$ and $1$. Then $y = (cy + y') + ((1 - c)y - y')$, and $Q$ has the values $c$ and $c - 1$ at the two vectors. If $q = 2$ and $\dim Y \ge 4$, there is a $w \in \{y, y'\}^\perp \cap Y$ with $Q(w) = 1$. Then $y = (y + w) + w$, and $Q(y + w) = Q(w) = 1$. If $q = 2$ and $\dim Y = 2$ with type $-$, there is no isotropic $y$. The only case that remains is $q = 2$ and $Y$ of dimension 2 with type $+$. Then $V$ belongs to $\mathrm{O}_4^+(2)$. In all other cases $R$ is transitive on the hyperbolic pairs.

*Even $q$, $n \ge 4$: induction.* Let $g$ be an isometry. After a correction by an element of $R$ it fixes $e$ and $f$, and it acts on $Y$ as an isometry. The space $Y$ has dimension $n - 2$ and the type of $V$. By induction this isometry is a product of reflections of $Y$. The induction fails only if $Y$ belongs to $\mathrm{O}_4^+(2)$. Then $V$ belongs to $\mathrm{O}_6^+(2)$. By @thm:liet-a8 this group is isomorphic to $S_8$, and the transpositions correspond to reflections. As the transpositions generate $S_8$, the theorem holds for $\mathrm{O}_6^+(2)$ too.
:::

The proof of @thm:liet-a8 uses this theorem nowhere, so there is no circle.

::: example ex:liet-o4plus (The exception $\mathrm{O}_4^+(2)$)
By @prop:liet-type the form $Q(z, w) = N(z) + N(w)$ on $\mathbb{F}_4^2$ has type $+$. As $N$ is 0 at 0 and 1 elsewhere, $Q(z, w) = 1$ if exactly one of $z$ and $w$ is 0. So there are only six nonisotropic vectors, three in each of the two planes. The reflections of one plane generate $\mathrm{O}_2^-(2) \cong S_3$, and they are the identity on the other plane. So $R \cong S_3 \times S_3$ has order 36. But $|\mathrm{O}_4^+(2)| = 72$. The map $(z, w) \mapsto (w, z)$ exchanges the two planes, and it is not in $R$.
:::

## The groups $\Omega$

For odd $q$ the group $\mathrm{SO}$ of the isometries with determinant 1 is not yet perfect. We define the right subgroup by the property that we want.

::: definition def:liet-omega (The groups Omega) {lean="none: not in Mathlib"}
Let $q$ be odd or $n$ even. $\Omega_n^\varepsilon(q)$ is the derived group of $\mathrm{O}_n^\varepsilon(q)$, and $\mathrm{P}\Omega_n^\varepsilon(q)$ is its quotient by the scalars that it contains. For odd $n$ we omit $\varepsilon$.
:::

Many books define $\Omega$ in another way, as the kernel of the spinor norm in $\mathrm{SO}_n^\varepsilon(q)$ for odd $q$, or of the Dickson invariant for even $q$. The Dickson invariant of $g$ is the rank of $g - 1$ modulo 2. For $n \ge 2$ this gives the same groups with one exception. In $\mathrm{O}_4^+(2)$ the kernel of the Dickson invariant has order 36, while the derived group has order 18. So for $\mathrm{O}_4^+(2)$ always look at the convention. For $n = 2$ the orthogonal group is dihedral (@exr:liet-dihedral), and $\Omega_2^\pm(q)$ is the group of the squares of its rotations.

We can bound the index. By @thm:liet-witt two reflections $s_a$ and $s_b$ are conjugate if $Q(a) = Q(b)$, and $s_{ca} = s_a$. So there are at most two classes of reflections for odd $q$ and only one for even $q$. By @thm:liet-reflections the quotient $\mathrm{O}_n^\varepsilon(q)/\Omega_n^\varepsilon(q)$ is generated by the images of the classes. Its order is at most 4 for odd $q$ and at most 2 for even $q$, again without $\mathrm{O}_4^+(2)$.

::: theorem thm:liet-omega-simple (Simple orthogonal groups) {lean="none: stated without proof, and not in Mathlib"}
Let $n \ge 5$, and let $q$ be odd if $n$ is odd. Then $\mathrm{P}\Omega_n^\varepsilon(q)$ is a nonabelian simple group, and
$$
|\mathrm{P}\Omega_{2m}^\varepsilon(q)| = \frac{q^{m(m-1)}(q^m - \varepsilon)}{\gcd(4, q^m - \varepsilon)}\prod_{i=1}^{m-1}(q^{2i} - 1), \qquad |\mathrm{P}\Omega_{2m+1}(q)| = \frac{q^{m^2}}{2}\prod_{i=1}^m(q^{2i} - 1) .
$$
:::

We do not prove this here. The books [@grove2002] and [@wilson2009] treat these groups in detail, and in [@steinberg2016] the theorem is a case of a general one. The proof with Iwasawa's lemma uses the isotropic points and, as the abelian group $A_x$, products of two reflections like $s_as_{a+x}$ with $x$ isotropic and orthogonal to $a$. For smaller $n$ we get groups that we know: $\Omega_3(q) \cong \mathrm{PSL}_2(q)$ (@exr:liet-so3) and $\Omega_4^-(q) \cong \mathrm{PSL}_2(q^2)$ (@exr:liet-omega4). The group $\mathrm{P}\Omega_4^+(q)$ is not simple. Dimension 6 with type $+$ gives nothing new either, and here is the proof.

## Two-dimensional subspaces of a space of dimension four

::: theorem thm:liet-klein (Dimension six and type plus) {lean="none: not in Mathlib"}
For each $q$ we have $\mathrm{P}\Omega_6^+(q) \cong \mathrm{PSL}_4(q)$. More precisely, $\Omega_6^+(q)$ is the image of $\mathrm{SL}_4(q)$ in its action on the second [[exterior-power]] of $\mathbb{F}_q^4$.
:::

::: proof
*Plan of the proof.* The exterior square of $\mathbb{F}_q^4$ has dimension 6 and carries a quadratic form of type $+$ that $\mathrm{SL}_4(q)$ keeps. So we get a homomorphism into $\mathrm{O}_6^+(q)$. We find its kernel, compute the index of its image $M$ from the orders, and show that $M$ is the derived group.

*Step 1: the form.* Let $e_1, \dots, e_4$ be the standard basis. By @thm:wedge-basis the $e_i \wedge e_j$ with $i < j$ are a basis of $\Lambda^2 = \Lambda^2(\mathbb{F}_q^4)$. For $\omega = \sum_{i<j} p_{ij}\,e_i \wedge e_j$ let
$$
Q(\omega) = p_{12}p_{34} - p_{13}p_{24} + p_{14}p_{23} .
$$
This is a nondegenerate form of type $+$: the pairs $(e_1 \wedge e_2, e_3 \wedge e_4)$, $(e_1 \wedge e_3, -e_2 \wedge e_4)$, $(e_1 \wedge e_4, e_2 \wedge e_3)$ are hyperbolic and pairwise orthogonal. Its polar form satisfies $\omega \wedge \eta = B(\omega, \eta)\,e_1 \wedge e_2 \wedge e_3 \wedge e_4$, as one sees on the basis vectors.

*Step 2: $\mathrm{SL}_4(q)$ keeps $Q$.* For $g \in \mathrm{SL}_4(q)$ let $\hat g = \Lambda^2g$, so $\hat g(v \wedge w) = gv \wedge gw$ (@prop:wedge-induced). Then $\hat g\omega \wedge \hat g\eta = \det(g)\,\omega \wedge \eta = \omega \wedge \eta$ by @thm:wedge-det-top. So $\hat g$ keeps $B$. Let $D(\omega) = Q(\hat g\omega) - Q(\omega)$. As $\hat g$ keeps $B$, we have $D(\omega + \eta) = D(\omega) + D(\eta)$, and $D(c\omega) = c^2D(\omega)$. The vectors $e_i \wedge e_j$ and $ge_i \wedge ge_j$ are decomposable, and $Q$ is 0 on them by the Plücker relation (@thm:wedge-decomposable). So $D = 0$ on the basis, and $D = 0$. This argument works for even $q$ too, where $B$ does not determine $Q$.

*Step 3: the kernel.* Suppose that $\hat g = \mu$ is a scalar. For independent $v, w$ we have $gv \wedge gw = \mu\,v \wedge w$, and by @prop:wedge-subspace $g$ maps the plane $\langle v, w \rangle$ to itself. Each point is the intersection of two planes. So $g$ fixes all points, and $g = \lambda$ is a scalar by @lem:pslq-points, with $\lambda^2 = \mu$. In particular $\hat g = 1$ if and only if $g = \pm 1$. So the image $M$ of $\mathrm{SL}_4(q)$ has the order $|\mathrm{SL}_4(q)|/\gcd(2, q - 1)$.

*Step 4: the index.* We have $|\mathrm{SL}_4(q)| = q^6(q^2 - 1)(q^3 - 1)(q^4 - 1)$ and $|\mathrm{O}_6^+(q)| = 2q^6(q^3 - 1)(q^2 - 1)(q^4 - 1)$. So $M$ has index 4 in $\mathrm{O}_6^+(q)$ for odd $q$, and index 2 for even $q$.

*Step 5: $M = \Omega_6^+(q)$.* Let $G = \mathrm{O}_6^+(q)$. The group $M$ is perfect, because $\mathrm{SL}_4(q)$ is perfect by @thm:pslq-perfect. So $M = M' \le G'$. For even $q$ the subgroup $M$ of index 2 is normal with an abelian quotient, and $G' \le M$. For odd $q$ let $S$ be the subgroup of the elements of $G$ with determinant 1. It has index 2 in $G$, since reflections have determinant $-1$. The determinant is 1 on the perfect group $M$, so $M \le S$ with index 2. Hence $M$ is normal in $S$ and $S' \le M = M' \le S'$. So $M = S'$. A derived group of a normal subgroup is normal, so $M$ is normal in $G$. The quotient $G/M$ has order 4 and is abelian. This gives $G' \le M$. In both cases $M = G'$.

*Step 6: scalars.* By Step 3 the scalars in $M$ are the images of the scalars in $\mathrm{SL}_4(q)$. So $M$ modulo its scalars is $\mathrm{PSL}_4(q)$.
:::

The isotropic points of $\Lambda^2$ are the points $\langle v \wedge w \rangle$. So they correspond to the planes of $\mathbb{F}_q^4$, which are the lines of the projective space of dimension 3. There are $(q^2 + 1)(q^2 + q + 1)$ of them, and 35 for $q = 2$. G7 studies this correspondence between lines and points over any field. So the 35 divisions of eight letters into two sets of four are also the 35 lines of the projective space of dimension 3 over $\mathbb{F}_2$. In Chapter 8 the groups $A_8$ and $\mathrm{PSL}_3(4)$ had the same order 20160 and were not isomorphic. Now we see that $A_8$ is $\mathrm{PSL}_4(2)$.

::: check chk:liet-orthogonal
1. Let $q$ be odd. What is the determinant of a product of $k$ reflections? Which determinant has an element of $\Omega_n^\varepsilon(q)$?
2. Which even subsets of eight letters are orthogonal to $\{1, 2, 3, 4\}$ in $E_8$? Count the classes with $Q = 0$ among them, without the zero class and the class itself.
3. Why does the proof of @thm:liet-reflections for odd $q$ not work for even $q$?
:::
