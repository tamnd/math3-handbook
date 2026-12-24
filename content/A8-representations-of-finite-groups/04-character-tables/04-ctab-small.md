---
title: Tables of small groups
---

## Cyclic groups and direct products

Let $G = C_n = \langle g \rangle$ and $\zeta = e^{2\pi i/n}$. Each class has one element, and by @thm:rgal-abelian-degree-one all $n$ irreducible characters are linear. A linear character is fixed by its value at $g$, which is an $n$-th root of unity. So the characters are $\chi_j(g^k) = \zeta^{jk}$ for $j = 0, \dots, n - 1$, and the table is the matrix $(\zeta^{jk})_{j,k}$. Its weighted table $U = n^{-1/2}(\zeta^{jk})$ is the matrix of the discrete Fourier transform.

For a product of two groups, the table is a product of tables. For characters $\chi$ of $G$ and $\psi$ of $H$, let $\chi \times \psi$ be the function $(g, h) \mapsto \chi(g)\psi(h)$ on $G \times H$.

::: proposition prop:ctab-direct-product (Direct products) {lean="none: the proof needs that the products of the irreducible characters of two groups are all the irreducible characters of their direct product, which is left to a later pass"}
The irreducible characters of $G \times H$ are the $\chi \times \psi$ with $\chi \in \operatorname{Irr}(G)$ and $\psi \in \operatorname{Irr}(H)$, and these are pairwise distinct.
:::

::: proof
Let $\chi$ and $\psi$ belong to $\rho$ on $V$ and $\sigma$ on $W$. Then $(g, h) \mapsto \rho(g) \otimes \sigma(h)$ is a representation of $G \times H$ on $V \otimes W$, and $\operatorname{tr}(A \otimes B) = \operatorname{tr}A \operatorname{tr}B$. So $\chi \times \psi$ is a character. The sum over $G \times H$ splits into a product of sums, so
$$ \langle \chi \times \psi, \chi' \times \psi' \rangle_{G \times H} = \langle \chi, \chi' \rangle_G\,\langle \psi, \psi' \rangle_H . $$
Hence the $\chi \times \psi$ are orthonormal, so they are irreducible and pairwise distinct. Conjugation in $G \times H$ acts on each factor, so the classes of $G \times H$ are the products $C \times D$ of classes. Their number is the number of characters $\chi \times \psi$, and @thm:chor-basis shows that there are no others.
:::

So the table of $G \times H$ is the Kronecker product of the two tables. @exr:ctab-klein writes the table of $C_2 \times C_2$ in this way.

## Dihedral groups

Let $D_n = \langle r, s : r^n = s^2 = 1,\ srs^{-1} = r^{-1} \rangle$, of order $2n$. Since $sr^ks^{-1} = r^{-k}$ and $r(r^ks)r^{-1} = r^{k+2}s$, the classes are as follows.

- For $n$ odd: $\{1\}$, the pairs $\{r^k, r^{-k}\}$ for $1 \le k \le (n-1)/2$, and all $n$ reflections. These are $(n + 3)/2$ classes.
- For $n$ even: $\{1\}$, $\{r^{n/2}\}$, the pairs $\{r^k, r^{-k}\}$ for $1 \le k < n/2$, the reflections $r^{2k}s$, and the reflections $r^{2k+1}s$. These are $n/2 + 3$ classes.

The commutator $srs^{-1}r^{-1} = r^{-2}$ shows that $D_n' = \langle r^2 \rangle$. For $n$ odd this is $\langle r \rangle$ of index $2$, and the two linear characters send $s$ to $\pm 1$ and $r$ to $1$. For $n$ even it has the index $4$, and the four linear characters send $r$ and $s$ to $\pm 1$ independently.

For $1 \le j < n/2$, let $\rho_j(r) = \operatorname{diag}(\zeta^j, \zeta^{-j})$ and let $\rho_j(s)$ swap the two basis vectors. These matrices satisfy the relations, and the character is
$$ \psi_j(r^k) = 2\cos(2\pi jk/n), \qquad \psi_j(r^ks) = 0 . $$
Write $\psi_j(r^k) = \zeta^{jk} + \zeta^{-jk}$. Then $|\psi_j(r^k)|^2 = 2 + \zeta^{2jk} + \zeta^{-2jk}$, and the sum over $k$ of the last two terms is $0$ since $\zeta^{2j} \ne 1$. So $\langle \psi_j, \psi_j \rangle = 2n/2n = 1$, and $\psi_j$ is irreducible. The values $\psi_j(r) = 2\cos(2\pi j/n)$ differ for different $j$ in the range. The count is now complete: for $n$ odd, $2 + (n-1)/2$ characters, and for $n$ even, $4 + (n/2 - 1)$. Both equal the number of classes. As a check, the squares give $2 + 4(n-1)/2 = 2n$ and $4 + 4(n/2 - 1) = 2n$.

Let $\varphi = (1 + \sqrt{5})/2$ be the golden ratio, with $\varphi^2 = \varphi + 1$. Then $2\cos(2\pi/5) = \varphi - 1$ and $2\cos(4\pi/5) = -\varphi$. @fig:ctab-dihedral shows the tables of $D_5$ and $D_6$.

