---
title: Quaternion algebras
---

In this chapter $k$ is a field, and an algebra is an algebra over $k$ (@def:tnsm-algebra) of finite dimension, unless the text says otherwise. Hamilton's quaternions $\mathbb{H}$ of A4 (@sec:rng-examples) are a division ring of dimension $4$ over $\mathbb{R}$ that is not commutative. This section builds an algebra of dimension $4$ for each pair of nonzero numbers $a$, $b$ in a field.

## The algebra (a, b)

In this section $1 + 1 \neq 0$ in $k$. A4 writes $k$ for Hamilton's product $ij$. Here $k$ is the field, so we write $ij$ for that product.

::: definition def:csa-quaternion-algebra (Quaternion algebra)
Let $a, b \in k$ be nonzero, and let $q(x, y) = ax^2 + by^2$ on $k^2$. The **quaternion algebra** $(a, b)_k$ is the Clifford algebra $\operatorname{Cl}(k^2, q)$ (@def:talg-clifford-algebra). We write $i$ and $j$ for the images of the basis vectors $e_1$ and $e_2$ of $k^2$.
:::

Here $B_q(e_1, e_2) = q(1, 1) - q(1, 0) - q(0, 1) = 0$, so $e_1, e_2$ is an orthogonal basis. By @thm:talg-clifford-dimension, the four elements $1, i, j, ij$ are a basis of $(a, b)_k$, and @eq:talg-clifford-rule gives
$$ i^2 = a, \qquad j^2 = b, \qquad ji = -ij . $$ {#eq:csa-quaternion-rules}
The other products of basis vectors follow from these rules. For example, $(ij)^2 = ijij = -i^2j^2 = -ab$ and $(ij)i = -i^2 j = -aj$. @fig:csa-quaternion-table lists all of them.

::: figure fig:csa-quaternion-table {fig=a6-csa-quaternion-table width=0.72}
The multiplication table of $(a, b)_k$ in the basis $1, i, j, ij$. The entry in row $x$ and column $y$ is the product $xy$. Off the diagonal, two of $i$, $j$, $ij$ anticommute. The diagonal holds the squares $a$, $b$ and $-ab$.
:::

For $k = \mathbb{R}$ and $a = b = -1$ the rules are Hamilton's rules @eq:rng-hamilton-rules, and $(-1, -1)_{\mathbb{R}} \cong \mathbb{H}$ by @prop:talg-clifford-quaternions. The property of a Clifford algebra after @def:talg-clifford-algebra gives the maps out of $(a, b)_k$.

::: lemma lem:csa-quaternion-maps (Maps out of a quaternion algebra)
Let $B$ be an algebra, and let $u, w \in B$ with $u^2 = a$, $w^2 = b$ and $wu = -uw$. There is exactly one homomorphism of algebras $\varphi : (a, b)_k \to B$ with $\varphi(i) = u$ and $\varphi(j) = w$.
:::

::: proof
Let $f : k^2 \to B$ be the linear map with $f(e_1) = u$ and $f(e_2) = w$. Then $f(x, y)^2 = x^2u^2 + xy(uw + wu) + y^2w^2 = ax^2 + by^2 = q(x, y)$. So $f$ extends to exactly one homomorphism $\operatorname{Cl}(k^2, q) \to B$.
:::

## The norm

For $x = x_0 + x_1 i + x_2 j + x_3 ij$, the conjugate is $\bar x = x_0 - x_1 i - x_2 j - x_3 ij$, and the **norm of a quaternion** $x$ is $N(x) = x \bar x$. Write $x = x_0 + v$ with $v = x_1 i + x_2 j + x_3 ij$. Then $\bar x = x_0 - v$ and $x \bar x = x_0^2 - v^2 = \bar x x$. In $v^2$ the cross terms cancel, since two different basis vectors among $i$, $j$, $ij$ anticommute. So
$$ N(x) = x\bar x = \bar x x = x_0^2 - a x_1^2 - b x_2^2 + ab x_3^2 . $$ {#eq:csa-norm}
The norm is an element of $k$. As a function of $(x_0, x_1, x_2, x_3)$ it is a quadratic form on $k^4$, the norm form of $(a, b)_k$.

::: proposition prop:csa-quaternion-norm (The norm of a quaternion)
Let $x, y \in (a, b)_k$.

1. $\overline{xy} = \bar y \bar x$ and $N(xy) = N(x)N(y)$.
2. The element $x$ is a unit exactly when $N(x) \neq 0$, and then $x^{-1} = N(x)^{-1} \bar x$.
3. The algebra $(a, b)_k$ is a division ring exactly when $N(x) = 0$ only for $x = 0$.
:::

::: proof
1. Both sides of $\overline{xy} = \bar y \bar x$ are bilinear in $x$ and $y$, so it is enough to take basis vectors. If $x$ or $y$ is $1$, both sides agree. Let $x, y \in \{i, j, ij\}$, so that $\bar x = -x$ and $\bar y = -y$. If $x = y$, then $x^2 \in k$ and $\overline{x^2} = x^2 = \bar x \bar x$. If $x \neq y$, then $xy = -yx$ is a multiple of the third basis vector, so $\overline{xy} = -xy = yx = \bar y \bar x$. Now $N(xy) = xy\bar y \bar x = x N(y) \bar x = N(x)N(y)$, since $N(y) \in k$ commutes with $x$.
2. If $N(x) \neq 0$, then $x \cdot N(x)^{-1}\bar x = 1 = N(x)^{-1}\bar x \cdot x$ by @eq:csa-norm. If $xy = 1$, then $N(x)N(y) = N(1) = 1$ by part 1, so $N(x) \neq 0$.
3. This follows from part 2.
:::

::: example ex:csa-hamilton (Inverses in the quaternions)
In $\mathbb{H} = (-1, -1)_{\mathbb{R}}$ the norm is $x_0^2 + x_1^2 + x_2^2 + x_3^2$, as in @eq:rng-quaternion-norm. It is $0$ only for $x = 0$, so $\mathbb{H}$ is a division ring. For $x = 1 + i + j$ we get $N(x) = 3$ and
$$ (1 + i + j)^{-1} = \tfrac{1}{3}(1 - i - j) . $$
The check is the product $(1 + i + j)(1 - i - j) = 3$ of @sec:artw-wedderburn. The same norm shows that $(-1, -1)_{\mathbb{Q}}$ is a division ring.
:::

For $(1, 1)_{\mathbb{R}}$ the norm is $x_0^2 - x_1^2 - x_2^2 + x_3^2$, and $N(1 + i) = 0$. So $1 + i$ is not a unit, and $(1 + i)(1 - i) = 1 - i^2 = 0$. @fig:csa-norm compares the two norm forms on the pure quaternions $x_1 i + x_2 j + x_3 ij$.

::: figure fig:csa-norm {fig=a6-csa-norm width=0.9}
The norm on the pure quaternions $v = x_1 i + x_2 j + x_3 ij$. Left: in $(-1, -1)_{\mathbb{R}}$, $N(v) = x_1^2 + x_2^2 + x_3^2$, and the elements with $N(v) = 1$ form the unit sphere. Right: in $(1, 1)_{\mathbb{R}}$, $N(v) = x_3^2 - x_1^2 - x_2^2$, and the elements with $N(v) = 0$ form a cone. Each nonzero point of the cone is a zero divisor.
:::

## A division ring or a matrix ring

::: proposition prop:csa-quaternion-simple (Two kinds of quaternion algebra)
The center of $(a, b)_k$ is $k$, and $(a, b)_k$ is a simple ring. It is a division ring or isomorphic to $M_2(k)$. It is isomorphic to $M_2(k)$ exactly when $N(x) = 0$ for some $x \neq 0$.
:::

::: proof
Let $x = x_0 + x_1 i + x_2 j + x_3 ij$. From the table, $ix - xi = 2x_2\, ij + 2ax_3\, j$ and $jx - xj = -2x_1\, ij - 2bx_3\, i$. Since $2 \neq 0$, $a \neq 0$ and $b \neq 0$, an element of the center has $x_1 = x_2 = x_3 = 0$. So the center is $k$.

For simplicity, follow the proof for $\mathbb{H}_p$ in @sec:artw-wedderburn. Let $J \neq 0$ be an ideal and $0 \neq x \in J$. Conjugation by $i$ fixes $1$ and $i$, and changes the signs of $j$ and $ij$. So $x + ixi^{-1} = 2(x_0 + x_1 i) \in J$. Conjugation by $j$ then gives $4x_0 \in J$. The elements $xi$, $xj$ and $x\,ij$ have the coefficients $ax_1$, $bx_2$ and $-abx_3$ at $1$, so in the same way $4ax_1, 4bx_2, 4abx_3 \in J$. One of these numbers is nonzero, so $J$ contains a unit and $J = (a, b)_k$.

So $(a, b)_k$ is simple of dimension $4$, with $k$ in its center. The count in @sec:artw-wedderburn makes it a division ring or $M_2(k)$. A division ring has $N(x) \neq 0$ for each $x \neq 0$, by @prop:csa-quaternion-norm. In $M_2(k)$ the matrix $E_{11} \neq 0$ is not a unit. So in the case $(a, b)_k \cong M_2(k)$, the element $x$ that maps to $E_{11}$ is not a unit, and $N(x) = 0$.
:::

::: example ex:csa-one-b (The algebra $(1, b)_k$ is a matrix ring)
In $M_2(k)$ let
$$ I = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \qquad J = \begin{bmatrix} 0 & b \\ 1 & 0 \end{bmatrix}, \qquad IJ = \begin{bmatrix} 0 & b \\ -1 & 0 \end{bmatrix} = -JI . $$
Then $I^2 = 1$ and $J^2 = b$, so @lem:csa-quaternion-maps gives $\varphi : (1, b)_k \to M_2(k)$ with $\varphi(i) = I$ and $\varphi(j) = J$. The image contains $E_{11} = \frac{1}{2}(1 + I)$, $E_{22} = \frac{1}{2}(1 - I)$, $E_{12} = \frac{1}{2b}(J + IJ)$ and $E_{21} = \frac{1}{2}(J - IJ)$. So $\varphi$ is onto, and it is an isomorphism since both sides have dimension $4$. The element $1 + i$ has norm $1 - 1 = 0$, and $\varphi(1 + i) = 2E_{11}$.
:::

## The quaternions modulo a prime

Let $p$ be an odd prime. @sec:artw-wedderburn showed that $\mathbb{H}_p = (-1, -1)_{\mathbb{F}_p}$ is $M_2(\mathbb{F}_p)$ for $p = 3$, from a zero divisor. A zero of $x^2 + y^2 + 1$ gives the isomorphism for each $p$.

The squares $x^2$ with $x \in \mathbb{F}_p$ take $(p + 1)/2$ values, and so do the elements $-1 - y^2$. Since $(p + 1)/2 + (p + 1)/2 > p$, the two sets meet, and some $x, y$ satisfy $x^2 + y^2 + 1 = 0$. By @eq:csa-norm with $a = b = -1$, the element $x + yi + j$ has norm $x^2 + y^2 + 1 = 0$. Now put
$$ I = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}, \qquad J = \begin{bmatrix} x & y \\ y & -x \end{bmatrix}, \qquad IJ = \begin{bmatrix} -y & x \\ x & y \end{bmatrix} = -JI . $$ {#eq:csa-fp-matrices}
Then $I^2 = -1$ and $J^2 = (x^2 + y^2) \cdot 1 = -1$. So @lem:csa-quaternion-maps gives $\varphi : (-1, -1)_{\mathbb{F}_p} \to M_2(\mathbb{F}_p)$. Its kernel is an ideal that does not contain $1$, so it is $0$ by @prop:csa-quaternion-simple. Both sides have dimension $4$, and $\varphi$ is an isomorphism.

For $p = 3$ take $x = y = 1$; for $p = 5$ take $x = 0$, $y = 2$; for $p = 7$ take $x = 2$, $y = 3$. This gives
$$ J_3 = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}, \qquad J_5 = \begin{bmatrix} 0 & 2 \\ 2 & 0 \end{bmatrix}, \qquad J_7 = \begin{bmatrix} 2 & 3 \\ 3 & 5 \end{bmatrix} . $$
For $p = 3$ the zero $1 + i + j$ goes to $\begin{bmatrix} 2 & 0 \\ 2 & 0 \end{bmatrix}$, a matrix of rank $1$. @fig:csa-norm-mod-p marks all the zeros of $x^2 + y^2 + 1$ for these three primes. There are $p - 1$ of them when $p \equiv 1 \pmod 4$ and $p + 1$ when $p \equiv 3 \pmod 4$; @exr:csa-count-zeros asks for a proof.

::: figure fig:csa-norm-mod-p {fig=a6-csa-norm-mod-p width=0.95}
The points $(x, y)$ of $\mathbb{F}_p^2$ with $x^2 + y^2 + 1 = 0$, for $p = 3$, $5$ and $7$. There are $4$, $4$ and $8$ of them. Each gives the zero $x + yi + j$ of the norm form of $(-1, -1)_{\mathbb{F}_p}$, and the matrices @eq:csa-fp-matrices. The ringed point is the one used in the text.
:::

## Computing in a quaternion algebra

::: algorithm alg:csa-quaternion (Arithmetic in a quaternion algebra)
Input: nonzero $a, b$ in $k = \mathbb{Q}$ or $k = \mathbb{F}_p$ with $p$ odd, and $x, y \in (a, b)_k$ by their coordinates in the basis $1, i, j, ij$. Output: $xy$, $\bar x$, $N(x)$, and $x^{-1}$ or the answer that $x$ is not a unit.

1. multiply $x$ and $y$ term by term with the table of @fig:csa-quaternion-table
2. form $\bar x$ and $N(x)$ by @eq:csa-norm, and check that $x \bar x = N(x)$
3. if $N(x) = 0$, report that $x$ is not a unit; else return $x^{-1} = N(x)^{-1} \bar x$, and check that $xx^{-1} = x^{-1}x = 1$
:::

The method `Mul` of `examples/A6/quaternion` does step 1. Each coordinate of the product collects the four products of basis vectors that land on its basis vector.

```go file=examples/A6/quaternion/quaternion.go region=mul
// Mul returns the product x y, by the table
// i^2 = a, j^2 = b, ji = -ij, (ij)^2 = -ab,
// i(ij) = aj, (ij)i = -aj, j(ij) = -bi, (ij)j = bi.
func (h *Algebra[E]) Mul(x, y Q[E]) Q[E] {
    f, a, b := h.F, h.A, h.B
    m := f.Mul
    ab := m(a, b)
    c0 := f.Add(f.Add(m(x[0], y[0]), m(a, m(x[1], y[1]))),
        f.Sub(m(b, m(x[2], y[2])), m(ab, m(x[3], y[3]))))
    c1 := f.Add(f.Add(m(x[0], y[1]), m(x[1], y[0])),
        m(b, f.Sub(m(x[3], y[2]), m(x[2], y[3]))))
    c2 := f.Add(f.Add(m(x[0], y[2]), m(x[2], y[0])),
        m(a, f.Sub(m(x[1], y[3]), m(x[3], y[1]))))
    c3 := f.Add(f.Add(m(x[0], y[3]), m(x[3], y[0])),
        f.Sub(m(x[1], y[2]), m(x[2], y[1])))
    return Q[E]{c0, c1, c2, c3}
}
```

The tests compare `Mul` for $(2, -3)_{\mathbb{Q}}$ with products of $2 \times 2$ matrices over $\mathbb{Q}(\sqrt 2)$, and check the rule $N(xy) = N(x)N(y)$ on random elements over $\mathbb{F}_{13}$. Over $\mathbb{F}_3$ the method `Inv` reports that $1 + i + j$ is not a unit, and over $\mathbb{Q}$ it returns $\frac{1}{3}(1 - i - j)$.

::: check chk:csa-quaternions
1. In $(2, 3)_{\mathbb{Q}}$, find $(i + j)^2$ and $N(1 + i + j)$.
2. Find the inverse of $2 + ij$ in $\mathbb{H}$.
3. Is $(-1, 1)_{\mathbb{Q}}$ a division ring?
:::
