---
title: Solutions
---

## Check yourself

::: answer chk:canf-module
1. Yes. For $v = e_1 + e_2$, $Av = (1, 2)$, and $v, Av$ are independent, so $v$ generates $V_A$. $\operatorname{Ann}(V_A) = (m_A) = ((x - 1)(x - 2))$, and $\operatorname{Ann}(e_1) = (x - 1)$, since $Ae_1 = e_1$.
2. Here $x$ acts as $1$, so each subspace is a submodule, and $V_A = Fe_1 \oplus Fe_2$. Each line $Fe_i$ is cyclic with the annihilator $(x - 1)$, so it is isomorphic to $F[x]/(x - 1)$. For every $v$, $F[x]\,v = Fv$ has dimension at most $1$, so no $v$ generates $V_A$.
3. The $A$-invariant subspaces: $0$, the line $\mathbb{R}e_1$ and $\mathbb{R}^2$. A line $\mathbb{R}v$ with $v = (a, b)$ and $b \neq 0$ is not invariant, since $Av = (b, 0)$ is not a multiple of $v$.
:::

::: answer chk:canf-presentation
1. $xI - A = \begin{pmatrix} x - 1 & -1 \\ 0 & x - 1 \end{pmatrix}$. The entry $-1$ is a unit and the determinant is $(x - 1)^2$, so the Smith normal form is $\operatorname{diag}(1, (x - 1)^2)$.
2. Modulo $K$, $x e_1 \equiv Ae_1 = 2e_1$, so $x^2 e_1 \equiv 4 e_1$, and $x e_2 \equiv 3 e_2$. So $x^2 e_1 + x e_2 \equiv (4, 3)$.
3. The product of the diagonal entries is $\det(xI - A) = \chi_A$ times a unit, and $\chi_A$ is monic of degree $n$, so it is not $0$.
:::

::: answer chk:canf-rational
1. $(x - 2)(x^2 + 3) = x^3 - 2x^2 + 3x - 6$, so
$$ R(A) = (2) \oplus (2) \oplus \begin{pmatrix} 0 & 0 & 6 \\ 1 & 0 & -3 \\ 0 & 1 & 2 \end{pmatrix} . $$
2. $A$ is already in rational canonical form: it is a block diagonal matrix of companion matrices $C(d_1), \dots, C(d_s)$ with $d_1 \mid \dots \mid d_s$.
3. The degrees add up to $2$, so $d_1 = x - a$ and $d_2 = x - a$. These are the scalar matrices $aI$.
:::

::: answer chk:canf-similarity
1. Yes. Both have $\chi = (x - 2)^2$, and neither is scalar, so each has the single invariant factor $(x - 2)^2$.
2. The Smith normal form of $\operatorname{diag}(x - 1, x - 2, x - 2)$ is $\operatorname{diag}(1, x - 2, (x - 1)(x - 2))$. So the similarity invariants are $x - 2$ and $(x - 1)(x - 2)$.
3. Yes. The last invariant factor is $m$ and the product is $\chi$. If $\deg m = 3$, the list is $(m)$. If $\deg m = 2$, the list is $(\chi/m, m)$. If $\deg m = 1$, the list is $(m, m, m)$. So $\chi$ and $m$ fix the list, and @thm:canf-similarity applies.
:::

::: answer chk:canf-jordan
1. $J_2(3) \oplus J_1(3) \oplus J_3(-1)$. The invariant factors are $x - 3$ and $(x - 3)^2 (x + 1)^3$.
2. The drops are $3$ and $2$: three blocks, two of size at least $2$, none of size at least $3$. So the sizes are $2, 2, 1$.
3. $r_{k-1} - r_k$ is the number of elementary divisors $(x - \lambda)^e$ with $e \geq k$, by @prop:canf-block-count. This number cannot grow when $k$ grows.
:::

