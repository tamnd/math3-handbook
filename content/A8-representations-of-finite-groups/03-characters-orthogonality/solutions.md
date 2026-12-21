---
title: Solutions
---

## Check yourself

::: answer chk:chor-opening
1. On the classes of $1$, $r^2$, $\{r, r^3\}$, $\{s, sr^2\}$ and $\{sr, sr^3\}$ it is $2, -2, 0, 0, 0$. A rotation through a right angle and every reflection have the trace $0$.
2. By part 4 of @prop:chor-basic, $\rho(g) = cI$ with $3c = -3$. So $\rho(g) = -I$.
3. No. Each $g \in S_3$ is conjugate to $g^{-1}$, so $\chi(g)$ is real. Its eigenvalues are cube roots of $1$ or square roots of $1$. A real sum $a + b\omega + c\bar\omega$ of cube roots has $b = c$, so it equals $a - b$. In both cases $\chi(g)$ is an integer.
:::

::: answer chk:chor-constructions
1. By @prop:chor-constructions it is $\chi\overline{\chi} = |\chi|^2$, which is $4, 0, 1$.
2. $\operatorname{sgn}^2 = 1$, the trivial character.
3. $\dim \Lambda^2 V = n(n-1)/2$, which is $0$ exactly when $n \le 1$.
:::

::: answer chk:chor-orthogonality
1. The classes of $Q_8$ are $\{1\}$, $\{-1\}$, $\{\pm i\}$, $\{\pm j\}$ and $\{\pm k\}$, and $\chi = 2, -2, 0, 0, 0$. So $\langle \chi, \chi \rangle = \frac{1}{8}(4 + 4) = 1$.
2. $3 = \sum a_i^2$ forces three $a_i$ equal to $1$. So $V$ is a sum of three irreducible representations, pairwise not equivalent.
3. Its inner products with $1$, $\operatorname{sgn}$ and the plane are $0$, $0$ and $\frac{1}{6}(8 + 0 + 2 \cdot 2) = 2$. So it is the sum of two copies of the plane.
:::

::: answer chk:chor-decompose
1. The character is $3, 1, 3, 0, 1$. Its inner products with the table are $1, 0, 1, 0, 0$, so it is $1 + \chi_2$.
2. By @thm:chor-irreducibility and its proof, $\langle \chi, \chi \rangle = \sum a_i^2$ with integers $a_i$.
3. By @cor:chor-regular, $|G| = 1 + 1 + 1 + 9 = 12$. The group $A_4$ is an example.
:::

::: answer chk:chor-basis
1. $D_4$ has $5$ classes, so $5$ irreducible characters. Four squares plus one more sum to $8$ only as $1 + 1 + 1 + 1 + 4$, so the degrees are $1, 1, 1, 1, 2$.
2. $\varphi = 0$, since $\operatorname{Irr}(G)$ is a basis and the coefficients of $\varphi$ are the inner products.
3. $\hat{f}(\rho) = \rho(1) = I$. At $g = 1$ the formula reads $1 = \frac{1}{|G|}\sum_\rho d_\rho^2$, which is @cor:chor-regular again.
:::

::: answer chk:chor-centre
1. Let $\chi(g^j) = \zeta^{kj}$ and $\psi(g^j) = \zeta^{lj}$ with $\zeta = e^{2\pi i/n}$. Then $e_\chi = \frac{1}{n}\sum_j \zeta^{-kj}g^j$, and it acts on $\psi$ as $\frac{1}{n}\sum_j \zeta^{(l-k)j}$, which is $1$ for $l = k$ and $0$ otherwise.
2. $\chi_3(1)^2 = 9$.
3. $\omega_{\chi_2}(z_C) = 6 \cdot 0/2 = 0$.
:::

::: answer chk:chor-virtual
1. It is $1, -1, -2$. Its inner product with $1$ is $\frac{1}{6}(1 - 3 - 4) = -1 < 0$, so it is not a character.
2. With $\theta = \sum a_\chi\chi$ and $\psi = \sum b_\chi\chi$, $\langle \theta, \psi \rangle = \sum a_\chi b_\chi \in \mathbb{Z}$.
3. $\chi_3^2 = 9, 1, 1, 0, 1$ has the inner products $1, 0, 1, 1, 1$ with the table. So $\chi_3^2 = 1 + \chi_2 + \chi_3 + \chi_3'$, and $9 = 1 + 2 + 3 + 3$.
:::

