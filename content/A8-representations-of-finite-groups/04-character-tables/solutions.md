---
title: Solutions
---

## Check yourself

::: answer chk:ctab-opening
1. $\frac{1}{24}(1 \cdot 2 \cdot 3 + 6 \cdot 0 \cdot 1 + 3 \cdot 2 \cdot (-1) + 8 \cdot (-1) \cdot 0 + 6 \cdot 0 \cdot (-1)) = \frac{1}{24}(6 - 6) = 0$.
2. $\chi_2$ is $0$ at the two classes where $\operatorname{sgn}$ is $-1$, and $\operatorname{sgn}$ is $1$ elsewhere. So the product equals $\chi_2$ at each class.
3. The rows $1$, $\operatorname{sgn}$ and $\chi_2$, with the values $1, 1, 2$. The rows $\chi_3$ and $\chi_3'$ take the value $-1$ there.
:::

::: answer chk:ctab-columns
1. $1 + 1 + 0 + 1 + 1 = 4$. The centralizer contains $\langle (1\ 2\ 3\ 4) \rangle$, which has $4$ elements, so it is this cyclic group.
2. The first column gives $|G| = \sum_\chi \chi(1)^2$, and there are $r$ terms, each at least $1$. All degrees are $1$ exactly when $|G| = r$, that is, when each class has one element, that is, when $G$ is abelian.
3. Five squares that add up to $8$, with the trivial degree $1$ among them. The group is not abelian, since it would have $8$ classes otherwise. So not all degrees are $1$, and the only choice is $1, 1, 1, 1, 2$.
:::

::: answer chk:ctab-kernels
1. $\operatorname{sgn} \cdot \chi_2 = \chi_2$, so the kernel is $V_4$.
2. The rows whose kernels contain $V_4$: $1$, $\operatorname{sgn}$ and $\chi_2$. They give the table of $S_3$.
3. Let $\rho$ be faithful and irreducible. Each $g \in Z(G)$ acts as a scalar $c(g)$ by @cor:rgal-center-scalar, and $g \mapsto c(g)$ is a homomorphism $Z(G) \to \mathbb{C}^\times$. It is injective since $\rho$ is faithful. A finite subgroup of $\mathbb{C}^\times$ is cyclic, so $Z(G)$ is cyclic.
:::

::: answer chk:ctab-small
1. For $n = 8$ there are $8/2 + 3 = 7$ classes, the four linear characters, and $\psi_1, \psi_2, \psi_3$ of degree $2$. Indeed $4 + 3 \cdot 4 = 16$.
2. With $g = (u, v)$, $u$ of order $2$ and $v$ of order $3$, the characters $\lambda \times \mu$ of @prop:ctab-direct-product send $g$ to a sixth root of unity, and the six choices give the six sixth roots. So they are the characters $\chi_j$ for $\zeta = e^{2\pi i/6}$, in some order.
3. The $3$-cycles. The column of $(1\ 2\ 3)$ is $1, \omega, \omega^2, 0$, which is not real. The other columns are real, and the identity and the products of two transpositions are their own inverses.
:::

::: answer chk:ctab-a5
1. $\frac{1}{60}(9 + 15 + 0 + 12\varphi(1 - \varphi) + 12(1 - \varphi)\varphi)$. Since $\varphi(1 - \varphi) = \varphi - \varphi^2 = -1$, this is $\frac{1}{60}(24 - 24) = 0$.
2. $1 + \varphi^2 + (1 - \varphi)^2 + 1 + 0 = 1 + 3 + 1 = 5$. The centralizer is $\langle (1\ 2\ 3\ 4\ 5) \rangle$.
3. $A_4$ is the stabilizer of $5$. Its classes $1$, $(1\ 2\ 3)$, $(1\ 2)(3\ 4)$, $(1\ 3\ 2)$ lie in the classes of $A_5$ with the values $3, 0, -1, 0$. This is $\psi$.
:::

::: answer chk:ctab-class-algebra
1. The sum of $\chi(t)^2\overline{\chi(1)}/\chi(1)$ over the three rows is $1 + 1 + 0 = 2$, so $a_{tt1} = \frac{9}{6} \cdot 2 = 3$. Indeed $xy = 1$ with transpositions means $y = x$, and there are three choices.
2. A product of two transpositions is even, and $(1\ 2\ 3\ 4)$ is odd. The formula also gives $0$.
3. $A_4$ has $4$ classes, so $4 \cdot 12 = 48$ pairs.
:::

