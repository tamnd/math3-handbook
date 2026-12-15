---
title: Solutions
---

## Check yourself

::: answer chk:cos-subgroups
1. No. It holds $s$ and $rs$, but not their product $s \cdot rs = srs = r^{-1} = r^3$.
2. $\{0, 3, 6, 9\}$ is a subgroup: it is finite and closed under addition modulo 12, so @prop:cos-finite-subgroup applies. $\{0, 3, 6\}$ is not, since $3 + 6 = 9$ is missing.
3. Yes. The product of the matrices with upper entries $a$ and $b$ is the matrix with upper entry $a + b$, the identity has $a = 0$, and the inverse of the matrix with entry $a$ has entry $-a$.
:::

::: answer chk:cos-cyclic
1. $\langle 6 \rangle = \{0, 6, 12, 3, 9\}$ and $\langle 9 \rangle = \{0, 9, 3, 12, 6\}$. They are the same subgroup of order 5, since $\gcd(6, 15) = \gcd(9, 15) = 3$.
2. $1$, $3$, $5$ and $7$, the residues prime to 8 (@cor:cos-generators).
3. Yes. The powers of $2$ modulo 9 are $2, 4, 8, 7, 5, 1$, so $2$ has order 6 and generates $U(9)$.
:::

::: answer chk:cos-cayley-graphs
1. The arrows for $2$ form the two triangles $0 \to 2 \to 4 \to 0$ and $1 \to 3 \to 5 \to 1$. The lines for $3$ join $0$ to $3$, $2$ to $5$ and $4$ to $1$. The graph is a prism, and it is connected, since $\{2, 3\}$ generates $\mathbb{Z}/6$: $3 - 2 = 1$.
2. The walk passes $r$, $r^2$, $r^2 s$ and ends at $r^2 s r = r^2 r^{-1} s = rs$.
3. $ij = k$, $ji = -k$ and $(ij)^2 = k^2 = -1$.
:::

::: answer chk:cos-cosets
1. The cosets are $\{a, a + 6\}$ for $a = 0, 1, \dots, 5$. There are 6 of them, so the index is 6.
2. $r\langle s \rangle = \{r, rs\}$ and $\langle s \rangle r = \{r, sr\} = \{r, r^3 s\}$. They differ.
3. No. A coset that holds $1$ is $1 + \langle 3 \rangle = \{1, 4\}$.
:::

::: answer chk:cos-lagrange
1. No element of order 8, since 8 does not divide 20. A subgroup of order 10 is allowed by Lagrange's theorem, and $\mathbb{Z}/20$ has one, $\langle 2 \rangle$.
2. $\varphi(15) = 8$, so $7^8 \equiv 1$ and $7^{100} = (7^8)^{12} \cdot 7^4 \equiv 7^4$. Since $7^2 = 49 \equiv 4$ and $4^2 = 16 \equiv 1$, the answer is $1$.
3. The order divides 35, so it is 1, 5, 7 or 35. The conditions rule out 1, 5 and 7, so $g$ has order 35 and the group is cyclic.
:::

::: answer chk:cos-converse
1. The identity and the turns by 120 and 240 degrees about the axis through the vertex 4 and the centre of the opposite face. They give $e$, $(1\ 2\ 3)$ and $(1\ 3\ 2)$, up to the direction of the turn.
2. Yes: $\{e\}$, $\langle s \rangle$, $\langle r \rangle$ and $D_4$ have the orders 1, 2, 4 and 8.
3. $6$, $5$ and $30$, and $30 = 6 \cdot 5$ as the tower law says.
:::

