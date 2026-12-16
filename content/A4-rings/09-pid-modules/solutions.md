---
title: Solutions
---

## Check yourself

::: answer chk:snf-two-forms
1. $xI - A = \operatorname{diag}(x - 2, x - 2)$ is already in Smith normal form, since $x - 2$ divides $x - 2$. It presents $\mathbb{Q}[x]/(x - 2) \oplus \mathbb{Q}[x]/(x - 2)$, which is $\mathbb{Q}^2$ with $x$ acting as multiplication by $2$, the module $V_A$.
2. The gcd of the entries is $2$ and the determinant is $36 - 16 = 20$, so the form is $\operatorname{diag}(2, 10)$. The group is $\mathbb{Z}/2 \oplus \mathbb{Z}/10$, of order $20$.
3. Subtract $3$ times row $1$ from row $2$, which gives $\begin{pmatrix} 1 & 2 \\ 0 & -2 \end{pmatrix}$. Subtract $2$ times column $1$ from column $2$, and multiply row $2$ by $-1$. This gives $\operatorname{diag}(1, 2)$. Over $\mathbb{Q}$ both matrices are invertible, and an invertible matrix $B$ satisfies $B^{-1} B I = I$. Over $\mathbb{Z}$, equivalent matrices have determinants that differ by a unit $\pm 1$. The determinants $-2$ and $2$ are not $\pm 1$, so neither matrix is equivalent to $I$.
:::

::: answer chk:snf-submodules
1. The last entries of the vectors of $N$ form all of $\mathbb{Z}$, since $(-3, 0, 1) \in N$. The vectors of $N$ with last entry $0$ are the $(a, b, 0)$ with $a + 2b = 0$, and their second entries form $\mathbb{Z}$, with $(-2, 1, 0)$. The vectors with the last two entries $0$ are only $0$. So $(-2, 1, 0)$ and $(-3, 0, 1)$ form a basis, and the rank is $2$.
2. Yes. The ideal is $(x - 1)$, since $x - 1$ divides $x^2 - 1$. A nonzero principal ideal $(a)$ of a domain is free with the basis $a$, since $ra = 0$ forces $r = 0$.
3. The submodule $2\mathbb{Z} \oplus \mathbb{Z}$ has rank $2$ and index $2$. The submodule $\mathbb{Z}(1, 1)$ has rank $1$.
:::

::: answer chk:snf-smith
1. Here $g = 2 = 1 \cdot 10 + (-2) \cdot 4$, so $s = 1$, $t = -2$, and $U = \begin{pmatrix} 1 & -2 \\ -2 & 5 \end{pmatrix}$. Then $\det U = 5 - 4 = 1$, and $U(10, 4) = (10 - 8, -20 + 20) = (2, 0)$.
2. The corner $2$ divides the rest of the first row and column, which are $0$, but not the entry $3$. Step 4 of the proof adds row $2$ to row $1$, which gives $\begin{pmatrix} 2 & 3 \\ 0 & 3 \end{pmatrix}$. A Bézout step on the columns puts the gcd $1$ in the corner. The result is $\operatorname{diag}(1, 6)$, since the determinant stays $6$ up to sign.
3. The entries have the gcd $\Delta_1 = 1$. The $2 \times 2$ minors are $60$, $90$ and $60$, with the gcd $\Delta_2 = 30$. So the form is $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 30 & 0 \end{pmatrix}$.
4. The determinant of $xI - A$ is the characteristic polynomial $\chi_A$, which is monic of degree $n$ and so not $0$. The product of the diagonal entries of the Smith normal form is $\det(P(xI - A)Q)$, which is $\chi_A$ times a unit. So no diagonal entry is $0$.
:::

