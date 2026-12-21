---
title: Subalgebras and ideals
---

A Lie algebra has subalgebras, ideals and quotients, as a ring does. This section defines them, with the center and the derived algebra, and finds the first simple Lie algebra.

## Subalgebras, ideals and quotients

::: definition def:lalg-subalgebra (Lie subalgebra)
A **Lie subalgebra** of a Lie algebra $L$ is a subspace $K$ of $L$ with $[x, y] \in K$ for all $x, y \in K$.
:::

The algebras of Section 1.3 are Lie subalgebras of $\mathfrak{gl}_n$ or $\mathfrak{gl}_{2n}$, and every line $kx$ is one. For subspaces $I$ and $J$ of $L$, we write $[I, J]$ for the span of the brackets $[x, y]$ with $x \in I$ and $y \in J$.

::: definition def:lalg-ideal (Lie ideal)
A **Lie ideal** of a Lie algebra $L$ is a subspace $I$ of $L$ with $[x, y] \in I$ for all $x \in L$ and $y \in I$, that is, with $[L, I] \subseteq I$.
:::

We say ideal for short. Since $[y, x] = -[x, y]$, left and right ideals are the same. Every bracket in $\mathfrak{gl}_n$ has trace $0$, so $\mathfrak{sl}_n$ is an ideal of $\mathfrak{gl}_n$. Section 1.3 showed that $[\mathfrak{b}_n, \mathfrak{b}_n] \subseteq \mathfrak{n}_n$, so $\mathfrak{n}_n$ is an ideal of $\mathfrak{b}_n$. But $\mathfrak{b}_n$ is not an ideal of $\mathfrak{gl}_n$ for $n \ge 2$, since $[E_{21}, E_{11}] = E_{21}$.

Sums and intersections of ideals are ideals, and so is $[I, J]$ for ideals $I$ and $J$. For $x \in L$, $a \in I$ and $b \in J$, the form @eq:lalg-jacobi-leibniz of the Jacobi identity gives
$$ [x, [a, b]] = [[x, a], b] + [a, [x, b]] , $$
and both terms lie in $[I, J]$, since $[x, a] \in I$ and $[x, b] \in J$.

::: definition def:lalg-quotient (Quotient Lie algebra)
Let $I$ be an ideal of a Lie algebra $L$. The **quotient Lie algebra** $L/I$ is the quotient space of @def:quo-quotient-space with the bracket
$$ [x + I, y + I] = [x, y] + I . $$
:::

The bracket is well defined: for $x' = x + a$ and $y' = y + b$ with $a, b \in I$,
$$ [x', y'] = [x, y] + [x, b] + [a, y] + [a, b] , $$
and the last three terms lie in $I$. The rules of @def:lalg-lie-algebra hold in $L/I$ because they hold in $L$, and the quotient map keeps brackets. A subalgebra is not enough. For $K = kx$ in the algebra with $[x, y] = y$, the elements $0$ and $x$ have the same class, but $[0, y] = 0$ and $[x, y] = y$ do not.

## The center and the derived algebra

::: definition def:lalg-center (Center of a Lie algebra)
The **center of a Lie algebra** $L$ is $Z(L) = \{ z \in L : [z, x] = 0 \text{ for all } x \in L \}$.
:::

::: definition def:lalg-derived-algebra (Derived algebra)
The **derived algebra** of a Lie algebra $L$ is the subspace $[L, L]$, the span of all brackets $[x, y]$.
:::

Both are ideals, since $[x, z] = 0 \in Z(L)$ and every bracket lies in $[L, L]$. $L$ is abelian exactly when $Z(L) = L$, and exactly when $[L, L] = 0$. For an ideal $I$, the quotient $L/I$ is abelian exactly when $[L, L] \subseteq I$. So $[L, L]$ is the smallest ideal with an abelian quotient, as the commutator subgroup is for groups.

In the algebra with $[x, y] = y$, the derived algebra is $ky$. In $\mathfrak{sl}_2$ the brackets $2e$, $-2f$ and $h$ show that the derived algebra is $\mathfrak{sl}_2$ outside characteristic $2$.

::: proposition prop:lalg-derived-gl (The derived algebra and the center of gl_n)
For $n \ge 1$ and every field $k$, $[\mathfrak{gl}_n, \mathfrak{gl}_n] = \mathfrak{sl}_n$, and $Z(\mathfrak{gl}_n)$ is the line $kI$ of scalar matrices.
:::

::: proof
Every bracket has trace $0$, so $[\mathfrak{gl}_n, \mathfrak{gl}_n] \subseteq \mathfrak{sl}_n$. For the other inclusion, let $i \ne j$. By @eq:lalg-matrix-units, $[E_{ii}, E_{ij}] = E_{ij}$ and $[E_{ij}, E_{ji}] = E_{ii} - E_{jj}$. The units $E_{ij}$ with $i \ne j$ and the differences $E_{ii} - E_{i+1, i+1}$ are $n^2 - 1$ independent matrices of trace $0$, so they span $\mathfrak{sl}_n$.

Scalar matrices are central. Conversely, let $x$ commute with every $E_{ij}$. The product $x E_{ij}$ has the column $i$ of $x$ in column $j$ and zeros elsewhere. The product $E_{ij} x$ has the row $j$ of $x$ in row $i$ and zeros elsewhere. For $i \ne j$, compare the entries off the place $(i, j)$: column $i$ of $x$ is $0$ outside row $i$, and row $j$ of $x$ is $0$ outside column $j$. Compare the entries at $(i, j)$: $x_{ii} = x_{jj}$. So $x$ is diagonal with equal diagonal entries.
:::