::: answer chk:cos-lattice
1. The subgroups of $\mathbb{Z}/8$ form a chain $\{0\} < \langle 4 \rangle < \langle 2 \rangle < \mathbb{Z}/8$. The lattice of $V_4$ has $\{e\}$ at the bottom, the three subgroups $\{e, a\}$, $\{e, b\}$, $\{e, c\}$ in the middle and $V_4$ at the top.
2. $s \cdot r^2 s = s r^2 s = r^{-2} = r^2$, so the join of $\langle s \rangle$ and $\langle r^2 s \rangle$ is $\{e, r^2, s, r^2 s\}$. Since $s \cdot rs = r^3$, the join of $\langle s \rangle$ and $\langle rs \rangle$ holds $r^3$ and $s$, so it is all of $D_4$.
3. $|H| = 3$, $|K| = 2$ and $H \cap K = \{0\}$, so $|H + K| = 6$. Indeed $H + K = \{0, 4, 8, 6, 10, 2\} = \langle 2 \rangle$.
:::

::: answer chk:cos-subspaces
1. There are five: $\{0\}$, the three lines spanned by $(1, 0)$, $(0, 1)$ and $(1, 1)$, and the whole group. All of them are subspaces, as for every subgroup over $\mathbb{Z}/p$.
2. It has $3^2 = 9$ elements and $27/9 = 3$ cosets.
3. $\mathbb{Q}$ is a subgroup of $(\mathbb{R}, +)$. It is not a subspace over $\mathbb{R}$, since $\sqrt 2 \cdot 1$ is not rational.
:::

## Exercises

::: solution exr:cos-subgroups-z8
By @thm:cos-cyclic-subgroups there is one subgroup for each divisor. In $\mathbb{Z}/8$: $\{0\}$, $\langle 4 \rangle = \{0, 4\}$, $\langle 2 \rangle = \{0, 2, 4, 6\}$ and $\langle 1 \rangle$, a chain of four. In $\mathbb{Z}/10$: $\{0\}$, $\langle 5 \rangle = \{0, 5\}$, $\langle 2 \rangle = \{0, 2, 4, 6, 8\}$ and $\langle 1 \rangle$. Its lattice is a diamond: $\langle 5 \rangle$ and $\langle 2 \rangle$ sit side by side between $\{0\}$ and $\mathbb{Z}/10$, like the divisors 2 and 5 between 1 and 10.
:::

::: solution exr:cos-cosets-4z
1. $4\mathbb{Z}$, $1 + 4\mathbb{Z}$, $2 + 4\mathbb{Z}$ and $3 + 4\mathbb{Z}$, the residue classes modulo 4. The index is 4.
2. $\{0, 4, 8\}$, $\{1, 5, 9\}$, $\{2, 6, 10\}$ and $\{3, 7, 11\}$. Each has 3 elements, like $\langle 4 \rangle$.
:::

::: solution exr:cos-orders-u12
$1$ has order 1. Since $5^2 = 25$, $7^2 = 49$ and $11^2 = 121$ are $1$ modulo 12, the other three have order 2. No element has order 4, so $U(12)$ is not cyclic. The products are $5 \cdot 7 = 35 \equiv 11$, $5 \cdot 11 = 55 \equiv 7$ and $7 \cdot 11 = 77 \equiv 5$. So the product of any two of $5$, $7$, $11$ is the third, which is the table of $V_4$ (@def:grp-klein-four) with $a = 5$, $b = 7$, $c = 11$.
:::

::: solution exr:cos-which-subgroups
1. Yes, it is $\langle 4 \rangle$.
2. Yes. The set is finite, and the product of any two of its elements is in it: $(1\ 2)(3\ 4)$ is the product of $(1\ 2)$ and $(3\ 4)$, and a product of $(1\ 2)(3\ 4)$ with $(1\ 2)$ gives $(3\ 4)$. So @prop:cos-finite-subgroup applies.
3. No. $(1\ 2)(1\ 3) = (1\ 3\ 2)$ is not in the set.
4. Yes. A product of two such matrices is diagonal with positive entries, and the inverse of $\mathrm{diag}(a, b)$ is $\mathrm{diag}(1/a, 1/b)$.
5. No. $2 \cdot 2 = 4$ has modulus 4, and $1$ is missing.
:::

