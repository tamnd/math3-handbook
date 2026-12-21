---
title: Subalgebras and ideals
---

A ring has subrings, ideals and quotient rings, and a Lie algebra has the same three things. Since the bracket is anticommutative, left and right ideals are the same. This section defines them, with the center and the derived algebra, and finds the first simple Lie algebra.

## Subalgebras, ideals and quotients

::: definition def:lalg-subalgebra (Lie subalgebra)
A **Lie subalgebra** of a Lie algebra $L$ is a subspace $K$ of $L$ with $[x, y] \in K$ for all $x, y \in K$.
:::

A Lie subalgebra is a Lie algebra with the bracket of $L$. The algebras $\mathfrak{sl}_n$, $\mathfrak{so}_n$, $\mathfrak{sp}_{2n}$, $\mathfrak{b}_n$ and $\mathfrak{n}_n$ of Section 1.3 are Lie subalgebras of $\mathfrak{gl}_n$ or $\mathfrak{gl}_{2n}$. Every line $kx$ is a Lie subalgebra, since $[ax, bx] = 0$.

For subspaces $I$ and $J$ of $L$, we write $[I, J]$ for the span of the brackets $[x, y]$ with $x \in I$ and $y \in J$. It is the span of the brackets, not the set of them, since a sum of two brackets need not be a bracket.

::: definition def:lalg-ideal (Lie ideal)
A **Lie ideal** of a Lie algebra $L$ is a subspace $I$ of $L$ with $[x, y] \in I$ for all $x \in L$ and $y \in I$, that is, with $[L, I] \subseteq I$.
:::

We say ideal for short when the context is a Lie algebra. Since $[y, x] = -[x, y]$, the condition $[L, I] \subseteq I$ is the same as $[I, L] \subseteq I$. Every ideal is a Lie subalgebra. The subspaces $0$ and $L$ are ideals of every $L$.

The trace gives the first example. Every bracket in $\mathfrak{gl}_n$ has trace $0$, so $[\mathfrak{gl}_n, \mathfrak{sl}_n] \subseteq \mathfrak{sl}_n$, and $\mathfrak{sl}_n$ is an ideal of $\mathfrak{gl}_n$. Section 1.3 showed that $[\mathfrak{b}_n, \mathfrak{b}_n] \subseteq \mathfrak{n}_n$, so $\mathfrak{n}_n$ is an ideal of $\mathfrak{b}_n$. But $\mathfrak{b}_n$ is not an ideal of $\mathfrak{gl}_n$ for $n \ge 2$. By @eq:lalg-matrix-units, $[E_{21}, E_{11}] = E_{21}$, which is not upper triangular.

Sums and intersections of ideals are ideals. If $I$ and $J$ are ideals, then $[I, J]$ is an ideal as well. For $x \in L$, $a \in I$ and $b \in J$, the form @eq:lalg-jacobi-leibniz of the Jacobi identity gives
$$ [x, [a, b]] = [[x, a], b] + [a, [x, b]] , $$
and both terms lie in $[I, J]$, since $[x, a] \in I$ and $[x, b] \in J$.

::: definition def:lalg-quotient (Quotient Lie algebra)
Let $I$ be an ideal of a Lie algebra $L$. The **quotient Lie algebra** $L/I$ is the quotient space of @def:quo-quotient-space with the bracket
$$ [x + I, y + I] = [x, y] + I . $$
:::

The bracket is well defined. If $x + I = x' + I$ and $y + I = y' + I$, write $x' = x + a$ and $y' = y + b$ with $a, b \in I$. Then
$$ [x', y'] = [x, y] + [x, b] + [a, y] + [a, b] , $$
and the last three terms lie in $I$, since $I$ is an ideal. So $[x', y'] + I = [x, y] + I$. The bracket of $L/I$ is bilinear, and it satisfies the two rules of @def:lalg-lie-algebra because the bracket of $L$ does. The quotient map $x \mapsto x + I$ is linear and keeps brackets. The definition needs $I$ to be an ideal, not only a subalgebra. For the subalgebra $K = kx$ of the algebra with $[x, y] = y$, the elements $0$ and $x$ have the same class, but $[0, y] = 0$ and $[x, y] = y$ lie in different classes of $K$.

## The center and the derived algebra

::: definition def:lalg-center (Center of a Lie algebra)
The **center of a Lie algebra** $L$ is $Z(L) = \{ z \in L : [z, x] = 0 \text{ for all } x \in L \}$.
:::

::: definition def:lalg-derived-algebra (Derived algebra)
The **derived algebra** of a Lie algebra $L$ is the subspace $[L, L]$, the span of all brackets $[x, y]$.
:::

