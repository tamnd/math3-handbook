---
title: Solutions
---

## Check yourself

::: answer chk:fsi-opening
1. The sign character gives $1 \times 1$ matrices $\pm 1$, which are real. So it has real type.
2. The elements of $D_4$ are $r^k$ and $r^k s$ with $0 \le k \le 3$. Since $sr^ks = r^{-k}$, each $(r^k s)^2 = r^k r^{-k} = 1$, and $(r^2)^2 = 1$. So only $r$ and $r^3$ have order $4$.
3. By @prop:chor-constructions, $\overline{\chi}$ is the character of $V^*$. Since $\langle \overline{\chi}, \overline{\chi} \rangle = \langle \chi, \chi \rangle = 1$, it is irreducible by @thm:chor-irreducibility. Since $\chi$ is not real valued, $\overline{\chi} \ne \chi$.
:::

::: answer chk:fsi-forms
1. The matrices $\rho(r)$ and $\rho(s)$ are orthogonal, so $\rho(g)^{\mathsf T} I \rho(g) = I$ for $g = r, s$. The elements $g$ with $\rho(g)^{\mathsf T}\rho(g) = I$ form a subgroup, and $r$ and $s$ generate $D_4$. So $I$ is invariant.
2. Here $g$ acts as the number $\chi(g)$. It is a real root of unity, so $\chi(g) = \pm 1$ and $B(gu, gv) = \chi(g)^2 uv = uv$.
3. By @prop:fsi-self-dual, a nonzero invariant form makes $\chi$ real valued. A character of complex type is not real valued.
:::

::: answer chk:fsi-indicator
1. Here $\nu(1) = \frac{1}{|G|}\sum_g 1 = 1$.
2. Write $\chi = \sum_s m_s\chi_s$ with irreducible $\chi_s$. The indicator is linear in $\chi$, so $\nu(\chi) = \sum_s m_s\nu(\chi_s)$ is an integer by @thm:fsi-indicator. So $\nu(\overline{\chi}) = \overline{\nu(\chi)} = \nu(\chi)$.
3. The sum is $|G|\nu(\chi)$, and $\nu(\chi) \in \{1, 0, -1\}$ by @thm:fsi-indicator.
:::

::: answer chk:fsi-square-roots
1. All three characters of $S_3$ have $\nu = 1$, so $r(1) = 1 + 1 + 2 = 4$. Without $1$ this leaves $3$ elements of order $2$, the three transpositions.
2. Let $C_4 = \langle g \rangle$. The squares of $1, g, g^2, g^3$ are $1, g^2, 1, g^2$, so $r = 2, 0, 2, 0$. The characters $\chi_k(g) = i^k$ have $\nu = 1, 0, 1, 0$ for $k = 0, 1, 2, 3$, since $\chi_0$ and $\chi_2$ have real values and $\chi_1$ and $\chi_3$ do not. Then $\chi_0 + \chi_2$ takes the values $2, 0, 2, 0$, as the theorem says.
3. Each $x \in G$ is a square root of exactly one element, $x^2$. So $\sum_g r(g)$ counts each $x$ once.
:::

::: answer chk:fsi-real-classes
1. The classes of $D_4$ are $\{1\}$, $\{r^2\}$, $\{r, r^3\}$, $\{s, r^2 s\}$ and $\{rs, r^3 s\}$. Since $r^{-1} = r^3$ and the other elements have order at most $2$, each class holds the inverses of its elements. The classes of $Q_8$ are $\{1\}$, $\{-1\}$, $\{\pm i\}$, $\{\pm j\}$ and $\{\pm k\}$, and $i^{-1} = -i$, $j^{-1} = -j$, $k^{-1} = -k$.
2. Let $C_6 = \langle g \rangle$. It is abelian, so the class of $g^k$ is real exactly when $g^{2k} = 1$, that is, for $k = 0$ and $k = 3$. The character $\chi_m(g) = e^{2\pi i m/6}$ is real valued exactly when $e^{2\pi i m/6} = \pm 1$, that is, for $m = 0$ and $m = 3$. There are two of each, as @prop:fsi-real-count says.
3. The order $15$ is odd, so by @cor:fsi-odd-order there is only one, the trivial character.
:::

