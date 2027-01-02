---
title: Central polynomials and generic matrices
---

A central polynomial has central values and is not an identity. To test such properties on all matrix rings at once, we evaluate at matrices whose entries are independent variables.

## Polynomials with integer coefficients

Let $X = \{ x_1, x_2, \dots \}$ be a set of variables that do not commute. We write $\mathbb{Z}\langle X \rangle$ for the integer combinations of words in $X$, with the product given by writing words one after the other. It is the free algebra $R\langle X \rangle$ of A6, @def:talg-free-algebra, with $R = \mathbb{Z}$. For $f \in \mathbb{Z}\langle x_1, \dots, x_m \rangle$ and elements $a_1, \dots, a_m$ of a ring $A$, the value $f(a_1, \dots, a_m)$ is obtained by putting $a_i$ in place of $x_i$.

Chapter 8 uses coefficients in $k$. Let $A$ be a $k$-algebra. The map $n \mapsto n \cdot 1$ from $\mathbb{Z}$ to $k$, applied to each coefficient, sends $f \in \mathbb{Z}\langle X \rangle$ to a polynomial $\bar f \in k\langle X \rangle$. The values of $f$ and $\bar f$ on $A$ are the same. We need integer coefficients in @sec:cpol-formanek, where one polynomial serves all fields at once. The image $\bar f$ can be $0$ when $f \neq 0$: for $f = 2 x_1$ and $k$ of characteristic $2$.

::: definition def:cpol-central-polynomial (Central polynomial) {lean="none: Mathlib has FreeAlgebra.lift for values but no central polynomials"}
Let $A$ be a $k$-algebra with $1$, with center $Z(A)$. Let $f \in k\langle x_1, \dots, x_m \rangle$, or $f \in \mathbb{Z}\langle x_1, \dots, x_m \rangle$ with its values as above. Then $f$ is a **central polynomial** of $A$ when the three conditions below hold.

1. The constant term of $f$ is $0$.
2. $f(a_1, \dots, a_m) \in Z(A)$ for all $a_1, \dots, a_m \in A$.
3. $f(a_1, \dots, a_m) \neq 0$ for some $a_1, \dots, a_m \in A$.
:::

Condition 3 says that $f$ is not an identity of $A$, and it gives $\bar f \neq 0$. Condition 1 excludes the constant $1$ of @sec:cpol-opening.

::: example ex:cpol-first-central (First central polynomials)
Let $C$ be a commutative $k$-algebra with $C \neq 0$. By @eq:cpol-square and the value $I$ at $E_{12}, E_{21}$, the polynomial $[x_1, x_2]^2$ is a central polynomial of $M_2(C)$. If $A \neq 0$ is a commutative algebra, then $x_1$ is a central polynomial of $A$. The polynomial $s_{2n}$ has central values on $M_n(C)$, since all of them are $0$, but it fails condition 3.
:::

## Generic matrices

Let $\Lambda$ be $\mathbb{Z}$ or a field $k$, and let $n, m \geq 1$. Let $\Lambda[\xi]$ be the polynomial ring over $\Lambda$ in the $m n^2$ commuting variables $\xi^{(l)}_{ij}$, with $1 \leq l \leq m$ and $1 \leq i, j \leq n$. The **generic matrices** are
$$ X_l = \bigl( \xi^{(l)}_{ij} \bigr)_{i, j = 1}^{n} \in M_n(\Lambda[\xi]) \qquad (l = 1, \dots, m) . $$
Each entry of $X_l$ is its own variable. So a statement about $X_1, \dots, X_m$ that uses only ring operations passes to all matrices over all commutative rings. Part 1 of @prop:cpol-generic makes this precise.

We also need matrices with $n$ distinct eigenvalues. For a square matrix $b$ over $C$ let $\chi_b(t) = \det(tI - b) \in C[t]$ be its characteristic polynomial, and let $f'$ be the derivative of a polynomial $f$. A repeated root of $f$ is also a root of $f'$. The next lemma turns this remark into a polynomial test.