::: answer chk:canf-cayley-hamilton
1. Each $d_i$ divides $(x - 1)^2$ and has degree at least $1$, and the degrees add up to $6$, with $d_s = (x - 1)^2$. The lists are $(x - 1)^2, (x - 1)^2, (x - 1)^2$; then $x - 1, x - 1, (x - 1)^2, (x - 1)^2$; and $x - 1, x - 1, x - 1, x - 1, (x - 1)^2$.
2. No. By @cor:canf-char-min, $m_A$ divides $\chi_A$, but $x^3 - x$ does not divide $x^3$.
3. $A^2 = A$ says that $x^2 - x = x(x - 1)$ kills $A$, so $m_A$ divides $x(x - 1)$. Its factors are distinct and linear, so $A$ is diagonalizable.
:::

::: answer chk:canf-dictionary
1. With $\mathbb{Z}/2 \leftrightarrow F[x]/(x)$ and $\mathbb{Z}/4 \leftrightarrow F[x]/(x^2)$, the operator is the nilpotent $J_1(0) \oplus J_2(0)$ of size $3$.
2. Every operator $T$ has a vector $v$ with $m_{T,v} = m_T$.
3. The partitions of $3$ are $3$, $2 + 1$ and $1 + 1 + 1$. So there are $3$ groups and $3$ classes of nilpotent matrices.
:::

::: answer chk:canf-finite-fields
1. $5^2 + 5 = 30$ similarity classes, and $5^2 - 1 = 24$ conjugacy classes of $\mathrm{GL}_2$.
2. $A^2 = I$ means that $m_A$ divides $x^2 - 1 = (x - 1)^2$ over this field. So $m_A = x - 1$ or $(x - 1)^2$: the class of $I$, and the class of $J_2(1)$ with $3$ elements.
3. $1 + 1 + 8 + 8 + 12 + 6 + 6 + 6 = 48$. Yes.
:::

## Exercises

::: solution exr:canf-rational-from-factors
The size is $1 + 2 + 3 = 6$. $\chi_A = (x + 1)^3 (x - 2)^3$ and $m_A = (x + 1)(x - 2)^2$. Since $(x + 1)(x - 2) = x^2 - x - 2$ and $(x + 1)(x - 2)^2 = x^3 - 3x^2 + 4$,
$$ R(A) = (-1) \oplus \begin{pmatrix} 0 & 2 \\ 1 & 1 \end{pmatrix} \oplus \begin{pmatrix} 0 & 0 & -4 \\ 1 & 0 & 0 \\ 0 & 1 & 3 \end{pmatrix} . $$
:::

::: solution exr:canf-jordan-from-divisors
The Jordan form is $J_3(1) \oplus J_1(1) \oplus J_2(-2) \oplus J_1(-2) \oplus J_1(i)$, of size $8$. By the rule of @thm:snf-elementary, the largest powers of each factor go into the last invariant factor, and the others into the one before. So $d_1 = (x - 1)(x + 2)$ and $d_2 = (x - 1)^3 (x + 2)^2 (x - i)$. Then $\chi_A = (x - 1)^4 (x + 2)^3 (x - i)$ and $m_A = d_2$.
:::

::: solution exr:canf-similar-three
$A - 2I$ and $B - 2I$ have rank $1$ and square $0$. So $A$ and $B$ have the blocks $J_2(2)$ and $J_1(2)$, and the invariant factors $x - 2$ and $(x - 2)^2$. $C = J_3(2)$ has the single invariant factor $(x - 2)^3$. So $A$ and $B$ are similar, and $C$ is similar to neither.
:::

::: solution exr:canf-cayley-check
$\chi_A = x^2 - 5x - 2$. $A^2 = \begin{pmatrix} 7 & 10 \\ 15 & 22 \end{pmatrix}$, and $A^2 - 5A - 2I = \begin{pmatrix} 7 - 5 - 2 & 10 - 10 \\ 15 - 15 & 22 - 20 - 2 \end{pmatrix} = 0$. $A$ is not scalar, so $s = 1$ and the single invariant factor is $x^2 - 5x - 2$.
:::