::: answer chk:fsi-real-algebra
1. The characters $\chi_0$ and $\chi_2$ of $C_4$ have real type, and $\chi_1$, $\chi_3 = \overline{\chi_1}$ form a pair of complex type. So $\mathbb{R}[C_4] \cong \mathbb{R} \times \mathbb{R} \times \mathbb{C}$, and $1 + 1 + 2 = 4$.
2. The factor $M_{\chi_s(1)}(\mathbb{R})$ has the real dimension $\chi_s(1)^2$. The factor $M_{\psi_t(1)/2}(\mathbb{H})$ has $4(\psi_t(1)/2)^2 = \psi_t(1)^2$. The factor $M_{\theta_u(1)}(\mathbb{C})$ has $2\theta_u(1)^2 = \theta_u(1)^2 + \overline{\theta_u}(1)^2$. So the sum is $\sum_\chi \chi(1)^2$ over all irreducible $\chi$, which is $|G|$ by @thm:msk-regular.
3. The four linear characters have real type, so $m_{\mathbb{R}} = 1$ for them. The character $\psi$ has quaternionic type, so $m_{\mathbb{R}}(\psi) = 2$.
:::

## Exercises

::: solution exr:fsi-cyclic-three
Let $C_3 = \langle g \rangle$. The squares of $1, g, g^2$ are $1, g^2, g$. So
$$ \nu(\chi) = \tfrac{1}{3}\bigl(\chi(1) + \chi(g^2) + \chi(g)\bigr) . $$
This is $1$ for the trivial character. For $\chi_1$ it is $\frac{1}{3}(1 + \omega^2 + \omega) = 0$, and for $\chi_2$ it is $\frac{1}{3}(1 + \omega^4 + \omega^2) = \frac{1}{3}(1 + \omega + \omega^2) = 0$. So the types are real, complex and complex.
:::

::: solution exr:fsi-s4-involutions
A permutation with $\sigma^2 = 1$ is a product of disjoint transpositions. There is $1$ with no transposition, $\binom{4}{2} = 6$ with one, and $3$ with two. So there are $10$. The partitions of $4$ give $f^{(4)} = 1$, $f^{(3, 1)} = 3$, $f^{(2, 2)} = 2$, $f^{(2, 1, 1)} = 3$ and $f^{(1^4)} = 1$, with the sum $10$. The degrees of $S_4$ are $1, 1, 2, 3, 3$ (@sec:ctab-small), with the sum $10$. This agrees with @cor:fsi-symmetric-involutions and with @thm:fsi-square-roots, since all five characters have $\nu = 1$.
:::

::: solution exr:fsi-s3-plane
Let $\chi$ be the character of degree $2$, with the values $2, 0, -1$ on the classes of $1$, $(1\ 2)$ and $(1\ 2\ 3)$. By the formula of @sec:fsi-indicator, $\nu(\chi) = \frac{1}{6}(4 \cdot 2 + 2 \cdot (-1)) = 1$, so $\chi$ has real type.

For the second way, let $S_3$ act on the triangle with the vertices $e^{2\pi i k/3}$ in $\mathbb{R}^2 = \mathbb{C}$. The rotation $R$ of @sec:fsi-opening and the reflection $\operatorname{diag}(1, -1)$ permute the vertices, and they generate a group of $6$ real matrices that acts on the vertices as $S_3$. The traces are $2$ at $1$, $0$ at the three reflections, and $2\cos(2\pi/3) = -1$ at the two rotations. This is $\chi$, so a basis of real matrices exists.
:::