::: lemma lem:cpol-repeated (A test for repeated roots) {lean="none: Mathlib has Polynomial.resultant but not this form of the test"}
Let $L$ be a field, $f = t^n + c_{n-1} t^{n-1} + \dots + c_0 \in L[t]$ with $n \geq 1$, and $f'$ its derivative. Let $V$ be the space of pairs $(u, v)$ in $L[t]$ with $\deg u \leq n - 2$ and $\deg v \leq n - 1$, where $u = 0$ if $n = 1$. Let $W$ be the space of polynomials of degree at most $2n - 2$, and $\Phi_f(u, v) = uf + vf'$.

1. $\dim V = \dim W = 2n - 1$, and $f$ and $f'$ are coprime exactly when $\Phi_f : V \to W$ is injective.
2. There is a polynomial $r_n \in \mathbb{Z}[c_0, \dots, c_{n-1}]$, the same for all fields, with this property. The determinant of $\Phi_f$ in the bases of monomials is the value of $r_n$ at the coefficients of $f$.
3. Let $f$ and $f'$ be coprime, and let $K \supseteq L$ be a field with $f = (t - \lambda_1) \cdots (t - \lambda_n)$ in $K[t]$. Then $\lambda_1, \dots, \lambda_n$ are distinct.
:::

::: proof
1. The pairs $(t^i, 0)$ with $i \leq n - 2$ and $(0, t^j)$ with $j \leq n - 1$ are a basis of $V$, so $\dim V = (n - 1) + n$. The monomials $1, t, \dots, t^{2n-2}$ are a basis of $W$.

