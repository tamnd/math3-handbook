---
title: Self-adjoint operators
---

A complex number $z$ is real when $\overline{z} = z$. For operators the adjoint plays the part of the conjugate, so the operators with $T^* = T$ should behave like real numbers. They do: their eigenvalues are real, and every operator splits into a "real part" and an "imaginary part" made of such operators. A1 proved the real form for [[symmetric-matrix|symmetric matrices]] (@thm:symmetric-real-eigenvalues).

## The definition

::: definition def:cip-self-adjoint (Self-adjoint operator)
An operator $T$ on a finite-dimensional complex inner product space is **self-adjoint** when $T^* = T$, that is, when $\langle Tu, v \rangle = \langle u, Tv \rangle$ for all $u$ and $v$. A square complex matrix $A$ with $A^* = A$ is a **Hermitian matrix**.
:::

::: lean def:cip-self-adjoint
:::

By @sec:cip-adjoint, an operator is self-adjoint if and only if its matrix in an orthonormal basis is Hermitian. A Hermitian matrix has a real diagonal, and $a_{jk} = \overline{a_{kj}}$. The map $-iD$ of @ex:cip-derivative is self-adjoint.

::: example ex:cip-hermitian-2 (A Hermitian matrix of order 2)
Let $A = \begin{pmatrix} 2 & 1 - i \\ 1 + i & 3 \end{pmatrix}$. The characteristic polynomial is
$$ (2 - \lambda)(3 - \lambda) - (1 - i)(1 + i) = \lambda^2 - 5\lambda + 6 - 2 = (\lambda - 1)(\lambda - 4) , $$
so the eigenvalues are 1 and 4, both real. The eigenvectors $u = (i - 1, 1)$ and $v = (1 - i, 2)$ are orthogonal:
$$ \langle u, v \rangle = \overline{(i - 1)}\,(1 - i) + \overline{1} \cdot 2 = (-1 - i)(1 - i) + 2 = -2 + 2 = 0 . $$
:::

## Real eigenvalues

Part 2 of the next theorem holds over $\mathbb{C}$ only.

::: theorem thm:cip-self-adjoint-real (Self-adjoint operators are real)
Let $T$ be an operator on a finite-dimensional complex inner product space $V$.

1. If $T$ is self-adjoint, then $\langle v, Tv \rangle$ is real for every $v$, every eigenvalue of $T$ is real, and eigenvectors of $T$ for different eigenvalues are orthogonal.
2. If $\langle v, Tv \rangle$ is real for every $v$, then $T$ is self-adjoint.
:::

::: proof
Part 1. For every $v$, $\overline{\langle v, Tv \rangle} = \langle Tv, v \rangle = \langle v, Tv \rangle$, so $\langle v, Tv \rangle$ is real. If $Tv = \lambda v$ with $v \neq 0$, then $\langle v, Tv \rangle = \lambda\lVert v \rVert^2$. This number and $\lVert v \rVert^2 > 0$ are real, so $\lambda$ is real. Let $Tu = \lambda u$ and $Tv = \mu v$ with $\lambda \neq \mu$, both real. Then
$$ \lambda\langle u, v \rangle = \overline{\lambda}\langle u, v \rangle = \langle Tu, v \rangle = \langle u, Tv \rangle = \mu\langle u, v \rangle , $$
so $(\lambda - \mu)\langle u, v \rangle = 0$, and $\langle u, v \rangle = 0$.

