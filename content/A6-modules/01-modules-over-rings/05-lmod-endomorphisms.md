---
title: Endomorphism rings
---

The homomorphisms from a module to itself can be added and composed, so they form a ring. This ring is the most useful tool of the chapter. It turns the ring into a ring of matrices, it finds the direct summands of a module, and it measures how much symmetry a module has.

## The ring of endomorphisms

::: definition def:lmod-endomorphism-ring (Endomorphism ring)
Let $M$ be a left $R$-module. The **endomorphism ring** $\operatorname{End}_R(M)$ is the set $\operatorname{Hom}_R(M, M)$ with the sum $(\varphi + \psi)(m) = \varphi(m) + \psi(m)$ and the product $\varphi\psi = \varphi \circ \psi$.
:::

::: lean def:lmod-endomorphism-ring
:::

The composite of two homomorphisms is a homomorphism, and composition is associative and distributes over the sum, so $\operatorname{End}_R(M)$ is a ring with identity $\mathrm{id}_M$. The module $M$ is a left module over $\operatorname{End}_R(M)$ by $\varphi \cdot m = \varphi(m)$, and the condition $\varphi(rm) = r\varphi(m)$ says that the two actions commute.

For $R = k$ and $M = k^n$, the ring $\operatorname{End}_k(k^n)$ is $M_n(k)$. For $R = k[x]$ and $M$ the module of a matrix $A$, an endomorphism is a matrix $X$ with $XA = AX$, so $\operatorname{End}_{k[x]}(M)$ is the commutant of $A$. In @sec:lmod-concrete we counted its dimension for small $A$; @alg:lmod-commutant finds a basis of the commutant of any list of matrices.

::: algorithm alg:lmod-commutant (Commutant of a list of matrices) {lean="none: this library has the linear system, but not the row reduction and the basis"}
Input: $n \times n$ matrices $A_1, \dots, A_s$ over a field $k$. Output: a basis of $\{X : XA_i = A_iX \text{ for all } i\}$.

1. Write $X$ with $n^2$ unknown entries. Each equation $XA_i - A_iX = 0$ gives $n^2$ linear equations in the unknowns.
2. Put all $sn^2$ equations in one matrix and bring it to reduced row echelon form.
3. Return one basis vector of the null space for each free unknown, written as an $n \times n$ matrix.
:::

```go file=examples/A6/modules/modules.go region=commutant
var eqs [][]E
for _, a := range mats {
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            // (XA - AX)_{ij} = sum_k X_{ik} A_{kj} - A_{ik} X_{kj}
            row := make([]E, n*n)
            for t := range row {
                row[t] = f.Zero()
            }
            for k := 0; k < n; k++ {
                row[i*n+k] = f.Add(row[i*n+k], a[k][j])
                row[k*n+j] = f.Add(row[k*n+j], f.Neg(a[i][k]))
            }
            eqs = append(eqs, row)
        }
    }
}
vecs := NullSpace(f, eqs, n*n)
```

The cost is one Gaussian elimination on $sn^2$ rows and $n^2$ columns. The tests of the package check the dimensions found in @sec:lmod-concrete. These are $4$ for the identity of size $2$, $2$ for a nilpotent $N \neq 0$ of size $2$, $5$ for $\operatorname{diag}(1, 1, 2)$, and $1$ for the pair $E_{12}$, $E_{21}$.

## The endomorphisms of the ring itself

What is $\operatorname{End}_R(R)$ for the left module ${}_R R$? A homomorphism $\varphi$ is fixed by $a = \varphi(1)$, since $\varphi(r) = \varphi(r \cdot 1) = r\varphi(1) = ra$. So every endomorphism is a right multiplication $\rho_a : r \mapsto ra$, and each $\rho_a$ is a homomorphism, since $\rho_a(sr) = sra = s\rho_a(r)$. Now compose: $\rho_a\rho_b(r) = rba = \rho_{ba}(r)$. The order is reversed. @fig:lmod-endomorphism draws the case $R = \mathbb{Z}/6$.

