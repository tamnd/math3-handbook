---
title: Solutions
---

## Check yourself

::: answer chk:minp-polynomials
$x^4 - 1 = (x - 1)(x^3 + x^2 + x + 1) + 0$, so the algorithm stops after one division, and the gcd is $x^3 + x^2 + x + 1$. Over $\mathbb{F}_2$, $x^3 + x + 1$ takes the value $1$ at $0$ and at $1$. It has degree $3$ and no root, so it is irreducible.
:::

::: answer chk:minp-evaluation
$A^2 = \begin{bmatrix} 1 & 3 \\ 0 & 4 \end{bmatrix}$, so $A^2 - 3A = \begin{bmatrix} -2 & 0 \\ 0 & -2 \end{bmatrix}$. Also $A(A - 3I) = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix} \begin{bmatrix} -2 & 1 \\ 0 & -1 \end{bmatrix} = \begin{bmatrix} -2 & 0 \\ 0 & -2 \end{bmatrix}$. The eigenvalues $1$ and $2$ of $A$ go to $p(1) = p(2) = -2$.
:::

::: answer chk:minp-minimal-polynomial
$P^2 = P$ and $P$ is not scalar, so $m_P = x^2 - x$. The matrix $\operatorname{diag}(1, -1, 1)$ is killed by $(x - 1)(x + 1)$ and is not scalar, so its minimal polynomial is $x^2 - 1$.
:::

::: answer chk:minp-cayley-hamilton
$\chi_A = x^2 - 3x + 1$, so $A^2 - 3A + I = 0$ and $A(3I - A) = I$. Thus $A^{-1} = 3I - A = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$, and $AA^{-1} = I$ checks.
:::

::: answer chk:minp-primary
Bézout: $(x - 1) - (x - 2) = 1$. For the factor $x - 1$, take $q = x - 2$ and $s = -1$: $E_1 = 2I - A = \begin{bmatrix} 1 & -1 \\ 0 & 0 \end{bmatrix}$, with image the line of $e_1$. For $x - 2$: $E_2 = A - I = \begin{bmatrix} 0 & 1 \\ 0 & 1 \end{bmatrix}$, with image the line of $(1, 1)$. These are the eigenlines for $1$ and $2$.
:::

::: answer chk:minp-diagonalizable
$\operatorname{diag}(2, 3)$: yes, $m = (x - 2)(x - 3)$. The second matrix: no, $m = (x - 2)^2$, since it is not $2I$. The swap: yes, $m = x^2 - 1 = (x - 1)(x + 1)$. A matrix with $A^3 = A$: yes, $m$ divides $x(x - 1)(x + 1)$, which has distinct real roots.
:::

::: answer chk:minp-jordan-chevalley
$S = 3I$ and $N = A - 3I = \begin{bmatrix} 2 & 4 \\ -1 & -2 \end{bmatrix}$, with $N^2 = 0$. The matrix is not $3I$, so $m_A = (x - 3)^2$ and $N \neq 0$.
:::

## Exercises

::: solution exr:minp-divide
1. $x^5 - 3x^3 + x + 2 = (x^3 - 2x)(x^2 - 1) + (2 - x)$.
2. $a = (x + 1) b + (2x^2 + 2x + 2)$, and $b = \tfrac{1}{2}(x - 1)(2x^2 + 2x + 2)$. So $\gcd(a, b) = x^2 + x + 1$, and $x^2 + x + 1 = \tfrac{1}{2} a - \tfrac{1}{2}(x + 1) b$. In fact $a = (x^2 + 1)(x^2 + x + 1)$ and $b = (x - 1)(x^2 + x + 1)$.
3. $x^3 + x + 1 = (x^2 + x)(x + 1) + 1$ over $\mathbb{F}_2$. The remainder is the value $1 + 1 + 1 = 1$ at $x = 1$.
:::

::: solution exr:minp-small-matrices
1. $m = x - 3$, and $\chi = (x - 3)^2$.
2. $m = \chi = (x - 3)^2$.
3. $m = (x - 1)(x - 2)$, and $\chi = (x - 1)^2 (x - 2)$.
4. $m = x^2$, and $\chi = x^3$.
5. The matrix $J$ of ones has $J^2 = 3J$, and it is not scalar, so $m = x^2 - 3x = x(x - 3)$, and $\chi = x^2 (x - 3)$.
:::

::: solution exr:minp-inverse
$\chi_A = x^3 - 3x^2 + 3x - 3$. So $A(A^2 - 3A + 3I) = 3I$, and
$$ A^{-1} = \tfrac{1}{3}(A^2 - 3A + 3I) = \tfrac{1}{3} \begin{bmatrix} 1 & -2 & 2 \\ 1 & 1 & -1 \\ -1 & 2 & 1 \end{bmatrix}. $$
:::

