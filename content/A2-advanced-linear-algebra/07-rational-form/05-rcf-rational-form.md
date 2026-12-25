---
title: The rational canonical form
---

We now prove that the invariant factors decide similarity. The proof reads the module $V_A$ from the matrix $xI - A$. The space $F[x]^n$ of columns of $n$ polynomials is a module over $F[x]$, with a polynomial times a column computed entry by entry. It is a vector space over $F$ of infinite dimension, with the basis $x^k e_i$.

::: lemma lem:rcf-presentation (A presentation of $V_A$) {lean="none: Mathlib has the module over F[x] given by an operator, but not this presentation by the matrix x I minus A"}
Let $A$ be $n \times n$ over $F$, and define $\varphi: F[x]^n \to F^n$ by
$$ \varphi(f_1, \dots, f_n) = f_1(A) e_1 + \dots + f_n(A) e_n . $$
Then $\varphi$ is linear and onto, $\varphi(x f) = A \varphi(f)$, and the kernel of $\varphi$ is $(xI - A) F[x]^n$, the set of the columns $(xI - A) g$ with $g$ in $F[x]^n$. So $V_A$ is isomorphic, as a module, to the quotient $F[x]^n / (xI - A) F[x]^n$.
:::

::: proof
Linearity and $\varphi(xf) = A\varphi(f)$ are clear, and the constant columns map onto $F^n$. Column $j$ of $xI - A$ is $x e_j - \sum_i a_{ij} e_i$, and $\varphi$ maps it to $A e_j - \sum_i a_{ij} e_i = 0$. Since $\varphi(xf) = A\varphi(f)$, $\varphi$ also kills each polynomial multiple of these columns, so $(xI - A)F[x]^n \subseteq \ker \varphi$.

For the converse, let $K = (xI - A)F[x]^n$. Modulo $K$, we can replace $x e_j$ by the constant column $\sum_i a_{ij} e_i$. Repeat this on the term of top degree. Then each $f$ is congruent modulo $K$ to a constant column $c$, and $\varphi(f) = \varphi(c) = c$. So if $\varphi(f) = 0$, then $c = 0$ and $f$ lies in $K$. The first isomorphism theorem (@thm:quo-first-isomorphism) gives the isomorphism, and it respects $x$ because $\varphi$ does.
:::

So the matrix $xI - A$ describes the module: $F[x]^n$ gives the generators $e_1, \dots, e_n$, and the columns of $xI - A$ give the relations among them. Elementary operations change the generators and the relations, but not the module.

::: definition def:rcf-rational-form (Rational canonical form)
A matrix is in **rational canonical form** if it is $C(d_1) \oplus C(d_2) \oplus \dots \oplus C(d_s)$, with $d_1, \dots, d_s$ monic of degree at least $1$ and $d_1 \mid d_2 \mid \dots \mid d_s$.
:::

::: lean def:rcf-rational-form
:::

::: theorem thm:rcf-rational-form (The rational canonical form) {lean="none: Mathlib has the structure theorem for finitely generated torsion modules over a principal ideal domain, but not the invariant factors of a matrix or the rational canonical form"}
Let $A$ be $n \times n$ over $F$, with invariant factors $d_1 \mid \dots \mid d_s$. Then $A$ is similar to $C(d_1) \oplus \dots \oplus C(d_s)$, and to no other matrix in rational canonical form. Moreover $m_A = d_s$ and $\chi_A = d_1 \cdots d_s$.
:::

::: proof
Let $P(xI - A)Q = D = \operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$. The map $f \mapsto Pf$ is an isomorphism of $F[x]^n$ onto itself as a module, with inverse $f \mapsto P^{-1} f$. It maps $(xI - A)F[x]^n$ onto $P(xI - A)F[x]^n = P(xI - A)Q F[x]^n = D F[x]^n$, since $Q$ maps $F[x]^n$ onto itself. So by @lem:rcf-presentation,
$$ V_A \cong F[x]^n / D F[x]^n . $$
The columns $Dg$ are those whose entry $i$ is a multiple of the diagonal entry $i$ of $D$. So the quotient splits entry by entry into the direct sum of the quotients $F[x]/(1) = 0$ and $F[x]/(d_i)$. By @prop:quo-polys-mod-p, $F[x]/(d_i)$ has the basis $1, x, \dots, x^{k-1}$ with $k = \deg d_i$. Multiplication by $x$ maps each basis vector to the next, and maps $x^{k-1}$ to $x^k$, which equals $-a_0 - a_1 x - \dots - a_{k-1} x^{k-1}$ modulo $d_i$. So its matrix is $C(d_i)$, and
$$ V_A \cong V_{C(d_1)} \oplus \dots \oplus V_{C(d_s)} = V_R, \qquad R = C(d_1) \oplus \dots \oplus C(d_s). $$
By part 3 of @prop:rcf-dictionary, $A$ is similar to $R$.

