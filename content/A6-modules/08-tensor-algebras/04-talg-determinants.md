---
title: Determinants over a commutative ring
---

## The determinant from the top power

Let $A$ be an $n \times n$ matrix over $R$. The map $(x_1, \dots, x_k) \mapsto Ax_1 \wedge \dots \wedge Ax_k$ is $k$-linear and alternating. So it gives a linear map $\Lambda^k(A): \Lambda^k(R^n) \to \Lambda^k(R^n)$ with $x_1 \wedge \dots \wedge x_k \mapsto Ax_1 \wedge \dots \wedge Ax_k$. Also $\Lambda^k(AB) = \Lambda^k(A)\Lambda^k(B)$. For $k = n$, the module $\Lambda^n(R^n)$ is free of rank $1$ with the basis $e_{1 \dots n} = e_1 \wedge \dots \wedge e_n$.

::: proposition prop:talg-det-top (The determinant on the top power)
For each $n \times n$ matrix $A$ over $R$,
$$ Ae_1 \wedge Ae_2 \wedge \dots \wedge Ae_n = (\det A)\, e_1 \wedge e_2 \wedge \dots \wedge e_n . $$ {#eq:talg-det-top}
So $\det(AB) = \det A \det B$ for all $n \times n$ matrices $A$ and $B$ over $R$.
:::

::: proof
Put $Ae_j = \sum_i a_{ij} e_i$ and expand the product. A term with a repeated $e_i$ is $0$. The other terms are $a_{\sigma(1)1} \cdots a_{\sigma(n)n}\, e_{\sigma(1)} \wedge \dots \wedge e_{\sigma(n)}$ for the permutations $\sigma$. Sort the factors by swaps of neighbours: $e_{\sigma(1)} \wedge \dots \wedge e_{\sigma(n)} = \operatorname{sgn}(\sigma)\, e_{1 \dots n}$. So the coefficient is $\sum_\sigma \operatorname{sgn}(\sigma) a_{\sigma(1)1} \cdots a_{\sigma(n)n}$. Replace $\sigma$ by $\sigma^{-1}$, which has the same sign, to get @eq:det-formula. For the product rule, $\Lambda^n(AB) = \Lambda^n(A)\Lambda^n(B)$ multiplies $e_{1 \dots n}$ by $\det(AB)$ on the left and by $\det A \det B$ on the right.
:::

This is @thm:wedge-det-top over a ring. The proof of @thm:det-product in Volume A1 used division. This proof uses none.

## The adjugate

The adjugate of @def:adjugate uses only determinants of submatrices, so it makes sense over $R$.

::: proposition prop:talg-adjugate (The adjugate over a ring)
For each $n \times n$ matrix $A$ over a commutative ring $R$,
$$ A \operatorname{adj}(A) = \operatorname{adj}(A) A = (\det A)\, I . $$ {#eq:talg-adjugate}
:::

::: proof
Let $X = (x_{ij})$ be the matrix of $n^2$ variables over the ring $P = \mathbb{Z}[x_{11}, \dots, x_{nn}]$. Each entry of $X \operatorname{adj}(X) - (\det X) I$ is a polynomial $g \in P$. For integers $c_{ij}$, put $g(c)$ for the value of $g$ at $x_{ij} = c_{ij}$. Then $g(c)$ is an entry of $C \operatorname{adj}(C) - (\det C) I$ for the integer matrix $C = (c_{ij})$. This is $0$ by @prop:adjugate over $\mathbb{Q}$. A polynomial over $\mathbb{Z}$ that vanishes at all integer points is $0$. For one variable this is @thm:pring-roots, and for more variables use induction on the number of variables. So $g = 0$. Now send $x_{ij} \mapsto a_{ij}$ by @prop:pring-universal. This homomorphism $P \to R$ takes $\det X$ to $\det A$ and $\operatorname{adj}(X)$ to $\operatorname{adj}(A)$, since they are polynomials in the entries. The other product is the same.
:::

The proof transfers an identity from $\mathbb{Q}$ to all commutative rings. It works for each identity between polynomials in the entries of matrices.

::: proposition prop:talg-det-unit (Invertible matrices)
An $n \times n$ matrix $A$ over $R$ is invertible exactly when $\det A$ is a unit of $R$. Then $A^{-1} = (\det A)^{-1} \operatorname{adj}(A)$.
:::

::: proof
If $AB = I$, then $\det A \det B = \det I = 1$ by @prop:talg-det-top, so $\det A$ is a unit. If $\det A$ is a unit $u$, then $u^{-1} \operatorname{adj}(A)$ is a two-sided inverse of $A$ by @eq:talg-adjugate.
:::

So if $AB = I$ for square matrices over $R$, then $\det A$ is a unit and $BA = I$ too.

::: example ex:talg-adjugate-zt (A matrix over $\mathbb{Z}[t]$)
Let
$$ A = \begin{bmatrix} t & 1 & 0 \\ 0 & t & 1 \\ 1 & 0 & t \end{bmatrix} , \qquad \operatorname{adj}(A) = \begin{bmatrix} t^2 & -t & 1 \\ 1 & t^2 & -t \\ -t & 1 & t^2 \end{bmatrix} . $$
Expand along the first row to get $\det A = t \cdot t^2 - 1 \cdot (0 - 1) = t^3 + 1$. @fig:talg-adjugate checks that $A \operatorname{adj}(A) = (t^3 + 1) I$. The units of $\mathbb{Z}[t]$ are $\pm 1$, so $A$ is not invertible over $\mathbb{Z}[t]$. Send $t \mapsto 0$: the matrix becomes a permutation matrix with determinant $1$, and its inverse is $\operatorname{adj}(A)$ at $t = 0$. Send $t \mapsto 1$: the determinant is $2$, so the integer matrix is not invertible over $\mathbb{Z}$, but it is invertible over $\mathbb{Q}$.
:::

::: figure fig:talg-adjugate {fig=a6-talg-adjugate width=0.95}
The product $A \operatorname{adj}(A)$ for the matrix of @ex:talg-adjugate-zt. Each entry of the product is a row of $A$ against a column of $\operatorname{adj}(A)$. The diagonal entries are $t^3 + 1$. Off the diagonal the two terms cancel, as marked for the entry $(1, 2)$: $t \cdot (-t) + 1 \cdot t^2 = 0$.
:::

## Cayley-Hamilton over a ring

The characteristic polynomial $\chi_A(x) = \det(xI - A)$ of @def:characteristic-polynomial is a monic polynomial of degree $n$ in $R[x]$. Volume A4 proved @thm:canf-cayley-hamilton over a field from the invariant factors. The adjugate gives a proof over each commutative ring.

::: theorem thm:talg-cayley-hamilton (Cayley-Hamilton over a commutative ring)
Let $A$ be an $n \times n$ matrix over $R$, with $\chi_A(x) = x^n + c_{n-1}x^{n-1} + \dots + c_0$. Then
$$ \chi_A(A) = A^n + c_{n-1} A^{n-1} + \dots + c_1 A + c_0 I = 0 . $$
:::

::: proof
Apply @prop:talg-adjugate over the ring $R[x]$ to the matrix $xI - A$:
$$ (xI - A)\, B(x) = \chi_A(x)\, I , \qquad B(x) = \operatorname{adj}(xI - A) . $$
The entries of $B(x)$ are minors of size $n - 1$, so they have degree at most $n - 1$. Write $B(x) = \sum_{k=0}^{n-1} B_k x^k$ with matrices $B_k$ over $R$, and put $B_{-1} = B_n = 0$ and $c_n = 1$. Compare the coefficients of $x^k$ on both sides:
$$ B_{k-1} - AB_k = c_k I \qquad (0 \leq k \leq n) . $$
Multiply the equation for $k$ by $A^k$ on the left and add:
$$ \chi_A(A) = \sum_{k=0}^{n} c_k A^k = \sum_{k=0}^{n} \left( A^k B_{k-1} - A^{k+1} B_k \right) = A^0 B_{-1} - A^{n+1} B_n = 0 . $$
The sum telescopes, since the term $A^{k+1}B_k$ of index $k$ cancels the term of index $k + 1$.
:::

For $A$ in @ex:talg-adjugate-zt, $xI - A$ has the determinant $\chi_A(x) = (x - t)^3 - 1$. So $(A - tI)^3 = I$. Indeed $A - tI$ is the permutation matrix of a $3$-cycle.

## Onto maps of finitely generated modules

The same trick with the adjugate proves a fact about modules. A module that is not free has no determinant, but a matrix over a larger ring does the job.

::: proposition prop:talg-surjective-injective (Onto implies injective)
Let $M$ be a finitely generated $R$-module and $f: M \to M$ an $R$-linear map that is onto. Then $f$ is injective, so it is an isomorphism.
:::

::: proof
Make $M$ an $R[x]$-module by $x \cdot m = f(m)$, as in Volume A4. Let $m_1, \dots, m_n$ generate $M$. Since $f$ is onto, $m_i = f(u_i)$ for some $u_i = \sum_j b_{ij} m_j$, so $m_i = \sum_j b_{ij} x \cdot m_j$. Let $P$ be the matrix with the entries $p_{ij} = b_{ij}x$ in $R[x]$. Then $(I - P)$ times the column of the $m_j$ is $0$. Multiply on the left by $\operatorname{adj}(I - P)$ and use @eq:talg-adjugate: $\det(I - P)\, m_j = 0$ for each $j$. Each entry of $P$ is a multiple of $x$, so $\det(I - P) = 1 + x q(x)$ for some $q \in R[x]$. Thus $m + q(f)(f(m)) = 0$ for each $m \in M$. If $f(m) = 0$, then $m = 0$.
:::

Both conditions matter. Multiplication by $p$ on the Prüfer group $\mathbb{Z}(p^\infty)$ of @prop:injf-prufer is onto, but its kernel has $p$ elements. That group is not finitely generated. Multiplication by $2$ on $\mathbb{Z}$ is injective but not onto, so the converse of @prop:talg-surjective-injective fails.

As a corollary, $n$ elements $v_1, \dots, v_n$ that generate $R^n$ form a basis. Indeed the map $R^n \to R^n$ with $e_i \mapsto v_i$ is onto, so it is injective.

::: check chk:talg-determinants
1. Over $\mathbb{Z}/6$, is $\begin{bmatrix} 1 & 2 \\ 3 & 1 \end{bmatrix}$ invertible? Is $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$?
2. Write down $\chi_A$ and check $\chi_A(A) = 0$ for $A = \begin{bmatrix} 0 & 1 \\ t & 0 \end{bmatrix}$ over $\mathbb{Z}[t]$.
3. Let $f$ be the map on $\bigoplus_{i \geq 1} \mathbb{Z}$ with $f(e_1) = 0$ and $f(e_{i+1}) = e_i$. Show that $f$ is onto and not injective. Which condition of @prop:talg-surjective-injective fails?
:::