## Exercises

::: solution exr:chor-regular-character
1. The matrix of $g$ has $1$ in the row $gx$ and the column $x$. A diagonal entry is $1$ exactly when $gx = x$, that is, when $g = 1$. So the trace is $|G|$ at $1$ and $0$ elsewhere.
2. $\langle \chi_{\mathrm{reg}}, \chi \rangle = \frac{1}{6} \cdot 6\chi(1) = \chi(1)$, which is $1, 1, 2$. So $\chi_{\mathrm{reg}} = 1 + \operatorname{sgn} + 2\chi$. At $1$ this is $1 + 1 + 4 = 6$, at a reflection $1 - 1 + 0 = 0$, and at a rotation $1 + 1 - 2 = 0$.
3. $\langle \chi_{\mathrm{reg}}, \chi_{\mathrm{reg}} \rangle = \frac{1}{|G|}|G|^2 = |G|$. This agrees with $\sum_\chi \chi(1)^2 = |G|$.
:::

::: solution exr:chor-s3-permutation
$\pi = 3, 1, 0$ on the classes of sizes $1, 3, 2$. So $\langle \pi, \pi \rangle = \frac{1}{6}(9 + 3) = 2$ and $\langle \pi, 1 \rangle = \frac{1}{6}(3 + 3) = 1$. By @thm:chor-irreducibility and its proof, $\pi$ is a sum of two distinct irreducible characters, and one of them is $1$. So $\pi - 1 = 2, 0, -1$ is irreducible, and it is the character of the plane.
:::

::: solution exr:chor-s4-exterior
1. The eigenvalues are $1, 1, 1$; $-1, 1, 1$; $-1, -1, 1$; $\omega, \bar\omega, 1$; and $i, -1, -i$. The sums of the products of pairs are $3$, $-1 - 1 + 1 = -1$, $1 - 1 - 1 = -1$, $1 + \omega + \bar\omega = 0$, and $-i + 1 + i = 1$.
2. $\chi^2 = 9, 1, 1, 0, 1$ and $\chi(g^2) = 3, 3, 3, 0, -1$, so $\frac{1}{2}(\chi^2 - \chi(g^2)) = 3, -1, -1, 0, 1$.
3. Its norm is $\frac{1}{24}(9 + 6 + 3 + 0 + 6) = 1$, so $\Lambda^2 V$ is irreducible by @thm:chor-irreducibility. The values are those of $\chi_3' = \operatorname{sgn} \cdot \chi_3$.
:::

::: solution exr:chor-c4-table
1. $\langle \chi_k, \chi_l \rangle = \frac{1}{4}\sum_{j=0}^{3}i^{(k-l)j}$. For $k = l$ this is $1$. Otherwise $w = i^{k-l} \ne 1$ has $w^4 = 1$, and $1 + w + w^2 + w^3 = (w^4 - 1)/(w - 1) = 0$.
2. The matrices $I$, $J$, $-I$, $-J$, with $J$ the rotation through a right angle, have the traces $2, 0, -2, 0$. The inner product with $\chi_k$ is $\frac{1}{4}(2 - 2(-1)^k)$, which is $1$ for $k = 1, 3$ and $0$ for $k = 0, 2$. So the character is $\chi_1 + \chi_3$, and $J$ has the eigenvalues $i$ and $-i$.
:::

::: solution exr:chor-basic-proof
1. $\langle u, v \rangle_G$ is a sum of Hermitian inner products, so it is linear and conjugate symmetric, and $\langle v, v \rangle_G \ge (v, v) > 0$ for $v \ne 0$ from the term $g = 1$. Also $\langle \rho(h)u, \rho(h)v \rangle_G = \sum_g (\rho(gh)u, \rho(gh)v) = \langle u, v \rangle_G$, since $gh$ runs over $G$.
2. In an orthonormal basis, a matrix that keeps the inner product has orthonormal columns, so it is unitary.
3. A unitary matrix is normal, so by the spectral theorem of A2, Chapter 8, it is diagonalizable in an orthonormal basis. An eigenvector $v$ with $\rho(g)v = \lambda v$ gives $\langle v, v \rangle_G = |\lambda|^2\langle v, v \rangle_G$, so $|\lambda| = 1$. Then $\rho(g^{-1}) = \rho(g)^{-1}$ is the conjugate transpose of $\rho(g)$, so its trace is $\overline{\chi(g)}$.
:::