::: answer chk:snf-stacked
1. The vectors $(2, 3)$ and $(1, 1)$ form a basis of $\mathbb{Z}^2$, since $\det \begin{pmatrix} 2 & 1 \\ 3 & 1 \end{pmatrix} = -1$. The vectors $e_1 = (2, 3)$ and $6e_2 = (6, 6)$ lie in $N$. Conversely $(2, 0) = -2e_1 + 6e_2$ and $(0, 3) = 3e_1 - 6e_2$. So $e_1$ and $6e_2$ span $N$, and they are independent, so they form a basis of $N$.
2. Any basis $e_1, e_2$ of $\mathbb{Z}^2$ works with $d_1 = d_2 = 2$: the vectors $2e_1$ and $2e_2$ form a basis of $2\mathbb{Z}^2$, since a vector lies in $2\mathbb{Z}^2$ exactly when both its coordinates in the basis $e_1, e_2$ are even.
3. By @cor:snf-quotient-of-stacked with $r = n$, $\mathbb{Z}^n / N \cong \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_n$, which has $|d_1 \cdots d_n|$ elements.
:::

::: answer chk:snf-invariant
1. The prime powers are $2, 3$ from $6$, then $2, 5$ from $10$, and $3, 5$ from $15$. Each prime appears twice with the exponent $1$, so the invariant factors are $30, 30$.
2. The matrix is already in Smith normal form, since $x$ divides $x(x - 1)$. The invariant factors are $x$ and $x(x - 1)$, and $\operatorname{Ann}(M) = (x(x - 1))$ by @prop:snf-annihilator.
3. The invariant factors are $2, 12$, so the annihilator is $12\mathbb{Z}$. The element $(1, 1)$ has the order $\operatorname{lcm}(4, 6) = 12$, so its annihilator is also $12\mathbb{Z}$.
:::

::: answer chk:snf-elementary
1. Here $12 = 4 \cdot 3$ and $18 = 2 \cdot 9$, so the elementary divisors are $2, 4, 3, 9$. The invariant factors are $2 \cdot 3 = 6$ and $4 \cdot 9 = 36$.
2. The largest invariant factor takes the largest power of each prime: $8 \cdot 9 = 72$. Then $4 \cdot 3 = 12$, then $2$. So the factors are $2, 12, 72$, and the order is $2 \cdot 12 \cdot 72 = 1728 = 2 \cdot 4 \cdot 8 \cdot 3 \cdot 9$.
3. $x^3 - x = x(x - 1)(x + 1)$ with three coprime factors, so the elementary divisors are $x$, $x - 1$ and $x + 1$.
:::

::: answer chk:snf-uniqueness
1. Yes. Both have the elementary divisors $2, 3, 4$.
2. The powers of $2$ are $8$ and $2$, rows of $3$ and $1$ boxes. So $c_1(2) = 2$, $c_2(2) = 1$, $c_3(2) = 1$ and $c_1(3) = 1$.
3. $T/3T$ is $\mathbb{Z}/3 \oplus \mathbb{Z}/3$ for the first group and $\mathbb{Z}/3$ for the second. The dimensions $2$ and $1$ over $\mathbb{F}_3$ differ, so the groups are not isomorphic.
:::

::: answer chk:snf-corollaries
1. $\mathbb{Z}/10 \oplus \mathbb{Z}/21$ is cyclic, since $\gcd(10, 21) = 1$. $\mathbb{Z}/10 \oplus \mathbb{Z}/15$ is not, since $\gcd(10, 15) = 5$. $\mathbb{Z} \oplus \mathbb{Z}/2$ is not, since $s + t = 2$.
2. The torsion part has the elementary divisors $2, 4, 3, 9$ and the invariant factors $6, 36$. With the free part, $s + t = 1 + 2 = 3$ generators.
3. $F = \mathbb{Z}(1, 0)$ and $F = \mathbb{Z}(1, 1)$. Each is free of rank $1$, meets $0 \oplus \mathbb{Z}/2$ only in $0$, and together with it spans $M$.
:::

