---
title: Symmetric powers
---

A $k$-linear map $f : V^k \to W$ is symmetric if $f(v_{\sigma(1)}, \dots, v_{\sigma(k)}) = f(v_1, \dots, v_k)$ for every permutation $\sigma$. The dot product on $\mathbb{R}^n$ is an example. The construction of the exterior power works for these maps too, and the space that comes out is a space of polynomials.

::: definition def:wedge-symmetric-power (Symmetric power)
Let $V$ be a vector space over $F$ and $k \ge 1$. A **symmetric power** $S^k V$ is a vector space with a symmetric $k$-linear map $V^k \to S^k V$, written $(v_1, \dots, v_k) \mapsto v_1 v_2 \cdots v_k$. It has this universal property: for every vector space $W$ and every symmetric $k$-linear map $f : V^k \to W$ there is exactly one linear map $L : S^k V \to W$ with $L(v_1 \cdots v_k) = f(v_1, \dots, v_k)$ for all $v_1, \dots, v_k$. We set $S^0 V = F$.
:::

::: lean def:wedge-symmetric-power
:::

The construction is the one of @prop:wedge-construction with another subspace: $S^k V$ is the quotient of $V^{\otimes k}$ by the span of the differences $\cdots \otimes v_i \otimes \cdots \otimes v_j \otimes \cdots - \cdots \otimes v_j \otimes \cdots \otimes v_i \otimes \cdots$, where the dots stand for the same vectors on both sides. The proof is the same, and @exr:wedge-symmetric-construction asks you to write it out. In $S^k V$ the factors commute, so a product of basis vectors depends only on how many times each $e_i$ appears. For $a = (a_1, \dots, a_n)$ with $a_i \ge 0$ we write $e^a = e_1^{a_1} \cdots e_n^{a_n}$ for the product with $a_i$ factors $e_i$.

::: theorem thm:wedge-symmetric-basis (Basis of the symmetric power) {lean="none: Mathlib has the symmetric power, but not its basis of monomials or its dimension"}
Let $e_1, \dots, e_n$ be a basis of $V$ and $k \ge 0$. The elements $e^a$ with $a_1 + \dots + a_n = k$ form a basis of $S^k V$, and
$$ \dim S^k V = \binom{n + k - 1}{k} . $$
The linear map $S^k V \to F[x_1, \dots, x_n]$ with $e^a \mapsto x_1^{a_1} \cdots x_n^{a_n}$ is an isomorphism onto the homogeneous polynomials of degree $k$.
:::

::: proof
Expand $v_1 \cdots v_k$ by linearity: each term is a multiple of some $e^a$, so the $e^a$ span $S^k V$. For the independence, send $v \in V$ to the linear polynomial $\ell_v = \sum_i v_i x_i$, where $v_i$ are the coordinates of $v$. The product $\ell_{v_1} \cdots \ell_{v_k}$ is $k$-linear and symmetric, so it gives a linear map $L$ on $S^k V$, which sends $e^a$ to the monomial $x_1^{a_1} \cdots x_n^{a_n}$, and distinct monomials are linearly independent in the polynomial ring. So the $e^a$ are independent, and $L$ is an isomorphism onto the homogeneous polynomials of degree $k$. An $a$ with $a_1 + \dots + a_n = k$ is a row of $k$ balls and $n - 1$ walls, so there are $\binom{n + k - 1}{k}$ of them.
:::

Unlike $\Lambda^k V$, the space $S^k V$ is not 0 for any $k$, since $e_1^k \ne 0$. @fig:wedge-symmetric compares the two powers for $n = 3$.

::: figure fig:wedge-symmetric {fig=a2-wedge-symmetric width=1}
(a) The basis of $S^3 F^3$: the ten monomials $x^a y^b z^c$ with $a + b + c = 3$, in a triangle with $x^3$, $y^3$ and $z^3$ at the corners. (b) The dimensions of $S^k F^3$ and $\Lambda^k F^3$ for $k = 0, \dots, 5$. The first are $\binom{k + 2}{2} = 1, 3, 6, 10, 15, 21$; the second are $\binom{3}{k} = 1, 3, 3, 1, 0, 0$.
:::