Both are ideals. For $Z(L)$, the bracket $[x, z]$ of any $x$ with $z \in Z(L)$ is $0$, which lies in $Z(L)$. For $[L, L]$, every bracket lies in it by definition. $L$ is abelian exactly when $Z(L) = L$, and exactly when $[L, L] = 0$.

The derived algebra measures how far $L$ is from abelian, in this precise sense. For an ideal $I$, the quotient $L/I$ is abelian exactly when $[x, y] + I = I$ for all $x, y$, that is, when $[L, L] \subseteq I$. So $[L, L]$ is the smallest ideal with an abelian quotient. This is the analogue of the commutator subgroup of a group.

::: example ex:lalg-small-centers
In the algebra with $[x, y] = y$, the derived algebra is the line $ky$. Its center is $0$: an element $z = ax + by$ has $[z, x] = -by$ and $[z, y] = ay$, so $z \in Z(L)$ forces $a = b = 0$. In the Heisenberg algebra both the center and the derived algebra are the line $kz$, by @exr:lalg-heisenberg-center. In $\mathfrak{sl}_2$ the brackets @eq:lalg-sl2-table give $2e$, $-2f$ and $h$. So outside characteristic $2$ the derived algebra is all of $\mathfrak{sl}_2$.
:::

For $\mathfrak{gl}_n$ both ideals have a short description, which holds over every field.

::: proposition prop:lalg-derived-gl (The derived algebra and the center of gl_n)
For $n \ge 1$ and every field $k$, $[\mathfrak{gl}_n, \mathfrak{gl}_n] = \mathfrak{sl}_n$, and $Z(\mathfrak{gl}_n)$ is the line $kI$ of scalar matrices.
:::

::: proof
Every bracket has trace $0$, so $[\mathfrak{gl}_n, \mathfrak{gl}_n] \subseteq \mathfrak{sl}_n$. For the other inclusion, let $i \ne j$. By @eq:lalg-matrix-units, $[E_{ii}, E_{ij}] = E_{ij}$ and $[E_{ij}, E_{ji}] = E_{ii} - E_{jj}$. The units $E_{ij}$ with $i \ne j$ and the differences $E_{ii} - E_{i+1, i+1}$ with $i < n$ are $n^2 - n + n - 1 = n^2 - 1$ independent matrices of trace $0$. So they span $\mathfrak{sl}_n$, and they all lie in $[\mathfrak{gl}_n, \mathfrak{gl}_n]$.

A scalar matrix commutes with every matrix, so $kI \subseteq Z(\mathfrak{gl}_n)$. Conversely, let $x$ commute with every $E_{ij}$. The product $x E_{ij}$ has the column $i$ of $x$ in column $j$ and zeros elsewhere. The product $E_{ij} x$ has the row $j$ of $x$ in row $i$ and zeros elsewhere. For $i \ne j$, compare the entries off the place $(i, j)$: column $i$ of $x$ is $0$ outside row $i$, and row $j$ of $x$ is $0$ outside column $j$. Compare the entries at $(i, j)$: $x_{ii} = x_{jj}$. So $x$ is diagonal with equal diagonal entries.
:::

When the characteristic of $k$ does not divide $n$, the trace of $I$ is $n \ne 0$. Then $\mathfrak{gl}_n = \mathfrak{sl}_n \oplus kI$ as vector spaces, and both summands are ideals. Exercise @exr:lalg-gl-split turns this into a product of Lie algebras.

## Simple Lie algebras

::: definition def:lalg-simple (Simple Lie algebra)
A Lie algebra $L$ is a **simple Lie algebra** if it is not abelian and its only ideals are $0$ and $L$.
:::

A simple algebra has $Z(L) = 0$, since $Z(L)$ is an ideal and $Z(L) = L$ would make $L$ abelian. It has $[L, L] = L$, since $[L, L]$ is an ideal and $[L, L] = 0$ would make $L$ abelian. The condition "not abelian" leaves out the Lie algebra of dimension $1$, whose only ideals are $0$ and itself. Chapter 3 shows how the simple algebras build up the semisimple ones, as the simple groups build up the finite groups.

::: theorem thm:lalg-sl2-simple (sl_2 is simple)
If the characteristic of $k$ is not $2$, then $\mathfrak{sl}_2$ is a simple Lie algebra. In characteristic $2$, the line $kh$ is an ideal of $\mathfrak{sl}_2$.
:::