::: solution exr:chor-sym-alt-proof
1. $T(e_i \otimes e_j) = e_j \otimes e_i$, so $(A \otimes A)T(e_i \otimes e_j) = Ae_j \otimes Ae_i = \sum_{k, l}a_{kj}a_{li}\,e_k \otimes e_l$. The coefficient of $e_i \otimes e_j$ is $a_{ij}a_{ji}$, and $\sum_{i,j}a_{ij}a_{ji} = \operatorname{tr}(A^2)$.
2. $T^2 = 1$, so $P = \frac{1}{2}(1 + T)$ has $P^2 = P$. It fixes $\mathrm{Sym}$ and kills $\mathrm{Alt}$. Also $T(A \otimes A) = (A \otimes A)T$, since both send $u \otimes v$ to $Av \otimes Au$.
3. $A \otimes A$ maps $\mathrm{Sym}$ and $\mathrm{Alt}$ into themselves. In a basis that follows $\mathrm{Sym} \oplus \mathrm{Alt}$, $(A \otimes A)P$ keeps the block of $\mathrm{Sym}$ and has $0$ for the other block. So the trace on $\mathrm{Sym}$ is $\operatorname{tr}((A \otimes A)P) = \frac{1}{2}(\operatorname{tr}(A)^2 + \operatorname{tr}(A^2))$, using @prop:chor-constructions and part 1. The trace on $\mathrm{Alt}$ is the rest, $\frac{1}{2}(\operatorname{tr}(A)^2 - \operatorname{tr}(A^2))$. With $A = \rho(g)$ and $A^2 = \rho(g^2)$ this is @prop:chor-sym-alt.
:::