::: answer chk:snf-abelian
1. $72 = 2^3 \cdot 3^2$. There are $3$ choices for the part of order $8$ and $2$ for the part of order $9$, so $6$ groups.
2. $\sigma(6) = 1 + 2 + 3 + 6 = 12$. All quotients are cyclic, since $6$ has no square factor.
3. Yes, with $a = 2$, $b = 2$ and $d = 4$, since $0 \leq 2 < 4$. Here $\gcd(2, 2, 4) = 2$, so $d_1 = 2$ and $d_2 = 8/2 = 4$. The quotient is $\mathbb{Z}/2 \oplus \mathbb{Z}/4$.
:::

## Solutions

::: solution exr:snf-two-by-two
1. $\Delta_1 = 3$ and $\det = 36 - 54 = -18$, so the form is $\operatorname{diag}(3, 6)$, and the group is $\mathbb{Z}/3 \oplus \mathbb{Z}/6$.
2. $\Delta_1 = 2$ and $\det = 56 - 60 = -4$, so the form is $\operatorname{diag}(2, 2)$, and the group is $\mathbb{Z}/2 \oplus \mathbb{Z}/2$.
3. $\Delta_1 = 1$ and $\det = 35$, so the form is $\operatorname{diag}(1, 35)$, and the group is $\mathbb{Z}/35$. This is the Chinese remainder theorem: $\mathbb{Z}/5 \oplus \mathbb{Z}/7 \cong \mathbb{Z}/35$.
:::

::: solution exr:snf-z4-z6-z9
1. The prime powers are $4$, then $2$ and $3$, then $9$. So the elementary divisors are $2, 4, 3, 9$, and the invariant factors are $2 \cdot 3 = 6$ and $4 \cdot 9 = 36$.
2. $\mathbb{Z}/12 \oplus \mathbb{Z}/18$ has the elementary divisors $4, 3, 2, 9$, the same list. So the groups are isomorphic by @thm:snf-uniqueness.
:::

::: solution exr:snf-order-60
$60 = 2^2 \cdot 3 \cdot 5$. The part of order $4$ is $\mathbb{Z}/4$ or $\mathbb{Z}/2 \oplus \mathbb{Z}/2$. So there are two groups: $\mathbb{Z}/60$, with the elementary divisors $4, 3, 5$, and $\mathbb{Z}/2 \oplus \mathbb{Z}/30$, with the elementary divisors $2, 2, 3, 5$.
:::

::: solution exr:snf-cyclic-sums
1. $\mathbb{Z}/6 \oplus \mathbb{Z}/35 \cong \mathbb{Z}/210$ is cyclic, since $\gcd(6, 35) = 1$. $\mathbb{Z}/6 \oplus \mathbb{Z}/9 \cong \mathbb{Z}/3 \oplus \mathbb{Z}/18$ is not, since $\gcd(6, 9) = 3$.
2. Cyclic. The polynomials $x^2 + 1$ and $x - 1$ are coprime, so the sum is $\mathbb{Q}[x]/((x^2 + 1)(x - 1))$ by @prop:snf-crt-split.
3. Not cyclic. The invariant factors are $x - 1, x - 1$, so $t = 2$, and @cor:snf-cyclic-test applies.
:::

::: solution exr:snf-order-360
$360 = 2^3 \cdot 3^2 \cdot 5$. The part of order $8$ has the elementary divisors $8$, or $2, 4$, or $2, 2, 2$. The part of order $9$ has $9$, or $3, 3$. This gives $6$ groups, with the invariant factors
$$ 360; \quad 3, 120; \quad 2, 180; \quad 6, 60; \quad 2, 2, 90; \quad 2, 6, 30 . $$
Only the first is cyclic.
:::