::: answer chk:ctab-dixon
1. Part 2 of the list in Section 4.7: $(M_iw^\chi)_j = w^\chi_iw^\chi_j$. So $M_iw^\chi = w^\chi_iw^\chi$.
2. The orders of the elements are $1, 2, 3, 5$, so $e = 30$. Then $31 \equiv 1 \pmod{30}$, $31$ is prime, and $31^2 = 961 > 240$.
3. $s = 1 + \frac{4}{6} + \frac{1}{3} + 0 + \frac{4}{6} = \frac{8}{3}$, so $\chi(1)^2 = 24 \cdot \frac{3}{8} = 9$ and $\chi(1) = 3$. The row is $3, 1, -1, 0, -1$, which is $\chi_3$.
:::

::: answer chk:ctab-limits
1. Two, the rows of degree $1$. So $|G : G'| = 2$, and $|G'| = 24$. In fact $G' = \mathrm{SL}_2(\mathbb{F}_3)$.
2. $1 \subset V_4 \subset A_4$, with factors of orders $4$ and $3$.
3. No. $D_4$ has $2$ elements of order $4$ and $Q_8$ has $6$, and the tables are equal.
:::

## Exercises

::: solution exr:ctab-klein
Let $C_2 \times C_2 = \{1, a, b, ab\}$. The characters of $C_2$ are $1$ and $\varepsilon$ with $\varepsilon(\text{generator}) = -1$, so the products give the following table.

| | $1$ | $a$ | $b$ | $ab$ |
|---|---|---|---|---|
| $1 \times 1$ | $1$ | $1$ | $1$ | $1$ |
| $\varepsilon \times 1$ | $1$ | $-1$ | $1$ | $-1$ |
| $1 \times \varepsilon$ | $1$ | $1$ | $-1$ | $-1$ |
| $\varepsilon \times \varepsilon$ | $1$ | $-1$ | $-1$ | $1$ |

Each class has one element. Two different rows agree in two places and differ in two, so their inner product is $\frac{1}{4}(1 + 1 - 1 - 1) = 0$, and each row has the norm $1$. The same holds for the columns, and each column has the square sum $4 = |C_G(g)|$. The kernels are $G$, $\{1, b\}$, $\{1, a\}$ and $\{1, ab\}$. Their intersections add $1$. So the normal subgroups are $1$, the three subgroups of order $2$ and $G$. These are all subgroups, as expected for an abelian group.
:::

::: solution exr:ctab-centralizers
For $D_5$, with $\varphi^2 = \varphi + 1$ and $(\varphi - 1)^2 = 2 - \varphi$: the column of $1$ gives $1 + 1 + 4 + 4 = 10$. The column of $r$ gives $1 + 1 + (2 - \varphi) + (\varphi + 1) = 5$, and so does the column of $r^2$. The column of $s$ gives $1 + 1 = 2$. The class sizes are $10/10, 10/5, 10/5, 10/2 = 1, 2, 2, 5$.

For $A_4$: the column of $1$ gives $1 + 1 + 1 + 9 = 12$. The columns of $(1\ 2\ 3)$ and $(1\ 3\ 2)$ give $1 + |\omega|^2 + |\omega^2|^2 + 0 = 3$. The column of $(1\ 2)(3\ 4)$ gives $1 + 1 + 1 + 1 = 4$. In the column order $1, (1\ 2\ 3), (1\ 2)(3\ 4), (1\ 3\ 2)$ of @fig:ctab-a4 the class sizes are $1, 4, 3, 4$.
:::

::: solution exr:ctab-s3-last-row
The degree is $\psi(1)$ with $\psi(1)^2 = 6 - 1 - 1$, so $\psi(1) = 2$. At a transposition $t$, $\psi(t) = -\frac{1}{2}(1 \cdot 1 + 1 \cdot (-1)) = 0$. At a $3$-cycle $c$, $\psi(c) = -\frac{1}{2}(1 + 1) = -1$. So the last row is $2, 0, -1$.
:::