::: solution exr:minp-irreducible
1. Over $\mathbb{F}_2$: $x^2 + 1 = (x + 1)^2$ is not irreducible. $x^2 + x + 1$ and $x^3 + x + 1$ have no root, and degree at most $3$, so they are irreducible. $x^4 + 1 = (x + 1)^4$, since squaring is additive in characteristic $2$.
2. A real polynomial of degree $2$ that factors has a factor of degree $1$, and so a real root. A real polynomial $p$ of degree $m \geq 3$ has a complex root $z$. If $z$ is real, $x - z$ is a real factor of $p$. If not, $\bar{z}$ is also a root, and $(x - z)(x - \bar{z}) = x^2 - 2 \operatorname{Re}(z) x + |z|^2$ is a real factor of degree $2 < m$.
:::

::: solution exr:minp-special
1. $P^2 - P = 0$, so $m_P \mid x(x - 1)$. If $m_P = x$ then $P = 0$, and if $m_P = x - 1$ then $P = I$. So $m_P = x^2 - x$.
2. $m_N = x^j$ for some $j \leq n$, by the Cayley-Hamilton theorem. Since $N^{n-1} \neq 0$, $j = n$.
3. The first $n - 1$ columns of $C$ give $Ce_k = e_{k+1}$ for $k < n$, so $C^k e_1 = e_{k+1}$. The vectors $e_1, Ce_1, \dots, C^{n-1} e_1$ are independent, so $\deg m_{C, e_1} = n$. And $C^n e_1 = Ce_n = -a_0 e_1 - \dots - a_{n-1} e_n$, so $p(C) e_1 = 0$ and $m_{C, e_1} = p$. Now $p = m_{C, e_1}$ divides $m_C$, which divides $\chi_C$, of degree $n$. All three are monic of degree $n$, so they are equal.
:::

::: solution exr:minp-power
$m_A = (x - 2)^2$. The remainder of $x^{100}$ is $r = \alpha + \beta x$ with $r(2) = 2^{100}$ and $r'(2) = 100 \cdot 2^{99}$. So $r = 100 \cdot 2^{99} x - 99 \cdot 2^{100}$, and $A^{100} = \begin{bmatrix} 2^{100} & 100 \cdot 2^{99} \\ 0 & 2^{100} \end{bmatrix}$.

$m_B = \chi_B = x^2 - 3x + 2 = (x - 1)(x - 2)$. The remainder satisfies $r(1) = 1$ and $r(2) = 2^{100}$, so $r = (2^{100} - 1) x - (2^{100} - 2)$, and $B^{100} = (2^{100} - 1) B - (2^{100} - 2) I = \begin{bmatrix} 2 - 2^{100} & 2^{100} - 1 \\ 2 - 2^{101} & 2^{101} - 1 \end{bmatrix}$.
:::

::: solution exr:minp-invertible
Write $m_T = x g(x) + c$ with $c = m_T(0)$. If $c \neq 0$, then $T g(T) = -cI$, so $T^{-1} = -\tfrac{1}{c} g(T)$, a polynomial of degree $\deg m_T - 1$. If $c = 0$, then $m_T = xg$ with $g(T) \neq 0$; take $v$ with $g(T) v \neq 0$. Then $T(g(T) v) = 0$, so $T$ has a nonzero kernel. An operator that commutes with $T$ commutes with each polynomial in $T$, so with $T^{-1}$.
:::

::: solution exr:minp-same-factors
1. $p(S^{-1} A S) = S^{-1} p(A) S$ is $0$ exactly when $p(A) = 0$.
2. Let $N_1$ have the single nonzero entries $(N_1)_{12} = (N_1)_{34} = 1$, and $N_2$ the single nonzero entry $(N_2)_{12} = 1$. Both square to $0$ and are not $0$, so both have $m = x^2$ and $\chi = x^4$. They have ranks $2$ and $1$, so they are not similar.
3. Let $W$ be spanned by the Krylov sequence of some $v \neq 0$. By part 3 of @exr:minp-special, in the basis $v, Tv, \dots$ the restriction $T|_W$ has a companion matrix, so $\chi_{T|_W} = m_{T, v}$. By Chapter 4, $\chi_T = \chi_{T|_W} \chi_{T/W}$. An irreducible factor $p$ of $\chi_T$ divides $m_{T,v}$, which divides $m_T$, or it divides $\chi_{T/W}$. Then by induction on the dimension $p$ divides $m_{T/W}$, which divides $m_T$ because $m_T$ kills $T/W$.
:::