::: solution exr:fsi-a4-three
On the classes of $1$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ and $(1\ 3\ 2)$ the character is $\psi = 3, -1, 0, 0$. By the formula of @sec:fsi-indicator, $\nu(\psi) = \frac{1}{12}(4 \cdot 3 + 4 \cdot 0 + 4 \cdot 0) = 1$.

For the second way, take the regular tetrahedron with the vertices $v_1 = (1, 1, 1)$, $v_2 = (1, -1, -1)$, $v_3 = (-1, 1, -1)$ and $v_4 = (-1, -1, 1)$. The matrix $\operatorname{diag}(1, -1, -1)$ maps $v_1, v_2, v_3, v_4$ to $v_2, v_1, v_4, v_3$, so it acts as $(1\ 2)(3\ 4)$. The matrix $P$ with $P(x, y, z) = (z, x, y)$ fixes $v_1$ and maps $v_2, v_3, v_4$ to $v_3, v_4, v_2$, so it acts as $(2\ 3\ 4)$. These two permutations generate $A_4$. The vertices span $\mathbb{R}^3$, so a matrix is determined by its action on them. So the group of matrices generated by the two maps isomorphically onto $A_4$, and its inverse is a representation of $A_4$ by real matrices. Its character is $3$ at $1$, $\operatorname{tr}\operatorname{diag}(1, -1, -1) = -1$ at $(1\ 2)(3\ 4)$, and $\operatorname{tr} P = 0$ at the $3$-cycles. This is $\psi$, so $\psi$ has real type.
:::

::: solution exr:fsi-self-dual-matrices
Since $\rho(g)^{\mathsf T}\rho(g^{-1})^{\mathsf T} = (\rho(g^{-1})\rho(g))^{\mathsf T} = I$, we have $(\rho(g)^{\mathsf T})^{-1} = \rho^*(g)$. So $\rho(g)^{\mathsf T}M\rho(g) = M$ holds exactly when $M\rho(g) = \rho^*(g)M$.

In the dual basis of $V^*$, the element $g$ acts by $(gf)(v) = f(g^{-1}v)$, with the matrix $\rho(g^{-1})^{\mathsf T} = \rho^*(g)$. So the matrices $M$ with $M\rho(g) = \rho^*(g)M$ for all $g$ are the intertwining maps $V \to V^*$. If $V$ has a nonzero invariant form, then its matrix is a nonzero intertwining map, and by Schur's lemma (A6, @thm:ssm-schur) it is invertible, so $V \cong V^*$. If $V \cong V^*$, then an invertible intertwining matrix $M$ is the matrix of a nonzero invariant form.
:::

::: solution exr:fsi-form-matrices
Transpose $\rho(g)^{\mathsf T}M\rho(g) = M$ to get $\rho(g)^{\mathsf T}M^{\mathsf T}\rho(g) = M^{\mathsf T}$. As in @exr:fsi-self-dual-matrices, the two equations say $M\rho(g) = \rho^*(g)M$ and $M^{\mathsf T}\rho(g) = \rho^*(g)M^{\mathsf T}$. From the first, $M^{-1}\rho^*(g) = \rho(g)M^{-1}$. So
$$ M^{-1}M^{\mathsf T}\rho(g) = M^{-1}\rho^*(g)M^{\mathsf T} = \rho(g)M^{-1}M^{\mathsf T} . $$
So $C = M^{-1}M^{\mathsf T}$ commutes with every $\rho(g)$, and $C = cI$ by A6, @prop:ssm-schur-closed. Then $M^{\mathsf T} = cM$. Transpose again: $M = cM^{\mathsf T} = c^2 M$. Since $M \ne 0$, $c = \pm 1$, so $M$ is symmetric or alternating, as in @prop:fsi-form-type.
:::