::: figure fig:ctab-dihedral {fig=a8-ctab-dihedral width=0.95}
Left: the table of $D_5$, with the classes $1$, $\{r, r^4\}$, $\{r^2, r^3\}$ and the five reflections. The two rows of degree $2$ take the values $\varphi - 1$ and $-\varphi$ at $r$ and $r^2$, in the two orders. Right: the table of $D_6$, with four linear rows and two rows of degree $2$.
:::

## Two groups of order 8

The groups $D_4$ and $Q_8$ are the two groups of order $8$ that are not abelian (@thm:cls-order-eight). Their tables are the same.

::: proposition prop:ctab-d4-q8 (D4 and Q8 share a table) {lean="none: the statement is a computation with a concrete character table, which is left to a later pass"}
The groups $D_4$ and $Q_8$ are not isomorphic. Under the matching $1 \leftrightarrow 1$, $r^2 \leftrightarrow -1$, $r \leftrightarrow i$, $s \leftrightarrow j$, $rs \leftrightarrow k$ of class representatives, their character tables are equal.
:::

::: proof
The group $D_4$ has five elements of order $2$, namely $r^2$ and the four reflections. The group $Q_8$ has one, namely $-1$. So they are not isomorphic.

Let $G$ be either group, and $z$ the element $r^2$ or $-1$. In both cases $Z(G) = \{1, z\}$, and the classes are $\{1\}$, $\{z\}$ and three classes $\{x, zx\}$. The quotient $G/Z(G)$ has order $4$, and the images of $r$ and $s$, or of $i$ and $j$, are two different elements of order $2$. The cyclic group $C_4$ has only one element of order $2$, so the quotient is $C_2 \times C_2$. It is abelian, so $G' \subseteq Z(G)$, and $G' \ne 1$ since $G$ is not abelian. Hence $G' = Z(G)$, and by @prop:ctab-derived $G$ has four linear characters. They are the lifts of the four characters of $C_2 \times C_2$, and they match under the matching of the classes.

The fifth character $\psi$ has $\psi(1)^2 = 8 - 4$, so $\psi(1) = 2$. By the formula of Section 4.2, $\psi(g) = -\frac{1}{2}\sum_\lambda \lambda(g)$ over the four linear $\lambda$. At $z$ each $\lambda$ is $1$, so $\psi(z) = -2$. At $g \notin Z(G)$ the sum is the sum of the four characters of $C_2 \times C_2$ at an element other than $1$, which is $0$ by column orthogonality. So $\psi$ takes the values $2, -2, 0, 0, 0$ for both groups.
:::

@fig:ctab-d4-q8 shows the shared table. The plane of the square gives $\psi$ for $D_4$. For $Q_8$, the matrices $i \mapsto \operatorname{diag}(i, -i)$ and $j \mapsto \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ give $\psi$, with $k \mapsto \begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix}$.

::: figure fig:ctab-d4-q8 {fig=a8-ctab-d4-q8 width=0.95}
Left: the square, with the quarter turn $r$ and a mirror $s$. Middle: one table with two lines of class names, for $D_4$ and for $Q_8$. Right: the units $i, j, k$ with $ij = k$, $jk = i$ and $ki = j$.
:::

## The group A4

By @prop:alt-class-split, since $C_{S_4}((1\ 2\ 3)) = \langle (1\ 2\ 3)\rangle \subseteq A_4$, the eight $3$-cycles of $A_4$ split into two classes of size $4$, those of $(1\ 2\ 3)$ and of $(1\ 3\ 2)$. With $\{1\}$ and the three products of two transpositions, $A_4$ has four classes. The Klein group $V_4$ is normal, and $A_4/V_4 \cong C_3$ is generated by the image of $(1\ 2\ 3)$. Let $\omega = e^{2\pi i/3}$. The three characters of $C_3$ lift to $\chi_1 = 1$, and to $\chi_2$ and $\chi_3$ with $\chi_2((1\ 2\ 3)) = \omega$ and $\chi_3((1\ 2\ 3)) = \omega^2$. Both are $1$ on $V_4$.

The last character $\psi$ has $\psi(1)^2 = 12 - 3 = 9$, so $\psi(1) = 3$. The formula of Section 4.2 gives $\psi(g) = -\frac{1}{3}(1 + \chi_2(g) + \chi_3(g))$. At $(1\ 2\ 3)$ this is $-\frac{1}{3}(1 + \omega + \omega^2) = 0$, and at $(1\ 2)(3\ 4)$ it is $-1$. So $\psi = 3, 0, -1, 0$. It is the character $\pi - 1$ of $S_4$ restricted to $A_4$, and the rotations of a regular tetrahedron give it on $\mathbb{R}^3$. @fig:ctab-a4 shows the table.

::: figure fig:ctab-a4 {fig=a8-ctab-a4 width=0.95}
Left: the cube roots of unity $1, \omega, \omega^2$ on the unit circle. Right: the table of $A_4$. The two linear rows other than $1$ take the values $\omega$ and $\omega^2$ on the two classes of $3$-cycles, and the row of degree $3$ is $3, 0, -1, 0$.
:::

::: check chk:ctab-small
1. How many classes and how many characters of degree $2$ does $D_8$ have?
2. Show that $C_6 \cong C_2 \times C_3$ gives the same table as the formula $\zeta^{jk}$, up to the order of rows and columns.
3. Which elements of $A_4$ are not conjugate to their inverses?
:::