::: solution exr:canf-smith-three
$$ xI - A = \begin{pmatrix} x - 3 & -1 & 0 \\ 1 & x - 1 & 0 \\ 0 & 0 & x - 2 \end{pmatrix} . $$
Swap the first two rows. Subtract $x - 3$ times the new first row from the second row, and $x - 1$ times the first column from the second column. The entry at $(2, 2)$ becomes $-1 - (x - 3)(x - 1) = -(x - 2)^2$. So $xI - A \approx \operatorname{diag}(1, -(x - 2)^2, x - 2)$. Swap the last two rows and columns and make the entries monic: the Smith normal form is $\operatorname{diag}(1, x - 2, (x - 2)^2)$. Then
$$ R(A) = (2) \oplus \begin{pmatrix} 0 & -4 \\ 1 & 4 \end{pmatrix}, \qquad J = J_1(2) \oplus J_2(2) . $$
:::

::: solution exr:canf-minpoly-from-smith
The invariant factors are $x$, $x(x - 1)$ and $x(x - 1)^2$. So $\chi_A = x^3 (x - 1)^3$ and $m_A = x(x - 1)^2$. The elementary divisors are $x, x, x, x - 1, (x - 1)^2$, and the Jordan form is $J_1(0) \oplus J_1(0) \oplus J_1(0) \oplus J_1(1) \oplus J_2(1)$. The kernel of $A$ has dimension $3$, one for each block at $0$, so the rank is $3$. $A$ is not diagonalizable, since $(x - 1)^2$ divides $m_A$.
:::

::: solution exr:canf-nilpotent-classes
The partitions of $3$ give three classes.

| Blocks | Invariant factors | $\operatorname{rank} N$ | $\operatorname{rank} N^2$ |
| --- | --- | --- | --- |
| $J_3(0)$ | $x^3$ | $2$ | $1$ |
| $J_2(0) \oplus J_1(0)$ | $x, x^2$ | $1$ | $0$ |
| $0$ | $x, x, x$ | $0$ | $0$ |

For size $5$ there are $7$ classes, one for each of the partitions $5$, $4 + 1$, $3 + 2$, $3 + 1 + 1$, $2 + 2 + 1$, $2 + 1 + 1 + 1$ and $1 + 1 + 1 + 1 + 1$.
:::

::: solution exr:canf-transpose
$xI - A^{\mathsf T} = (xI - A)^{\mathsf T}$. If $P(xI - A)Q = D$ is the Smith normal form, then $Q^{\mathsf T}(xI - A^{\mathsf T})P^{\mathsf T} = D^{\mathsf T} = D$, and $P^{\mathsf T}$, $Q^{\mathsf T}$ are invertible. So $xI - A$ and $xI - A^{\mathsf T}$ have the same Smith normal form, and $A \sim A^{\mathsf T}$ by @thm:canf-similarity. The proof shows that some $S$ with $A^{\mathsf T} = S^{-1}AS$ exists, but it does not construct one.
:::

::: solution exr:canf-f2-classes
By @prop:canf-classes-gl2 with $q = 2$ there are $6$ classes:

| Invariant factors | A matrix | Size |
| --- | --- | --- |
| $x, x$ | $0$ | $1$ |
| $x + 1, x + 1$ | $I$ | $1$ |
| $x^2$ | $J_2(0)$ | $3$ |
| $(x + 1)^2$ | $J_2(1)$ | $3$ |
| $x(x + 1)$ | $\operatorname{diag}(0, 1)$ | $6$ |
| $x^2 + x + 1$ | $\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ | $2$ |

The sizes add up to $16 = 2^4$. The invertible classes are those of $I$, $J_2(1)$ and $C(x^2 + x + 1)$, of sizes $1$, $3$ and $2$. The group $\mathrm{GL}_2$ permutes the $3$ nonzero vectors of $F^2$, and only $I$ fixes all of them. So $\mathrm{GL}_2 \cong S_3$, and the classes match: the identity, the $3$ transpositions and the $2$ cycles of length $3$.
:::

