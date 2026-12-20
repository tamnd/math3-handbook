---
title: The rational canonical form
---

We now apply the structure theorem of Chapter 9 to $V_A$. The ring $F[x]$ is a principal ideal domain, and $V_A$ is finitely generated, so @thm:snf-structure applies. The rational canonical form of A2 is what the theorem says in the basis that it suggests.

::: definition def:canf-rational-form (The rational form of a matrix)
Let $A$ be an $n \times n$ matrix over $F$ with the invariant factors $d_1 \mid d_2 \mid \dots \mid d_s$, the monic diagonal entries of degree at least $1$ in the Smith normal form of $xI - A$. The matrix
$$ R(A) = C(d_1) \oplus C(d_2) \oplus \dots \oplus C(d_s) $$
is the [[rational-canonical-form|rational canonical form]] of $A$. Here $C(d)$ is the companion matrix of A2 (@def:rcf-companion), with ones below the diagonal and $-a_0, \dots, -a_{k-1}$ in the last column for $d = x^k + a_{k-1}x^{k-1} + \dots + a_0$.
:::

::: lean def:canf-rational-form
:::

The first step is a basis of one cyclic summand.

::: lemma lem:canf-companion-basis (A cyclic module and its companion matrix)
Let $d = x^k + a_{k-1}x^{k-1} + \dots + a_0$ be monic of degree $k \geq 1$, and let $\bar f$ be the class of $f$ in $F[x]/(d)$. The classes $\bar 1, \bar x, \dots, \bar x^{k-1}$ form a basis of $F[x]/(d)$ over $F$. In this basis, multiplication by $x$ has the matrix $C(d)$.
:::

::: proof
Each $f$ has a remainder $r$ of degree less than $k$ on division by $d$, and $\bar f = \bar r$, so the classes span. If $c_0 \bar 1 + \dots + c_{k-1}\bar x^{k-1} = 0$, then $d$ divides a polynomial of degree less than $k$, so the polynomial is $0$ and all $c_i = 0$. Multiplication by $x$ maps $\bar x^{i}$ to $\bar x^{i+1}$ for $i < k - 1$: these are the ones below the diagonal. It maps $\bar x^{k-1}$ to $\bar x^k = -a_0 \bar 1 - \dots - a_{k-1}\bar x^{k-1}$, the last column.
:::

::: lean lem:canf-companion-basis
:::

::: theorem thm:canf-rational (The rational canonical form)
Let $A$ be an $n \times n$ matrix over a field $F$ with the invariant factors $d_1 \mid \dots \mid d_s$. Then
$$ V_A \cong F[x]/(d_1) \oplus \dots \oplus F[x]/(d_s) $$
as $F[x]$-modules, and $A$ is similar to $R(A)$. If $A$ is similar to $C(e_1) \oplus \dots \oplus C(e_t)$ with monic $e_i$ of degree at least $1$ and $e_1 \mid \dots \mid e_t$, then $t = s$ and $e_i = d_i$ for each $i$.
:::

::: proof
By @thm:canf-presentation, $xI - A$ presents $V_A$. Its Smith normal form $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ presents $V_A$ too (@prop:modh-change-presentation). So
$$ V_A \cong \big(F[x]/(1)\big)^{n - s} \oplus F[x]/(d_1) \oplus \dots \oplus F[x]/(d_s) , $$
and $F[x]/(1) = 0$. Put together the bases of @lem:canf-companion-basis for the summands. The result is a basis of $V_A$ over $F$, and $x$ acts on it by $R(A)$. Now $x$ acts on $V_A$ as $A$, so $A$ and $R(A)$ are matrices of one operator in two bases, and they are similar.

For the uniqueness, let $A$ be similar to $B = C(e_1) \oplus \dots \oplus C(e_t)$. Then $V_A \cong V_B$ (@prop:modh-operator-presentation, or directly: $S$ with $B = S^{-1}AS$ gives the isomorphism $v \mapsto Sv$ from $V_B$ to $V_A$). By @lem:canf-companion-basis, $V_B \cong F[x]/(e_1) \oplus \dots \oplus F[x]/(e_t)$. The $e_i$ are not units, since their degree is at least $1$. So both lists are invariant factors of one module, and @thm:snf-uniqueness gives $t = s$ and $e_i = d_i$, since both lists are monic.
:::

This is @thm:rcf-rational-form of A2. The existence part is the proof of A2, now in the language of modules. The uniqueness part is new. A2 took it from the minors of $xI - A$, a property of matrices. Here it comes from @thm:snf-uniqueness, a property of the module $V_A$, and no matrix enters. The same argument with @thm:snf-elementary in place of @thm:snf-structure gives the elementary divisor form of A2 (@thm:rcf-elementary-form): $A$ is similar to the direct sum of the $C(q)$ over its elementary divisors $q$.