::: solution exr:snf-qx-two
1. $xI - A = \begin{pmatrix} x - 1 & -1 \\ 0 & x - 1 \end{pmatrix}$ has the entry $-1$, so $\Delta_1 = 1$, and $\det = (x - 1)^2$. The form is $\operatorname{diag}(1, (x - 1)^2)$, and $V_A \cong \mathbb{Q}[x]/((x - 1)^2)$ is cyclic.
2. $xI - A = \begin{pmatrix} x & 1 \\ -1 & x \end{pmatrix}$ has $\Delta_1 = 1$ and $\det = x^2 + 1$. The form is $\operatorname{diag}(1, x^2 + 1)$, and $V_A \cong \mathbb{Q}[x]/(x^2 + 1)$.
3. $xI - A = \operatorname{diag}(x - 2, x - 3)$. The entries have the gcd $1$, and $\det = (x - 2)(x - 3)$. The form is $\operatorname{diag}(1, (x - 2)(x - 3))$, and $V_A \cong \mathbb{Q}[x]/((x - 2)(x - 3)) \cong \mathbb{Q}[x]/(x - 2) \oplus \mathbb{Q}[x]/(x - 3)$. The matrix is diagonal, but the module is cyclic.
:::

::: solution exr:snf-stacked-basis
The matrix with the columns $(3, 1)$ and $(1, 3)$ has $\Delta_1 = 1$ and $\det = 8$, so $d_1 = 1$ and $d_2 = 8$. Take $e_1 = (1, 3)$ and $e_2 = (0, 1)$. They form a basis of $\mathbb{Z}^2$, since $\det \begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix} = 1$. The vectors $e_1 = (1, 3)$ and $8e_2 = (0, 8)$ lie in $N$, since $(0, 8) = 3 \cdot (1, 3) - (3, 1)$. Conversely $(1, 3) = e_1$ and $(3, 1) = 3e_1 - 8e_2$. So $e_1$ and $8e_2$ form a basis of $N$, and $\mathbb{Z}^2 / N \cong \mathbb{Z}/8$ by @cor:snf-quotient-of-stacked.
:::

::: solution exr:snf-z3-quotient
The entries have the gcd $\Delta_1 = 2$. A run of @alg:snf-smith gives $D = \operatorname{diag}(2, 6, 12)$. So $\mathbb{Z}^3 / N \cong \mathbb{Z}/2 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}/12$, with the elementary divisors $2, 2, 4, 3, 3$. The order is $2 \cdot 6 \cdot 12 = 144$, and the cofactor expansion along the first row gives $\det A = 2(-96 + 48) - 4(96 - 120) + 4(24 - 60) = -144$.
:::

::: solution exr:snf-index-p
1. The group $\mathbb{Z}^n / N$ has order $p$, so $p$ kills each of its elements by Lagrange's theorem. So $pv \in N$ for every $v$, and $p\mathbb{Z}^n \subseteq N$. A group of prime order is cyclic, so $\mathbb{Z}^n / N \cong \mathbb{Z}/p$.
2. By part 1 and the correspondence theorem, the subgroups of index $p$ correspond to the subgroups of index $p$ of $\mathbb{Z}^n / p\mathbb{Z}^n = \mathbb{F}_p^n$. A subgroup of $\mathbb{F}_p^n$ is closed under multiplication by the scalars $0, 1, \dots, p - 1$, so it is a subspace, and index $p$ means dimension $n - 1$. Such a subspace is the kernel of a nonzero linear form, and two forms have the same kernel exactly when one is a nonzero multiple of the other. There are $p^n - 1$ nonzero forms and $p - 1$ nonzero scalars, so there are $(p^n - 1)/(p - 1)$ subspaces.
3. For $n = 2$ the count is $p + 1 = \sigma(p)$.
:::

::: solution exr:snf-not-pid
Suppose $P \begin{pmatrix} 2 & x \end{pmatrix} Q = \begin{pmatrix} d & 0 \end{pmatrix}$ with $P$ a unit of $R$ and $Q$ invertible. The entry $d$ is a combination of $2$ and $x$, so $d \in (2, x)$. Also $\begin{pmatrix} 2 & x \end{pmatrix} = P^{-1} \begin{pmatrix} d & 0 \end{pmatrix} Q^{-1}$, so $2$ and $x$ are multiples of $d$. So $(2, x) = (d)$. But $d \mid 2$ forces $d$ to be a constant, $\pm 1$ or $\pm 2$, and $d \mid x$ then forces $d = \pm 1$. Then $1 \in (2, x)$. This is false: every element $2f + xg$ has an even constant term.
:::