::: solution exr:ctab-a4-kernels
The row $1$ has the kernel $A_4$. The rows $\chi_2$ and $\chi_3$ take the value $1$ at $1$ and at $(1\ 2)(3\ 4)$ only, since $\omega \ne 1$. So their kernel is $V_4$. The row $\psi = 3, 0, -1, 0$ takes the value $3$ at $1$ only, so it is faithful. The intersections give $A_4$, $V_4$ and $1$, and these are all the normal subgroups. The linear characters are $1, \chi_2, \chi_3$, so $A_4' = V_4$ with index $3$. The row $\psi$ has $|\psi(g)| = 3$ only at $g = 1$, so $Z(A_4) = 1$ by @prop:ctab-centre.
:::

::: solution exr:ctab-column-proof
1. $\langle \delta_C, \chi \rangle = \frac{1}{|G|}\sum_{x \in C}\overline{\chi(x)} = |C|\,\overline{\chi(h)}/|G|$.
2. The irreducible characters are an orthonormal basis of the class functions, so $\delta_C = \sum_\chi \langle \delta_C, \chi \rangle\chi$. At $g$ this gives
$$ \delta_C(g) = \frac{|C|}{|G|}\sum_\chi \overline{\chi(h)}\chi(g) . $$
So $\sum_\chi \chi(g)\overline{\chi(h)}$ is $|G|/|C| = |C_G(h)|$ if $g \in C$, and $0$ otherwise. If $g \in C$, then $|C_G(h)| = |C_G(g)|$.
:::

::: solution exr:ctab-kernel-proof
1. By part 4 of @prop:chor-basic, $|\chi(g)| = \chi(1)$ exactly when $\rho(g)$ is a scalar. The set of $g$ with $\rho(g)$ scalar is closed under products and inverses, and it is closed under conjugation, since $\rho(hgh^{-1}) = \rho(h)cI\rho(h)^{-1} = cI$. It contains $\ker\chi = \ker\rho$, where the scalar is $1$.
2. Write $\rho(g) = c(g)I$ for $g \in Z(\chi)$. Then $c: Z(\chi) \to \mathbb{C}^\times$ is a homomorphism with the kernel $\ker\chi$. So $Z(\chi)/\ker\chi$ is isomorphic to a finite subgroup of $\mathbb{C}^\times$, which is cyclic.
3. For $D_4$, $\psi = 2, -2, 0, 0, 0$, so $Z(\psi) = \{1, r^2\}$ and $\ker\psi = 1$. For $A_4$, $\psi = 3, 0, -1, 0$, so $Z(\psi) = \ker\psi = 1$.
:::

::: solution exr:ctab-direct-product-proof
As in the proof of @prop:ctab-direct-product, $\chi \times \psi$ is the character of $V \otimes W$, and the inner product splits into $\langle \chi, \chi' \rangle\langle \psi, \psi' \rangle$. So the $\chi \times \psi$ are orthonormal, hence irreducible and pairwise distinct. Their degrees satisfy
$$ \sum_{\chi, \psi}(\chi(1)\psi(1))^2 = \Big(\sum_\chi \chi(1)^2\Big)\Big(\sum_\psi \psi(1)^2\Big) = |G||H| . $$
By @cor:chor-sum-squares the squares of the degrees of all irreducible characters of $G \times H$ add up to $|G||H|$. Another irreducible character would add a positive square, so there is none.

For $C_2 \times S_3$ the degrees are $1, 1, 2$ twice, that is $1, 1, 1, 1, 2, 2$. For $S_3 \times S_3$ they are the products of $1, 1, 2$ with $1, 1, 2$: $1, 1, 1, 1, 2, 2, 2, 2, 4$, and $4 + 16 + 16 = 36$.
:::