When the characteristic of $k$ does not divide $n$, $\mathfrak{gl}_n = \mathfrak{sl}_n \oplus kI$ is a sum of ideals (@exr:lalg-gl-split).

## Simple Lie algebras

::: definition def:lalg-simple (Simple Lie algebra)
A Lie algebra $L$ is a **simple Lie algebra** if it is not abelian and its only ideals are $0$ and $L$.
:::

A simple algebra has $Z(L) = 0$ and $[L, L] = L$, since both are ideals and the other choice would make $L$ abelian. The condition "not abelian" leaves out the algebra of dimension $1$.

::: theorem thm:lalg-sl2-simple (sl_2 is simple)
If the characteristic of $k$ is not $2$, then $\mathfrak{sl}_2$ is a simple Lie algebra. In characteristic $2$, the line $kh$ is an ideal of $\mathfrak{sl}_2$.
:::

::: proof
Suppose the characteristic is not $2$. The algebra is not abelian, since $[e, f] = h \ne 0$. Let $I$ be a nonzero ideal, and let $x = ae + bh + cf$ be a nonzero element of $I$. By @eq:lalg-sl2-table, with $[e, h] = -2e$ and $[f, h] = 2f$,
$$ [e, x] = -2b e + c h, \qquad [e, [e, x]] = -2c e, \qquad [f, x] = -a h + 2b f, \qquad [f, [f, x]] = -2a f . $$
All four lie in $I$.

If $c \ne 0$, then $e \in I$, so $h = [e, f] \in I$ and $-2f = [h, f] \in I$. If $a \ne 0$, then $f \in I$, so $h \in I$ and $2e = [h, e] \in I$. If $a = c = 0$, then $h \in I$, so $2e$ and $-2f$ lie in $I$. In each case $I = \mathfrak{sl}_2$.

In characteristic $2$, the table @eq:lalg-sl2-table reads $[h, e] = 0$ and $[h, f] = 0$. So $h$ lies in the center, and the line $kh$ is an ideal.
:::

In characteristic $2$, $h = \operatorname{diag}(1, -1)$ is the identity matrix. Exercise @exr:lalg-sl2-simple gives a second proof by the eigenvectors of the map $y \mapsto [h, y]$, and shows that $\mathfrak{sl}_2$ in characteristic $2$ is a copy of the Heisenberg algebra.

## The ideals of two small algebras

::: example ex:lalg-ideals-b2-gl2 (The ideals of b_2 and gl_2)
In $\mathfrak{b}_2$ take the basis $a = E_{11}$, $n = E_{12}$, $d = E_{22}$, and put $z = a + d = I$. The brackets are $[a, n] = n$, $[d, n] = -n$ and $[a, d] = 0$. Let $I$ be an ideal, and $u = \alpha a + \beta n + \gamma d \in I$. Then $[a, u] = \beta n$ and $[n, u] = (\gamma - \alpha) n$ lie in $I$. So $n \in I$ unless $u \in kz$. Hence either $I \subseteq kz$, or $n \in I$, and then every subspace that contains $n$ is an ideal, since every bracket lies in $kn$. So the ideals of $\mathfrak{b}_2$ are $0$, $kz$, $kn$, every plane that contains $n$, and $\mathfrak{b}_2$.

Now let the characteristic of $k$ be other than $2$, and let $I$ be an ideal of $\mathfrak{gl}_2$. The intersection $I \cap \mathfrak{sl}_2$ is an ideal of $\mathfrak{sl}_2$, so by @thm:lalg-sl2-simple it is $0$ or $\mathfrak{sl}_2$. In the first case $I$ is $\mathfrak{sl}_2$ or $\mathfrak{gl}_2$. In the second, $[\mathfrak{gl}_2, I] \subseteq I \cap \mathfrak{sl}_2 = 0$, so $I \subseteq Z(\mathfrak{gl}_2) = kI$ by @prop:lalg-derived-gl. The ideals of $\mathfrak{gl}_2$ are $0$, $kI$, $\mathfrak{sl}_2$ and $\mathfrak{gl}_2$ (@fig:lalg-ideal-lattice).
:::

::: figure fig:lalg-ideal-lattice {fig=a9-lalg-ideal-lattice width=0.95}
The ideals of $\mathfrak{b}_2$ (left) and of $\mathfrak{gl}_2$ (right), ordered by inclusion from bottom to top. In $\mathfrak{b}_2$ the planes that contain $n = E_{12}$ form an infinite family, one for each line of $\mathfrak{b}_2 / kn$, and the plane $kn + kz$ is one of them. In $\mathfrak{gl}_2$ the four ideals form a square, outside characteristic $2$.
:::

::: check chk:lalg-ideals
1. Is $\mathfrak{so}_n$ an ideal of $\mathfrak{gl}_n$ for $n = 2$? Use $[E_{11}, E_{12} - E_{21}]$.
2. In the algebra with $[x, y] = y$, show that every $z$ with $[x, z] = 0$ is a multiple of $x$. Conclude that the center is $0$.
3. In $\mathfrak{b}_2$, is the plane spanned by $a$ and $n$ an ideal?
:::