::: theorem thm:lmod-end-of-r (The endomorphisms of the ring)
The map $R^{\mathrm{op}} \to \operatorname{End}_R({}_R R)$, $a \mapsto \rho_a$ with $\rho_a(r) = ra$, is an isomorphism of rings.
:::

::: proof
The paragraph above shows that the map is onto, and it is one to one since $\rho_a(1) = a$. It is additive, and $\rho_{a * b} = \rho_{ba} = \rho_a\rho_b$, so it is a ring homomorphism from $R^{\mathrm{op}}$.
:::

::: lean thm:lmod-end-of-r
:::

::: figure fig:lmod-endomorphism {fig=a6-lmod-endomorphism width=0.9}
The endomorphisms of ${}_R R$ for $R = \mathbb{Z}/6$ drawn on the clock with 6 points. Left: the left action of $r = 5$, which swaps $1$ and $5$ and swaps $2$ and $4$. Right: an endomorphism is fixed by the image $a$ of $1$, and it is right multiplication by $a$; the arrows show $\rho_2$. Doing $\rho_a$ and then $\rho_b$ is right multiplication by $ab$, read from the right, which is the product $b * a$ of the opposite ring.
:::

For a commutative ring $R^{\mathrm{op}} = R$, and the theorem says $\operatorname{End}_R(R) = R$, which A4 used in the form of @prop:modh-hom-from-r. The same argument applied to a free module gives matrices.

::: theorem thm:lmod-end-free (Endomorphisms of a free module)
For $n \geq 1$, $\operatorname{End}_R(R^n) \cong M_n(R^{\mathrm{op}})$.
:::

::: proof
Let $e_1, \dots, e_n$ be the standard basis, and write elements of $R^n$ as rows $(r_1, \dots, r_n) = \sum r_i e_i$. An endomorphism $\varphi$ is fixed by the rows $\varphi(e_i) = \sum_j a_{ij} e_j$, since $\varphi(\sum r_i e_i) = \sum_i r_i\varphi(e_i)$. So $\varphi$ is $r \mapsto rA$, the row $r$ times the matrix $A = (a_{ij})$, and every $A \in M_n(R)$ gives an endomorphism in this way. If $\varphi$ is $r \mapsto rA$ and $\psi$ is $r \mapsto rB$, then $\varphi\psi$ is $r \mapsto rBA$. So $\operatorname{End}_R(R^n)$ is $M_n(R)$ with the reversed product, that is $M_n(R)^{\mathrm{op}}$. Finally, the transpose is an isomorphism $M_n(R)^{\mathrm{op}} \to M_n(R^{\mathrm{op}})$: the $(i, j)$ entry of $(BA)^{\mathsf{T}}$ is $\sum_k b_{jk}a_{ki} = \sum_k a_{ki} * b_{jk}$, which is the $(i, j)$ entry of the product of $A^{\mathsf{T}}$ and $B^{\mathsf{T}}$ in $M_n(R^{\mathrm{op}})$.
:::

::: lean thm:lmod-end-free
:::

For $n = 1$ this is @thm:lmod-end-of-r. For $R = k$ a field, it is the familiar $\operatorname{End}_k(k^n) \cong M_n(k)$.

## Idempotents and direct summands

An element $e$ of a ring is idempotent if $e^2 = e$ (A4, @def:rng-idempotent). In $\operatorname{End}_R(M)$ the idempotents are the projections, and they find the direct summands (@fig:lmod-idempotent-summand).

::: theorem thm:lmod-summands-idempotents (Summands and idempotents)
Let $M$ be a left $R$-module.

1. If $e \in \operatorname{End}_R(M)$ is idempotent, then $M = eM \oplus (1 - e)M$, and $(1 - e)M = \ker e$.
2. If $M = N \oplus K$, then the projection $e$ onto $N$ along $K$ is an idempotent of $\operatorname{End}_R(M)$ with $eM = N$ and $\ker e = K$.
3. These two constructions are inverse to each other. So the decompositions $M = N \oplus K$ correspond one to one to the idempotents of $\operatorname{End}_R(M)$.
:::