::: solution exr:chor-kernel
1. If $\rho(g) = I$ then $\chi(g) = \chi(1)$. Conversely, $\chi(g) = \chi(1)$ gives $|\chi(g)| = \chi(1)$, so $\rho(g) = cI$ by @prop:chor-basic, and $nc = n$ gives $c = 1$.
2. $\ker\rho$ is the set of $g$ with $\rho(g) = I$, and part 1 describes it by $\chi$.
3. For $1$ the kernel is $S_4$, and for $\operatorname{sgn}$ it is $A_4$. For $\chi_2$ the value $2$ occurs at $1$ and at the class of $(1\ 2)(3\ 4)$, so the kernel is $V_4 = \{1, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$. For $\chi_3$ and $\chi_3'$ the value $3$ occurs only at $1$, so these representations are faithful.
:::

::: solution exr:chor-sum-squares-proof
1. A basis of $\mathcal{C}(G)$ has $\dim \mathcal{C}(G) = r$ elements, the number of classes. So $|\operatorname{Irr}(G)| = r$. The class function $\chi_{\mathrm{reg}}$ is $\sum_\chi \langle \chi_{\mathrm{reg}}, \chi \rangle\chi = \sum_\chi \chi(1)\chi$, since the basis is orthonormal. At $1$ this gives $|G| = \sum_\chi \chi(1)^2$.
2. Both have $5$ irreducible characters, one of them trivial, with the squares of the degrees adding to $8$. Four squares that add to $7$ are $1, 1, 1, 4$. So both groups have the degrees $1, 1, 1, 1, 2$, and the degrees do not tell them apart.
:::

::: solution exr:chor-dihedral-count
1. From $sr^ks^{-1} = r^{-k}$, the rotations fall into the classes $\{1\}$, $\{r^k, r^{-k}\}$ for $0 < k < n/2$, and $\{r^{n/2}\}$ when $n$ is even. Also $r^j(sr^k)r^{-j} = sr^{k-2j}$ and $s(sr^k)s^{-1} = sr^{-k}$. So the reflections $sr^k$ form one class for odd $n$, and two classes, by the parity of $k$, for even $n$. For odd $n$ this gives $1 + \frac{n-1}{2} + 1 = \frac{n+3}{2}$ classes. For even $n$ it gives $1 + \frac{n-2}{2} + 1 + 2 = \frac{n+6}{2}$.
2. $\rho_k$ has the trace $2\cos(2\pi kj/n)$ at $r^j$ and $0$ at each reflection. Its norm is $\frac{1}{2n}\sum_j 4\cos^2(2\pi kj/n) = \frac{1}{n}\sum_j (1 + \cos(4\pi kj/n)) = 1$, since $n$ does not divide $2k$. The values $2\cos(2\pi k/n)$ at $r$ are distinct for $0 < k < n/2$, so the characters are distinct.
3. For odd $n$ there are $\frac{n-1}{2}$ characters $\rho_k$, so $2$ more characters, and their squares add to $2n - 4 \cdot \frac{n-1}{2} = 2$. So they are linear. For even $n$ there are $\frac{n-2}{2}$ characters $\rho_k$, and $4$ more with squares adding to $2n - 2(n-2) = 4$, so four linear characters.
:::

::: solution exr:chor-s3-class-sums
1. $z_2^2$ is the sum of the $9$ products $st$ of reflections. The $3$ products with $s = t$ are $1$. The $6$ others are rotations, and each of $r, r^2$ appears $3$ times. So $z_2^2 = 3z_1 + 3z_3$. The $6$ products $sr^k$ are reflections, each twice, so $z_2z_3 = 2z_2$. And $z_3^2 = r^2 + 2r^3 + r^4 = 2 + r + r^2$.
2. With $(\omega(z_1), \omega(z_2), \omega(z_3))$ equal to $(1, 3, 2)$, $(1, -3, 2)$ and $(1, 0, -1)$, the three products give $9 = 3 + 6$, $6 = 6$ and $4 = 2 + 2$ for the first. They give $9 = 3 + 6$, $-6 = -6$ and $4 = 2 + 2$ for the second, and $0 = 3 - 3$, $0 = 0$ and $1 = 2 - 1$ for the third.
3. $e_1 = \frac{1}{6}(z_1 + z_2 + z_3)$, $e_{\operatorname{sgn}} = \frac{1}{6}(z_1 - z_2 + z_3)$ and $e_\chi = \frac{1}{3}(2z_1 - z_3)$. Then $e_\chi^2 = \frac{1}{9}(4z_1 - 4z_3 + 2z_1 + z_3) = \frac{1}{3}(2z_1 - z_3)$.
:::

::: solution exr:chor-cube-compute
The test `TestCube` in `examples/A8/characters/characters_test.go` does this. It lists the $26$ vectors, writes the two turns as permutations of them, and builds the $24$ rotations with `Closure`. It sorts the vectors by the number of zero entries into faces, edges and vertices, and names each diagonal by its vertex with first coordinate $1$. The action on the diagonals gives the class in $S_4$ and the table of Section 3.4. `PermChar` counts the fixed points. On the classes of $1$, the edge half turns, the face half turns, the third turns and the quarter turns:

| set | character | decomposition |
|---|---|---|
| faces | $6, 0, 2, 0, 2$ | $1 + \chi_2 + \chi_3'$ |
| edges | $12, 2, 0, 0, 0$ | $1 + \chi_2 + 2\chi_3 + \chi_3'$ |
| vertices | $8, 0, 0, 2, 0$ | $1 + \operatorname{sgn} + \chi_3 + \chi_3'$ |

Each has the multiplicity $1$ for the trivial character, since the rotations are transitive on each set. The degrees add up: $6 = 1 + 2 + 3$, $12 = 1 + 2 + 6 + 3$ and $8 = 1 + 1 + 3 + 3$.
:::

::: solution exr:chor-lean-char-one
```lean
import Mathlib

example {k G V : Type*} [Field k] [Group G] [AddCommGroup V] [Module k V]
    [FiniteDimensional k V] (ρ : Representation k G V) :
    ρ.character 1 = Module.finrank k V :=
  ρ.char_one
```
The lemma `Representation.char_one` is the statement. By hand, `rw [Representation.character, map_one, LinearMap.trace_one]` unfolds the character to the trace of $\rho(1)$, replaces $\rho(1)$ by the identity, and uses that the trace of the identity is the dimension.
:::

::: solution exr:chor-orthogonality-proof
1. $\rho_U(h)p = \frac{1}{|G|}\sum_g \rho_U(hg) = p$, so $p$ maps $U$ into $U^G$. For $u \in U^G$, $pu = \frac{1}{|G|}\sum_g u = u$. So $p^2 = p$, and $p$ is a projection with the image $U^G$. The trace of a projection is the dimension of its image, so $\dim U^G = \operatorname{tr}p = \frac{1}{|G|}\sum_g \chi_U(g)$.
2. By @thm:rgal-hom-invariants, $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$, and by @prop:chor-constructions the character of $\operatorname{Hom}(V, W)$ is $\overline{\chi_V}\chi_W$. Part 1 gives $\frac{1}{|G|}\sum_g \chi_W(g)\overline{\chi_V(g)} = \langle \chi_W, \chi_V \rangle$.
3. If $V$ and $W$ are irreducible and not equivalent, $\operatorname{Hom}_G(V, W) = 0$ by A6, @thm:ssm-schur. If $f: V \to W$ is an equivalence, then $\phi \mapsto f \circ \phi$ maps $\operatorname{End}_G(V)$ onto $\operatorname{Hom}_G(V, W)$, and $\operatorname{End}_G(V) = \mathbb{C}$ by A6, @prop:ssm-schur-closed. So the dimension is $1$. Hence $\langle \chi_W, \chi_V \rangle$ is $0$ or $1$ in the two cases, which is @thm:chor-orthogonality.
:::

::: solution exr:chor-idempotents-proof
1. Let $\rho$ and $\sigma$ have the characters $\chi$ and $\psi$, of degree $n$. Then $\chi(h)\psi(h^{-1}g) = \sum_{i, j, k}\rho(h)_{ii}\,\sigma(h^{-1})_{jk}\,\sigma(g)_{kj}$. If $\psi \ne \chi$, the relation $\frac{1}{|G|}\sum_h \rho(h)_{ii}\sigma(h^{-1})_{jk} = 0$ of the proof, with the roles of $\rho$ and $\sigma$ exchanged, makes the average $0$. If $\psi = \chi$, take $\sigma = \rho$. Then $\frac{1}{|G|}\sum_h \rho(h)_{ii}\rho(h^{-1})_{jk} = \delta_{ij}\delta_{ik}/n$, and the average is $\sum_i \rho(g)_{ii}/n = \chi(g)/\chi(1)$.
2. The coefficient of $g$ in $e_\chi e_\psi$ comes from the pairs $h \cdot h^{-1}g$:
$$ \frac{\chi(1)\psi(1)}{|G|^2}\sum_h \overline{\chi(h)}\,\overline{\psi(h^{-1}g)}. $$
By part 1 this is $0$ for $\psi \ne \chi$, and $\frac{\chi(1)^2}{|G|} \cdot \frac{\overline{\chi(g)}}{\chi(1)} = \frac{\chi(1)}{|G|}\overline{\chi(g)}$ for $\psi = \chi$, the coefficient of $g$ in $e_\chi$.
3. The coefficient of $g$ in $\sum_\chi e_\chi$ is $\frac{1}{|G|}\sum_\chi \chi(1)\overline{\chi(g)} = \frac{1}{|G|}\overline{\chi_{\mathrm{reg}}(g)}$ by @cor:chor-regular. This is $1$ at $g = 1$ and $0$ elsewhere, so the sum is $1$. Part 1 of the theorem holds since the coefficients of $e_\chi$ are constant on classes.
:::

::: solution exr:chor-fourier-proof
1. Since $f$ is a class function, $\rho(h)\hat{f}(\rho)\rho(h)^{-1} = \sum_g f(g)\rho(hgh^{-1}) = \hat{f}(\rho)$. By A6, @prop:ssm-schur-closed, $\hat{f}(\rho) = cI$, and $\chi(1)c = \sum_g f(g)\chi(g) = |G|\langle f, \overline{\chi} \rangle$.
2. The inversion formula gives $f(g) = \frac{1}{|G|}\sum_\rho \chi_\rho(1)c_\rho\chi_\rho(g^{-1}) = \sum_\rho \langle f, \overline{\chi_\rho} \rangle\overline{\chi_\rho}(g)$. The function $\overline{\chi_\rho}$ is the character of the dual, which is irreducible, since its norm is $1$. The dual of the dual is $\rho$ again, so $\rho \mapsto \rho^{*}$ permutes the classes, and the sum is $\sum_\chi \langle f, \chi \rangle\chi$.
3. For $f$ the indicator of the reflections, $\sum_g |f(g)|^2 = 3$. By part 1, $\hat{f}(1) = 3$, $\hat{f}(\operatorname{sgn}) = -3$ and $\hat{f}(\chi) = 0$, since $\chi$ is $0$ at the reflections. Each reflection is its own inverse and $f$ is real, so $f^{*} = f$. The right side is $\frac{1}{6}(9 + 9 + 2 \cdot 0) = 3$.
:::

::: solution exr:chor-virtual-proof
1. If $\theta \in R(G)$, its coefficients $\langle \theta, \chi \rangle$ are integers. Conversely, $\theta = \sum_\chi \langle \theta, \chi \rangle\chi$ by @thm:chor-basis, so integer inner products put $\theta$ in $R(G)$.
2. $\sum_\chi a_\chi^2 = 2$ with integers $a_\chi$ forces exactly two of them to be $\pm 1$ and the others $0$.
3. $\chi_3^2 = 9, 1, 1, 0, 1$. Subtract $1$, $\chi_2 = 2, 0, 2, -1, 0$ and $\chi_3 = 3, 1, -1, 0, -1$ class by class to get $\theta = 3, -1, -1, 0, 1$. It lies in $R(S_4)$, its norm is $\frac{1}{24}(9 + 6 + 3 + 0 + 6) = 1$, and $\theta(1) = 3 > 0$. So it is irreducible by @prop:chor-virtual-irreducible. It is $\chi_3'$.
:::

::: solution exr:chor-group-determinant
1. $\rho_{\mathrm{reg}}(k)$ has $1$ in the row $kh$ and the column $h$. So the entry $(g, h)$ of $\sum_k x_k\rho_{\mathrm{reg}}(k)$ is $x_k$ with $kh = g$, that is, $x_{gh^{-1}}$.
2. By @cor:chor-regular and @cor:chor-determines, $\rho_{\mathrm{reg}}$ is equivalent to the direct sum of $d_\rho$ copies of each $\rho$. So there is $P$ with $P^{-1}\rho_{\mathrm{reg}}(k)P$ block diagonal for all $k$, with the blocks $\rho(k)$. Then $P^{-1}(\sum_k x_k\rho_{\mathrm{reg}}(k))P$ is block diagonal with the blocks $\sum_k x_k\rho(k)$, and the determinant is the product of the determinants of the blocks.
3. For abelian $G$ every $\rho$ is a linear character $\lambda$ with $d_\rho = 1$ (@thm:rgal-abelian-degree-one), and $\det(\sum_g x_g\lambda(g)) = \sum_g \lambda(g)x_g$.
4. $\Theta(S_3) = (\sum_g x_g)(\sum_g \operatorname{sgn}(g)x_g)\Phi^2$ with $\Phi = \det(\sum_g x_g\rho(g))$ for the plane, a form of degree $2$. The degrees add up to $1 + 1 + 4 = 6$. With $x_g = 0$ on the reflections, $\Phi = \det(x_1I + x_r\rho(r) + x_{r^2}\rho(r)^2)$. In a basis of eigenvectors of $\rho(r)$, with the eigenvalues $\omega$ and $\omega^2$, the matrix is diagonal, and $\Phi = (x_1 + \omega x_r + \omega^2 x_{r^2})(x_1 + \omega^2 x_r + \omega x_{r^2})$.
:::

::: solution exr:chor-basis-fourier
1. Since $\overline{\varphi}$ is constant on classes, $\rho(h)\rho_\varphi\rho(h)^{-1} = \sum_g \overline{\varphi(g)}\rho(hgh^{-1}) = \rho_\varphi$. By A6, @prop:ssm-schur-closed, $\rho_\varphi = \lambda I$, and $n\lambda = \sum_g \overline{\varphi(g)}\chi(g) = |G|\langle \chi, \varphi \rangle$.
2. By part 1, $\rho_\varphi = 0$ for every irreducible $\rho$. By Maschke's theorem (Chapter 2), each representation $\sigma$ is equivalent to a direct sum of irreducible ones, and $\sigma_\varphi$ is the matching sum of the $\rho_\varphi$, which is $0$.
3. For the regular representation, $0 = \sum_g \overline{\varphi(g)}\,g \cdot 1 = \sum_g \overline{\varphi(g)}\,g$. The elements $g$ are a basis of $\mathbb{C}[G]$, so $\varphi = 0$. So the orthogonal complement of the span of $\operatorname{Irr}(G)$ in $\mathcal{C}(G)$ is $0$, and $\operatorname{Irr}(G)$ spans $\mathcal{C}(G)$. With @thm:chor-orthogonality it is an orthonormal basis, and the number of classes is $|\operatorname{Irr}(G)|$, with no use of A6, Chapter 11.
:::