::: solution exr:snf-subgroups-q
1. Let $a_1/b_1, \dots, a_k/b_k$ generate $H \subseteq \mathbb{Q}$, and let $b = b_1 \cdots b_k$. Then $H \subseteq \frac{1}{b}\mathbb{Z}$, and $q \mapsto bq$ is an isomorphism $\frac{1}{b}\mathbb{Z} \to \mathbb{Z}$. A subgroup of $\mathbb{Z}$ is cyclic, so $H$ is cyclic.
2. If $\mathbb{Q}$ were finitely generated, it would be cyclic by part 1, $\mathbb{Q} = \mathbb{Z}q$ with $q \neq 0$. But $q/2$ is not an integer multiple of $q$.
3. If $nq = 0$ with $n \neq 0$, then $q = 0$. So $\mathbb{Q}$ has no torsion. The hypothesis that fails is that $\mathbb{Q}$ is finitely generated.
:::

::: solution exr:snf-unimodular-row
Let $a = \begin{pmatrix} a_1 & \dots & a_n \end{pmatrix}$. By @thm:snf-smith there are a unit $u$ and an invertible $Q$ with $uaQ = \begin{pmatrix} d & 0 & \dots & 0 \end{pmatrix}$. By @prop:snf-minors, $d \sim \Delta_1 = 1$, so $d$ is a unit. So $a = w \cdot (\text{row } 1 \text{ of } Q^{-1})$ with the unit $w = u^{-1}d$. Multiply the first row of $Q^{-1}$ by $w$. The result has the first row $a$ and the determinant $w \det Q^{-1}$, which is a unit.

For $(6, 10, 15)$ the matrix
$$ \begin{pmatrix} 6 & 10 & 15 \\ 1 & 1 & 1 \\ 0 & 1 & 2 \end{pmatrix} $$
works: the cofactor expansion along the third row gives $\det = -(6 - 15) + 2(6 - 10) = 9 - 8 = 1$.
:::

::: solution exr:snf-hom-count
1. A homomorphism from a direct sum is given by its restrictions to the summands, which can be any homomorphisms. A homomorphism to a direct sum is given by its coordinates, which can be any homomorphisms. So $\operatorname{Hom}(G, H)$ is in bijection with the families of maps $\mathbb{Z}/m_i \to \mathbb{Z}/n_j$. By @prop:modh-hom-cyclic there are $\gcd(m_i, n_j)$ of each.
2. $\gcd(4, 6) \gcd(4, 8) \gcd(6, 6) \gcd(6, 8) = 2 \cdot 4 \cdot 6 \cdot 2 = 96$.
3. Write $G$ by its elementary divisors. For $q = p^k$, only the summands of order a power of $p$ give factors other than $1$. A summand $\mathbb{Z}/p^e$ gives $p^{\min(k, e)}$. So $|\operatorname{Hom}(\mathbb{Z}/p^k, G)| = p^{c_1 + \dots + c_k}$, where $c_j = c_j(p)$ is the number of boxes in column $j$ of @fig:snf-young. The counts for $k = 1, 2, \dots$ give all the $c_k(p)$, and these give the elementary divisors, as in the proof of @thm:snf-uniqueness. So $G \cong G'$.
:::

