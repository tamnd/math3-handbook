---
title: Maps between modules of matrices
---

## Commuting matrices

Let $k$ be a field, $A$ an $n \times n$ matrix and $B$ an $m \times m$ matrix over $k$. They make $k^n$ and $k^m$ into the $k[x]$-modules $V_A$ and $V_B$ (@def:canf-module-of-operator). A $k$-linear map $X: k^n \to k^m$ is an $m \times n$ matrix. It is $k[x]$-linear exactly when $X(Av) = B(Xv)$ for all $v$, since then $X(f(A)v) = f(B)Xv$ for each polynomial $f$. So
$$ \operatorname{Hom}_{k[x]}(V_A, V_B) = \{ X \in k^{m \times n} : XA = BX \} . $$
For $B = A$ this is the ring of the matrices that commute with $A$, the endomorphism ring of $V_A$ (@def:lmod-endomorphism-ring). Chapter 1 found it by solving linear equations (@alg:lmod-commutant). The structure theorem gives its dimension without solving.

::: theorem thm:hadj-commuting-dimension (The matrices with $XA = BX$) {lean="none: the proof needs the rational canonical form and the dimension of Hom between cyclic modules over a polynomial ring, which Mathlib does not have"}
Let $A$ have the invariant factors $d_1 \mid \dots \mid d_s$ and $B$ the invariant factors $e_1 \mid \dots \mid e_t$. Then
$$ \dim_k \{ X \in k^{m \times n} : XA = BX \} = \sum_{i=1}^{s} \sum_{j=1}^{t} \deg \gcd(d_i, e_j) . $$
:::

::: proof
By @thm:canf-rational, $V_A \cong \bigoplus_i k[x]/(d_i)$ and $V_B \cong \bigoplus_j k[x]/(e_j)$. By part 3 of @prop:hadj-sums-products,
$$ \operatorname{Hom}_{k[x]}(V_A, V_B) \cong \bigoplus_{i, j} \operatorname{Hom}_{k[x]}\bigl(k[x]/(d_i), k[x]/(e_j)\bigr) $$
as groups. Since $k[x]$ is commutative, this map is $k[x]$-linear, so it is also an isomorphism of vector spaces over $k$. By part 2 of @prop:hadj-cyclic-hom for the principal ideal domain $k[x]$, each summand is isomorphic to $k[x]/(g_{ij})$ with $g_{ij} = \gcd(d_i, e_j)$. This space has the basis $1, x, \dots, x^{\deg g_{ij} - 1}$.
:::

::: example ex:hadj-gcd-table (A table of gcds)
Let $A$ have the invariant factors $d_1 = x - 1$ and $d_2 = (x - 1)^2(x - 2)$, and $B$ the invariant factors $e_1 = x - 2$ and $e_2 = (x - 1)(x - 2)^2$. Both are $4 \times 4$. The gcds are $1$, $x - 1$, $x - 2$ and $(x - 1)(x - 2)$, with degrees $0, 1, 1, 2$. So the space of $X$ with $XA = BX$ has dimension $4$, out of $16$. @fig:hadj-gcd-table shows the table.
:::

::: figure fig:hadj-gcd-table {fig=a6-hadj-gcd-table width=0.8}
The table of $\deg \gcd(d_i, e_j)$ for the invariant factors of @ex:hadj-gcd-table. The rows are $d_1 = x - 1$ and $d_2 = (x - 1)^2(x - 2)$, and the columns are $e_1 = x - 2$ and $e_2 = (x - 1)(x - 2)^2$. Each cell shows the gcd and its degree. The degrees add up to $4$, the dimension of the space of $X$ with $XA = BX$.
:::

## The commutant of one matrix

