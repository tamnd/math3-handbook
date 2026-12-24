---
title: Solutions
---

## Check yourself

::: answer chk:lmod-concrete
1. No: $3 \cdot 1 = 3 \neq 0$ in $\mathbb{Z}/6$, so $3$ does not kill $\mathbb{Z}/6$. Yes: $3$ kills $\mathbb{Z}/3 \oplus \mathbb{Z}/3$, so it is a $\mathbb{Z}/3$-module, a plane over $\mathbb{F}_3$.
2. The only eigenvalue is $2$, and its eigenvectors span $\langle e_1 \rangle$. So the submodules are $0$, $\langle e_1 \rangle$ and $\mathbb{Q}^2$.
3. No. The products are $\begin{pmatrix} 1 & 2 \\ 0 & 2 \end{pmatrix}$ and $\begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$, so the matrices do not commute.
:::

::: answer chk:lmod-left
1. $1 - g + g^2 + g - g^2 + g^3 = 1 + g^3 = 2$, since $g^3 = 1$.
2. The lines of $\mathbb{F}_2^2$ are $\langle e_1 \rangle$, $\langle e_2 \rangle$ and $\langle e_1 + e_2 \rangle$. The matrix $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ sends $e_2$ to $e_1 + e_2$, and $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ sends $e_1 + e_2$ to $e_1$. So only $\langle e_1 \rangle$ is a submodule, and the submodules are $0$, $\langle e_1 \rangle$ and $\mathbb{F}_2^2$.
3. A homomorphism $D$ would satisfy $D(x \cdot 1) = x D(1)$. But $D(x) = 1$ and $xD(1) = 0$.
:::

::: answer chk:lmod-right
1. $\begin{pmatrix} a & b \\ 0 & 0 \end{pmatrix}\begin{pmatrix} p & q \\ r & s \end{pmatrix} = \begin{pmatrix} ap + br & aq + bs \\ 0 & 0 \end{pmatrix}$, so the set is closed under right multiplication. But $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} a & b \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ a & b \end{pmatrix}$, so it is not a left ideal.
2. $i * j = ji = -k$.
3. A left module over $M_2(k)$, by $AX$, and a right module over $M_3(k)$, by $XB$. The product $BX$ with $B \in M_3(k)$ is not defined.
:::

::: answer chk:lmod-carry-over
1. $\operatorname{Ann}(e_1)$ is the set of the $\begin{pmatrix} 0 & b \\ 0 & d \end{pmatrix}$, and $\operatorname{Ann}(e_2)$ is the set of the $\begin{pmatrix} a & 0 \\ 0 & 0 \end{pmatrix}$.
2. No. For $\varphi = \mathrm{id}$ on $M = k^2$ and $r = E_{11}$, the map $m \mapsto E_{11}m$ is not a homomorphism, since $E_{11}(E_{12}e_2) = e_1$ while $E_{12}(E_{11}e_2) = 0$.
3. The map is a homomorphism exactly when $r$ commutes with all of $\mathbb{H}$, that is, $r \in \mathbb{R}$, the center of $\mathbb{H}$.
:::

::: answer chk:lmod-endomorphisms
1. $\operatorname{End}_\mathbb{Z}(\mathbb{Z}/12) \cong \mathbb{Z}/12$, by @thm:lmod-end-of-r. Its idempotents are $0$, $1$, $4$ and $9$.
2. $M_2(k)^{\mathrm{op}}$, which is isomorphic to $M_2(k)$ by the transpose.
3. The commutant is the set of block matrices $\operatorname{diag}(B, c)$ with $B \in M_2(k)$ and $c \in k$. Such a matrix is idempotent when $B^2 = B$ and $c \in \{0, 1\}$. So $B$ is $0$, $I$, or a projection of rank $1$ onto a line along another line, and $c$ is $0$ or $1$.
:::

::: answer chk:lmod-quivers
1. The matrix has rank $1$, so the representation is $P_1 \oplus S_1 \oplus S_2$.
2. The paths are $e_1$, $e_2$, $e_3$, $a : 1 \to 2$, $b : 2 \to 3$ and $ba$. So $\dim kQ = 6$.
3. $kA_2e_1$ has the basis $e_1$ and $a$. Then $V_1 = e_1(kA_2e_1) = ke_1$ and $V_2 = ka$, and the arrow sends $e_1$ to $a$. So it is $P_1$.
:::

