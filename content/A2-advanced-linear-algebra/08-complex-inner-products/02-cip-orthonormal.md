---
title: Norms and orthonormal bases
---

Pythagoras, the Cauchy-Schwarz inequality and orthonormal bases carry over from A1 with small repairs, and the repairs come from one formula. For vectors $u$ and $v$ the rules of @def:cip-hermitian-inner-product give
$$ \lVert u + v \rVert^2 = \langle u + v, u + v \rangle = \lVert u \rVert^2 + \langle u, v \rangle + \langle v, u \rangle + \lVert v \rVert^2 = \lVert u \rVert^2 + 2\operatorname{Re}\langle u, v \rangle + \lVert v \rVert^2 , $$ {#eq:cip-expand}
because $a + \overline{a} = 2\operatorname{Re} a$. Only the real part of $\langle u, v \rangle$ appears, and this change runs through the section.

## Lengths and Pythagoras

The length obeys $\lVert cv \rVert = |c|\,\lVert v \rVert$ for each complex number $c$, because $\langle cv, cv \rangle = \overline{c}c\langle v, v \rangle = |c|^2\lVert v \rVert^2$. In particular $\lVert iv \rVert = \lVert v \rVert$, as @fig:cip-c2-vector showed.

If $u$ and $v$ are orthogonal, then @eq:cip-expand gives $\lVert u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2$. Over $\mathbb{R}$ the converse also holds, but over $\mathbb{C}$ it fails. In $\mathbb{C}^1$ take $u = 1$ and $v = i$. Then $\lVert u + v \rVert^2 = |1 + i|^2 = 2 = \lVert u \rVert^2 + \lVert v \rVert^2$, but $\langle u, v \rangle = \overline{1}\,i = i \neq 0$. Pythagoras sees only the real part of $\langle u, v \rangle$.

The orthogonal decomposition of A1 carries over with the coefficient in the right slot. Let $e \neq 0$ and put $c = \langle e, v \rangle / \lVert e \rVert^2$. Then
$$ \langle e, v - ce \rangle = \langle e, v \rangle - c\,\lVert e \rVert^2 = 0 , $$
so $v = ce + w$ with $w = v - ce$ orthogonal to $e$. The vector that we project goes in the linear slot.

## The Cauchy-Schwarz inequality

::: theorem thm:cip-cauchy-schwarz (Cauchy-Schwarz)
For all vectors $u$ and $v$ of a complex inner product space,
$$ |\langle u, v \rangle| \le \lVert u \rVert\,\lVert v \rVert . $$
Equality holds if and only if one of $u$ and $v$ is a multiple of the other.
:::

::: proof
If $u = 0$, both sides are 0, and $u = 0 \cdot v$. Let $u \neq 0$. Write $v = cu + w$ as above, with $c = \langle u, v \rangle / \lVert u \rVert^2$ and $w$ orthogonal to $u$. The vectors $cu$ and $w$ are orthogonal, so Pythagoras gives
$$ \lVert v \rVert^2 = |c|^2\lVert u \rVert^2 + \lVert w \rVert^2 \ge |c|^2\lVert u \rVert^2 = \frac{|\langle u, v \rangle|^2}{\lVert u \rVert^2} . $$
Multiply by $\lVert u \rVert^2$ and take square roots. Equality holds if and only if $w = 0$, which says that $v = cu$ is a multiple of $u$.
:::

::: lean thm:cip-cauchy-schwarz
:::

This is the proof of A1 (@thm:orth-cauchy-schwarz) with $|c|^2$ in place of $c^2$. By @eq:cip-expand and $\operatorname{Re} a \le |a|$,
$$ \lVert u + v \rVert^2 \le \lVert u \rVert^2 + 2|\langle u, v \rangle| + \lVert v \rVert^2 \le \lVert u \rVert^2 + 2\lVert u \rVert\,\lVert v \rVert + \lVert v \rVert^2 = (\lVert u \rVert + \lVert v \rVert)^2 , $$
which is the triangle inequality.

## Polarization

The lengths of a few vectors give back the inner product. Over $\mathbb{R}$ two lengths suffice (@exr:cip-polarization-real). Over $\mathbb{C}$ we need four, one for each power of $i$.

::: proposition prop:cip-polarization (Polarization identity)
For all vectors $u$ and $v$ of a complex inner product space,
$$ \langle u, v \rangle = \frac14 \sum_{k=0}^{3} i^k\,\lVert i^k u + v \rVert^2 = \frac14\left( \lVert u + v \rVert^2 - \lVert v - u \rVert^2 + i\lVert iu + v \rVert^2 - i\lVert v - iu \rVert^2 \right) . $$
:::

::: proof
Put $a = \langle u, v \rangle$. By @eq:cip-expand and @eq:cip-first-slot, $\lVert i^k u + v \rVert^2 = \lVert u \rVert^2 + \lVert v \rVert^2 + i^{-k}a + i^k\overline{a}$. Multiply by $i^k$ and add over $k = 0, 1, 2, 3$. Since $\sum_k i^k = 0$ and $\sum_k i^{2k} = 0$, only $\sum_k a = 4a$ remains.
:::

::: lean prop:cip-polarization
:::

The identity has a use that @sec:cip-unitary needs. Let $T$ be a linear map with $\lVert Tv \rVert = \lVert v \rVert$ for every $v$. Then $\lVert T(i^k u + v) \rVert = \lVert i^k u + v \rVert$, so polarization gives $\langle Tu, Tv \rangle = \langle u, v \rangle$. A linear map that keeps lengths keeps inner products.

## Orthonormal bases and coordinates

A list $e_1, \dots, e_m$ is orthonormal when $\langle e_j, e_k \rangle$ is 1 for $j = k$ and 0 for $j \neq k$. As in A1, an orthonormal list is linearly independent. If $\sum_k c_ke_k = 0$, then $0 = \langle e_j, \sum_k c_ke_k \rangle = c_j$ for each $j$.

Let $e_1, \dots, e_n$ be an [[orthonormal-basis|orthonormal basis]] of $V$, and write $v = \sum_k c_ke_k$. The inner product with $e_j$ picks out one coefficient, $\langle e_j, v \rangle = c_j$, so
$$ v = \sum_{k=1}^{n} \langle e_k, v \rangle\,e_k . $$ {#eq:cip-coordinates}
The coordinates of $v$ are the inner products $\langle e_k, v \rangle$, with the basis vector in the first slot. The inner product of two vectors and the length follow from the coordinates:
$$ \langle u, v \rangle = \sum_{k=1}^{n} \overline{\langle e_k, u \rangle}\,\langle e_k, v \rangle, \qquad \lVert v \rVert^2 = \sum_{k=1}^{n} |\langle e_k, v \rangle|^2 . $$ {#eq:cip-parseval}
The second formula is [Parseval's identity]{.idx}. For the first, expand both vectors by @eq:cip-coordinates. So in orthonormal coordinates every complex inner product space of dimension $n$ looks like $\mathbb{C}^n$ with @eq:cip-standard.

::: check chk:cip-coordinates
In $\mathbb{C}^2$ the vectors $e_1 = (1, i)/\sqrt2$ and $e_2 = (1, -i)/\sqrt2$ are orthonormal. Find the coordinates of $v = (1, 0)$ in this basis.
:::

## Projection and Bessel's inequality

Let $U$ be a subspace with an orthonormal basis $e_1, \dots, e_m$. The orthogonal projection of $v$ on $U$ is
$$ P_Uv = \sum_{k=1}^{m} \langle e_k, v \rangle\,e_k . $$ {#eq:cip-projection}
Each $\langle e_j, v - P_Uv \rangle$ is 0, so $v - P_Uv$ is orthogonal to $U$. As in A1 (@thm:best-approximation), $P_Uv$ is the point of $U$ nearest to $v$.

::: proposition prop:cip-bessel (Bessel's inequality)
Let $e_1, \dots, e_m$ be an orthonormal list in a complex inner product space $V$. For each $v$ in $V$,
$$ \sum_{k=1}^{m} |\langle e_k, v \rangle|^2 \le \lVert v \rVert^2 , $$
with equality if and only if $v$ is in the span of $e_1, \dots, e_m$.
:::

::: proof
Let $U$ be the span of the list. By Pythagoras, $\lVert v \rVert^2 = \lVert P_Uv \rVert^2 + \lVert v - P_Uv \rVert^2$, and $\lVert P_Uv \rVert^2 = \sum_k |\langle e_k, v \rangle|^2$ by @eq:cip-parseval in $U$. Equality holds if and only if $v = P_Uv$.
:::

::: lean prop:cip-bessel
:::

Bessel's inequality matters in spaces of functions, where no finite part of the list $e_k$ of @ex:cip-functions is a basis. @sec:cip-fourier uses it there.

## Gram-Schmidt over $\mathbb{C}$

The [[gram-schmidt|Gram-Schmidt process]] of A1 (@alg:gram-schmidt) keeps its steps over $\mathbb{C}$. Each coefficient has the new basis vector in the first slot, as in @eq:cip-projection.

::: algorithm alg:cip-gram-schmidt (Gram-Schmidt over $\mathbb{C}$)
1. input: linearly independent vectors $a_1, \dots, a_n$ of a complex inner product space
2. for $j = 1, \dots, n$:
3. | $w_j \leftarrow a_j$
4. | for $k = 1, \dots, j - 1$:
5. | | $r_{kj} \leftarrow \langle q_k, a_j \rangle$
6. | | $w_j \leftarrow w_j - r_{kj}q_k$
7. | $r_{jj} \leftarrow \lVert w_j \rVert$
8. | $q_j \leftarrow w_j / r_{jj}$
9. return $q_1, \dots, q_n$ and the numbers $r_{kj}$
:::

Step 6 subtracts the projection of $a_j$ on the span of $q_1, \dots, q_{j-1}$. With the columns $a_j$ in $A$, the $q_j$ in $Q$ and the $r_{kj}$ in the upper triangular $R$, we get $A = QR$ and $Q^*Q = I$, the complex QR factorization.

::: example ex:cip-gram-schmidt (Two vectors of $\mathbb{C}^3$)
Take $a_1 = (1, i, 0)$ and $a_2 = (0, 1, 1)$. First, $\lVert a_1 \rVert^2 = 1 + |i|^2 = 2$, so $q_1 = (1, i, 0)/\sqrt2$. Next,
$$ r_{12} = \langle q_1, a_2 \rangle = \frac{1}{\sqrt2}\left(\overline{1} \cdot 0 + \overline{i} \cdot 1 + 0 \cdot 1\right) = \frac{-i}{\sqrt2} . $$
Then $w_2 = a_2 - r_{12}q_1 = (0, 1, 1) + \tfrac{i}{2}(1, i, 0) = (\tfrac{i}{2}, \tfrac12, 1)$. Its squared length is $\tfrac14 + \tfrac14 + 1 = \tfrac32$, so $r_{22} = \sqrt{3/2}$ and $q_2 = (i, 1, 2)/\sqrt6$. As a check, $\langle q_1, q_2 \rangle$ is a multiple of $\overline{1} \cdot i + \overline{i} \cdot 1 = i - i = 0$.
:::

::: pitfall pit:cip-gram-schmidt-order (The coefficient in the wrong order)
The coefficient $\langle a_j, q_k \rangle$ is the conjugate of the right number. In @ex:cip-gram-schmidt it gives $w' = a_2 - \tfrac{i}{\sqrt2}q_1 = (-\tfrac{i}{2}, \tfrac32, 1)$, and $\langle q_1, w' \rangle = -\sqrt2\,i \neq 0$. The error stays hidden when the coefficients are real, so test code on complex data.
:::

The Go package `cqr` runs the modified process: as soon as $q_j$ is known, it removes the part along $q_j$ from all later columns. In floating point this loses less orthogonality.

```go file=examples/A2/cqr/cqr.go region=gram-schmidt
for j := 0; j < n; j++ {
    v := cols[j] // a_j less its parts along q_0, ..., q_{j-1}
    size := cmat.Norm(v)
    if size <= tol*colNorm(a, j) {
        return nil, nil, ErrDependent
    }
    r[j][j] = complex(size, 0)
    qs[j] = make([]complex128, m)
    for i := range v {
        qs[j][i] = v[i] / complex(size, 0)
    }
    for k := j + 1; k < n; k++ { // remove the part along q_j
        c := cmat.Inner(qs[j], cols[k]) // <q_j, a_k>: q_j in the first slot
        r[j][k] = c
        for i := range cols[k] {
            cols[k][i] -= c * qs[j][i]
        }
    }
}
```

The tests check @ex:cip-gram-schmidt, $A = QR$ and $Q^*Q = I$ on random input, and the error for a dependent column.