::: proof
Suppose the characteristic is not $2$. The algebra is not abelian, since $[e, f] = h \ne 0$. Let $I$ be a nonzero ideal, and let $x = ae + bh + cf$ be a nonzero element of $I$. By @eq:lalg-sl2-table, with $[e, h] = -2e$ and $[f, h] = 2f$,
$$ [e, x] = -2b e + c h, \qquad [e, [e, x]] = -2c e, \qquad [f, x] = -a h + 2b f, \qquad [f, [f, x]] = -2a f . $$
All four lie in $I$.

If $c \ne 0$, then $-2c \ne 0$, and $e \in I$. Then $h = [e, f] \in I$ and $-2f = [h, f] \in I$, so $f \in I$, and $I = \mathfrak{sl}_2$. If $a \ne 0$, then $f \in I$ in the same way. Then $h = [e, f] \in I$ and $2e = [h, e] \in I$, so $I = \mathfrak{sl}_2$. If $a = c = 0$, then $x = bh$ with $b \ne 0$, so $h \in I$. Then $2e = [h, e]$ and $-2f = [h, f]$ lie in $I$, and again $I = \mathfrak{sl}_2$.

In characteristic $2$, the table @eq:lalg-sl2-table reads $[h, e] = 0$ and $[h, f] = 0$. So $h$ lies in the center, and the line $kh$ is an ideal.
:::

The proof uses division by $2$ at three places, and each of them fails in characteristic $2$. There $h = \operatorname{diag}(1, -1)$ is the identity matrix, so the ideal $kh$ is the center $kI$ of $\mathfrak{gl}_2$. Exercise @exr:lalg-sl2-simple gives a second proof by the eigenvectors of the map $y \mapsto [h, y]$, and shows that $\mathfrak{sl}_2$ in characteristic $2$ is a copy of the Heisenberg algebra.

## The ideals of two small algebras

::: example ex:lalg-ideals-b2-gl2 (The ideals of b_2 and gl_2)
In $\mathfrak{b}_2$ take the basis $a = E_{11}$, $n = E_{12}$, $d = E_{22}$, and put $z = a + d = I$. The brackets are $[a, n] = n$, $[d, n] = -n$ and $[a, d] = 0$. Let $I$ be an ideal, and $u = \alpha a + \beta n + \gamma d \in I$. Then $[a, u] = \beta n$ and $[n, u] = (\gamma - \alpha) n$ lie in $I$. So $n \in I$, unless $\beta = 0$ and $\alpha = \gamma$, that is, unless $u \in kz$. Hence either $I \subseteq kz$, or $n \in I$. In the second case every subspace that contains $n$ is an ideal, since every bracket lies in $kn$. So the ideals of $\mathfrak{b}_2$ are $0$, $kz$, $kn$, every plane that contains $n$, and $\mathfrak{b}_2$. Over an infinite field there are infinitely many planes.

Now let the characteristic of $k$ be other than $2$, and let $I$ be an ideal of $\mathfrak{gl}_2$. The intersection $I \cap \mathfrak{sl}_2$ is an ideal of $\mathfrak{sl}_2$, so by @thm:lalg-sl2-simple it is $0$ or $\mathfrak{sl}_2$. If it is $\mathfrak{sl}_2$, then $I$ is $\mathfrak{sl}_2$ or $\mathfrak{gl}_2$, since $\mathfrak{sl}_2$ has codimension $1$. If it is $0$, then $[\mathfrak{gl}_2, I] \subseteq I \cap \mathfrak{sl}_2 = 0$, since brackets have trace $0$. So $I \subseteq Z(\mathfrak{gl}_2) = kI$ by @prop:lalg-derived-gl. The ideals of $\mathfrak{gl}_2$ are $0$, $kI$, $\mathfrak{sl}_2$ and $\mathfrak{gl}_2$ (@fig:lalg-ideal-lattice).
:::

::: figure fig:lalg-ideal-lattice {fig=a9-lalg-ideal-lattice width=0.95}
The ideals of $\mathfrak{b}_2$ (left) and of $\mathfrak{gl}_2$ (right), ordered by inclusion from bottom to top. In $\mathfrak{b}_2$ the planes that contain $n = E_{12}$ form an infinite family, one for each line of $\mathfrak{b}_2 / kn$, and the plane $kn + kz$ is one of them. In $\mathfrak{gl}_2$ the four ideals form a square, outside characteristic $2$.
:::

::: check chk:lalg-ideals
1. Is $\mathfrak{so}_n$ an ideal of $\mathfrak{gl}_n$ for $n = 2$? Use $[E_{11}, E_{12} - E_{21}]$.
2. In the algebra with $[x, y] = y$, show that every $z$ with $[x, z] = 0$ is a multiple of $x$. Conclude that the center is $0$.
3. In $\mathfrak{b}_2$, is the plane spanned by $a$ and $n$ an ideal?
:::