::: solution exr:minp-krylov-compute
1. $m_A = (x - 2)^3 = x^3 - 6x^2 + 12x - 8$, and $\chi_A = (x - 2)^4$.
2. $m_{A, e_1} = (x - 2)^3$, $m_{A, e_3} = x - 2$ and $m_{A, e_4} = x - 2$, since $e_3$ and $e_4$ are eigenvectors. The least common multiple is $(x - 2)^3$.
3. No: $\gcd(m_A, m_A') = (x - 2)^2 \neq 1$, so $m_A$ has a repeated root.
:::

::: solution exr:minp-lean
Mathlib writes $\chi_M$ as `M.charpoly`, and `Matrix.charpoly_fin_two` rewrites it as $x^2 - (\operatorname{tr} M) x + \det M$. Rewrite Cayley-Hamilton with it, and evaluate the polynomial at $A$:

```lean
open Matrix Polynomial

example (A : Matrix (Fin 2) (Fin 2) ℚ) :
    A ^ 2 - A.trace • A + A.det • (1 : Matrix (Fin 2) (Fin 2) ℚ) = 0 := by
  have h := aeval_self_charpoly A
  rw [charpoly_fin_two] at h
  simpa [Algebra.smul_def, trace_fin_two, sub_eq_add_neg, add_assoc] using h
```

For the matrix of the opening, `aeval_self_charpoly !![(1 : ℚ), 2; 3, 4]` is a term of type `aeval A A.charpoly = 0`.
:::

::: solution exr:minp-derivative
1. $D$ lowers the degree by one, so $D^{n+1} = 0$ and $D^n x^n = n! \neq 0$: $m_D = x^{n+1}$. The shift $S p(x) = p(x + 1)$ has $(S - I) p = p(x + 1) - p(x)$, which lowers the degree by one too. So $m_S = (x - 1)^{n+1}$.
2. $D^p x^k = k(k - 1) \cdots (k - p + 1) x^{k - p}$, and a product of $p$ consecutive integers is divisible by $p$. So $D^p = 0$ over $\mathbb{F}_p$. And $D^{p-1} x^{p-1} = (p - 1)! \neq 0$ in $\mathbb{F}_p$. So $m_D = x^p$.
:::

::: hint exr:minp-primary-proof
Use $sf + tg = 1$ as in @lem:minp-coprime-kernels. For $\ker f(T) = \operatorname{im} g(T)$: if $v = g(T) w$, then $f(T) v = m_T(T) w = 0$; if $f(T) v = 0$, then $v = g(T) t(T) v$. For the minimal polynomial, argue as in part 2 of the proof of @thm:minp-primary-decomposition.
:::

::: hint exr:minp-block-lcm
$p(A)$ is block diagonal with blocks $p(B)$ and $p(C)$, so $p(A) = 0$ exactly when $m_B$ and $m_C$ divide $p$. For the triangular case, $m_B(A) m_C(A)$ is a product of a matrix with zero upper left block and a matrix with zero lower right block, both block triangular. For the example take $B = C = [0]$ and $X = [1]$: $m_B = m_C = x$, but $m_A = x^2$.
:::

::: hint exr:minp-roots-of-unity
1. $m_A$ divides $x^k - 1$, and $\gcd(x^k - 1, k x^{k-1}) = 1$ over $\mathbb{C}$. 2. A rotation by $120^\circ$. 3. Over $\mathbb{F}_3$, $x^3 - 1 = (x - 1)^3$; take $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, with $A^3 = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix} = I$.
:::

::: hint exr:minp-field-extension
The Krylov algorithm on $I, A, A^2, \dots$ does row reduction, and the first dependence and its coefficients do not depend on whether we see the entries as rational or complex. Rank does not change when the field grows.
:::

::: hint exr:minp-semisimple-real
1. A real irreducible factor of degree $2$ has two distinct conjugate roots, and distinct real irreducible factors have no common complex root. 2. If $m_T$ is irreducible, each nonzero $v$ spans with $Tv, T^2 v, \dots$ a subspace on which $m_{T, v} = m_T$. Build the complement from such subspaces. For the general case, apply this on each primary component.
:::

::: hint exr:minp-ch-ring
The coefficients of $B(x) = \operatorname{adj}(xI - A)$ lie in $R$, and $M \operatorname{adj} M = \det(M) I$ holds over each commutative ring, because both sides are the same polynomials in the entries. The telescoping sum then works word for word. Lang states the theorem for matrices over any commutative ring [@lang2002].
:::

::: hint exr:minp-nilpotent-count
1. A $2 \times 2$ matrix is nilpotent exactly when $\operatorname{tr} A = \det A = 0$, by the Cayley-Hamilton theorem. With $A = \begin{bmatrix} a & b \\ c & -a \end{bmatrix}$ the condition is $bc = -a^2$. For $a = 0$ there are $2q - 1$ pairs $(b, c)$; for each of the $q - 1$ values $a \neq 0$, $b$ is any of $q - 1$ values and $c$ is fixed. The total is $2q - 1 + (q - 1)^2 = q^2$. Over $\mathbb{F}_2$ these are $0$, $E_{12}$, $E_{21}$ and $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$. 2. There are $q^{n^2}$ matrices in all.
:::