::: solution exr:fsi-odd-squares
Let $|G| = m$, with $m$ odd. For $x \in G$, $x^m = 1$, so $x = x^{m + 1} = (x^2)^{(m + 1)/2}$. So $x$ is determined by $x^2$, and the map $x \mapsto x^2$ is injective. As $G$ is finite, it is a bijection. So
$$ \nu(\chi) = \frac{1}{|G|}\sum_{x \in G}\chi(x^2) = \frac{1}{|G|}\sum_{g \in G}\chi(g) = \langle \chi, 1 \rangle . $$
For an irreducible $\chi \ne 1$ this is $0$ by @thm:chor-orthogonality, so $\chi$ has complex type by @thm:fsi-indicator. In particular it is not real valued.
:::

::: solution exr:fsi-q8-alternating
The elements $\pm 1$ have square $1$, and the six elements $\pm i$, $\pm j$, $\pm k$ have square $-1$. With $\psi(1) = 2$ and $\psi(-1) = -2$,
$$ \nu(\psi) = \tfrac{1}{8}\bigl(2 \cdot 2 + 6 \cdot (-2)\bigr) = -1 . $$
Let $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$. For $g = i$, the matrix $\sigma(i)^{\mathsf T}M\sigma(i)$ has the rows $(-a, b)$ and $(c, -d)$. So invariance under $i$ gives $a = d = 0$. For $g = j$, with $a = d = 0$, the matrix $\sigma(j)^{\mathsf T}M\sigma(j)$ has the rows $(0, -c)$ and $(-b, 0)$. So invariance under $j$ gives $c = -b$. The forms kept by $i$ and $j$ are kept by the group they generate, which is $Q_8$. So the invariant forms are the multiples $b\,\omega$ of $\omega$, whose matrix has the rows $(0, 1)$ and $(-1, 0)$. They are alternating, as @thm:fsi-indicator predicts.
:::

::: solution exr:fsi-a5
The square of an element of $(1\ 2)(3\ 4)$ is $1$. The square of $(1\ 2\ 3)$ is $(1\ 3\ 2)$, which lies in the same class. The square of $g = (1\ 2\ 3\ 4\ 5)$ is $(1\ 3\ 5\ 2\ 4)$, and the square of $g^2$ is $g^4 = g^{-1}$, which is conjugate to $g$, since the column of $g$ in @thm:ctab-a5 is real (@sec:fsi-real-classes). So squaring swaps the two classes of $5$-cycles. With the class sizes $1, 15, 20, 12, 12$,
$$ \nu(\chi) = \tfrac{1}{60}\bigl(16\chi(1) + 20\chi((1\ 2\ 3)) + 12\chi(g) + 12\chi(g^2)\bigr) . $$
For the five rows this gives $\frac{1}{60}(16 + 20 + 24) = 1$, $\frac{1}{60}(48 + 0 + 12(\varphi + 1 - \varphi)) = 1$ twice, $\frac{1}{60}(64 + 20 - 24) = 1$ and $\frac{1}{60}(80 - 20 + 0) = 1$. So all five have real type. By @thm:fsi-square-roots, $r(1) = 1 + 3 + 3 + 4 + 5 = 16$, so $A_5$ has $15$ elements of order $2$. These are the elements of type $(2, 2, 1)$: there are $5$ choices of the fixed point and $3$ ways to pair the other four points.
:::

::: solution exr:fsi-young-real
Let $W$ be the real vector space with the tabloids of shape $\lambda$ as a basis, with $S_n$ permuting them. Its complexification is $M^\lambda$, with the character $\xi^\lambda$. By @prop:symr-triangular, $\chi^\lambda$ occurs exactly once in $\xi^\lambda$.

By @cor:symr-rational, $\chi^\lambda$ has integer values. So the central idempotent $e = \frac{\chi^\lambda(1)}{n!}\sum_\sigma \chi^\lambda(\sigma^{-1})\sigma$ of @thm:chor-central-idempotents lies in $\mathbb{Q}[S_n] \subseteq \mathbb{R}[S_n]$. Let $U = eW$. It is a real subspace, and $S_n$ maps it to itself, since $e$ is central. The map $e$ is given by a real matrix, so the image of $e$ on $M^\lambda$ is the complex span of $U$, and $U_{\mathbb{C}} = eM^\lambda$. By @thm:chor-central-idempotents, $eM^\lambda$ is the sum of the irreducible subrepresentations of $M^\lambda$ with the character $\chi^\lambda$, and there is only one. So $U$ is a real form of the representation with the character $\chi^\lambda$, and $\chi^\lambda$ has real type.
:::

