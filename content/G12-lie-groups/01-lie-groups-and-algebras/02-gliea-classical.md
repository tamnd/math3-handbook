---
title: The classical groups
---

G4 found the dimensions of $SO(n)$, $U(n)$, $SL(n, \mathbb{R})$ and three more groups, one at a time (@prop:lgp-dimensions). New here are the groups over the quaternions, and one proof for all groups that preserve a form.

## Quaternionic matrices

Let $\mathbb{H}$ be the algebra of quaternions. We multiply vectors of $\mathbb{H}^n$ by scalars on the right. Then a matrix $A \in M(n, \mathbb{H})$ acts on the left, and $A(va) = (Av)a$. Write $v = z + jw$ with $z, w \in \mathbb{C}^n$. This identifies $\mathbb{H}^n$ with $\mathbb{C}^{2n}$. Right multiplication by $i$ is the product by the complex number $i$. Since $zj = j\bar z$ and $jwj = -\bar w$, right multiplication by $j$ is the map
$$ J(z, w) = (-\bar w, \bar z) , \qquad J^2 = -I . $$ {#eq:gliea-j}
It is conjugate-linear: $J(\lambda v) = \bar\lambda J(v)$ for $\lambda \in \mathbb{C}$.

::: proposition prop:gliea-quaternionic (Quaternionic matrices as complex matrices) {lean="none: this library has not stated it yet"}
The real algebra $M(n, \mathbb{H})$ is isomorphic to the algebra of the matrices $B \in M(2n, \mathbb{C})$ with $BJ = JB$. The matrix $A = P + jQ$ with $P, Q \in M(n, \mathbb{C})$ corresponds to
$$ B = \begin{pmatrix} P & -\bar Q \\ Q & \bar P \end{pmatrix} , $$ {#eq:gliea-quaternionic}
and $A^*$ corresponds to $B^*$.
:::

::: proof
A real linear map of $\mathbb{H}^n$ is the product by a matrix over $\mathbb{H}$ exactly if it commutes with the right multiplications by $i$ and $j$. The first condition says that it is a complex matrix $B$, and the second that $BJ = JB$. From $Pj = j\bar P$ and $jQj = -\bar Q$ we get
$$ (P + jQ)(z + jw) = (Pz - \bar Q w) + j(Qz + \bar P w) , $$
which is @eq:gliea-quaternionic. Finally $(P + jQ)^* = P^* - Q^*j = P^* - jQ^{\mathsf{T}}$. Its complex matrix has the rows $(P^*, Q^*)$ and $(-Q^{\mathsf{T}}, P^{\mathsf{T}})$, and this is $B^*$.
:::

For $n = 1$ and $|P|^2 + |Q|^2 = 1$, these are the matrices of $SU(2)$. The unit quaternions are the first case of a new family.

::: definition def:gliea-sp (Compact symplectic group)
The **compact symplectic group** is $Sp(n) = \{ A \in M(n, \mathbb{H}) : A^*A = I \}$, the group of the matrices that preserve the form $v^*w$ on $\mathbb{H}^n$.
:::

::: lean def:gliea-sp
:::

So $Sp(1) = SU(2)$. The groups $Sp(2n, \mathbb{R})$ and $Sp(2n, \mathbb{C})$ consist of the real and the complex $2n \times 2n$ matrices with $A^{\mathsf{T}} J_n A = J_n$, where $J_n$ has the blocks $0, I$ in the first row and $-I, 0$ in the second.

::: pitfall pit:gliea-symplectic-names
The names look alike, and the groups are not. $Sp(n)$ is compact, and its number counts quaternionic coordinates. $Sp(2n, \mathbb{R})$ is not compact, and its number is the size of the matrix. Some books write $Sp(2n)$ or $USp(2n)$ for our $Sp(n)$, and $Sp(n, \mathbb{R})$ for our $Sp(2n, \mathbb{R})$. $Sp(n)$ is the intersection of $U(2n)$ and $Sp(2n, \mathbb{C})$ (@exr:gliea-sp-intersection).
:::

## One table

Let $I_{p,q}$ be the diagonal matrix with $p$ entries $1$ and then $q$ entries $-1$. The groups $O(p, q)$ and $U(p, q)$ consist of the matrices over $\mathbb{R}$ with $A^{\mathsf{T}} I_{p,q} A = I_{p,q}$ and of those over $\mathbb{C}$ with $A^* I_{p,q} A = I_{p,q}$. An $S$ in a name adds $\det A = 1$.

::: proposition prop:gliea-classical-dimensions (The classical groups) {lean="none: Mathlib has the classical matrix groups, but not their structure as Lie groups"}
Let $n \ge 1$ and $m = p + q \ge 1$. Each group of the table is a [[matrix-lie-group|matrix Lie group]], with the dimension and the Lie algebra shown. The last column says when it is compact.

| group | dimension | Lie algebra | compact |
| --- | --- | --- | --- |
| $GL(n, \mathbb{R})$, $GL(n, \mathbb{C})$, $GL(n, \mathbb{H})$ | $n^2$, $2n^2$, $4n^2$ | all matrices | never |
| $SL(n, \mathbb{R})$, $SL(n, \mathbb{C})$ | $n^2 - 1$, $2n^2 - 2$ | $\operatorname{tr} X = 0$ | $n = 1$ |
| $O(p, q)$, $SO(p, q)$ | $m(m - 1)/2$ | $X^{\mathsf{T}} I_{p,q} + I_{p,q} X = 0$ | $pq = 0$ |
| $O(n, \mathbb{C})$, $SO(n, \mathbb{C})$ | $n(n - 1)$ | $X^{\mathsf{T}} + X = 0$ | $n = 1$ |
| $U(p, q)$ | $m^2$ | $X^* I_{p,q} + I_{p,q} X = 0$ | $pq = 0$ |
| $SU(p, q)$ | $m^2 - 1$ | the same, and $\operatorname{tr} X = 0$ | $pq = 0$ |
| $Sp(2n, \mathbb{R})$, $Sp(2n, \mathbb{C})$ | $n(2n + 1)$, $2n(2n + 1)$ | $X^{\mathsf{T}} J_n + J_n X = 0$ | never |
| $Sp(n)$ | $n(2n + 1)$ | $X^* + X = 0$ over $\mathbb{H}$ | always |
:::

::: proof
Matrices over $\mathbb{C}$ and $\mathbb{H}$ are real matrices of a larger size. The groups $GL$ are open sets of matrices.

*Groups of a form.* Let $\mathbb{K}$ be $\mathbb{R}$, $\mathbb{C}$ or $\mathbb{H}$. Let $A^\tau$ be $A^{\mathsf{T}}$ (not for $\mathbb{H}$) or $A^*$, so that $(AB)^\tau = B^\tau A^\tau$. Let $S$ be invertible with $S^\tau = \varepsilon S$ and $\varepsilon = \pm 1$. Each group in the table with a condition $A^\tau S A = S$ is a case of this. The map $F(A) = A^\tau S A$ takes values in the real space $W$ of the matrices $C$ with $C^\tau = \varepsilon C$, and
$$ dF_A(B) = B^\tau S A + A^\tau S B . $$
Let $F(A) = S$ and $C \in W$. Then $A^\tau S$ is invertible, so some $B$ has $A^\tau S B = \frac12 C$. Taking $\tau$ gives $B^\tau S A = \varepsilon \cdot \frac12 C^\tau = \frac12 C$. So $dF_A(B) = C$, and $S$ is a regular value of $F$. By @thm:sie-regular-level-set the group is a closed embedded submanifold, with the tangent space $\{ X : X^\tau S + SX = 0 \}$ at $I$.

*Dimensions.* The map $X \mapsto C = SX$ takes this space onto the space of all $C$ with $C^\tau = -\varepsilon C$, since $(SX)^\tau = \varepsilon X^\tau S$. For $A^{\mathsf{T}}$ and $\varepsilon = 1$ these are the skew-symmetric matrices, of dimension $m(m-1)/2$ over $\mathbb{R}$ or $\mathbb{C}$. For $J_n$ we have $\varepsilon = -1$, and $C$ is symmetric of size $2n$, which gives $n(2n+1)$. For $A^*$ and $\varepsilon = 1$ we have $C^* = -C$. Over $\mathbb{C}$ there are $m$ imaginary diagonal entries and $m(m-1)/2$ free complex entries, so the dimension is $m^2$. Over $\mathbb{H}$ there are $3n$ real numbers on the diagonal and $4 \cdot n(n-1)/2$ above it, together $n(2n+1)$.

*Determinant 1.* On $GL$ we have $d(\det)_A(AB) = \det A \operatorname{tr} B$, so $1$ is a regular value of $\det$, and the tangent space of $SL$ at $I$ is $\operatorname{tr} X = 0$. For $O(p, q)$ and $O(n, \mathbb{C})$ the condition gives $(\det A)^2 = 1$. So the part with $\det A = 1$ is open and closed, with the same tangent space. For $U(p, q)$ the condition gives $|\det A| = 1$, and $\det \colon U(p, q) \to S^1$ is smooth. Its differential at $A$ is $AX \mapsto \det A \operatorname{tr} X$. This is onto the tangent line $i\mathbb{R} \det A$, since $X = isI$ is allowed for real $s$. So $SU(p, q)$ has one dimension less.

*Compactness.* All groups except $GL$ are closed sets of matrices, so each is compact exactly if it is bounded. If $A^*A = I$, all entries have absolute value at most $1$. This covers $Sp(n)$ and the cases $pq = 0$. For $n = 1$, $SL$ is $\{1\}$ and $O(1, \mathbb{C})$ is $\{1, -1\}$. The groups $GL$ contain $tI$ for all $t > 0$. In the other cases take
$$ \begin{pmatrix} \cosh t & \sinh t \\ \sinh t & \cosh t \end{pmatrix} , \qquad \begin{pmatrix} \cosh t & i\sinh t \\ -i\sinh t & \cosh t \end{pmatrix} , \qquad \begin{pmatrix} e^t & 0 \\ 0 & e^{-t} \end{pmatrix} . $$
The first one, in one positive and one negative coordinate, lies in $SO(p, q)$ and $SU(p, q)$. The second one lies in $SO(2, \mathbb{C})$. The third one, in the coordinates $1, 2$ or in the coordinates $k, n + k$, lies in $SL(2)$ and $Sp(2n)$. All are unbounded for $t \to \infty$.
:::

::: example ex:gliea-dimensions (Four dimensions)
$SU(3)$ has the dimension $9 - 1 = 8$, $Sp(2)$ has $2 \cdot 5 = 10$, $SO(5)$ has $5 \cdot 4/2 = 10$, and $SO(1, 3)$ has $4 \cdot 3/2 = 6$. The two dimensions $10$ are no accident: Chapter 4 shows that $Sp(2)$ and $SO(5)$ have isomorphic Lie algebras.
:::

@fig:gliea-classical arranges the groups by the scalars and the form.

::: figure fig:gliea-classical {fig=g12-gliea-classical width=1.0}
The groups of a form, with their real dimensions. Each row is one of $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}$ and each column a kind of form, and $m = p + q$. The compact groups are shaded. The groups $O(p, q)$ and $U(p, q)$ are drawn for $pq > 0$, where they are not compact. Over $\mathbb{H}$ only the Hermitian column is filled, since the text uses no other form there.
:::

::: check chk:gliea-classical
1. Why is $SO(n, \mathbb{C})$ not compact for $n \ge 2$, although $A^{\mathsf{T}} A = I$?
2. Which matrices $X$ form the Lie algebra of $Sp(1)$? Compare with $\mathfrak{su}(2)$.
3. Find the dimension of $SU(2, 1)$ and of $Sp(4, \mathbb{R})$.
:::
