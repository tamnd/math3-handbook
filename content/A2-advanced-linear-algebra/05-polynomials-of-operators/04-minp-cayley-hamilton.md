---
title: The Cayley-Hamilton theorem
---

The dimension count of the last section gives a killing polynomial of degree at most $n^2$. The truth is much better: the characteristic polynomial $\chi_A(x) = \det(xI - A)$, of degree $n$, kills $A$.

::: theorem thm:minp-cayley-hamilton (Cayley-Hamilton)
For each $n \times n$ matrix $A$ over a field $F$, $\chi_A(A) = 0$. So $m_A$ divides $\chi_A$, and $\deg m_A \leq n$. The same holds for an operator $T$ on a space of dimension $n$.
:::

::: lean thm:minp-cayley-hamilton
:::

For $n = 2$ the theorem says that $A^2 - (\operatorname{tr} A) A + (\det A) I = 0$, which you can check from the entries. For the matrix of the opening, $\operatorname{tr} A = 5$ and $\det A = -2$, and this is $A^2 = 5A + 2I$.

::: pitfall pit:minp-fake-proof (Putting A into the determinant)
"Set $x = A$ in $\det(xI - A)$ to get $\det(AI - A) = \det 0 = 0$." This is not a proof. The number $\det(AI - A)$ is a scalar, while $\chi_A(A)$ is a matrix. The entries of $xI - A$ are polynomials in a scalar variable $x$, and we cannot put a matrix in the place of $x$ inside the entries and then take the determinant.
:::

The proof uses the adjugate. In A1 we proved $M \operatorname{adj}(M) = \det(M) I$ for a matrix over a field (A1, @prop:adjugate). The proof used only cofactor expansion, that is, sums and products of the entries. So the identity holds for matrices whose entries are polynomials in $x$, because these entries add and multiply by the same rules.

::: proof
Let $B(x) = \operatorname{adj}(xI - A)$. Each entry of $B(x)$ is a cofactor of $xI - A$, a determinant of size $n - 1$, so it is a polynomial of degree at most $n - 1$. Collect the coefficients of each power of $x$ into a matrix:
$$ B(x) = B_0 + B_1 x + \dots + B_{n-1} x^{n-1}, $$
with $B_k$ matrices over $F$. Write $\chi_A(x) = c_0 + c_1 x + \dots + c_{n-1} x^{n-1} + x^n$. The identity $(xI - A) B(x) = \chi_A(x) I$ holds for the polynomial entries. Compare the coefficients of each power of $x$ on the two sides:
$$ -AB_0 = c_0 I, \qquad B_{k-1} - AB_k = c_k I \;\; (1 \leq k \leq n - 1), \qquad B_{n-1} = I. $$
Multiply the equation for $x^k$ on the left by $A^k$, and add all of them:
$$ -AB_0 + (AB_0 - A^2 B_1) + (A^2 B_1 - A^3 B_2) + \dots + A^n B_{n-1} = c_0 I + c_1 A + \dots + c_{n-1} A^{n-1} + A^n. $$
On the left each term cancels the next (@fig:minp-cayley-hamilton-2x2), and the sum is $0$. The right side is $\chi_A(A)$. The other claims follow from @thm:minp-minimal-polynomial and from the matrix of $T$ in a basis.
:::

::: figure fig:minp-cayley-hamilton-2x2 {fig=a2-minp-cayley-hamilton-2x2 width=0.85}
The proof for $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, with $n = 2$. The rows are the equations for $x^0$, $x^1$ and $x^2$, multiplied by $I$, $A$ and $A^2$. On the left, each product cancels the one in the next row; on the right the sum is $\chi_A(A) = A^2 - 5A - 2I$.
:::

The theorem is named after Arthur Cayley, who stated it in 1858 and checked it for $2 \times 2$ and $3 \times 3$ matrices, and after William Rowan Hamilton, who found a case of it for quaternions. Ferdinand Georg Frobenius gave the first proof for each $n$ in 1878 (see the notes).

## Consequences

The minimal polynomial and the characteristic polynomial have the same roots in $F$: both have the eigenvalues as roots, by @thm:minp-minimal-polynomial and A1. When $\chi_T$ splits, with distinct eigenvalues $\lambda_1, \dots, \lambda_k$, the minimal polynomial must be
$$ \chi_T = \prod_{i=1}^{k} (x - \lambda_i)^{a_i}, \qquad m_T = \prod_{i=1}^{k} (x - \lambda_i)^{e_i}, \qquad 1 \leq e_i \leq a_i, $$
where $a_i$ is the algebraic multiplicity of $\lambda_i$. Chapter 6 shows that $e_i$ is the size of the largest Jordan block for $\lambda_i$. In general, each irreducible factor of $\chi_T$ divides $m_T$ (@exr:minp-same-factors).

The theorem also computes. If $\chi_A = c_0 + c_1 x + \dots + x^n$, then $c_0 = \chi_A(0) = \det(-A) = (-1)^n \det A$. When $A$ is invertible, $c_0 \neq 0$, and
$$ A(c_1 I + c_2 A + \dots + A^{n-1}) = -c_0 I \quad \text{gives} \quad A^{-1} = -\frac{1}{c_0}\left(c_1 I + c_2 A + \dots + A^{n-1}\right). $$
So $A^{-1}$ is a polynomial in $A$. The same works with $m_A$ in place of $\chi_A$, and gives a polynomial of smaller degree when $m_A \neq \chi_A$.

High powers reduce in the same way. To find $A^N$, divide $x^N$ by $m_A$ (or by $\chi_A$): $x^N = q(x) m_A(x) + r(x)$ with $\deg r < \deg m_A$. Then $A^N = q(A) m_A(A) + r(A) = r(A)$.

::: example ex:minp-power (The hundredth power of a shear)
Let $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, with $m_A = (x - 1)^2$. Divide $x^{100}$ by $(x - 1)^2$. The remainder $r(x) = \alpha + \beta x$ satisfies $r(1) = 1$, the value of $x^{100}$ at $1$. Differentiate $x^{100} = q(x)(x - 1)^2 + r(x)$ and set $x = 1$: $\beta = r'(1) = 100$. So $r(x) = 100x - 99$, and
$$ A^{100} = 100A - 99I = \begin{bmatrix} 1 & 100 \\ 0 & 1 \end{bmatrix}. $$
:::

The method of the example works whenever $m_A$ splits: at a root $\lambda$ of multiplicity $e$, the remainder $r$ agrees with $x^N$ in its value and its first $e - 1$ derivatives. Chapter 6 uses this for $e^{tA}$.

::: check chk:minp-cayley-hamilton
Use the Cayley-Hamilton theorem to write $A^{-1}$ as a polynomial in $A$ for $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$, and check the answer.
:::
