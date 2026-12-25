---
title: Change of field
---

A space over $\mathbb{C}$ is also a space over $\mathbb{R}$: we stop using the complex scalars that are not real. This section looks at what happens to bases and dimension when the field shrinks. The answer is a product formula, the tower law, and it has a quick consequence for finite fields.

## Restriction of scalars

::: definition def:fld-restriction-of-scalars (Restriction of scalars)
Let $F$ be a subfield of $K$, and let $V$ be a space over $K$. The same set $V$, with the same addition and with the multiples $cv$ only for $c$ in $F$, is a space over $F$. Passing from the $K$-space to this $F$-space is the **restriction of scalars**.
:::

::: lean def:fld-restriction-of-scalars
:::

The rules of a space for scalars in $F$ are among the rules for scalars in $K$, so nothing needs proof. A subspace over $K$ is a subspace over $F$, and a $K$-linear map is $F$-linear. The converse fails: there are more $F$-subspaces and more $F$-linear maps.

::: example ex:fld-c-over-r (The complex numbers as a real plane)
Restrict the scalars of $\mathbb{C}$ from $\mathbb{C}$ to $\mathbb{R}$. The numbers $1$ and $i$ form a basis over $\mathbb{R}$: each $z$ is $a \cdot 1 + b \cdot i$ with real $a$, $b$ in exactly one way. So $\mathbb{C}$ over $\mathbb{R}$ is the plane $\mathbb{R}^2$, and $z = 3 + 2i$ has the coordinates $(3, 2)$, as in @fig:fld-c-over-r (a).

Multiplication by $w = 1 + i$ is $\mathbb{C}$-linear, so it is $\mathbb{R}$-linear. It sends $1$ to $1 + i$ and $i$ to $i - 1$, so in the basis $1$, $i$ its matrix is
$$ M = \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix} = \sqrt{2} \begin{bmatrix} \cos 45^\circ & -\sin 45^\circ \\ \sin 45^\circ & \cos 45^\circ \end{bmatrix} , $$
a rotation by $45^\circ$ times $\sqrt{2}$. In general, multiplication by $a + bi$ has the matrix $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$. Complex conjugation $z \mapsto \bar z$ is $\mathbb{R}$-linear, with the matrix $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$, but it is not $\mathbb{C}$-linear, since $\overline{iz} = -i\bar z$. The $\mathbb{R}$-linear maps of the plane that are $\mathbb{C}$-linear are exactly the multiplications, whose matrices have the form above.
:::

::: figure fig:fld-c-over-r {fig=a2-fld-c-over-r width=0.95}
The complex numbers as a space over $\mathbb{R}$. (a) The basis $1$, $i$, and $z = 3 \cdot 1 + 2 \cdot i$ with the coordinates $(3, 2)$. (b) Multiplication by $1 + i$ is $\mathbb{R}$-linear. It maps the unit square, dashed, with corners $0$, $1$, $1 + i$, $i$, to the square with corners $0$, $1 + i$, $2i$, $-1 + i$: a turn by $45^\circ$ and a stretch by $\sqrt{2}$.
:::

The same works for $\mathbb{C}^n$. If $e_1, \dots, e_n$ is a basis over $\mathbb{C}$, then $e_1, ie_1, \dots, e_n, ie_n$ is a basis over $\mathbb{R}$, and $\mathbb{C}^n$ over $\mathbb{R}$ is a copy of $\mathbb{R}^{2n}$. A complex $n \times n$ matrix becomes a real $2n \times 2n$ matrix made of $2 \times 2$ blocks of the form above. Chapter 8 uses this when it compares real and complex inner products.

## The tower law

::: definition def:fld-extension-degree (Degree of a field extension)
Let $F$ be a subfield of $K$. The **degree of the extension** is $[K : F] = \dim_F K$, the dimension of $K$ as a space over $F$. The extension is finite when its degree is finite.
:::

::: lean def:fld-extension-degree
:::

So $[\mathbb{C} : \mathbb{R}] = 2$, $[\mathbb{Q}(\sqrt{2}) : \mathbb{Q}] = 2$, and $[\mathbb{R} : \mathbb{Q}]$ is infinite by @prop:fld-r-over-q. The next theorem is the reason for the word "tower".