::: solution exr:fsi-every-table
The test `TestBook` in `examples/A8/indicator/indicator_test.go` builds each group of the book, computes its table with @alg:ctab-dixon and the indicators with @alg:fsi-indicator, and runs @alg:fsi-count-roots. It also checks that $\nu = 0$ exactly on the rows that are not real, and that the number of real rows is the number of real classes. All checks pass. The indicators, sorted, are as follows.

| Group | $\nu$ |
|---|---|
| $C_6$ | $0, 0, 0, 0, 1, 1$ |
| $S_3$, $D_4$, $S_4$, $A_5$, $S_5$ | all $1$ |
| $Q_8$ | $-1, 1, 1, 1, 1$ |
| $A_4$ | $0, 0, 1, 1$ |
| $F_{20}$ | $0, 0, 1, 1, 1$ |
| $\mathrm{SL}_2(\mathbb{F}_3)$ | $-1, 0, 0, 0, 0, 1, 1$ |
| $\mathrm{GL}_2(\mathbb{F}_3)$ | $0, 0, 1, 1, 1, 1, 1, 1$ |

Only $Q_8$ and $\mathrm{SL}_2(\mathbb{F}_3)$ have a row of quaternionic type. The degrees of $\mathrm{SL}_2(\mathbb{F}_3)$ are $1, 1, 1, 2, 2, 2, 3$, and the real rows are the trivial row, one row of degree $2$ and the row of degree $3$. A matrix $A \in \mathrm{SL}_2(\mathbb{F}_3)$ with $A^2 = I$ is diagonalizable with the eigenvalues $\pm 1$, and their product is $1$, so $A = \pm I$. So $r(1) = 2$. The row of degree $3$ has real type, since its degree is odd. By @thm:fsi-square-roots, $2 = 1 + 3 + 2\nu(\chi)$ for the real row $\chi$ of degree $2$, and this forces $\nu(\chi) = -1$.
:::

::: solution exr:fsi-lean-quaternion
```lean
import Mathlib.GroupTheory.SpecificGroups.Quaternion

open QuaternionGroup

example (i : ZMod (2 * 2)) :
    orderOf (xa (n := 2) i) = 4 ∧ xa (n := 2) i ^ 2 = a 2 :=
  ⟨orderOf_xa i, xa_sq i⟩
```
The lemma `QuaternionGroup.orderOf_xa` says that each `xa i` has order $4$, and `QuaternionGroup.xa_sq` says that `xa i ^ 2 = a n`. For $n = 2$ the element `a 2` has order $2$, so it is the element $-1$ of $Q_8$. With `a 1` and `a 3`, which are $\pm i$ and also have the square `a 2`, this gives the six square roots of $-1$, as $r(-1) = 6$ in @sec:fsi-square-roots.
:::

::: solution exr:fsi-indicator-trace
Let $\Phi_A(T) = A^{\mathsf T}TA$, and let $E_{kl}$ be the matrix units. The $(k, l)$ entry of $A^{\mathsf T}E_{kl}A$ is $A_{kk}A_{ll}$. So the trace of $\Phi_A$ is $\sum_{k, l}A_{kk}A_{ll} = \operatorname{tr}(A)^2$. On the symmetric matrices take the basis $E_{kk}$ and $E_{kl} + E_{lk}$ with $k < l$. The coefficient of $E_{kk}$ in $\Phi_A(E_{kk})$ is $A_{kk}^2$, and the coefficient of $E_{kl} + E_{lk}$ in $\Phi_A(E_{kl} + E_{lk})$ is $A_{kk}A_{ll} + A_{lk}A_{kl}$. So the trace is
$$ \sum_k A_{kk}^2 + \sum_{k < l}\bigl(A_{kk}A_{ll} + A_{kl}A_{lk}\bigr) = \tfrac{1}{2}\Bigl(\sum_{k, l}A_{kk}A_{ll} + \sum_{k, l}A_{kl}A_{lk}\Bigr) = \tfrac{1}{2}\bigl(\operatorname{tr}(A)^2 + \operatorname{tr}(A^2)\bigr) . $$
The map $\Phi_A$ keeps the symmetric and the alternating matrices, so on the alternating matrices the trace is $\frac{1}{2}(\operatorname{tr}(A)^2 - \operatorname{tr}(A^2))$.