::: solution exr:ctab-d5
1. With the sizes $1, 2, 2, 5$: $\langle \psi_1, \psi_1 \rangle = \frac{1}{10}(4 + 2(2 - \varphi) + 2(\varphi + 1)) = \frac{1}{10} \cdot 10 = 1$, and the same for $\psi_2$. Also $\langle \psi_1, \psi_2 \rangle = \frac{1}{10}(4 + 2(\varphi - 1)(-\varphi) + 2(-\varphi)(\varphi - 1)) = \frac{1}{10}(4 - 4(\varphi^2 - \varphi)) = 0$.
2. $\psi_1^2 = 4, 2 - \varphi, \varphi + 1, 0$. The sum $\chi_1 + \chi_2 + \psi_2$ is $1 + 1 + 2 = 4$ at $1$, $2 - \varphi$ at $r$, $1 + 1 + \varphi - 1 = \varphi + 1$ at $r^2$, and $1 - 1 + 0 = 0$ at $s$.
3. The kernels are $D_5$ for $\chi_1$, $\langle r \rangle$ for $\chi_2$, and $1$ for $\psi_1$ and $\psi_2$, since $\varphi - 1 \ne 2$ and $-\varphi \ne 2$. So the normal subgroups are $1$, $\langle r \rangle$ and $D_5$.
:::

::: solution exr:ctab-commuting-proof
1. For the action by conjugation, the fixed points of $g$ are $C_G(g)$, and the orbits are the classes. Burnside's lemma gives $k = \frac{1}{|G|}\sum_g |C_G(g)|$. The sum counts the pairs $(g, x)$ with $gx = xg$, so it is $k|G|$.
2. If $G/Z(G) = \langle xZ(G) \rangle$, then every element is $x^az$ with $z$ central, and two such elements commute. So $G$ would be abelian. Hence $G/Z(G)$ is not cyclic. The center gives $|Z(G)|$ classes of size $1$. Every other class has size at least $2$, so there are at most $(|G| - |Z(G)|)/2$ of them, and $k \le (|G| + |Z(G)|)/2$.
3. A group of order $1$, $2$ or $3$ is cyclic, so $|G/Z(G)| \ge 4$ and $|Z(G)| \le |G|/4$. The chance is $k|G|/|G|^2 = k/|G| \le \frac{1}{2}(1 + \frac{1}{4}) = \frac{5}{8}$. For $D_4$, $k = 5$ and $|G| = 8$.
:::

::: solution exr:ctab-s4-products
1. With $|C_t| = 6$, the factor is $36/24 = 3/2$. The sums $\sum_\chi \chi(t)^2\overline{\chi(g)}/\chi(1)$ over the five rows are: at $g = 1$, $1 + 1 + 0 + 1 + 1 = 4$; at $(1\ 2)(3\ 4)$, $1 + 1 + 0 - \frac{1}{3} - \frac{1}{3} = \frac{4}{3}$; at $(1\ 2\ 3)$, $1 + 1 + 0 + 0 + 0 = 2$; at $(1\ 2)$ and at $(1\ 2\ 3\ 4)$, $0$, since the terms cancel in pairs. So $z_tz_t = 6z_1 + 2z_{(1\,2)(3\,4)} + 3z_{(1\,2\,3)}$.
2. Of the $36$ products, $6$ are $x^2 = 1$. Two transpositions with one common point give a $3$-cycle, and there are $24$ such ordered pairs, $3$ for each of the $8$ $3$-cycles. Two disjoint ones give one of the $3$ products of two transpositions, with $6$ ordered pairs, $2$ for each. Indeed $6 + 24 + 6 = 36$.
3. The factor is $6 \cdot 8/24 = 2$, and the sum is $1 + (-1)(1)(-1) + 0 + 0 + 0 = 2$ over $\chi(t)\chi(c)\overline{\chi((1\,2\,3\,4))}/\chi(1)$. So there are $4$ pairs. With $x = (a\ b)$, $y = x(1\ 2\ 3\ 4)$ must be a $3$-cycle, which happens when $a, b$ are neighbors in the cycle: $x = (1\ 2), (2\ 3), (3\ 4), (1\ 4)$.
:::

::: solution exr:ctab-gl2f3-compute
The test file builds the group from `groups.Book()`, and `characters.ClassesOf` computes its classes. Order the classes as $1$; $8$ of order $3$; $12$ of order $2$; $6$ of order $8$; $6$ of order $4$; $6$ more of order $8$; $8$ of order $6$; and $-I$. `Table` returns these rows, here reordered to put the five lifts first, and `Check` passes.