Part 2. For each operator $S$ and all $u$ and $w$, the polarization identity for operators holds:
$$ \langle u, Sw \rangle = \frac14\sum_{k=0}^{3} i^k\,\langle x_k, Sx_k \rangle, \qquad x_k = i^ku + w . $$ {#eq:cip-operator-polarization}
The proof is that of @prop:cip-polarization: expand, multiply by $i^k$ and add. Now apply @eq:cip-operator-polarization to $S = T$ and to $S = T^*$. For every $x$, $\langle x, T^*x \rangle = \langle Tx, x \rangle = \overline{\langle x, Tx \rangle} = \langle x, Tx \rangle$, because $\langle x, Tx \rangle$ is real. So the two right sides agree, and $\langle u, T^*w \rangle = \langle u, Tw \rangle$ for all $u$ and $w$. Thus $T^* = T$.
:::

::: lean thm:cip-self-adjoint-real
:::

In the same way, $\langle v, Tv \rangle = 0$ for every $v$ gives $T = 0$. Over $\mathbb{R}$ both facts fail: the quarter turn $R$ of $\mathbb{R}^2$ has $\langle v, Rv \rangle = 0$ for every $v$.

In quantum mechanics a measurable quantity is a self-adjoint operator $T$, and the average of many measurements in the state $v$ is $\langle v, Tv \rangle$. Part 1 says that this number is real, as a measured number must be [@vonneumann1932].

::: check chk:cip-self-adjoint
Which of these matrices are Hermitian? $\begin{pmatrix} 1 & i \\ i & 1 \end{pmatrix}$, $\begin{pmatrix} 0 & i \\ -i & 0 \end{pmatrix}$, $\begin{pmatrix} i & 0 \\ 0 & 1 \end{pmatrix}$.
:::

Chapter 9 shows that a Hermitian matrix is unitarily equivalent to a real diagonal matrix, the complex form of @thm:spectral-real of A1.

## Skew-adjoint operators

An operator with $T^* = -T$ is [skew-adjoint]{.idx}, and a matrix with $A^* = -A$ is [skew-Hermitian]{.idx}. $T$ is skew-adjoint if and only if $iT$ is self-adjoint, so its eigenvalues lie on the imaginary axis. The derivative $D$ of @ex:cip-derivative is skew-adjoint, with the eigenvalues $ik$.

## The Cartesian decomposition

Every complex number is $z = x + iy$ with $x = (z + \overline{z})/2$ and $y = (z - \overline{z})/(2i)$ real. The same formulas work for operators. Let $T$ be any operator and put
$$ A = \frac{T + T^*}{2}, \qquad B = \frac{T - T^*}{2i} . $$ {#eq:cip-cartesian}
Then $T = A + iB$, and both parts are self-adjoint. The split is unique, since $T = A + iB$ gives $T^* = A - iB$. This is the [Cartesian decomposition]{.idx} of $T$. In the same way, unitary operators play the part of the unit circle.

The eigenvalues of $T$ are not sums of those of $A$ and $iB$, as @fig:cip-hermitian-spectrum shows.

::: figure fig:cip-hermitian-spectrum {fig=a2-cip-hermitian-spectrum width=0.95}
The eigenvalues of a random complex matrix $T$ of order 6 and of its two parts. Left: the six eigenvalues of the Hermitian part $A$ (coloured dots) lie on the real axis, and the six eigenvalues of the skew-Hermitian part $iB$ (rings) lie on the imaginary axis. Right: the eigenvalues of $T = A + iB$ lie off both axes.
:::

## The numerical range

There is a set that the two parts do control. The [numerical range]{.idx} of $T$ is the set $W(T)$ of the numbers $\langle v, Tv \rangle$ for the unit vectors $v$. Since $\langle v, Av \rangle$ and $\langle v, Bv \rangle$ are real by @thm:cip-self-adjoint-real,
$$ \operatorname{Re}\langle v, Tv \rangle = \langle v, Av \rangle, \qquad \operatorname{Im}\langle v, Tv \rangle = \langle v, Bv \rangle . $$
On unit vectors, $\langle v, Av \rangle$ is the [[rayleigh-quotient|Rayleigh quotient]] of A1, with values between the extreme eigenvalues $a_1 \le a_2$ of $A$. So $W(T)$ lies in the box $[a_1, a_2] \times [b_1, b_2]$ made from $A$ and $B$. It also contains each eigenvalue of $T$.

::: example ex:cip-cartesian (A matrix and its two parts)
Let $T = \begin{pmatrix} 1 + i & 2 \\ 0 & 2 - i \end{pmatrix}$, with the eigenvalues $1 + i$ and $2 - i$. Then
$$ A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & -i \\ i & -1 \end{pmatrix} . $$
The eigenvalues of $A$ are $(3 \mp \sqrt5)/2$, and those of $B$ are $\mp\sqrt2$. @fig:cip-cartesian draws $W(T)$, a filled ellipse with the eigenvalues of $T$ as foci that touches all four sides of the box.
:::

::: figure fig:cip-cartesian {fig=a2-cip-cartesian width=0.8}
The numerical range $W(T)$ (coloured) of the matrix $T$ of @ex:cip-cartesian. It is an ellipse with the eigenvalues $\lambda_1 = 1 + i$ and $\lambda_2 = 2 - i$ of $T$ as foci. The dashed box has the eigenvalues $a_1$, $a_2$ of $A$ as its left and right sides and the eigenvalues $b_1$, $b_2$ of $B$ as its bottom and top.
:::

Toeplitz [@toeplitz1918] and Hausdorff [@hausdorff1919] proved that the numerical range of every operator is convex. @exr:cip-numerical-range leads you through the proof.