Let $P = \frac{1}{|G|}\sum_g \Phi_{\rho(g)}$. Since $\Phi_{\rho(h)}\Phi_{\rho(g)} = \Phi_{\rho(g)\rho(h)} = \Phi_{\rho(gh)}$, we get $\Phi_{\rho(h)}P = P$ for each $h$, and so $P^2 = P$. The image of $P$ is the set of $T$ with $\Phi_{\rho(h)}T = T$ for all $h$, that is, the matrices of the invariant forms. The trace of a projection is the dimension of its image. With $\operatorname{tr}\rho(g) = \chi(g)$ and $\operatorname{tr}\rho(g)^2 = \chi(g^2)$, this gives
$$ a = \frac{1}{|G|}\sum_g \tfrac{1}{2}\bigl(\chi(g)^2 + \chi(g^2)\bigr), \qquad b = \frac{1}{|G|}\sum_g \tfrac{1}{2}\bigl(\chi(g)^2 - \chi(g^2)\bigr) . $$
So $a - b = \nu(\chi)$, and the last paragraph of the proof of @thm:fsi-indicator finishes the argument.
:::

::: solution exr:fsi-roots-centre
Each $x$ has exactly one square, so $z = \sum_x x^2 = \sum_g r(g)\,g$. For $h \in G$, $hzh^{-1} = \sum_x (hxh^{-1})^2 = z$, since $x \mapsto hxh^{-1}$ is a bijection. So $z$ is central. Let $V$ be irreducible with the character $\chi$. Then $z$ acts on $V$ as an intertwining map, so as a scalar $c_\chi$ by A6, @prop:ssm-schur-closed. Its trace is $\sum_x \chi(x^2) = |G|\nu(\chi)$, so $c_\chi = |G|\nu(\chi)/\chi(1)$.

By @thm:chor-central-idempotents, $e_\chi$ acts as $1$ on $V$ and as $0$ on the other irreducible representations. So $z - \sum_\chi c_\chi e_\chi$ acts as $0$ on every irreducible representation, so on $\mathbb{C}[G]$, which is a sum of them. Applied to $1 \in \mathbb{C}[G]$, this gives $z = \sum_\chi c_\chi e_\chi$. With $e_\chi = \frac{\chi(1)}{|G|}\sum_g \chi(g^{-1})g$, the coefficient of $g$ is
$$ r(g) = \sum_\chi \frac{|G|\nu(\chi)}{\chi(1)} \cdot \frac{\chi(1)}{|G|}\chi(g^{-1}) = \sum_\chi \nu(\chi)\chi(g^{-1}) . $$
Since $x^2 = g$ exactly when $(x^{-1})^2 = g^{-1}$, we have $r(g^{-1}) = r(g)$. So $r(g) = \sum_\chi \nu(\chi)\chi(g)$.
:::

::: solution exr:fsi-real-count-trace
If $f$ is a class function, then so is $Tf$, since $(hgh^{-1})^{-1} = hg^{-1}h^{-1}$. For a class $C$ let $1_C$ be its indicator function. Then $T1_C = 1_{C^{-1}}$, where $C^{-1}$ is the class of the inverses. So $T$ permutes this basis, and its trace is the number of classes with $C^{-1} = C$, the number of real classes. In the basis $\operatorname{Irr}(G)$ (@thm:chor-basis), $T\chi = \overline{\chi}$ by @prop:chor-basic, and $\overline{\chi}$ is again irreducible. So $T$ permutes this basis too, and its trace is the number of real valued $\chi$. The trace does not depend on the basis.
:::

