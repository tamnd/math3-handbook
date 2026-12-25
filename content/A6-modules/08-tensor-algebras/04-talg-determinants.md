---
title: Determinants over a commutative ring
---

## The determinant from the top power

Let $A$ be an $n \times n$ matrix over $R$. The map $(x_1, \dots, x_k) \mapsto Ax_1 \wedge \dots \wedge Ax_k$ is alternating, so it gives a linear map $\Lambda^k(A)$ on $\Lambda^k(R^n)$, and $\Lambda^k(AB) = \Lambda^k(A)\Lambda^k(B)$. The module $\Lambda^n(R^n)$ is free with the basis $e_{1 \dots n} = e_1 \wedge \dots \wedge e_n$.

::: proposition prop:talg-det-top (The determinant on the top power) {lean="none: this library has not stated the formula for the wedge product yet"}
For each $n \times n$ matrix $A$ over $R$,
$$ Ae_1 \wedge Ae_2 \wedge \dots \wedge Ae_n = (\det A)\, e_1 \wedge e_2 \wedge \dots \wedge e_n . $$ {#eq:talg-det-top}
So $\det(AB) = \det A \det B$ for all $n \times n$ matrices $A$ and $B$ over $R$.
:::

::: proof
Expand with $Ae_j = \sum_i a_{ij} e_i$. The terms with a repeated $e_i$ are $0$, and $e_{\sigma(1)} \wedge \dots \wedge e_{\sigma(n)} = \operatorname{sgn}(\sigma)\, e_{1 \dots n}$. So the coefficient is $\sum_\sigma \operatorname{sgn}(\sigma) a_{\sigma(1)1} \cdots a_{\sigma(n)n}$, which is @eq:det-formula with $\sigma^{-1}$ for $\sigma$. Then $\Lambda^n(AB) = \Lambda^n(A)\Lambda^n(B)$ gives the product rule.
:::

This is @thm:wedge-det-top over a ring, and unlike @thm:det-product it uses no division.

## The adjugate

The adjugate of @def:adjugate makes sense over $R$.

::: proposition prop:talg-adjugate (The adjugate over a ring)
For each $n \times n$ matrix $A$ over a commutative ring $R$,
$$ A \operatorname{adj}(A) = \operatorname{adj}(A) A = (\det A)\, I . $$ {#eq:talg-adjugate}
:::

::: proof
Let $X = (x_{ij})$ be the matrix of variables over $P = \mathbb{Z}[x_{11}, \dots, x_{nn}]$. Each entry $g$ of $X \operatorname{adj}(X) - (\det X) I$ is a polynomial that vanishes at each integer point, by @prop:adjugate over $\mathbb{Q}$. So $g = 0$, by @thm:pring-roots and induction on the number of variables. Now apply the homomorphism $P \to R$ with $x_{ij} \mapsto a_{ij}$ (@prop:pring-universal, applied once for each variable). The other product is the same.
:::

::: lean prop:talg-adjugate
:::

::: proposition prop:talg-det-unit (Invertible matrices)
An $n \times n$ matrix $A$ over $R$ is invertible exactly when $\det A$ is a unit of $R$. Then $A^{-1} = (\det A)^{-1} \operatorname{adj}(A)$.
:::

::: proof
If $AB = I$, then $\det A \det B = \det I = 1$ by @prop:talg-det-top, so $\det A$ is a unit. If $\det A$ is a unit $u$, then $u^{-1} \operatorname{adj}(A)$ is a two-sided inverse of $A$ by @eq:talg-adjugate.
:::

::: lean prop:talg-det-unit
:::

::: example ex:talg-adjugate-zt (A matrix over $\mathbb{Z}[t]$)
Let
$$ A = \begin{bmatrix} t & 1 & 0 \\ 0 & t & 1 \\ 1 & 0 & t \end{bmatrix} , \qquad \operatorname{adj}(A) = \begin{bmatrix} t^2 & -t & 1 \\ 1 & t^2 & -t \\ -t & 1 & t^2 \end{bmatrix} . $$
The first row gives $\det A = t \cdot t^2 - 1 \cdot (0 - 1) = t^3 + 1$, and @fig:talg-adjugate checks @eq:talg-adjugate. The units of $\mathbb{Z}[t]$ are $\pm 1$, so $A$ is not invertible. At $t = 0$ it is a permutation matrix with the inverse $\operatorname{adj}(A)$; at $t = 1$ the determinant is $2$, so it is invertible over $\mathbb{Q}$ but not over $\mathbb{Z}$.
:::

::: figure fig:talg-adjugate {fig=a6-talg-adjugate width=0.95}
The product $A \operatorname{adj}(A)$ for @ex:talg-adjugate-zt. Off the diagonal the terms cancel, as marked for the entry $(1, 2)$.
:::

## Cayley-Hamilton over a ring

The characteristic polynomial $\chi_A(x) = \det(xI - A)$ (@def:characteristic-polynomial) is monic of degree $n$. Volume A4 proved @thm:canf-cayley-hamilton over a field; the adjugate gives it over each commutative ring.

::: theorem thm:talg-cayley-hamilton (Cayley-Hamilton over a commutative ring)
Let $A$ be an $n \times n$ matrix over $R$, with $\chi_A(x) = x^n + c_{n-1}x^{n-1} + \dots + c_0$. Then
$$ \chi_A(A) = A^n + c_{n-1} A^{n-1} + \dots + c_1 A + c_0 I = 0 . $$
:::

::: proof
Apply @prop:talg-adjugate over the ring $R[x]$ to the matrix $xI - A$:
$$ (xI - A)\, B(x) = \chi_A(x)\, I , \qquad B(x) = \operatorname{adj}(xI - A) . $$
The entries of $B(x)$ have degree at most $n - 1$. Write $B(x) = \sum_{k=0}^{n-1} B_k x^k$, and put $B_{-1} = B_n = 0$ and $c_n = 1$. Compare the coefficients of $x^k$:
$$ B_{k-1} - AB_k = c_k I \qquad (0 \leq k \leq n) . $$
Multiply by $A^k$ on the left and add; the sum telescopes:
$$ \chi_A(A) = \sum_{k=0}^{n} c_k A^k = \sum_{k=0}^{n} \left( A^k B_{k-1} - A^{k+1} B_k \right) = A^0 B_{-1} - A^{n+1} B_n = 0 . $$
:::

::: lean thm:talg-cayley-hamilton
:::

For $A$ in @ex:talg-adjugate-zt, $\chi_A(x) = (x - t)^3 - 1$, so $(A - tI)^3 = I$: indeed $A - tI$ is the matrix of a $3$-cycle.

## Onto maps of finitely generated modules

::: proposition prop:talg-surjective-injective (Onto implies injective)
Let $M$ be a finitely generated $R$-module and $f: M \to M$ an $R$-linear map that is onto. Then $f$ is injective, so it is an isomorphism.
:::

::: proof
Make $M$ an $R[x]$-module by $x \cdot m = f(m)$. Let $m_1, \dots, m_n$ generate $M$. Since $f$ is onto, $m_i = \sum_j b_{ij} x \cdot m_j$ for some $b_{ij} \in R$. With $P = (b_{ij}x)$, $(I - P)$ kills the column of the $m_j$. Multiply by $\operatorname{adj}(I - P)$: $\det(I - P)\, m_j = 0$ by @eq:talg-adjugate. Now $\det(I - P) = 1 + x q(x)$, so $m + q(f)(f(m)) = 0$ for each $m$. If $f(m) = 0$, then $m = 0$.
:::

::: lean prop:talg-surjective-injective
:::

Multiplication by $p$ on the Prüfer group of @prop:injf-prufer is onto with a kernel of $p$ elements: that group is not finitely generated. Multiplication by $2$ on $\mathbb{Z}$ is injective and not onto. As a corollary, $n$ elements that generate $R^n$ form a basis.

::: check chk:talg-determinants
1. Over $\mathbb{Z}/6$, is $\begin{bmatrix} 1 & 2 \\ 3 & 1 \end{bmatrix}$ invertible? Is $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$?
2. Write down $\chi_A$ and check $\chi_A(A) = 0$ for $A = \begin{bmatrix} 0 & 1 \\ t & 0 \end{bmatrix}$ over $\mathbb{Z}[t]$.
3. Let $f$ be the map on $\bigoplus_{i \geq 1} \mathbb{Z}$ with $f(e_1) = 0$ and $f(e_{i+1}) = e_i$. Show that $f$ is onto and not injective. Which condition of @prop:talg-surjective-injective fails?
:::