::: answer chk:lmod-free
1. An isomorphism $\mathbb{Z}^2 \cong \mathbb{Z}^3$ would give matrices with $AB = I_2$ and $BA = I_3$. Reducing modulo $2$ gives the same over $\mathbb{F}_2$, so $\mathbb{F}_2^2 \cong \mathbb{F}_2^3$, which is false.
2. $v_5 = v_{2 \cdot 2 + 1}$ is odd. So $s_1t_1(v_5) = s_1(0) = 0$ and $s_2t_2(v_5) = s_2(v_2) = v_5$.
3. $A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & s_1 & s_2 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & 0 \\ 0 & t_1 \\ 0 & t_2 \end{pmatrix}$. Then $AB = I_2$ and $BA = I_3$ by @eq:lmod-cuntz.
:::

## Exercises

::: solution exr:lmod-z6-z4
1. $n = \operatorname{lcm}(6, 4) = 12$. So $M$ is a $\mathbb{Z}/12$-module.
2. $2M = \{0, 2, 4\} \oplus \{0, 2\}$, with $6$ elements.
3. $2a = 0$ in $\mathbb{Z}/6$ gives $a \in \{0, 3\}$, and $2b = 0$ in $\mathbb{Z}/4$ gives $b \in \{0, 2\}$. So there are $4$ such elements.
:::

::: solution exr:lmod-nilpotent
1. $A^2 = \begin{pmatrix} 1 - 1 & -1 + 1 \\ 1 - 1 & -1 + 1 \end{pmatrix} = 0$.
2. $A(x, y) = (x - y, x - y)$, so $\ker A = \operatorname{im} A = \langle (1, 1) \rangle$. A submodule line is spanned by an eigenvector, and the only eigenvalue is $0$. So the submodules are $0$, $\langle (1, 1) \rangle$ and $\mathbb{Q}^2$.
3. Take $b_2 = e_1$ and $b_1 = Ab_2 = (1, 1)$, and let $Q$ have the columns $b_1$, $b_2$. Then $Q^{-1}AQ = N$. So $P = Q^{-1} = \begin{pmatrix} 0 & 1 \\ 1 & -1 \end{pmatrix}$, and $m \mapsto Pm$ is an isomorphism $V_A \to V_N$, since $PA = NP$.
:::

::: solution exr:lmod-left-ideals
1. The rows of $BA$ are combinations of the rows of $A$, so they lie in $W$. Each of the two rows can be any vector of $W$, so $\dim L_W = 2\dim W$.
2. Let $L$ be a left ideal and $W$ the span of the rows of all its matrices, so $L \subseteq L_W$. If $A \in L$ has the row $w$ in row $i$, then $E_{1i}A$ has the first row $w$ and the second row $0$, and $E_{2i}A$ has the second row $w$ and the first row $0$. These lie in $L$, and their sums give all of $L_W$. So $L = L_W$, and $\dim L = 2$ forces $\dim W = 1$.
3. One for each line of $\mathbb{F}_2^2$, so $3$.
:::

::: solution exr:lmod-matrices-bimodule
The axioms are the rules of matrix algebra, and $(AX)B = A(XB)$ is associativity. The set with last column $0$ is a left submodule, since the last column of $AX$ is $A$ times the last column of $X$. For $n \geq 2$ it is not a sub-bimodule: if $B$ swaps the first and the last column, then $XB$ has last column the first column of $X$.
:::

::: solution exr:lmod-transpose-op
1. The transpose is additive, bijective and keeps $I$. The $(i, j)$ entry of $(BA)^{\mathsf{T}}$ is $\sum_k b_{jk}a_{ki}$, and the $(i, j)$ entry of the product of $A^{\mathsf{T}}$ and $B^{\mathsf{T}}$ in $M_n(R^{\mathrm{op}})$ is $\sum_k a_{ki} * b_{jk} = \sum_k b_{jk}a_{ki}$. So $(A * B)^{\mathsf{T}} = A^{\mathsf{T}}B^{\mathsf{T}}$ in $M_n(R^{\mathrm{op}})$.
2. $k^{\mathrm{op}} = k$ since $k$ is commutative.
3. Put $A \cdot u = uA^{\mathsf{T}}$. Then $(AB) \cdot u = uB^{\mathsf{T}}A^{\mathsf{T}} = A \cdot (B \cdot u)$. The map $u \mapsto u^{\mathsf{T}}$ sends $uA^{\mathsf{T}}$ to $Au^{\mathsf{T}}$, so it is an isomorphism onto the columns.
:::