If $A$ is also similar to $C(e_1) \oplus \dots \oplus C(e_t)$ in rational canonical form, then by @prop:rcf-similar-same and @prop:rcf-block-companion, the invariant factors of $A$ are $e_1, \dots, e_t$. So $t = s$ and $e_i = d_i$.

The product formula is @eq:rcf-product. The minimal polynomial of a block diagonal matrix is the lcm of those of its blocks. By @thm:rcf-cyclic-companion, the blocks have $m = d_i$. The lcm of $d_1 \mid \dots \mid d_s$ is $d_s$.
:::

So the invariant factors are a complete list of invariants for similarity, and the rational canonical form is one chosen matrix in each similarity class.

::: theorem thm:rcf-similarity (The similarity test) {lean="none: Mathlib has no invariant factors of a matrix and no rational canonical form"}
For $n \times n$ matrices $A$ and $B$ over $F$, these are equivalent:

1. $A$ and $B$ are similar;
2. $xI - A \approx xI - B$ over $F[x]$;
3. $A$ and $B$ have the same invariant factors;
4. $A$ and $B$ have the same rational canonical form.
:::

::: proof
1 gives 2 by @prop:rcf-similar-same. 2 gives 3 by the uniqueness of the Smith form, and 3 gives 4 by the definition. If 4 holds, $A$ and $B$ are similar to the same matrix, so to each other (A1, @prop:similar-equivalence).
:::

::: corollary cor:rcf-cyclic-test (Cyclic operators) {lean="none: Mathlib has no invariant factors of an operator, and the proof needs the rational canonical form"}
An operator $T$ is cyclic exactly when $m_T = \chi_T$, that is, when $T$ has one invariant factor.
:::

::: proof
If $T$ has one invariant factor $d_1$, then $T$ has the matrix $C(d_1)$ in some basis, so $e_1$ of that basis is a cyclic vector. If $T$ is cyclic, then $m_T = \chi_T$ by @thm:rcf-cyclic-companion. If $m_T = \chi_T$, then $d_s = d_1 \cdots d_s$, so $s = 1$.
:::

::: example ex:rcf-rational-jordan (A rational canonical form)
$J = J_2(2) \oplus J_1(2)$ has the invariant factors $x - 2$ and $(x - 2)^2 = x^2 - 4x + 4$ (@ex:rcf-invariant-jordan). So
$$ J \sim C(x - 2) \oplus C(x^2 - 4x + 4) = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 0 & -4 \\ 0 & 1 & 4 \end{bmatrix}. $$
It is not cyclic: $m_J = (x - 2)^2$ and $\chi_J = (x - 2)^3$.
:::

The algorithms are short once the Smith form is there. The rational canonical form puts the companion matrices of the invariant factors on the diagonal.

::: algorithm alg:rcf-rational-form (Rational canonical form)
1. compute the Smith form of $xI - A$ by @alg:rcf-smith
2. keep the diagonal entries of degree at least $1$: the invariant factors
3. return the block diagonal matrix of their companion matrices
:::

```go file=examples/A2/smith/smith.go region=rational
var blocks []minpoly.Matrix
for _, f := range InvariantFactors(a) {
    blocks = append(blocks, Companion(f))
}
return BlockDiagonal(blocks)
```

The similarity test compares two lists of polynomials. It never finds a matrix $S$ with $B = SAS^{-1}$. To find one, compute $S_A$ and $S_B$ with $S_A^{-1} A S_A = R = S_B^{-1} B S_B$, from cyclic vectors as in @ex:rcf-cyclic-three. Then $S = S_B S_A^{-1}$.

::: algorithm alg:rcf-similarity-test (Similarity test)
1. if the sizes differ, return false
2. compute the invariant factors of $A$ and of $B$
3. return true exactly when the two lists are equal
:::

```go file=examples/A2/smith/smith.go region=similar
if len(a) != len(b) {
    return false
}
fa, fb := InvariantFactors(a), InvariantFactors(b)
if len(fa) != len(fb) {
    return false
}
for i := range fa {
    if !poly.Equal(fa[i], fb[i]) {
        return false
    }
}
return true
```

::: pitfall pit:rcf-same-min-char (The same m and the same chi are not enough)
For $n \leq 3$, $m_A$ and $\chi_A$ decide the invariant factors, so they decide similarity. From $n = 4$ on they do not. The matrices $J_2(0) \oplus J_2(0)$ and $J_2(0) \oplus J_1(0) \oplus J_1(0)$ both have $m = x^2$ and $\chi = x^4$. Their invariant factors are $x^2, x^2$ and $x, x, x^2$.
:::

::: check chk:rcf-rational-form
Find the invariant factors and the rational canonical form of $\operatorname{diag}(1, 1, 2)$. Is it cyclic?
:::