::: solution exr:canf-diagonalizable
1. $m = x^2 + 1$. It is irreducible over $\mathbb{Q}$ and $\mathbb{R}$, so the matrix is not diagonalizable there. Over $\mathbb{C}$, $m = (x - i)(x + i)$, and it is.
2. $m = (x - 1)^2$, so it is diagonalizable over no field.
3. $m_A$ divides $x^3 - x = x(x - 1)(x + 1)$. In $\mathbb{Q}$ the three roots are distinct, so $A$ is diagonalizable over all three fields. Over the field with $2$ elements, $x^3 - x = x(x + 1)^2$, and $A = J_2(1)$ satisfies $A^2 = I$, so $A^3 = A$, but it is not diagonalizable.
4. $e_1$ is a cyclic vector, so $m = \chi = x^3 - 1 = (x - 1)(x^2 + x + 1)$. The factor $x^2 + x + 1$ is irreducible over $\mathbb{Q}$ and $\mathbb{R}$, so the matrix is not diagonalizable there. Over $\mathbb{C}$ the three cube roots of $1$ are distinct, and it is.
:::

::: solution exr:canf-presentation-dimension
1. The proof of @thm:canf-presentation shows that each $f$ is congruent modulo $K$ to a constant column. So the classes of $e_1, \dots, e_n$ span $F[x]^n / K$ over $F$.
2. Since $K \subseteq \ker \varepsilon$, the map $\varepsilon$ induces a linear map $\bar\varepsilon: F[x]^n / K \to V_A$, onto since $\varepsilon$ is. The source has dimension at most $n$, and the target has dimension $n$. So $\bar\varepsilon$ is a bijection, and $\ker \varepsilon = K$.
3. With the Smith normal form $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$, $F[x]^n / K \cong \bigoplus F[x]/(d_i)$, of dimension $\sum \deg d_i = \deg \det(xI - A) = n$.
:::

::: solution exr:canf-real-similar
The real and the imaginary parts of $AS = SB$ give $AU = UB$ and $AV = VB$. So $A(U + tV) = (U + tV)B$ for every real $t$. The function $p(t) = \det(U + tV)$ is a polynomial in $t$ of degree at most $n$, and $p(i) = \det S \neq 0$. So $p$ is not the zero polynomial, and it has at most $n$ roots. Choose a real $t$ that is not a root. Then $R = U + tV$ is real and invertible, and $B = R^{-1}AR$.
:::

::: solution exr:canf-classes-three
By @thm:canf-similarity, count the lists $d_1 \mid \dots \mid d_s$ of monic polynomials with degrees adding up to $3$.

- $s = 1$: any monic cubic, $q^3$ lists.
- $s = 2$: $\deg d_1 = 1$ and $\deg d_2 = 2$, with $d_1 = x - a$ dividing $d_2 = (x - a)(x - b)$, $q^2$ lists.
- $s = 3$: $d_1 = d_2 = d_3 = x - a$, $q$ lists.

So there are $q^3 + q^2 + q$ classes. For $\mathrm{GL}_3$, remove the lists with the root $0$: there remain $q^3 - q^2$ cubics with a nonzero constant term, $(q - 1)^2$ pairs $a, b \neq 0$ and $q - 1$ values $a \neq 0$. The sum is $q^3 - q$. For $q = 2$ the counts are $14$, as in @exr:rcf-f2-classes, and $6$.
:::

::: solution exr:canf-commuting
1. $v \mapsto Sv$ is $F$-linear. It respects the product by $x$ exactly when $S(Av) = A(Sv)$ for all $v$, that is $SA = AS$. Then it respects the product by every polynomial.
2. A homomorphism $\varphi$ is fixed by $\bar g = \varphi(\bar 1)$, since $\varphi(\bar f) = f \cdot \varphi(\bar 1) = \bar f \bar g$. Each $\bar g$ gives one. In $V_A$ this says $S = g(A)$. Two polynomials give the same matrix exactly when $d = m_A$ divides their difference, so the space of these matrices is isomorphic to $F[x]/(d)$, of dimension $\deg d = n$.
3. By part 1 the matrices that commute with $A$ are the endomorphisms of $V_A \cong \bigoplus_i F[x]/(d_i)$. They are the matrices of homomorphisms $F[x]/(d_i) \to F[x]/(d_j)$. Such a homomorphism is fixed by $\bar g = \varphi(\bar 1)$ with $d_i \bar g = 0$ in $F[x]/(d_j)$, that is $d_j \mid d_i g$. With $h = \gcd(d_i, d_j)$ this says $(d_j / h) \mid g$. So the homomorphisms form the space $(d_j/h)F[x] / (d_j)$, isomorphic to $F[x]/(h)$, of dimension $\deg h$. Adding up over $i$ and $j$ gives $\sum_{i,j} \deg \gcd(d_i, d_j)$.
:::