For $B = A$, $\gcd(d_i, d_j) = d_{\min(i, j)}$. The index $i$ is the smaller one for the pair $(i, i)$ and for $2(s - i)$ other pairs. So the matrices that commute with $A$ form a space of dimension
$$ \sum_{i=1}^{s} \bigl(2(s - i) + 1\bigr) \deg d_i . $$ {#eq:hadj-commutant}
This is at least $\sum_i \deg d_i = n$. The polynomials in $A$ commute with $A$. They form a space of dimension $\deg d_s$, the degree of the minimal polynomial (@cor:canf-char-min). When $s = 1$ both numbers are $n$, so each matrix that commutes with $A$ is a polynomial in $A$.

A Jordan block $J = \lambda I + N$ of size $n$ has the one invariant factor $(x - \lambda)^n$. So the matrices that commute with $J$ are the polynomials $c_0 I + c_1 N + \dots + c_{n-1} N^{n-1}$: the upper triangular matrices that are constant along each diagonal. @fig:hadj-commuting shows them.

::: figure fig:hadj-commuting {fig=a6-hadj-commuting width=0.95}
Matrices that commute with nilpotent Jordan matrices. (a) For one block of size $4$: a matrix $X$ with $XJ = JX$ is constant along each diagonal and $0$ below it, with $4$ free entries. (b) For blocks of sizes $2$ and $1$: the commuting matrices $\begin{bmatrix} a & b & c \\ 0 & a & 0 \\ 0 & d & e \end{bmatrix}$ have $5$ free entries, the number $\sum_{i, j} \min(p_i, p_j)$ for $p = (2, 1)$.
:::

For a nilpotent matrix with Jordan blocks of sizes $p_1 \geq \dots \geq p_s$, the invariant factors are $x^{p_s} \mid \dots \mid x^{p_1}$. The dimension is $\sum_{i, j} \min(p_i, p_j)$. For the blocks $(2, 1)$ this is $2 + 1 + 1 + 1 = 5$, as in @fig:hadj-commuting.

## The Sylvester equation

The map $L(X) = XA - BX$ is linear on $k^{m \times n}$. Its kernel is $\operatorname{Hom}_{k[x]}(V_A, V_B)$. So $XA - BX = C$ has exactly one solution for each $C$ when every $\gcd(d_i, e_j)$ is $1$. Since $d_i \mid d_s$ and $e_j \mid e_t$, this holds exactly when the minimal polynomials $d_s$ and $e_t$ are coprime. The gcd does not change when $k$ grows, since the Euclidean algorithm gives it. So the condition is that $A$ and $B$ have no common eigenvalue in an algebraically closed field that contains $k$. Over $\mathbb{C}$ this is @cor:tp-sylvester for the matrices $-B$ and $A$. The proof here works over every field.

For example, let $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ and $B = \operatorname{diag}(1, 2)$. Then $d_1 = (x - 1)^2$, $e_1 = (x - 1)(x - 2)$ and the gcd is $x - 1$. So the solutions of $XA = BX$ form a line, spanned by $X = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, and $XA - BX = C$ has no solution for some $C$.

::: algorithm alg:hadj-commutant-dimension (The dimension of the space of $X$ with $XA = BX$) {lean="none: the proof that the method is correct rests on the dimension formula for the matrices X with XA = BX, which is not in Lean yet"}
Input: an $n \times n$ matrix $A$ and an $m \times m$ matrix $B$ over $\mathbb{Q}$. Output: $\dim \{X : XA = BX\}$, computed in two ways.

1. build the $mn \times mn$ system in the entries of $X$: $(XA - BX)_{ij} = \sum_l X_{il} A_{lj} - \sum_l B_{il} X_{lj}$
2. $D_1 \gets mn - \operatorname{rank}$ of the system, by row reduction
3. $d_1, \dots, d_s \gets$ the invariant factors of $A$, and $e_1, \dots, e_t$ those of $B$ (@alg:canf-rational)
4. $D_2 \gets \sum_{i, j} \deg \gcd(d_i, e_j)$
5. return $D_1$ and $D_2$
:::

By @thm:hadj-commuting-dimension, $D_1 = D_2$. The function `EliminationDim` in `examples/A6/hom` builds the system of step 1, and `GcdDim` follows steps 3 and 4. The test `TestRandom` compares them on random matrices with repeated eigenvalues.

```go file=examples/A6/hom/hom.go region=system
n, m := len(a), len(b)
sys := make([][]*big.Rat, 0, m*n)
for i := 0; i < m; i++ {
    for j := 0; j < n; j++ {
        row := make([]*big.Rat, m*n)
        for t := range row {
            row[t] = new(big.Rat)
        }
        for l := 0; l < n; l++ { // (XA)_ij = sum_l X_il A_lj
            row[i*n+l].Add(row[i*n+l], a[l][j])
        }
        for l := 0; l < m; l++ { // (BX)_ij = sum_l B_il X_lj
            row[l*n+j].Sub(row[l*n+j], b[i][l])
        }
        sys = append(sys, row)
    }
}
return len(modules.NullSpace[*big.Rat](field.Q{}, sys, m*n))
```

::: check chk:hadj-commuting
1. Find the dimension of the space of matrices that commute with $\operatorname{diag}(2, 2, 3, 3, 3)$, by @eq:hadj-commutant and directly.
2. Find all $2 \times 2$ matrices that commute with $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$.
3. For which $\lambda$ does $X \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} - \lambda X = C$ have exactly one solution $X \in k^{1 \times 2}$ for each $C$?
:::