::: solution exr:fsi-quaternionic-even
1. By @thm:fsi-real-realizable, $V$ is a left module over the division ring $\mathbb{H}$. A module of finite dimension over a division ring has a basis, so $V \cong \mathbb{H}^m$ and $\dim_{\mathbb{R}} V = 4m$. So $n = \dim_{\mathbb{C}} V = 2m$. For the second way, $\chi$ is real valued, so $V$ has a nonzero invariant form by @prop:fsi-self-dual. It is not symmetric by @thm:fsi-real-realizable, so it is alternating and nondegenerate by @prop:fsi-form-type. So its rank is $n$, and $n$ is even by A2, @thm:form-symplectic-basis.
2. Let $E = \operatorname{End}_{\mathbb{R}G}(V_{\mathbb{R}})$. It contains the scalar $i$ and the map $J$ of @thm:fsi-real-realizable, which are real linear and commute with $G$. So it contains the span of $1$, $i$, $J$, $iJ$, a copy of $\mathbb{H}$. In a complex basis $e_1, \dots, e_n$ of $V$, take the real basis $e_1, \dots, e_n, ie_1, \dots, ie_n$ of $V_{\mathbb{R}}$. A complex matrix $X + iY$ becomes the real matrix with the blocks $X, -Y$ and $Y, X$, with the trace $2\operatorname{tr} X = 2\operatorname{Re}\operatorname{tr}(X + iY)$. So $V_{\mathbb{R}}$ has the character $2\operatorname{Re}\chi = 2\chi$, and $(V_{\mathbb{R}})_{\mathbb{C}} \cong V \oplus V$. By @eq:fsi-hom-complex, $\mathbb{C} \otimes E \cong M_2(\mathbb{C})$, so $\dim_{\mathbb{R}} E = 4$ and $E \cong \mathbb{H}$.

   If $V_{\mathbb{R}}$ were not simple, it would be $U \oplus U'$ with $U, U' \ne 0$, by @thm:msk-maschke. The projection to $U$ along $U'$ is an idempotent $e \in E$ with $e \ne 0, 1$. But $e(e - 1) = 0$, and a division ring has no zero divisors. So $V_{\mathbb{R}}$ is simple. If $V$ had real type, with $V = U_{\mathbb{C}}$ for a real representation $U$, then $V_{\mathbb{R}} = U \oplus iU$ would not be simple. So $V$ does not have real type.
:::

::: solution exr:fsi-frobenius-schur1906
For a unitary $g$, $g^{-1} = g^* = \overline{g}^{\mathsf T}$, so $(g^{\mathsf T})^{-1} = \overline{g}$. So $g^{\mathsf T}Sg = S$ is the same as $Sg = \overline{g}S$, and its conjugate is $\overline{S}\,\overline{g} = g\overline{S}$.