::: solution exr:canf-weierstrass
1. Take $P = B^{-1}$ and $Q = I$: $B^{-1}(xB - A) = xI - B^{-1}A$.
2. If $P(xB - A)Q = xB' - A'$ with constant invertible $P$ and $Q$, then $P$ and $Q$ are invertible over $F[x]$, and the two pencils have the same Smith normal form by @prop:snf-minors. Conversely, by part 1 the pencils are strictly equivalent to $xI - M$ and $xI - M'$ with $M = B^{-1}A$ and $M' = B'^{-1}A'$, which have the same Smith normal form. By @thm:canf-similarity, $M' = S^{-1}MS$ for a constant invertible $S$. Then $xI - M' = S^{-1}(xI - M)S$, and the pencils are strictly equivalent.
3. The paper calls the factors $(x - \lambda)^e$ *Elementartheiler*, the source of the name elementary divisors. It works with the pencil in two variables, $uB - vA$ in our notation, and needs only that its determinant is not identically $0$.
:::

::: solution exr:canf-frobenius
1. By @prop:snf-minors, $\Delta_{n-1}$ is the product of the first $n - 1$ diagonal entries of the Smith normal form, $d_1 \cdots d_{s-1}$, and $\Delta_n = \chi_A$ is the product of all of them. So $\chi_A / \Delta_{n-1} = d_s = m_A$ by @thm:canf-cayley-hamilton.
2. $(xI - A)\operatorname{adj}(xI - A) = \chi_A I$, so $\Delta_{n-1}(xI - A)C(x) = \Delta_{n-1} m_A I$. Since $F[x]$ is a domain, we can cancel $\Delta_{n-1} \neq 0$.
3. For the matrix of @ex:canf-ranks, every entry of $\operatorname{adj}(xI - A)$ is a multiple of $x - 2$. The entry at $(4, 4)$ is $(x - 2)^3$ and the entry at $(1, 2)$ is $(x - 2)(x + 1)$, so $\Delta_3 = x - 2$, and $m_A = (x - 2)^3(x + 1)/(x - 2) = (x - 2)^2(x + 1)$, as in the example.
:::

::: solution exr:canf-compute
1. For $A$ the package gives $x - 2$ and $x^3 - 3x^2 + 4 = (x - 2)^2(x + 1)$, and
$$ R(A) = (2) \oplus \begin{pmatrix} 0 & 0 & -4 \\ 1 & 0 & 0 \\ 0 & 1 & 3 \end{pmatrix} . $$
The symmetric matrix $A + A^{\mathsf T}$ has the single invariant factor $x^4 - 10x^3 + 3x^2 + 92x - 32 = (x - 4)(x^3 - 6x^2 - 21x + 8)$, so its rational form is the companion matrix of this polynomial, with the last column $(32, -92, -3, 10)$.
2. `Jordan` returns the blocks $J_3(1)$, $J_2(1)$, $J_1(-2)$ and reports that they fill $\mathbb{Q}^6$, for every $S$. The tests of the package do this for $300$ random cases.
3. A run with $2 \times 10^4$ samples gave about $99.5\%$ cyclic matrices and about $13\%$ with a split $\chi_A$. A matrix fails to be cyclic only if $\chi_A$ has a repeated root and the matrix is special besides, so this is rare. A random cubic $\chi_A$ rarely has three rational roots.
:::