::: solution exr:cos-cyclic-order
1. $\langle 8 \rangle = \{0, 8, 4\}$ has order $12/\gcd(12, 8) = 3$.
2. The order of $(1\ 2\ 3)(4\ 5)$ is the lcm of 3 and 2, which is 6.
3. The powers of 3 modulo 7 are $3, 2, 6, 4, 5, 1$, so $\langle 3 \rangle = U(7)$ has order 6, and $U(7)$ is cyclic.
4. $r$ has order 6, so $r^2$ has order $6/\gcd(6, 2) = 3$ by @prop:grp-order-of-power: $\langle r^2 \rangle = \{e, r^2, r^4\}$.
:::

::: solution exr:cos-subgroups-z24
The divisors of 24 are 1, 2, 3, 4, 6, 8, 12 and 24. The subgroup of order $d$ is $\langle 24/d \rangle$:

| Order | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Generator | $0$ | $12$ | $8$ | $6$ | $4$ | $3$ | $2$ | $1$ |

For divisors $a$ and $b$ of 24, $\langle b \rangle \subseteq \langle a \rangle$ exactly when $a \mid b$. So $\langle 8 \rangle$ lies in $\langle 1 \rangle$, $\langle 2 \rangle$, $\langle 4 \rangle$ and $\langle 8 \rangle$. The subgroups inside $\langle 4 \rangle$ are $\langle 4 \rangle$, $\langle 8 \rangle$, $\langle 12 \rangle$ and $\{0\}$.
:::

::: solution exr:cos-union
If $H \subseteq K$, then $H \cup K = K$ is a subgroup, and in the same way when $K \subseteq H$. Suppose neither holds, and take $h \in H \setminus K$ and $k \in K \setminus H$. If $hk \in H$, then $k = h^{-1}(hk) \in H$, which is false. If $hk \in K$, then $h = (hk)k^{-1} \in K$, which is false. So $hk \notin H \cup K$, and $H \cup K$ is not closed under products.
:::

::: solution exr:cos-cayley-z2-z4
1. The arrows for $(0, 1)$ form two squares, $(0, 0) \to (0, 1) \to (0, 2) \to (0, 3) \to (0, 0)$ and the same with first coordinate 1. The lines for $(1, 0)$ join $(0, b)$ to $(1, b)$. The graph is a square prism, drawn like a cube.
2. $(0, 0)$ has order 1. $(1, 0)$, $(0, 2)$ and $(1, 2)$ have order 2. The four elements $(a, b)$ with $b$ odd have order 4. No element has order 8, so $G$ is not cyclic. $G$ is abelian and $D_4$ is not, so $G \not\cong D_4$. The counts of elements of order 2 differ as well: 3 here and 5 in $D_4$.
:::

::: solution exr:cos-product-formula-s3
1. $H \cap K = \{e\}$, so $|HK| = 2 \cdot 3/1 = 6$ and $HK = S_3$. The products are $e$, $(1\ 2\ 3)$, $(1\ 3\ 2)$, $(1\ 2)$, $(1\ 2)(1\ 2\ 3) = (2\ 3)$ and $(1\ 2)(1\ 3\ 2) = (1\ 3)$.
2. $HK = \{e, rs, s, s \cdot rs\} = \{e, s, rs, r^3\}$, since $srs = r^{-1}$. $KH = \{e, s, rs, rs \cdot s\} = \{e, s, rs, r\}$. They differ. Neither is a subgroup: $r^3 \cdot r^3 = r^2$ is not in $HK$, and $r \cdot r = r^2$ is not in $KH$. Both have $2 \cdot 2/1 = 4$ elements, as the product formula says.
:::