::: solution exr:lmod-end-zn
1. The $\mathbb{Z}$-homomorphisms of $\mathbb{Z}/n$ are its $\mathbb{Z}/n$-homomorphisms, so @thm:lmod-end-of-r gives $(\mathbb{Z}/n)^{\mathrm{op}} = \mathbb{Z}/n$. Directly, $\varphi$ is $m \mapsto ma$ with $a = \varphi(1)$.
2. $e^2 = e$ means $n \mid e(e - 1)$. Since $\gcd(e, e - 1) = 1$, put $a = \gcd(n, e)$ and $b = \gcd(n, e - 1)$; then $n = ab$ with $\gcd(a, b) = 1$. Conversely, for $n = ab$ with $\gcd(a, b) = 1$, the Chinese remainder theorem gives exactly one $e$ with $e \equiv 0 \bmod a$ and $e \equiv 1 \bmod b$. Each prime power of $n$ goes to $a$ or to $b$, so there are $2^r$ idempotents.
3. $60 = 4 \cdot 3 \cdot 5$ gives $8$ idempotents: $0, 1, 16, 21, 25, 36, 40, 45$. The summand $e\mathbb{Z}/60$ is $\mathbb{Z}/b$, where $b$ is the product of the prime powers modulo which $e \equiv 1$. So $16$ gives $\mathbb{Z}/15 \oplus \mathbb{Z}/4$, $21$ gives $\mathbb{Z}/20 \oplus \mathbb{Z}/3$, $25$ gives $\mathbb{Z}/12 \oplus \mathbb{Z}/5$, $36$, $40$ and $45$ give the same three with the summands in the other order, and $0$ and $1$ give $0 \oplus \mathbb{Z}/60$ and $\mathbb{Z}/60 \oplus 0$.
:::

::: solution exr:lmod-c2-modules
1. $v_+ = \frac12(v + Tv)$ has $Tv_+ = v_+$, and $v_- = \frac12(v - Tv)$ has $Tv_- = -v_-$, since $T^2 = I$. So $V$ is the sum of the eigenspaces for $1$ and $-1$, and the sum is direct.
2. $T$ is similar to $I$, to $-I$ or to $\operatorname{diag}(1, -1)$, by the dimensions of the two eigenspaces. These are three modules that are not isomorphic.
3. $T^2 = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} = I$ over $\mathbb{F}_2$. Its only invariant line is $\langle e_1 \rangle$, since $Te_2 = e_1 + e_2$ and $T(e_1 + e_2) = e_2$. So $V$ is not a sum of two lines. Part 1 fails because $\frac12$ does not exist in $\mathbb{F}_2$.
:::

::: solution exr:lmod-quaternion-op
Conjugation is additive and bijective, keeps $1$, and $\overline{pq} = \bar q\,\bar p = \bar p * \bar q$. So it is an isomorphism $\mathbb{H} \to \mathbb{H}^{\mathrm{op}}$. For a right module, $(pq) \cdot m = m\bar q\,\bar p = p \cdot (q \cdot m)$. On the right module $\mathbb{H}$, $i \cdot m = m\bar i = -mi$; for example $i \cdot j = -ji = k$.
:::

::: solution exr:lmod-ibn-op
By @prop:lmod-iso-matrices, $R^m \cong R^n$ gives matrices over $R$ with $AB = I_m$ and $BA = I_n$. The computation of @exr:lmod-transpose-op works for rectangular matrices, so over $R^{\mathrm{op}}$ the transposes satisfy $B^{\mathsf{T}}A^{\mathsf{T}} = I_m$ and $A^{\mathsf{T}}B^{\mathsf{T}} = I_n$. So $(R^{\mathrm{op}})^n \cong (R^{\mathrm{op}})^m$. The same step from $R^{\mathrm{op}}$ back to $(R^{\mathrm{op}})^{\mathrm{op}} = R$ gives the converse. Right $R$-modules are left $R^{\mathrm{op}}$-modules, so invariant basis number for right modules is the same condition.
:::