| | $1$ | $3$ | $2$ | $8$ | $4$ | $8'$ | $6$ | $-I$ |
|---|---|---|---|---|---|---|---|---|
| size | $1$ | $8$ | $12$ | $6$ | $6$ | $6$ | $8$ | $1$ |
| | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| | $1$ | $1$ | $-1$ | $-1$ | $1$ | $-1$ | $1$ | $1$ |
| | $2$ | $-1$ | $0$ | $0$ | $2$ | $0$ | $-1$ | $2$ |
| | $3$ | $0$ | $1$ | $-1$ | $-1$ | $-1$ | $0$ | $3$ |
| | $3$ | $0$ | $-1$ | $1$ | $-1$ | $1$ | $0$ | $3$ |
| | $2$ | $-1$ | $0$ | $-i\sqrt{2}$ | $0$ | $i\sqrt{2}$ | $1$ | $-2$ |
| | $2$ | $-1$ | $0$ | $i\sqrt{2}$ | $0$ | $-i\sqrt{2}$ | $1$ | $-2$ |
| | $4$ | $1$ | $0$ | $0$ | $0$ | $0$ | $-1$ | $-4$ |

The first five rows take their degree at $-I$, so they are lifts from $S_4$. Under $\mathrm{GL}_2(\mathbb{F}_3) \to S_4$, the classes of orders $3$ and $6$ map to the $3$-cycles, and the $12$ elements of order $2$ map to the transpositions. The elements of order $4$ map to $(1\ 2)(3\ 4)$, and both classes of order $8$ map to the $4$-cycles. With this, the five rows are $1$, $\operatorname{sgn}$, $\chi_2$, $\chi_3$ and $\chi_3'$. The value $i\sqrt{2} = \zeta_8 + \zeta_8^3$ occurs in the two faithful rows of degree $2$, at the elements of order $8$. With $e = 24$ the program gives it as $\zeta_{24}^3 + \zeta_{24}^9$.
:::

::: solution exr:ctab-lean-commuting
```lean
import Mathlib

example (G : Type*) [Group G] [Finite G] :
    Nat.card {p : G × G // Commute p.1 p.2} = Nat.card (ConjClasses G) * Nat.card G :=
  card_comm_eq_card_conjClasses_mul_card G
```
The Mathlib lemma is the statement. Its proof is the one of @exr:ctab-commuting-proof: it counts the pairs as the sum of the centralizer orders, and applies Burnside's lemma to the action by conjugation, whose orbits are the classes.
:::

::: solution exr:ctab-normal-proof
1. By @prop:ctab-lift, $\operatorname{Irr}(G \mid N)$ is in bijection with $\operatorname{Irr}(G/N)$, with the same degrees. By @cor:chor-sum-squares for $G/N$, the squares add up to $|G/N|$.
2. Under the same bijection, $\theta_N$ is the lift of $\sum_{\psi}\psi(1)\psi$ over $\operatorname{Irr}(G/N)$. By @cor:chor-regular this is the regular character of $G/N$. It is $|G/N|$ at the coset $N$ and $0$ elsewhere. So $\theta_N(g)$ is $|G : N|$ for $g \in N$ and $0$ otherwise.
3. By part 2, $\ker\theta_N = \{g : \theta_N(g) = \theta_N(1)\} = N$. By part 2 of @prop:ctab-kernel, $\ker\theta_N$ is the intersection of the kernels of the $\chi \in \operatorname{Irr}(G \mid N)$.
:::

::: solution exr:ctab-class-constants-proof
1. Let $z_t$ be the class sum of $C_t$. The coefficient of $g$ in $z_1z_2\cdots z_m$ is $N(g)$. The product is central, so $N$ is constant on classes, and $z_1\cdots z_m = \sum_k N(g_k)z_k$. Apply the central character $\omega_\chi$:
$$ \prod_{t=1}^{m}\frac{|C_t|\chi(h_t)}{\chi(1)} = \sum_k N(g_k)\frac{|C_k|\chi(g_k)}{\chi(1)} . $$
Multiply by $\chi(1)\overline{\chi(g)}$ and sum over $\chi$. By @thm:ctab-column-orthogonality the right side becomes $N(g)|G|$. Dividing by $|G|$ gives the formula.
2. For $m = 1$, $N(g)$ is $1$ if $g \in C_1$ and $0$ otherwise. The formula says $N(g) = \frac{|C_1|}{|G|}\sum_\chi \chi(h_1)\overline{\chi(g)}$, which is column orthogonality.
3. Take $m = 3$, $g = 1$ and the classes of sizes $15$, $20$, $12$. The sum $\sum_\chi \chi(h_1)\chi(h_2)\chi(h_3)/\chi(1)$ is $1$ from the trivial row. For $\chi_3$ and $\chi_3'$ the factor $\chi(h_2) = 0$, for $\chi_4$ the factor $\chi(h_1) = 0$, and for $\chi_5$ the factor $\chi(h_3) = 0$. So there are $\frac{15 \cdot 20 \cdot 12}{60} \cdot 1 = 60$ triples.
:::