Let $g = \gcd(f, f')$ have degree at least $1$ (A2, @def:minp-gcd). Write $f = g f_1$ and $f' = g g_1$, with $g_1 = 0$ if $f' = 0$. Then $\deg f_1 \leq n - 1$, and $g_1 = 0$ or $\deg g_1 \leq n - 2$. So $(g_1, -f_1) \in V$ is not $0$, and $\Phi_f(g_1, -f_1) = g_1 g f_1 - f_1 g g_1 = 0$.

Let $f$ and $f'$ be coprime. The ring $L[t]$ is a principal ideal domain (A4, @cor:ufd-polynomial-field). So $af + bf' = 1$ for some $a, b \in L[t]$ (A4, @prop:ufd-pid-bezout). Let $uf + vf' = 0$. Then
$$ v = v(af + bf') = vaf - buf = (va - bu) f . $$
So $f$ divides $v$. Since $\deg v < n = \deg f$, we get $v = 0$, then $uf = 0$ and $u = 0$.

2. The column of $(t^i, 0)$ holds the coefficients of $t^i f$, and the column of $(0, t^j)$ those of $t^j f'$. These are $1$, the $c_i$, $n \cdot 1$ and the products $i c_i$. By the formula for the determinant as a sum over permutations, the determinant is a polynomial in the $c_i$ with integer coefficients. It does not depend on $L$.

3. Let $\lambda_i = \lambda_j = \lambda$ with $i \neq j$. Then $f = (t - \lambda)^2 h$ in $K[t]$, and $f' = 2 (t - \lambda) h + (t - \lambda)^2 h'$. So $t - \lambda$ divides $f$ and $f'$. It divides $af + bf' = 1$, which is false.
:::

::: lemma lem:cpol-diagonalize (Diagonal form over a larger field) {lean="none: Mathlib has Matrix.charpoly and splitting fields, but not this statement"}
Let $L$ be a field and $b \in M_n(L)$ with $n \geq 1$, and let $\chi_b$ and $\chi_b'$ be coprime. Then there are a field $K \supseteq L$, distinct $\lambda_1, \dots, \lambda_n \in K$ and an invertible $P \in M_n(K)$ with $P^{-1} b P = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$.
:::

::: proof
By A4, @cor:rquo-root-exists, a polynomial of degree at least $1$ over a field has a root in a larger field. By A4, @thm:pring-roots, the factor $t - \lambda$ then divides it. Repeat this at most $n$ times. We get a field $K \supseteq L$ with $\chi_b = (t - \lambda_1) \cdots (t - \lambda_n)$ in $K[t]$. The $\lambda_i$ are distinct by part 3 of @lem:cpol-repeated.

For each $i$ we have $\det(\lambda_i I - b) = \chi_b(\lambda_i) = 0$. So there is $v_i \neq 0$ in $K^n$ with $b v_i = \lambda_i v_i$. Suppose that the $v_i$ are linearly dependent. Take a relation $\sum_{i \in S} \alpha_i v_i = 0$ with all $\alpha_i \neq 0$ and with $S$ as small as possible. The set $S$ has at least two elements, since $v_i \neq 0$. Pick $j \in S$ and apply $b - \lambda_j I$:
$$ \sum_{i \in S, \, i \neq j} \alpha_i (\lambda_i - \lambda_j) \, v_i = 0 . $$
All these coefficients are nonzero, so this relation is shorter, which is false. So the matrix $P$ with the columns $v_1, \dots, v_n$ is invertible, and $bP = P \operatorname{diag}(\lambda_1, \dots, \lambda_n)$.
:::

## Testing on generic matrices

We use the companion matrix of a monic polynomial $h$ (A2, @def:rcf-companion). Its characteristic polynomial is $h$ (A2, @thm:rcf-cyclic-companion, part 3).

::: proposition prop:cpol-generic (Generic matrices) {lean="none: Mathlib has MvPolynomial.eval₂Hom and Matrix.map, but no generic matrices"}
Let $\Lambda$ be $\mathbb{Z}$ or a field $k$, let $n, m \geq 1$, and let $X_1, \dots, X_m \in M_n(\Lambda[\xi])$ be the generic matrices.

1. Let $f \in \Lambda\langle x_1, \dots, x_m \rangle$. Then $f(a_1, \dots, a_m) = 0$ for every commutative $\Lambda$-algebra $C$ and all $a_1, \dots, a_m \in M_n(C)$ exactly when $f(X_1, \dots, X_m) = 0$.
2. Part 1 holds with "is a scalar matrix" in place of "$= 0$" on both sides.
3. Let $k$ be a field. Put $h = t^n - 1$ if $n \cdot 1 \neq 0$ in $k$, and $h = t^n - t$ if $n \cdot 1 = 0$ in $k$. Then the companion matrix $c \in M_n(k)$ of $h$ has $\chi_c = h$, and $h$ and $h'$ are coprime.
4. Let $k$ be a field and $L$ the field of fractions of $k[\xi]$. Then $\chi_{X_1}$ and $\chi_{X_1}'$ are coprime in $L[t]$. So there are a field $K \supseteq L$ and an invertible $P \in M_n(K)$ such that $P^{-1} X_1 P$ is diagonal with $n$ distinct diagonal entries.
:::

::: proof
1. If $f$ is $0$ on all $M_n(C)$, take $C = \Lambda[\xi]$ and $a_l = X_l$. Conversely, let $C$ and $a_1, \dots, a_m$ be given. By A4, @prop:pring-universal, used once for each variable, there is a ring homomorphism $\varphi : \Lambda[\xi] \to C$ that is $\Lambda$-linear and sends $\xi^{(l)}_{ij}$ to the entry $(a_l)_{ij}$. Apply $\varphi$ to every entry. This gives a map $\Phi : M_n(\Lambda[\xi]) \to M_n(C)$ that is $\Lambda$-linear and keeps sums and products, since an entry of a product is a sum of products of entries. So $\Phi(X_l) = a_l$ and $\Phi(f(X_1, \dots, X_m)) = f(a_1, \dots, a_m)$. If $f(X_1, \dots, X_m) = 0$, then $f(a_1, \dots, a_m) = 0$.

2. The same proof works. If $f(X_1, \dots, X_m) = zI$ with $z \in \Lambda[\xi]$, then $f(a_1, \dots, a_m) = \varphi(z) I$.

3. By A2, @thm:rcf-cyclic-companion, $\chi_c = h$. Let $n \cdot 1 \neq 0$. Then $h' = n t^{n-1}$ and $n h - t h' = -n$, a nonzero constant. A common divisor of $h$ and $h'$ divides this unit, so $h$ and $h'$ are coprime. Let $n \cdot 1 = 0$. Then $h' = n t^{n-1} - 1 = -1$, and again $h$ and $h'$ are coprime.

4. The coefficients of $\chi_{X_1} = \det(tI - X_1)$ are polynomials in the $\xi^{(1)}_{ij}$ with integer coefficients, by the formula for the determinant. Put them into the polynomial $r_n$ of @lem:cpol-repeated. This gives $\rho \in \mathbb{Z}[\xi]$. For $a \in M_n(k)$, the map $\varphi$ of part 1 with $a_1 = a$ sends $\rho$ to the value of $r_n$ at the coefficients of $\chi_a$. For $a = c$ of part 3 this value is not $0$, by part 1 of @lem:cpol-repeated. So the image of $\rho$ in $k[\xi] \subseteq L$ is not $0$, and $\chi_{X_1}$ and $\chi_{X_1}'$ are coprime over $L$ by the same lemma. Now apply @lem:cpol-diagonalize to $b = X_1$.
:::

Part 4 with $k = \mathbb{Q}$ is what @sec:cpol-formanek uses. With $k = \mathbb{F}_p$ it says that $X_1$ keeps $n$ distinct eigenvalues modulo every prime $p$. In part 3, for $k = \mathbb{F}_2$ and $n = 2$, the polynomial $h = t^2 - t$ has the roots $0$ and $1$, while $t^2 - 1 = (t - 1)^2$ has a repeated root.

## Polynomials over an infinite field

::: lemma lem:cpol-nonzero-value (Nonzero values) {lean="none: Mathlib has MvPolynomial.funext for infinite fields, which is close to this lemma"}
Let $F$ be an infinite field, $r \geq 1$, and let $P_1, \dots, P_s \in F[z_1, \dots, z_r]$ be nonzero. Then there is $c \in F^r$ with $P_i(c) \neq 0$ for $i = 1, \dots, s$.
:::

::: proof
The ring $F[z_1, \dots, z_r]$ is a domain (A4, @prop:pring-several-domain). So $P = P_1 \cdots P_s$ is not $0$, and it is enough to find $c$ with $P(c) \neq 0$. We use induction on $r$. For $r = 1$, the polynomial $P$ has at most $\deg P$ roots (A4, @thm:pring-roots), and $F$ is infinite. For $r > 1$, write $P = \sum_j Q_j z_r^j$ with $Q_j \in F[z_1, \dots, z_{r-1}]$, and some $Q_j \neq 0$. By induction there is $c' \in F^{r-1}$ with $Q_j(c') \neq 0$. Then $P(c', z_r)$ is a nonzero polynomial in $z_r$, and the case $r = 1$ gives $c_r$ with $P(c', c_r) \neq 0$.
:::

::: check chk:cpol-central

1. For which fields $k$ is $2 x_1 \in \mathbb{Z}\langle x_1 \rangle$ a central polynomial of the algebra $k$?
2. Let $n = 2$ and $m = 2$. Compute the entry $(1, 1)$ of $[X_1, X_2]$.
3. Find a nonzero $P \in \mathbb{F}_2[z]$ with $P(c) = 0$ for all $c \in \mathbb{F}_2$. Which hypothesis of @lem:cpol-nonzero-value fails?
:::
