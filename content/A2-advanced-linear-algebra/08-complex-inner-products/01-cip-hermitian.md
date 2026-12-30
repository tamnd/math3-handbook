---
title: Hermitian inner products
---

In $\mathbb{R}^n$ the length of a vector comes from the dot product. In $\mathbb{C}^n$ the same formula fails at once. The vector $(1, i)$ gives $1 \cdot 1 + i \cdot i = 0$, and the vector $(1, 2i)$ gives $1 - 4 = -3$, so the "squared length" can be 0 or negative. For one complex number, the squared distance from 0 is not $z^2$ but $|z|^2 = \overline{z} z$. So the product that gives lengths in $\mathbb{C}^n$ must conjugate the entries of one of the two vectors. This section finds the rules of that product and makes them into a definition.

## The inner product of $\mathbb{C}^n$

For $z$ and $w$ in $\mathbb{C}^n$ put
$$ \langle z, w \rangle = \overline{z_1} w_1 + \overline{z_2} w_2 + \dots + \overline{z_n} w_n . $$ {#eq:cip-standard}
Then $\langle z, z \rangle = |z_1|^2 + \dots + |z_n|^2$, which is positive for $z \neq 0$. The conjugate sits on the first vector, so the product is linear in the second slot. A swap of the two vectors conjugates each term, so $\langle w, z \rangle = \overline{\langle z, w \rangle}$.

::: example ex:cip-c2 (A computation in $\mathbb{C}^2$)
Take $z = (1 + i, 1 + 2i)$ and $w = (3, 1 - i)$. The conjugates of the entries of $z$ are $1 - i$ and $1 - 2i$, so
$$ \langle z, w \rangle = (1 - i) \cdot 3 + (1 - 2i)(1 - i) = (3 - 3i) + (-1 - 3i) = 2 - 6i . $$
In the other order, $\langle w, z \rangle = 3(1 + i) + (1 + i)(1 + 2i) = (3 + 3i) + (-1 + 3i) = 2 + 6i$, the conjugate of $\langle z, w \rangle$. The length of $z$ comes from $\langle z, z \rangle = |1 + i|^2 + |1 + 2i|^2 = 2 + 5 = 7$, so $\lVert z \rVert = \sqrt 7$.
:::

@fig:cip-c2-vector draws $z$ as two arrows, one in the plane of each entry, together with $iz$. Read in $\mathbb{R}^4$, the vectors $z$ and $iz$ are perpendicular. But $\langle z, iz \rangle = i\langle z, z \rangle = 7i$: the complex inner product sees $iz$ as a multiple of $z$.

::: figure fig:cip-c2-vector {fig=a2-cip-c2-vector width=0.9}
The vector $z = (1 + i, 1 + 2i)$ of $\mathbb{C}^2$ drawn as two arrows (coloured), one in the complex plane of each entry. The dashed arrows show $iz = (-1 + i, -2 + i)$: each arrow turns a quarter turn and keeps its length. Read in $\mathbb{R}^4$, $z$ and $iz$ are perpendicular, but $\langle z, iz \rangle = 7i$.
:::

In matrix form, write $z^*$ for the row $(\overline{z_1}, \dots, \overline{z_n})$. Then $\langle z, w \rangle = z^* w$, a row times a column. This replaces the formula $\mathbf{u} \cdot \mathbf{v} = \mathbf{u}^{\mathsf T}\mathbf{v}$ of A1.

## The definition

We take the three properties of @eq:cip-standard as the definition.

::: definition def:cip-hermitian-inner-product (Hermitian inner product)
Let $V$ be a vector space over $\mathbb{C}$. A **Hermitian inner product** on $V$ assigns to each pair of vectors $u$, $v$ of $V$ a complex number $\langle u, v \rangle$ such that for all $u$, $v$, $w$ in $V$ and each complex number $c$:

1. $\langle u, v + w \rangle = \langle u, v \rangle + \langle u, w \rangle$ and $\langle u, cv \rangle = c\langle u, v \rangle$ (linearity in the second slot);
2. $\langle v, u \rangle = \overline{\langle u, v \rangle}$ (conjugate symmetry);
3. $\langle v, v \rangle \ge 0$, and $\langle v, v \rangle = 0$ only for $v = 0$ (positivity).

A **complex inner product space** is a vector space over $\mathbb{C}$ together with a Hermitian inner product. The length of $v$ is $\lVert v \rVert = \sqrt{\langle v, v \rangle}$, and $u$ and $v$ are orthogonal when $\langle u, v \rangle = 0$.
:::

::: lean def:cip-hermitian-inner-product
:::

Rule 2 with $u = v$ gives $\langle v, v \rangle = \overline{\langle v, v \rangle}$, so $\langle v, v \rangle$ is real, and rule 3 makes sense. Rules 1 and 2 together give the behaviour in the first slot:
$$ \langle u + w, v \rangle = \langle u, v \rangle + \langle w, v \rangle, \qquad \langle cu, v \rangle = \overline{c}\,\langle u, v \rangle . $$ {#eq:cip-first-slot}
For the second formula, $\langle cu, v \rangle = \overline{\langle v, cu \rangle} = \overline{c}\,\overline{\langle v, u \rangle} = \overline{c}\langle u, v \rangle$. A map with these two properties is [conjugate linear]{.idx}. A function of two vectors that is linear in one slot and conjugate linear in the other is [sesquilinear]{.idx}.

When every vector and every scalar is real, the conjugates do nothing. Then the three rules are the rules of a real [[inner-product|inner product]] (@def:inner-product, A1). So every proof in this chapter that does not use $i$ also holds over $\mathbb{R}$.

::: check chk:cip-first-slot
Let $\langle u, v \rangle = 2 + i$. Find $\langle iu, v \rangle$, $\langle u, iv \rangle$ and $\langle v, u \rangle$.
:::

## The conjugate transpose

For matrices, the row $z^*$ of conjugates has a general form.

::: definition def:cip-conjugate-transpose (Conjugate transpose)
The **conjugate transpose** of an $m \times n$ complex matrix $A$ is the $n \times m$ matrix $A^*$ with the entries $(A^*)_{jk} = \overline{a_{kj}}$. It is the transpose of $A$ with each entry conjugated.
:::

::: lean def:cip-conjugate-transpose
:::

For example,
$$ A = \begin{pmatrix} 1 & i \\ 2 - i & 3 \end{pmatrix}, \qquad A^* = \begin{pmatrix} 1 & 2 + i \\ -i & 3 \end{pmatrix} . $$
For a real matrix, $A^* = A^{\mathsf T}$. The rules of the transpose carry over, but a scalar comes out conjugated:
$$ (A + B)^* = A^* + B^*, \quad (cA)^* = \overline{c}A^*, \quad (AB)^* = B^*A^*, \quad (A^*)^* = A . $$
The conjugate transpose moves a matrix from one slot of the inner product to the other. For $A$ of size $m \times n$, $z$ in $\mathbb{C}^n$ and $w$ in $\mathbb{C}^m$,
$$ \langle Az, w \rangle = (Az)^* w = z^* A^* w = \langle z, A^*w \rangle . $$ {#eq:cip-move}
@sec:cip-adjoint makes @eq:cip-move into the adjoint of a linear map.

## More inner products

::: example ex:cip-weighted (A weighted product)
Let $p_1, \dots, p_n$ be positive real numbers. Then $\langle z, w \rangle_p = p_1\overline{z_1}w_1 + \dots + p_n\overline{z_n}w_n$ is a Hermitian inner product on $\mathbb{C}^n$. Rule 2 needs each $p_k$ to be real, and rule 3 needs each $p_k$ to be positive.
:::

::: example ex:cip-functions (Complex functions on a circle)
Let $V$ be the space of the continuous functions $f : [0, 2\pi] \to \mathbb{C}$ with $f(0) = f(2\pi)$. Such a function is $f = g + ih$ with real continuous $g$ and $h$, and its integral is $\int f = \int g + i\int h$. Put
$$ \langle f, g \rangle = \frac{1}{2\pi}\int_0^{2\pi} \overline{f(x)}\,g(x)\,dx . $$ {#eq:cip-integral}
Rules 1 and 2 follow from the rules of the integral. For rule 3, $\langle f, f \rangle = \frac{1}{2\pi}\int_0^{2\pi} |f(x)|^2\,dx$, and the argument of A1 for a continuous function shows that this is positive when $f \neq 0$. The functions $e_k(x) = e^{ikx}$ for the integers $k$ lie in $V$. For $j \neq k$,
$$ \langle e_j, e_k \rangle = \frac{1}{2\pi}\int_0^{2\pi} e^{-ijx}e^{ikx}\,dx = \frac{1}{2\pi}\left[\frac{e^{i(k - j)x}}{i(k - j)}\right]_0^{2\pi} = 0, $$
because $e^{2\pi i(k - j)} = 1$. For $j = k$ the integrand is 1, so $\langle e_k, e_k \rangle = 1$. The functions $e_k$ are orthonormal, and @sec:cip-fourier builds on this fact.
:::

## The other order of the slots

Many books, Axler [@axler2024] and Halmos [@halmos1958] among them, put the conjugate on the second vector. Their product $(u, v)$ is linear in the first slot, and $(u, v) = \langle v, u \rangle$. We make the product linear in the second slot, for three reasons. Physics writes $\langle u | v \rangle$ with the conjugate on the left, after Dirac [@dirac1939]. The Lean library Mathlib uses the same order. And $\langle z, w \rangle = z^*w$ reads from left to right.

::: pitfall pit:cip-order (Mixing the two orders)
In a book with the other order, $(cu, v) = c\,(u, v)$. Copied with no change, it would say $\langle cu, v \rangle = c\langle u, v \rangle$, which is false for $c = i$. Before you copy a formula, rewrite each $(x, y)$ as $\langle y, x \rangle$.
:::

## Computing the inner product

The Go package `cmat` of this book holds complex vectors as slices of `complex128`. The function `Inner` computes @eq:cip-standard, with the conjugate on the first argument.

```go file=examples/A2/cmat/cmat.go region=inner
var s complex128
for k := range u {
    s += cmplx.Conj(u[k]) * v[k]
}
return s
```

The tests of the package check @ex:cip-c2, the linearity rules and @eq:cip-move on random input.