::: solution exr:lmod-rotation-c3
1. A submodule other than $0$ and $\mathbb{R}^2$ is a line that $T$ maps into itself, spanned by a real eigenvector. The characteristic polynomial of $T$ is $x^2 + x + 1$, which has no real root.
2. The eigenvalues are $\omega = e^{2\pi i/3}$ and $\bar\omega$, with the eigenvectors $(1, -i)$ and $(1, i)$. The submodules are $0$, $\mathbb{C}(1, -i)$, $\mathbb{C}(1, i)$ and $\mathbb{C}^2$.
3. The endomorphisms are the matrices that commute with $T$. Since $T$ is not a scalar, they are the $aI + bT$, and $\mathbb{R}[T] \cong \mathbb{R}[x]/(x^2 + x + 1) \cong \mathbb{C}$, a field.
:::

::: solution exr:lmod-compute-pairs
The function `CommutingPairClasses(2)` of the package returns $88$ pairs and $28$ classes. By hand: the two scalar matrices commute with all $16$ matrices, and each of the other $14$ matrices has a commutant of dimension $2$, with $4$ elements. So there are $2 \cdot 16 + 14 \cdot 4 = 88$ pairs. The classes can be counted by hand too. Fix $A_1$ up to conjugacy, among $0$, $I$, $N$, $I + N$, $\operatorname{diag}(1, 0)$ and the companion matrix $C$ of $x^2 + x + 1$. For $A_1 = 0$ and $A_1 = I$, $A_2$ is any matrix up to conjugacy, which gives $6$ classes each. For the other four, the commutant has $4$ elements, and the invertible elements of the commutant fix each of them under conjugation, which gives $4$ classes each. The total is $6 + 6 + 4 \cdot 4 = 28$.
:::

::: solution exr:lmod-lean-units
The products are $E_{12}E_{21} = E_{11}$ and $E_{21}E_{12} = E_{22}$, and these differ in the entry $(1, 1)$. Both matrices have entries in $\mathbb{Z}$ and only four entries, so Lean can compute them, and `decide` closes the goal:

```lean
example : Matrix.single (0 : Fin 2) (1 : Fin 2) (1 : ℤ) * Matrix.single 1 0 1 ≠
    Matrix.single 1 0 1 * Matrix.single 0 1 1 := by
  decide
```

A proof that shows the entry: assume the two products are equal, take the entry $(0, 0)$ of both sides, and simplify. The left side gives $1$ and the right side gives $0$.

```lean
example : Matrix.single (0 : Fin 2) (1 : Fin 2) (1 : ℤ) * Matrix.single 1 0 1 ≠
    Matrix.single 1 0 1 * Matrix.single 0 1 1 := by
  intro h
  have := congrFun (congrFun h 0) 0
  simp [Matrix.mul_apply, Matrix.single] at this
```

Both proofs were checked against Mathlib.
:::

::: solution exr:lmod-end-right
Let $\varphi$ be an endomorphism of $R_R$, and put $a = \varphi(1)$. Then $\varphi(r) = \varphi(1 \cdot r) = \varphi(1)r = ar$, so $\varphi = \lambda_a$, and each $\lambda_a$ is a homomorphism since $\lambda_a(rs) = ars = \lambda_a(r)s$. Now $\lambda_a\lambda_b(r) = abr = \lambda_{ab}(r)$, so the order is kept. The endomorphisms act on the left and the scalars on the right, so they do not interfere; for a left module both act on the left, and the reversal appears. If $R$ is commutative, then $R^{\mathrm{op}} = R$ and both say $\operatorname{End}_R(R) \cong R$.
:::

::: solution exr:lmod-t2-summands
1. For $e = \begin{pmatrix} a & b \\ 0 & d \end{pmatrix}$, $e^2 = e$ gives $a^2 = a$, $d^2 = d$ and $b(a + d) = b$. So the idempotents are $0$, $I$, $\begin{pmatrix} 1 & b \\ 0 & 0 \end{pmatrix}$ and $\begin{pmatrix} 0 & b \\ 0 & 1 \end{pmatrix}$ for any $b$.
2. $Re_{11}$ is the set of the $\begin{pmatrix} a & 0 \\ 0 & 0 \end{pmatrix}$, a copy of the submodule $\langle e_1 \rangle$ of the columns. $Re_{22}$ is the set of the $\begin{pmatrix} 0 & b \\ 0 & d \end{pmatrix}$, a copy of all the columns $k^2$. Since $e_{11} + e_{22} = 1$, ${}_RR = Re_{11} \oplus Re_{22}$.
3. By @thm:lmod-end-of-r, the idempotents of $\operatorname{End}_R(R)$ are the maps $r \mapsto re$ for the idempotents $e$ of $R$. For $e = \begin{pmatrix} 1 & b \\ 0 & 0 \end{pmatrix}$, $N = Re$ is the set of the $\begin{pmatrix} x & xb \\ 0 & 0 \end{pmatrix}$ and $K = R(1 - e) = Re_{22}$. So the decompositions are ${}_RR = Re \oplus Re_{22}$, one for each $b \in k$. Right multiplication by $e_{11}$ is an isomorphism $Re \to Re_{11}$, so the summands are always isomorphic to $Re_{11}$ and $Re_{22}$, though the submodule $Re$ changes with $b$.
:::