::: solution exr:snf-sublattice-count
1. If $\mathbb{Z}^2 / N \cong \mathbb{Z}/n$, the quotient map followed by the isomorphism is onto with the kernel $N$. Conversely, an onto $f$ with the kernel $N$ gives $\mathbb{Z}^2 / N \cong \mathbb{Z}/n$. If $f$ and $g$ are onto with the same kernel $N$, they induce isomorphisms $\bar f, \bar g: \mathbb{Z}^2/N \to \mathbb{Z}/n$, and $g = \alpha \circ f$ with the automorphism $\alpha = \bar g \circ \bar f^{-1}$. Since $f$ is onto, different $\alpha$ give different $\alpha \circ f$.
2. A homomorphism $f$ is given by $(f(e_1), f(e_2)) = (x, y) \in (\mathbb{Z}/n)^2$, and it is onto when $x$ and $y$ generate $\mathbb{Z}/n$, that is, when $\gcd(x, y, n) = 1$. By the Chinese remainder theorem the count is multiplicative in $n$. For $n = p^k$ the pairs must not both be multiples of $p$, which leaves $p^{2k} - p^{2k - 2} = p^{2k}(1 - 1/p^2)$ pairs.
3. $\mathbb{Z}/n$ has $\varphi(n) = n \prod_{p \mid n} (1 - 1/p)$ automorphisms, one for each unit. Each subgroup is the kernel of exactly $\varphi(n)$ onto maps, so the count is $n^2 \prod (1 - 1/p^2) / (n \prod (1 - 1/p)) = n \prod_{p \mid n} (1 + 1/p)$. For $n = 4$ this is $4 \cdot 3/2 = 6$, the six subgroups of @ex:snf-index-four with the quotient $\mathbb{Z}/4$.
:::

::: solution exr:snf-smith1861
Smith works with the determinants of the square submatrices of each order, and with their greatest common divisors. His invariants of the matrix are the quotients of these gcds, our $d_k = \Delta_k / \Delta_{k-1}$ of @prop:snf-minors. He shows that a unimodular change on each side brings the matrix to a diagonal form with these invariants. The proof of @thm:snf-smith in this chapter uses the Bézout step and the length $\ell(a)$, so it works over every principal ideal domain. Over $\mathbb{Z}$ the two arguments share one fact: the gcds of the minors do not change under invertible changes of rows and columns.
:::

::: solution exr:snf-frobenius1879
Frobenius calls the quotients $d_k = \Delta_k / \Delta_{k-1}$ the elementary divisors (Elementartheiler) of the matrix. In this chapter these are the invariant factors, and the elementary divisors are their prime power parts, as in Weierstrass's work on matrices of polynomials. Frobenius shows that the $\Delta_k$ do not change under invertible changes of rows and columns, so equivalent matrices have the same invariant factors, and that the diagonal form gives the converse. The proof of @thm:snf-uniqueness instead attaches the invariants to the module $R^n / \operatorname{im} A$, which also covers presentations of different sizes.
:::

::: solution exr:snf-kaplansky1949
1. Over a principal ideal domain, @thm:snf-smith brings every matrix to Smith normal form, which is diagonal with $d_1 \mid d_2 \mid \dots$. So a principal ideal domain is an elementary divisor ring.
2. Let $a, b \in R$. The matrix $\begin{pmatrix} a & b \end{pmatrix}$ is equivalent to $\begin{pmatrix} d & 0 \end{pmatrix}$. As in the solution of @exr:snf-not-pid, $d$ is a combination of $a$ and $b$, and $a$ and $b$ are multiples of $d$. So $(a, b) = (d)$ is principal.
:::

::: solution exr:snf-compute
1. The Smith normal form of the $6 \times 6$ gcd matrix is $\operatorname{diag}(1, 1, 2, 2, 2, 4)$. The product is $32 = 1 \cdot 1 \cdot 2 \cdot 2 \cdot 4 \cdot 2$, the product of $\varphi(1), \dots, \varphi(6)$.
2. For $8 \times 8$ the form is $\operatorname{diag}(1, 1, 2, 2, 2, 2, 4, 12)$, with the product $768 = \varphi(1) \cdots \varphi(8)$. The first invariant factors stay the same, and the last ones change.
3. In one run with $20000$ random matrices, $19600$ had $\det A \neq 0$, and $17911$ of these, about $0.914$, gave a cyclic quotient. By @prop:snf-minors the quotient is cyclic exactly when the four entries have the gcd $1$. The estimate is a little below $0.924$, since the entries are small. With entries from $-1000$ to $1000$ the same count gives about $0.925$.
:::