::: solution exr:ctab-sl2f3
1. $|\mathrm{GL}_2(\mathbb{F}_3)| = (9 - 1)(9 - 3) = 48$, and the determinant maps it onto $\mathbb{F}_3^\times$ of order $2$, so $|G| = 24$. If $A^2 = I$, then $A$ is diagonalizable with the eigenvalues $\pm 1$, since $x^2 - 1$ has two different roots. The determinant $1$ forces equal eigenvalues, so $A = \pm I$. The group acts on the four lines through $0$. The kernel is the scalars of determinant $1$, which is $\{\pm I\}$. So the image has order $12$. A subgroup $H$ of index $2$ in $S_4$ is normal and contains every square. Each $3$-cycle is the square of a $3$-cycle, and the $3$-cycles generate $A_4$. So $H = A_4$.
2. $ab = \begin{pmatrix} -1 & 1 \\ 1 & 1 \end{pmatrix}$, $a^{-1} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ and $b^2 = -I$, so $b^{-1} = -b$. Then $aba^{-1} = \begin{pmatrix} -1 & -1 \\ -1 & 1 \end{pmatrix} = -b$, and $aba^{-1}b^{-1} = (-b)(-b) = b^2 = -I$.
3. The four characters of $A_4$ lift to characters of degrees $1, 1, 1, 3$, with $-I$ in their kernels. Every linear character has $G'$ in its kernel, and $-I \in G'$ by part 2. So every linear character is one of these lifts. The other three characters have degrees at least $2$, and their squares add up to $24 - 12 = 12$. If one degree were $3$ or more, the other two squares would add up to at most $3$, but each of them is at least $4$. So the degrees are $2, 2, 2$.
:::

::: solution exr:ctab-three-classes
1. By @prop:act-class-size the classes have the sizes $1$, $|G|/c_2$ and $|G|/c_3$. They add up to $|G|$. Divide by $|G|$.
2. Let $n = |G|$ and $c_2 \le c_3$. The case $c_2 = 1$ is impossible, since then $1/n + 1/c_3 = 0$. If $c_2 \ge 4$, then $1/n \ge 1/2$, so $n \le 2 < c_2$, which is impossible. If $c_2 = 3$, then $1/n + 1/c_3 = 2/3$ with $c_3 \ge 3$, so $1/n \ge 1/3$, and $n = c_3 = 3$. If $c_2 = 2$, then $1/c_3 = 1/2 - 1/n$, so $c_3 = 2n/(n - 2)$. Then $n - 2$ divides $2n$ and so divides $4$, and $n = 3, 4, 6$. Here $n = 3$ gives $c_3 = 6 > n$. So the solutions are $(n; c_2, c_3) = (3; 3, 3), (4; 2, 4), (6; 2, 3)$.
3. A group of order $4$ is abelian and has $4$ classes, so $n = 4$ is out. A group of order $3$ is $C_3$. For $n = 6$ the class sizes are $1, 3, 2$, so $G$ is not abelian. An element $s$ of order $2$ exists by Cauchy's theorem. Its centralizer contains $\langle s \rangle$, so its order is even and it is $2$. So the class of $s$ has $3$ elements, and $\langle s \rangle$ is not normal. The action of $G$ on the $3$ cosets of $\langle s \rangle$ has a kernel inside $\langle s \rangle$ that is normal, so it is $1$. So $G$ embeds in $S_3$, and $G \cong S_3$.
:::