1. Since $S^{\mathsf T} = S$, we have $S^* = \overline{S}$, and $H^* = S^*\overline{S}^{\,*} = \overline{S}S = H$. For $v \ne 0$, $v^*Hv = v^*S^*Sv = \lVert Sv \rVert^2 > 0$, since $S$ is invertible. Next $Hg = \overline{S}Sg = \overline{S}\,\overline{g}S = g\overline{S}S = gH$. Finally $SH = S\overline{S}S = \overline{H}S$.
2. By the spectral theorem, $H$ has positive eigenvalues. There is a polynomial $p$ with real coefficients with $p(\lambda) = \lambda^{-1/2}$ at each eigenvalue $\lambda$, and $K = H^{-1/2} = p(H)$ is Hermitian and positive definite. Then $K$ commutes with $G$, and from $SH = \overline{H}S$ we get $SK = Sp(H) = p(\overline{H})S = \overline{K}S$. So $S_1 = SK$ satisfies $S_1^{\mathsf T} = K^{\mathsf T}S = \overline{K}S = SK = S_1$, and $g^{\mathsf T}S_1g = g^{\mathsf T}SgK = S_1$. Also $\overline{S_1}S_1 = \overline{S}\,\overline{K}SK = \overline{S}SK^2 = HH^{-1} = I$.
3. Let $U$ be symmetric and unitary, and write $U = X + iY$ with $X$ and $Y$ real. They are symmetric, since $U$ is. From $I = U^*U = (X - iY)(X + iY) = X^2 + Y^2 + i(XY - YX)$ we get $XY = YX$. By the spectral theorem $\mathbb{R}^n$ is the orthogonal sum of the eigenspaces of $X$. Since $Y$ commutes with $X$, it maps each eigenspace to itself, and the spectral theorem for $Y$ on each one gives a real orthogonal $O$ with $O^{\mathsf T}XO$ and $O^{\mathsf T}YO$ diagonal. Then $U = ODO^{\mathsf T}$ with $D$ diagonal and unitary, with the entries $e^{i\theta_k}$. Put $D^{1/2} = \operatorname{diag}(e^{i\theta_k/2})$ and $W = D^{1/2}O^{\mathsf T}$. Then $W$ is unitary and $W^{\mathsf T}W = OD^{1/2}D^{1/2}O^{\mathsf T} = U$.
4. Write $S_1 = W^{\mathsf T}W$ and $g' = WgW^{-1}$, a unitary matrix. Then
$$ g'^{\mathsf T}g' = (W^{\mathsf T})^{-1}g^{\mathsf T}W^{\mathsf T}WgW^{-1} = (W^{\mathsf T})^{-1}S_1W^{-1} = I . $$
So $g'^{\mathsf T} = g'^{-1} = g'^*$, which means $\overline{g'} = g'$. So $g'$ is real and orthogonal.

This is a second proof of part 1 of @thm:fsi-real-realizable for a unitary matrix representation.
:::

::: solution exr:fsi-schur-index-q8
1. Let $I$ have the rows $(0, -1)$ and $(1, 0)$, and let $J$ have the rows $(a, b)$ and $(b, -a)$. Then $I^2 = -1$, and $J^2 = (a^2 + b^2)\cdot 1 = -1$. The product $IJ$ has the rows $(-b, a)$ and $(a, b)$, and $JI$ has the rows $(b, -a)$ and $(-a, -b)$, so $IJ = -JI$. Put $K = IJ$. Then $K^2 = IJIJ = -I^2J^2 = -1$ and $IJK = K^2 = -1$. These are the relations $i^2 = j^2 = k^2 = ijk = -1$, which give the multiplication table of $Q_8$. The eight matrices are distinct, since a short computation with $a^2 + b^2 \ne 0$ shows that $1$, $I$, $J$, $K$ are linearly independent. So $\pm 1$, $\pm I$, $\pm J$, $\pm K$ form a representation of $Q_8$ over $F$. The traces of $I$, $J$ and $K$ are $0$, so the character is $2, -2, 0, 0, 0$, which is $\psi$.
2. In $\mathbb{Q}(i)$ take $a = i$ and $b = 0$. In $\mathbb{Q}(\sqrt{-2})$ take $a = \sqrt{-2}$ and $b = 1$. In both cases $a^2 + b^2 = -1$, so $m_F(\psi) = 1$.
3. Let $F \subseteq \mathbb{R}$. A representation over $F$ with the character $\psi$ would have real matrices, but $\psi$ has quaternionic type since $\nu(\psi) = -1$. So $m_F(\psi) \ge 2$. By @sec:fsi-real-algebra, $m_F(\psi) \le \psi(1) = 2$. So $m_F(\psi) = 2$. In a field inside $\mathbb{R}$ the equation $a^2 + b^2 = -1$ has no solution, so part 1 does not apply there.
:::