::: solution exr:cos-cosets-d4-right
$Hg = \{g, sg\}$. With $sr^k = r^{-k} s$ the right cosets are $H = \{e, s\}$, $Hr = \{r, r^3 s\}$, $Hr^2 = \{r^2, r^2 s\}$ and $Hr^3 = \{r^3, rs\}$. The left cosets are $\{e, s\}$, $\{r, rs\}$, $\{r^2, r^2 s\}$ and $\{r^3, r^3 s\}$. So $H$ and $Hr^2 = r^2 H$ are both left and right cosets, and the other two right cosets are not left cosets.
:::

::: solution exr:cos-subgroups-s4
Build the table with `cayley.Closure` from the generators, as in the test file of the package, and call `subgroups.All`. The counts of the subgroups by order are:

| Order | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Subgroups | 1 | 9 | 4 | 7 | 4 | 3 | 1 | 1 |

1. There are 30. The 9 of order 2 are generated by the 6 transpositions and the 3 products of two disjoint transpositions. The 4 of order 3 are generated by the 3-cycles, two to a subgroup.
2. Every divisor of 24 occurs. The 4 subgroups of order 6 fix one of the four points. The 3 of order 8 are copies of $D_4$, one for each way to place 1, 2, 3, 4 at the corners of a square. The one of order 12 is $A_4$.
3. Three of the seven are cyclic, generated by the six 4-cycles, two to a subgroup. The other four are not cyclic: the one in the question, and the three of the form $\{e, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$.
:::

::: solution exr:cos-finite-order-test
1. Let $h \in H$ have order $n$. Then $e = h^n \in H$, and $h^{-1} = h^{n-1} \in H$, where $h^0 = e$. So $H$ contains $e$ and inverses, and it is a subgroup by @prop:cos-subgroup-test.
2. $H = \{1, 2, 3, \dots\}$ is closed under addition but is not a subgroup. Every element of it has infinite order.
:::

::: solution exr:cos-finitely-many-subgroups
Suppose first that $g$ has infinite order. The subgroups $\langle g^k \rangle$ for $k = 1, 2, 3, \dots$ are distinct. Indeed, if $0 < k < m$ and $g^k \in \langle g^m \rangle$, then $g^k = g^{mj}$ for some integer $j$, and $k - mj \neq 0$, since $m$ does not divide $k$. That would give $g$ finite order. So the group has infinitely many subgroups. Suppose next that every element has finite order. Then $G$ is the union of the finite sets $\langle g \rangle$. If there are only finitely many of them, $G$ is finite. In both cases a group with finitely many subgroups is finite.
:::

::: solution exr:cos-a4-second-proof
1. $A_4$ holds $e$, the three elements $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$, $(1\ 4)(2\ 3)$ of order 2, and the eight 3-cycles of order 3. No element has order 6.
2. By @exr:grp-cayley-1854, $H \cong \mathbb{Z}/6$ or $H \cong S_3$. The first needs an element of order 6, so $H \cong S_3$, which has three elements of order 2.
3. The only elements of order 2 in $A_4$ are the three products of two transpositions, so all three lie in $H$. With $e$ they form a subgroup $V$ of order 4: the product of any two of them is the third. Then $V \le H$, and Lagrange's theorem gives $4 \mid 6$, which is false.
:::

::: solution exr:cos-even-order
Pair each $g$ with $g^{-1}$. The pairs $\{g, g^{-1}\}$ with $g \ne g^{-1}$ have two elements each, so the number of elements with $g = g^{-1}$ has the same parity as $|G|$, which is even. These elements are $e$ and the elements of order 2. Since $e$ is one of them, there is at least one more, and it has order 2.
:::

::: solution exr:cos-wilson
1. If $x^2 \equiv 1 \pmod p$, then $p \mid (x - 1)(x + 1)$. Since $p$ is prime, it divides $x - 1$ or $x + 1$ (@thm:euclid-lemma), so $x \equiv 1$ or $x \equiv -1 \equiv p - 1$.
2. $(p - 1)!$ is the product of all elements of $U(p)$. Each element other than $1$ and $p - 1$ pairs with its inverse, a different element, and each pair has product $1$. So $(p - 1)! \equiv 1 \cdot (p - 1) \equiv -1 \pmod p$. For $p = 2$ both sides are $1$.
:::

::: solution exr:cos-q8-cosets
1. The subgroups are $\{1\}$, $\{1, -1\}$, $\langle i \rangle$, $\langle j \rangle$, $\langle k \rangle$ and $Q_8$ (@fig:cos-q8-lattice). For $\{1\}$ and $Q_8$ the claim is clear. The element $-1$ commutes with every element, so $g\{1, -1\} = \{g, -g\} = \{1, -1\}g$. The other three subgroups have index 2. For such an $H$ and $g \in H$, $gH = H = Hg$. For $g \notin H$, the two left cosets are $H$ and $gH$, so $gH$ is the complement of $H$, and in the same way $Hg$ is the complement of $H$.
2. For $\langle s \rangle$ in $D_4$, $r\langle s \rangle = \{r, rs\}$ but $\langle s \rangle r = \{r, r^3 s\}$.
:::

::: solution exr:cos-finite-field-cyclic
1. Let $g$ have order $d$. The $d$ elements of $\langle g \rangle$ satisfy $x^d = 1$. The polynomial $x^d - 1$ has at most $d$ roots, so its roots are exactly the elements of $\langle g \rangle$. Every element of order $d$ is a root, so it lies in $\langle g \rangle$. A cyclic group of order $d$ has $\varphi(d)$ elements of order $d$ (@cor:cos-generators). So $\psi(d)$ is $0$ or $\varphi(d)$.
2. By Lagrange's theorem each element has an order $d$ that divides $n$. So the sum of $\psi(d)$ over the divisors $d$ of $n$ is $n$. By @prop:cos-phi-sum, the sum of $\varphi(d)$ is also $n$. Since $\psi(d) \le \varphi(d)$ for each $d$, equality holds for each $d$. In particular $\psi(n) = \varphi(n) \geq 1$, so $G$ has an element of order $n$.
3. The powers of 2 modulo 11 are $2, 4, 8, 5, 10, 9, 7, 3, 6, 1$, and modulo 13 they are $2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7, 1$. So $2$ generates both groups.
:::

::: solution exr:cos-lagrange-original
Write $\sigma f$ for the function $f(x_{\sigma(1)}, \dots, x_{\sigma(n)})$. Putting $x_{\sigma(i)}$ for $x_i$ and then $x_{\tau(j)}$ for $x_j$ puts $x_{\tau(\sigma(i))}$ for $x_i$, so $\tau(\sigma f) = (\tau\sigma) f$.

1. $e f = f$. If $\sigma f = f$ and $\tau f = f$, then $(\tau\sigma) f = \tau(\sigma f) = \tau f = f$, and $\sigma^{-1} f = \sigma^{-1}(\sigma f) = e f = f$.
2. $\sigma f = \tau f$ holds exactly when $(\tau^{-1}\sigma) f = f$, that is, when $\tau^{-1}\sigma \in H$, or $\sigma H = \tau H$. So the distinct functions match the left cosets of $H$, and there are $[S_n : H] = n!/|H|$ of them.
3. The functions are $x_1 x_2 + x_3 x_4$, $x_1 x_3 + x_2 x_4$ and $x_1 x_4 + x_2 x_3$, one for each way to split $\{1, 2, 3, 4\}$ into two pairs. $H$ holds the permutations that keep the split $\{1, 2\}$, $\{3, 4\}$: $e$, $(1\ 2)$, $(3\ 4)$, $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$, $(1\ 4)(2\ 3)$, $(1\ 3\ 2\ 4)$ and $(1\ 4\ 2\ 3)$. Then $24/8 = 3$.
:::