::: proof
1. The sets $eM$ and $(1 - e)M$ are the images of the homomorphisms $e$ and $1 - e$, so they are submodules. Each $m$ is $em + (1 - e)m$, so $M = eM + (1 - e)M$. If $m = ex = (1 - e)y$, then $m = ex = e^2 x = e(1 - e)y = (e - e^2)y = 0$. So the sum is direct. Finally $e(1 - e) = 0$ gives $(1 - e)M \subseteq \ker e$, and $m \in \ker e$ gives $m = (1 - e)m$.
2. The projection $e(n + k) = n$ is a homomorphism, and $e^2 = e$ since $e(n) = n$ for $n \in N$. Its image is $N$ and its kernel is $K$.
3. Starting from $e$, part 1 gives the pair $(eM, \ker e)$, and the projection onto $eM$ along $\ker e$ is $e$ again. Starting from $(N, K)$, part 2 gives $e$ with $eM = N$ and $\ker e = K$.
:::

::: lean thm:lmod-summands-idempotents
:::

::: figure fig:lmod-idempotent-summand {fig=a6-lmod-idempotent-summand width=0.85}
The idempotent $e = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}$ acting on $\mathbb{R}^2$. Its image is the line $\mathbb{R}e_1$, its kernel is the line spanned by $(1, -1)$, and each vector $m$ is the sum of $em$ on the first line and $(1 - e)m$ on the second.
:::

Over $R = k$, every subspace is a direct summand, and there are many idempotents. For other modules the idempotents can be few, and then the module has few summands.

::: example ex:lmod-few-idempotents (Modules with no summands)
1. A $\mathbb{Z}$-linear map of $\mathbb{Z}/4$ is also $\mathbb{Z}/4$-linear, since the action of $\mathbb{Z}/4$ comes from that of $\mathbb{Z}$. So $\operatorname{End}_\mathbb{Z}(\mathbb{Z}/4) = \operatorname{End}_{\mathbb{Z}/4}(\mathbb{Z}/4) \cong \mathbb{Z}/4$ by @thm:lmod-end-of-r, and its only idempotents are $0$ and $1$. So $\mathbb{Z}/4$ is not a direct sum of two nonzero submodules. In the same way $\operatorname{End}_\mathbb{Z}(\mathbb{Z}/6) \cong \mathbb{Z}/6$, which has the idempotents $0, 1, 3, 4$, and $\mathbb{Z}/6 = 3\mathbb{Z}/6 \oplus 4\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$.
2. The $k[x]$-module of the nilpotent matrix $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ has the commutant $\{aI + bN\}$. Its idempotents satisfy $(aI + bN)^2 = a^2I + 2abN = aI + bN$, so $a \in \{0, 1\}$ and $b = 0$. The module has no summands other than $0$ and itself, as @sec:lmod-concrete found from its three submodules.
:::

A module that is not zero and has no direct summands other than $0$ and itself is called indecomposable. Chapter 9 shows that every module of finite length is a direct sum of indecomposable modules, and that the summands are unique up to isomorphism and order (the Krull-Schmidt theorem). Its proof rests on @thm:lmod-summands-idempotents.

## The commutant

The endomorphism ring gives a second ring that acts on $M$, and the two actions commute. For a set $S$ of $n \times n$ matrices over $k$, the commutant $S' = \{X : XA = AX \text{ for all } A \in S\}$ is the [[centralizer]] of $S$ in $M_n(k)$. It is the endomorphism ring of $k^n$ as a module over the algebra generated by $S$. Applying the construction twice gives the double commutant $S''$, which contains $S$. Chapter 13 shows that $S'' = S$ when $S$ is a simple subalgebra of $M_n(k)$ that contains the identity, and @exr:lmod-double-commutant computes a case where $S$ is not simple.

::: check chk:lmod-endomorphisms
1. Find $\operatorname{End}_\mathbb{Z}(\mathbb{Z}/12)$ and its idempotents.
2. What is $\operatorname{End}_{M_2(k)}(M_2(k))$, as a ring?
3. Find the idempotents of the commutant of $\operatorname{diag}(1, 1, 2)$.
:::