::: solution exr:ctab-burnside-method
1. In the basis $1, r^2, r, s, rs$ of the classes,
$$ M_r = \begin{pmatrix} 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 2 & 2 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 2 \\ 0 & 0 & 0 & 2 & 0 \end{pmatrix}, \qquad M_s = \begin{pmatrix} 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 2 \\ 2 & 2 & 0 & 0 & 0 \\ 0 & 0 & 2 & 0 & 0 \end{pmatrix} . $$
For example, the row of $r$ in $M_r$ says $z_rz_r = 2z_1 + 2z_{r^2}$, since $r^2 = (r^3)^2$ and $rr^3 = r^3r = 1$.
2. The vectors $w = (1, 1, 2\alpha, 2\beta, 2\alpha\beta)$ with $\alpha, \beta = \pm 1$ and $w = (1, -1, 0, 0, 0)$ satisfy $M_rw = w_3w$ and $M_sw = w_4w$, as a direct check shows. They are independent, so they form a basis of common eigenvectors, and $M_r$ has the eigenvalues $2\alpha$, which are $2, 2, -2, -2$, and $0$.
3. On the eigenspace of $M_r$ for $2$, $M_s$ has the eigenvalues $2\beta = \pm 2$, and the same holds for $-2$. So $M_r$ and $M_s$ together give five lines. The rule $\chi(g_k) = \chi(1)w_k/|C_k|$ with sizes $1, 1, 2, 2, 2$ gives the four rows $1, 1, \alpha, \beta, \alpha\beta$ with $\chi(1) = 1$. The last vector has $s = 1 + 1 = 2$, so $\chi(1)^2 = 4$, and the row is $2, -2, 0, 0, 0$.
4. On $w^\chi$ the matrix $M_c = \sum_i c_iM_i$ has the eigenvalue $\sum_i c_iw^\chi_i$. For $\chi \ne \chi'$ the vectors $w^\chi$ and $w^{\chi'}$ differ, so $c \mapsto \sum_i c_i(w^\chi_i - w^{\chi'}_i)$ is a nonzero linear form. Its kernel is a hyperplane. Finitely many hyperplanes do not cover $\mathbb{C}^r$, so some $c$ lies in none of them. Then the $r$ eigenvalues differ.
:::

::: solution exr:ctab-dixon-mod-p
1. The orders of the elements are $1, 2, 3$, so $e = 6$. The primes $p \equiv 1 \pmod 6$ start with $7$, and $49 > 48$.
2. The row $j$ of $M_a$ lists the coefficients of $z_az_j$. We get $z_az_1 = z_a$, $z_az_a = 4z_{a'}$, $z_az_b = 3z_a$ and $z_az_{a'} = 4z_1 + 4z_b$. For example, the $16$ products of two elements of $a$ are $4$ times each element of $a'$.
3. Modulo $7$ the eigenvalues are $4, 1, 2, 0$, with the eigenvectors $(1, 4, 3, 4)$, $(1, 1, 3, 2)$, $(1, 2, 3, 1)$ and $(1, 0, 6, 0)$. For example, $M_a(1, 1, 3, 2) = (1, 8, 3, 16) \equiv (1, 1, 3, 2)$.
4. With the sizes $1, 4, 3, 4$ and $k^*$ swapping $a$ and $a'$: the first three vectors give $s \equiv 5$ and $d^2 \equiv 12 \cdot 5^{-1} \equiv 1$, so $d = 1$. The last gives $s = 1 + 36/3 \equiv 6$ and $d^2 \equiv 2$, so $d = 3$, the root below $7/2$. The values $dw_k/|C_k|$ are $(1, 1, 1, 1)$, $(1, 2, 1, 4)$, $(1, 4, 1, 2)$ and $(3, 0, 6, 0)$. Since $z = 3$ has order $6$, $\theta(\omega) = z^2 = 2$, and these are the rows $1$, $\chi_2$, $\chi_3$ and $\psi$ modulo $7$.
5. For the row $(1, 2, 1, 4)$, the powers $g^l$ for $l = 0, \dots, 5$ lie in the classes $1, a, a', 1, a, a'$, with the values $1, 2, 4, 1, 2, 4$. Then $m_t = 6^{-1}\sum_l x_lz^{-tl}$ modulo $7$ gives $m_2 = 1$ and $m_t = 0$ for $t \ne 2$. So the value at $g$ is $\zeta_6^2 = \omega$.
:::