## Quadratic forms

A symmetric bilinear form $b$ on $V$ is the same as a linear form on $S^2 V$, and its quadratic form $q(v) = b(v, v)$ is the value of that linear form on $v^2 \in S^2 V$. In coordinates, $q(x) = x^{\mathsf T} B x$ with the symmetric matrix $B = [b(e_i, e_j)]$, which is a [[quadratic-form|quadratic form]] of A1 (@def:quadratic-form) when $F = \mathbb{R}$.

If $1 + 1 \ne 0$ in $F$, then $q$ gives back $b$:
$$ b(u, v) = \tfrac{1}{2} \big( q(u + v) - q(u) - q(v) \big) . $$ {#eq:wedge-polarization}
This is the expansion $(u + v)^2 = u^2 + 2uv + v^2$ in $S^2 V$. Over $\mathbb{F}_2$ it fails: the forms $b(x, y) = x_1 y_2 + x_2 y_1$ and $b = 0$ on $\mathbb{F}_2^2$ have the same quadratic form $q(x) = 2 x_1 x_2 = 0$.

## Two halves of the tensor square

For $k = 2$ both powers are quotients of $V \otimes V$, and if $1 + 1 \ne 0$ they split it. Let $\tau$ be the swap $u \otimes v \mapsto v \otimes u$ of @exr:tp-sym-alt, and let $\mathrm{Sym}$ and $\mathrm{Alt}$ be the tensors with $\tau t = t$ and $\tau t = -t$.

::: proposition prop:wedge-tensor-square (The tensor square splits) {lean="none: Mathlib has no splitting of the tensor square into its symmetric and alternating parts"}
If $1 + 1 \ne 0$ in $F$, then $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$. The quotient map $V \otimes V \to \Lambda^2 V$ maps $\mathrm{Alt}$ isomorphically onto $\Lambda^2 V$ and has the kernel $\mathrm{Sym}$, and the quotient map $V \otimes V \to S^2 V$ maps $\mathrm{Sym}$ isomorphically onto $S^2 V$ and has the kernel $\mathrm{Alt}$. In dimensions, $n^2 = \binom{n + 1}{2} + \binom{n}{2}$.
:::

::: proof
Every tensor is $t = \frac{1}{2}(t + \tau t) + \frac{1}{2}(t - \tau t)$, and a tensor in both parts has $t = -t$, so $t = 0$. By @prop:wedge-construction the kernel of $V \otimes V \to \Lambda^2 V$ is spanned by the tensors $v \otimes v$. They lie in $\mathrm{Sym}$, and they span it, since $u \otimes v + v \otimes u = (u + v) \otimes (u + v) - u \otimes u - v \otimes v$. So the kernel is $\mathrm{Sym}$, and the map is an isomorphism on $\mathrm{Alt}$. The kernel of $V \otimes V \to S^2 V$ is spanned by the $u \otimes v - v \otimes u$, which span $\mathrm{Alt}$, and the same argument applies.
:::

In matrices, with $u \otimes v$ read as $u v^{\mathsf T}$ as in Chapter 11, the swap is the transpose, and the proposition is the split of a square matrix into a symmetric part and a skew-symmetric part, $M = \frac{1}{2}(M + M^{\mathsf T}) + \frac{1}{2}(M - M^{\mathsf T})$. For $k \ge 3$ the symmetric and the alternating tensors no longer fill $V^{\otimes k}$.

::: check chk:wedge-symmetric
1. Find $\dim S^2 F^3$ and $\dim S^3 F^2$, and list the basis elements $e^a$ of $S^2 F^3$.
2. Which symmetric matrix belongs to the quadratic form $q(x) = x_1^2 + 4 x_1 x_2 + 3 x_2^2$?
3. Split $M = \begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$ into a symmetric and a skew-symmetric part.
:::