::: theorem thm:fld-tower (The tower law)
Let $F$ be a subfield of $K$, and let $V$ be a space over $K$. If $(a_i)_{i \in I}$ is a basis of $K$ over $F$ and $(v_j)_{j \in J}$ is a basis of $V$ over $K$, then the products $(a_iv_j)_{(i, j) \in I \times J}$ form a basis of $V$ over $F$. In finite dimension,
$$ \dim_F V = [K : F] \cdot \dim_K V . $$ {#eq:fld-tower}
:::

::: proof
The products span. Each $v$ is $\sum_j c_jv_j$ with $c_j$ in $K$, and each $c_j$ is $\sum_i d_{ij}a_i$ with $d_{ij}$ in $F$, so $v = \sum_{i, j} d_{ij}(a_iv_j)$, a combination with coefficients in $F$ and finite support.

The products are independent. Let $\sum_{i, j} d_{ij}a_iv_j = 0$ with $d_{ij}$ in $F$, of finite support. Group the terms by $j$: $\sum_j \left(\sum_i d_{ij}a_i\right) v_j = 0$. The inner sums are elements of $K$, and the $v_j$ are independent over $K$, so $\sum_i d_{ij}a_i = 0$ for each $j$. The $a_i$ are independent over $F$, so each $d_{ij} = 0$. The count $|I \times J| = |I| \cdot |J|$ gives @eq:fld-tower.
:::

::: lean thm:fld-tower
:::

Take $V$ to be a field $L$ that contains $K$. Then the tower law reads $[L : F] = [L : K] \cdot [K : F]$.

::: example ex:fld-tower-sqrt2-sqrt3 (A tower of degree four)
Let $K = \mathbb{Q}(\sqrt{2})$, and let $L$ be the set of numbers $u + v\sqrt{3}$ with $u$, $v$ in $K$. As in @ex:fld-q-sqrt2, $L$ is a field, provided that $\sqrt{3}$ is not in $K$. Indeed, $(a + b\sqrt{2})^2 = 3$ with rational $a$, $b$ gives $a^2 + 2b^2 = 3$ and $2ab = 0$. If $b = 0$, then $a^2 = 3$. If $a = 0$, then $2b^2 = 3$, and $(2b)^2 = 6$. Both are impossible, since $\sqrt{3}$ and $\sqrt{6}$ are irrational. So $[L : K] = 2$, with the basis $1$, $\sqrt{3}$, and the tower law gives $[L : \mathbb{Q}] = 2 \cdot 2 = 4$, with the basis of products $1$, $\sqrt{2}$, $\sqrt{3}$, $\sqrt{6}$, shown in @fig:fld-tower.
:::

::: figure fig:fld-tower {fig=a2-fld-tower width=0.95}
A tower of fields. (a) $\mathbb{Q} \subset \mathbb{Q}(\sqrt{2}) \subset \mathbb{Q}(\sqrt{2}, \sqrt{3})$, with the degree 2 on each step and the degree $2 \cdot 2 = 4$ for the whole tower. (b) The basis of $\mathbb{Q}(\sqrt{2}, \sqrt{3})$ over $\mathbb{Q}$: each product of a basis vector $1$ or $\sqrt{2}$ of the lower step with a basis vector $1$ or $\sqrt{3}$ of the upper step.
:::

The tower law also shows what is impossible. A ruler and compass construction builds numbers by square roots, so each number it builds lies in a tower of steps of degree 2, a field whose degree over $\mathbb{Q}$ is a power of 2. The number $\sqrt[3]{2}$ lies in a field of degree 3 over $\mathbb{Q}$, and 3 does not divide a power of 2. This is the classical proof that no ruler and compass construction doubles the cube. The details belong to field theory, in A5 Galois Theory.

## The size of a finite field

::: proposition prop:fld-finite-field-size (The size of a finite field)
A finite field $F$ has $p^n$ elements, where $p = \operatorname{char} F$ is a prime and $n = [F : \mathbb{F}_p]$.
:::

::: proof
If the characteristic were 0, the multiples $m \cdot 1$ for $m = 1, 2, 3, \dots$ would all be different, and $F$ would be infinite. So the characteristic is a prime $p$ by @prop:fld-char-prime, and the prime field of $F$ is a copy of $\mathbb{F}_p$ (@def:fld-prime-field). Restrict the scalars of $F$ to that copy of $\mathbb{F}_p$. Then $F$ is a space over $\mathbb{F}_p$. It is finite, so it has a finite basis $a_1, \dots, a_n$, and its elements are the combinations $c_1a_1 + \dots + c_na_n$ with $c_i$ in $\mathbb{F}_p$, each obtained once. There are $p^n$ such combinations.
:::

::: lean prop:fld-finite-field-size
:::

So no field has 6 or 10 elements. A field with 4 elements exists, but it is not $\mathbb{Z}/4\mathbb{Z}$. @exr:fld-four-elements builds it as the set $\{0, 1, a, a + 1\}$ with $a^2 = a + 1$. In fact there is a field with $p^n$ elements for every prime $p$ and every $n \ge 1$, and it is unique up to isomorphism. The proof needs polynomials; A4 Rings gives it, and so does [@lidl1997, Chapter 2]. Over such a field $\mathbb{F}_q$ the count of @prop:fld-count-subspaces holds as stated, since its proof used only the number $q$ of elements.

::: check chk:fld-change-of-field
1. Find a basis of $\mathbb{C}^2$ over $\mathbb{R}$, and the coordinates of $(1 + i, 2)$ in it.
2. What is the matrix of $z \mapsto (2 - 3i)z$ as a map of $\mathbb{R}^2$?
3. Can a field with 8 elements contain a subfield with 4 elements? Use the tower law.
:::