::: solution exr:lmod-double-commutant
1. With $Je_1 = 0$, $Je_2 = e_1$ and $Je_3 = e_2$, the vector $e_3$ is cyclic. If $XJ = JX$, write $Xe_3 = ae_3 + be_2 + ce_1 = p(J)e_3$ with $p = a + bx + cx^2$. Then $X$ and $p(J)$ agree on $e_3$, $Je_3$ and $J^2e_3$, a basis, so $X = p(J)$. The matrices $I$, $J$, $J^2$ are independent, so the dimension is $3$.
2. A matrix commutes with every $a + bJ + cJ^2$ exactly when it commutes with $J$. So $\{J\}'' = \{J\}'$.
3. The test of the package for $J_3(0)$ gives the dimension $3$.
:::

::: solution exr:lmod-weyl-charp
1. Multiplication by $x$ maps $(x^p)$ into itself. The derivative does too, since $(x^pg)' = px^{p-1}g + x^pg' = x^pg'$. So both act on $k[x]/(x^p)$, and @eq:lmod-weyl holds there because it holds on $k[x]$. The quotient has dimension $p$.
2. The traces give $0 = \operatorname{tr}(PQ - QP) = \operatorname{tr}(I) = n \cdot 1$ in $k$, so $p \mid n$.
3. By induction, $\partial X^n - X^n\partial = nX^{n-1}$: from $n$ to $n + 1$, $\partial X^{n+1} = (X^n\partial + nX^{n-1})X = X^n(X\partial + 1) + nX^n = X^{n+1}\partial + (n + 1)X^n$. For $n = p$ the right side is $0$. In the same way $X\partial^n - \partial^nX = -n\partial^{n-1}$. So $X^p$ and $\partial^p$ commute with both generators, hence with all of $A_1$.
:::

::: solution exr:lmod-kronecker
1. An isomorphism is a pair of nonzero scalars $(f_1, f_2)$ with $f_2a = a'f_1$ and $f_2b = b'f_1$, so $(a', b') = (f_2/f_1)(a, b)$.
2. $(0, 0) = (k \rightrightarrows 0) \oplus (0 \rightrightarrows k)$. A splitting of $(a, b)$ into nonzero summands must split the dimension vector $(1, 1)$ as $(1, 0) + (0, 1)$, and then both maps are $0$. So $(a, b) \neq (0, 0)$ is indecomposable, and by part 1 the classes are the points $(a : b)$ of the projective line.
3. Over an infinite field the projective line is infinite. The graph of the Kronecker quiver has a double edge, so it is not a Dynkin diagram [@gabriel1972].
:::

::: solution exr:lmod-hamilton
1. A nonzero submodule contains some $q \neq 0$, hence $q^{-1}q = 1$, hence all of $\mathbb{H}$.
2. $\operatorname{End}_\mathbb{H}(\mathbb{H}) \cong \mathbb{H}^{\mathrm{op}} \cong \mathbb{H}$.
3. For $w \in \mathbb{C}$, $wj = j\bar w$. So $q = z + wj$ sends $1$ to $1 \cdot z + j\bar w$ and $j$ to $zj + wj^2 = 1 \cdot (-w) + j\bar z$. Its matrix is $\begin{pmatrix} z & -w \\ \bar w & \bar z \end{pmatrix}$. So $i$, $j$ and $k = ij$ give $\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}$, $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and $\begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix}$. The product of the first two is the third, and its square is $-I$, so $ijk = k^2 = -1$.
4. An $\mathbb{H}$-module $M$ of finite dimension over $\mathbb{R}$ is spanned over $\mathbb{H}$ by finitely many elements. The proof of A1 that a spanning set contains a basis uses only inverses of nonzero scalars, so it works over $\mathbb{H}$, and $M \cong \mathbb{H}^d$. So $\dim_\mathbb{R} M = 4d$, which is never $3$.
:::