::: example ex:canf-rational (Two block forms of one matrix)
Let $B = I_2 \oplus \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ over $\mathbb{Q}$, of size $4$. Then $xI - B$ is $\operatorname{diag}(x - 1, x - 1)$ next to a $2 \times 2$ block of determinant $x^2 + 1$ with a unit entry. So $xI - B$ is equivalent to $\operatorname{diag}(1, x - 1, x - 1, x^2 + 1)$. This diagonal is not in Smith normal form, since $x - 1$ does not divide $x^2 + 1$. By @prop:snf-crt-split,
$$ V_B \cong \mathbb{Q}[x]/(x - 1) \oplus \mathbb{Q}[x]/(x - 1) \oplus \mathbb{Q}[x]/(x^2 + 1) \cong \mathbb{Q}[x]/(x - 1) \oplus \mathbb{Q}[x]/\big((x - 1)(x^2 + 1)\big) . $$
So the elementary divisors are $x - 1$, $x - 1$, $x^2 + 1$, and the invariant factors are $d_1 = x - 1$ and $d_2 = (x - 1)(x^2 + 1) = x^3 - x^2 + x - 1$. @fig:canf-companion-blocks shows the two forms:
$$ R(B) = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & -1 \\ 0 & 0 & 1 & 1 \end{pmatrix} , \qquad C(x - 1) \oplus C(x - 1) \oplus C(x^2 + 1) = B . $$
:::

::: figure fig:canf-companion-blocks {fig=a4-canf-companion-blocks width=0.9}
The two block forms of the matrix $B$ of @ex:canf-rational. Left: the rational canonical form $C(x - 1) \oplus C(x^3 - x^2 + x - 1)$, one block for each invariant factor. Right: the elementary divisor form $C(x - 1) \oplus C(x - 1) \oplus C(x^2 + 1)$, one block for each elementary divisor.
:::

The proof is also a method. We compute the Smith normal form of $xI - A$ over $F[x]$ with @alg:snf-smith, keep the diagonal entries of degree at least $1$, and write down their companion matrices.

::: algorithm alg:canf-rational (The rational canonical form)
Input: an $n \times n$ matrix $A$ over $\mathbb{Q}$. Output: the invariant factors $d_1 \mid \dots \mid d_s$ of $A$ and the matrix $R(A)$.

1. form the matrix $xI - A$ over $\mathbb{Q}[x]$
2. find its Smith normal form $\operatorname{diag}(e_1, \dots, e_n)$ by @alg:snf-smith, with monic $e_i$
3. let $d_1, \dots, d_s$ be the $e_i$ of degree at least $1$, in order
4. for each $i$, write down $C(d_i)$
5. return $d_1, \dots, d_s$ and $C(d_1) \oplus \dots \oplus C(d_s)$
:::

The package `examples/A4/canonical` follows the algorithm. It calls `smith.Smith` with the ring `smith.QX` of Chapter 9 for step 2. Its tests take random matrices $A$ and random invertible $S$, and check that $SAS^{-1}$ has the same invariant factors as $A$, that their product is $\det(xI - A)$, and that $A$ is similar to $R(A)$.

```go file=examples/A4/canonical/canonical.go region=rational
// InvariantFactors returns the invariant factors d_1 | d_2 | ... | d_s of a:
// the monic diagonal entries of degree at least 1 of the Smith normal form
// of x I - a over Q[x].
func InvariantFactors(a Matrix) []smith.Poly {
    var ds []smith.Poly
    for _, d := range smith.Smith[smith.Poly](smith.QX{}, CharMatrix(a)).Diagonal() {
        if d.Deg() >= 1 {
            ds = append(ds, d)
        }
    }
    return ds
}

// Companion returns the companion matrix of a monic polynomial p of degree
// d >= 1: ones below the diagonal and -a_0, ..., -a_{d-1} in the last column.
func Companion(p smith.Poly) Matrix {
    d := p.Deg()
    c := Zero(d)
    for i := 1; i < d; i++ {
        c[i][i-1].SetInt64(1)
    }
    for i := range d {
        c[i][d-1].Neg(p[i])
    }
    return c
}

// BlockDiagonal returns the block diagonal matrix with the given blocks.
func BlockDiagonal(blocks []Matrix) Matrix {
    n := 0
    for _, b := range blocks {
        n += len(b)
    }
    m := Zero(n)
    at := 0
    for _, b := range blocks {
        for i := range b {
            for j := range b {
                m[at+i][at+j].Set(b[i][j])
            }
        }
        at += len(b)
    }
    return m
}

// Rational returns the rational canonical form of a, the block diagonal
// matrix C(d_1) + ... + C(d_s) of the companion matrices of its invariant
// factors.
func Rational(a Matrix) Matrix {
    var blocks []Matrix
    for _, d := range InvariantFactors(a) {
        blocks = append(blocks, Companion(d))
    }
    return BlockDiagonal(blocks)
}
```

::: check chk:canf-rational
1. Write down $R(A)$ for a $5 \times 5$ matrix $A$ with the invariant factors $x - 2$, $x - 2$ and $(x - 2)(x^2 + 3)$.
2. A matrix $A$ has $R(A) = A$. What can you say about $A$?
3. Which $2 \times 2$ matrices over $F$ have two invariant factors?
:::
