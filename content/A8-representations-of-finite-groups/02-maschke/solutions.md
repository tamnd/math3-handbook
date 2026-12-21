---
title: Solutions
---

## Check yourself

::: answer chk:msk-opening
1. Yes. Here $s\pi s^{-1}(x, y) = s\pi(y, x) = (x, x)$, so $\bar{\pi}(x, y) = \left(\tfrac{x + y}{2}, \tfrac{x + y}{2}\right)$, the same map as before.
2. It is $0$ on $W$. Each conjugate $A^j\pi A^{-j}$ is the identity on the invariant line $W$, so the sum is $3 \cdot \mathrm{id} = 0$ on $W$ in $\mathbb{F}_3$.
3. Yes. It has degree $1$, so it is irreducible, and it is a direct sum with one summand.
:::

::: answer chk:msk-maschke
1. Twice: $\rho(g)$ maps $W$ into $W$, so the image of $\bar{\pi}$ lies in $W$; and $\rho(g)^{-1}w \in W$, so $\pi$ fixes it and $\bar{\pi}w = w$.
2. Yes, since $2 \nmid 3$. The complement is the plane $x_1 + x_2 + x_3 = 0$. It is invariant under the shift, and it does not contain $(1, 1, 1)$, since $1 + 1 + 1 = 1$ in $\mathbb{F}_2$.
3. $N^2 = 6N = 0$, since $6 = 0$ in $\mathbb{F}_3$. As $hN = N$ for all $h$, the line $kN$ is the trivial representation.
:::

::: answer chk:msk-averaging
1. $\rho(e) = \frac{1}{6}\sum_g \operatorname{sgn}(g) = \frac{3 - 3}{6} = 0$, so $V^G = 0$.
2. There are $6$ transpositions, $3$ double transpositions, $8$ three-cycles and $6$ four-cycles, so the count is $(12 + 6 \cdot 2)/24 = 1$. The action is transitive.
3. $\rho(e)$ projects onto $V^G$, a subrepresentation. If $V^G = V$, then every $g \in G$ acts as the identity and $V$ is the trivial representation. So $V^G = 0$, and $\rho(e) = 0$.
:::

::: answer chk:msk-unitary
1. $\rho(g)^*\rho(g) = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$, so $H = \begin{pmatrix} 1 & 1/2 \\ 1/2 & 3/2 \end{pmatrix}$.
2. The sixth roots of unity $e^{2\pi ij/6}$, $j = 0, \dots, 5$, since $\rho(g)^6 = I$.
3. An orthogonal matrix is normal, so it is diagonalizable over $\mathbb{C}$. The shear has $1$ as its only eigenvalue and is not $I$, so it is not diagonalizable. Also it changes lengths: $Ae_2 = (1, 1)$.
:::

::: answer chk:msk-isotypic
1. $V \oplus V$ has one isotypic component with multiplicity $2$, so $\operatorname{End}_G(V \oplus V) \cong M_2(\mathbb{C})$ has dimension $4$.
2. $\dim\operatorname{End}_G(\mathbb{C}^3) = 2 = 1 + 1$, so $\mathbb{C}^3$ is a sum of two inequivalent irreducible representations: the trivial line and $V_0$.
3. $2 = 1^2 + 1^2$ is the only way to write $2$ as a sum of squares. So $V$ is a sum of two inequivalent irreducible representations.
:::

::: answer chk:msk-group-algebra
1. A degree $3$ would add $9 > 6$ to the sum of squares.
2. The rest of the sum is $8 - 4 = 4$, and each further degree is at least $2$. So there is one more, of degree $2$.
3. $\hat{f}(\rho) = \rho(1) = I$.
:::

::: answer chk:msk-fields
1. Its characteristic polynomial $x^2 + 1$ has no real root, so it is irreducible over $\mathbb{R}$. Over $\mathbb{C}$ it has the eigenvalues $i$ and $-i$, and it splits into two lines.
2. $s_3$ swaps $v_1$ and $v_2$, so $av_1 + bv_2$ is fixed when $a = b$: the multiples of $v_1 + v_2$.
3. Yes, since $-1 = 2 \neq 1$ in $\mathbb{F}_3$.
:::

## Exercises

::: solution exr:msk-swap-average
1. Write $(x, y) = a(1, 1) + b(1, 2)$. Then $b = y - x$ and $a = 2x - y$, so $\pi(x, y) = (2x - y)(1, 1)$.
2. Since $s$ fixes $(1, 1)$, $s\pi s(x, y) = (2y - x)(1, 1)$. So $\bar{\pi}(x, y) = \tfrac{1}{2}(x + y)(1, 1)$, the same map as in @sec:msk-opening. Its kernel is $x + y = 0$, the line of $(1, -1)$.
:::

::: solution exr:msk-nilpotent-f3
$gN = g + g^2 + g^3 = N$, and $N^2 = (1 + g + g^2)N = 3N = 0$. So $kN$ is a subrepresentation with trivial action. If $k[C_3] = kN \oplus L$ with $L$ invariant, then $L$ is a left ideal. Write $1 = cN + l$ and multiply by $N$: $N = cN^2 + Nl = Nl \in L$. This contradicts $kN \cap L = 0$, as in @prop:msk-converse.
:::

::: solution exr:msk-regular-invariants
Let $v = \sum_x a_x x$ with $hv = v$ for all $h$. The coefficient of $hx$ in $hv$ is $a_x$, so $a_{hx} = a_x$ for all $h$ and $x$. As $G$ is transitive on itself, all $a_x$ are equal, and $v = aN$. Conversely $hN = N$. This uses no division, so it holds in every characteristic. When $\operatorname{char} k \nmid |G|$, $\rho(e)1 = e = N/|G|$.
:::

::: solution exr:msk-square-vertices
Number the vertices $1, 2, 3, 4$ around the square. The identity fixes $4$ vertices. The rotations by $90^\circ$, $180^\circ$ and $270^\circ$ fix none. The two reflections in the diagonals fix $2$ each, and the two reflections in the lines through the midpoints of opposite sides fix none. So there are $(4 + 2 + 2)/8 = 1$ orbit on the vertices and $(16 + 4 + 4)/8 = 3$ orbits on the ordered pairs. By @sec:msk-isotypic, $\dim\operatorname{End}_G(\mathbb{C}^4) = 3 = 1 + 1 + 1$, so $\mathbb{C}^4$ is a sum of three inequivalent irreducible representations, each once.
:::

::: solution exr:msk-converse-augmentation
Since $\varepsilon(ha) = \varepsilon(a)$, $I$ is a subrepresentation, of dimension $|G| - 1$. Let $L$ be an invariant complement, the line of $l$. Then $\varepsilon(l) \neq 0$, since $l \notin I$. For $h \in G$, $hl = c_hl$ for some $c_h \in k$, and $\varepsilon(l) = \varepsilon(hl) = c_h\varepsilon(l)$ gives $c_h = 1$. So $l$ is invariant, and $l = aN$ by @exr:msk-regular-invariants. But $\varepsilon(N) = |G| = 0$, so $l \in I$, a contradiction. By A6, @thm:ssm-equivalent, $k[G]$ is not semisimple.
:::

::: solution exr:msk-invariants-dim
1. Each $v$ is $Pv + (v - Pv)$, with $P(v - Pv) = Pv - P^2v = 0$. If $v = Pw$ and $Pv = 0$, then $v = P^2w = Pv = 0$. So $V = \operatorname{im} P \oplus \ker P$. Take a basis of $\operatorname{im} P$ followed by one of $\ker P$. In it $P$ is diagonal with $\operatorname{rank} P$ ones, so $\operatorname{tr} P = \operatorname{rank} P$ in $k$.
2. By @prop:msk-diagonalizable, $\rho(g)$ has eigenvalues $\lambda_j$ with $|\lambda_j| = 1$, and $\rho(g^{-1})$ has the eigenvalues $\lambda_j^{-1} = \bar{\lambda}_j$. So $\operatorname{tr}\rho(g^{-1}) = \overline{\operatorname{tr}\rho(g)}$. By @eq:msk-hom-dim, $\dim\operatorname{Hom}_G(W, V)$ is the complex conjugate of $\dim\operatorname{Hom}_G(V, W)$. Both are integers, so they are equal.
:::

::: solution exr:msk-diagonalizable
By @sec:msk-unitary there is a basis in which $U = \rho(g)$ is unitary. Then $U^*U = I = UU^*$, so $U$ is normal, and the complex spectral theorem (A2, @thm:spec-complex) gives an orthonormal basis of eigenvectors. From $U^n = I$, each eigenvalue has $\lambda^n = 1$. Over $\mathbb{F}_2$ the shear satisfies $A^2 = I$ but has $1$ as its only eigenvalue and is not $I$, so it is not diagonalizable. Over $\mathbb{R}$ the rotation by $120^\circ$ satisfies $r^3 = I$ but has no real eigenvalue.
:::

::: solution exr:msk-unitary-subgroup
$G$ acts on $\mathbb{C}^n$ by its own matrices. By @thm:msk-invariant-inner-product, $H = \frac{1}{|G|}\sum_{g} g^*g$ is positive definite and $g^*Hg = H$. Write $H = LL^*$ and $P = L^*$ as in @alg:msk-unitarize. Then $(PgP^{-1})^*(PgP^{-1}) = P^{-*}g^*HgP^{-1} = P^{-*}HP^{-1} = I$. Over $\mathbb{R}$ take $H = \frac{1}{|G|}\sum_g g^{\mathsf{T}}g$, the real Cholesky factor of A1, @thm:cholesky, and transposes in place of adjoints. Then $PgP^{-1} \in O(n)$.
:::

::: solution exr:msk-integers
1. $\rho(m)\rho(n) = \begin{pmatrix} 1 & m + n \\ 0 & 1 \end{pmatrix} = \rho(m + n)$ and $\rho(0) = I$. An invariant line is an eigenline of $\rho(1)$, whose only eigenvalue is $1$ with eigenspace the line of $e_1$. So that line is the only invariant line.
2. A complement of the line of $e_1$ would be a second invariant line, so there is none. An invariant inner product would make the orthogonal complement invariant, as in @cor:msk-unitary-complement. Also $\lVert\rho(n)e_2\rVert$ would be constant, but $\rho(n)e_2 = (n, 1)$ is unbounded.
3. The first step: there is no average $\frac{1}{|G|}\sum_g$ over the infinite group $\mathbb{Z}$, and the sum $\sum_n \rho(n)\pi\rho(n)^{-1}$ does not converge.
:::

::: solution exr:msk-c2-reps
1. $e_+ + e_- = 1$, $e_+e_- = \tfrac{1}{4}(1 - g^2) = 0$ and $e_{\pm}^2 = \tfrac{1}{4}(1 \pm 2g + g^2) = \tfrac{1}{2}(1 \pm g) = e_{\pm}$.
2. Put $V_{\pm} = e_{\pm}V$. Then $v = e_+v + e_-v$, and $ge_{\pm} = \pm e_{\pm}$, so $g$ acts as $\pm 1$ on $V_{\pm}$. If $v \in V_+ \cap V_-$, then $v = e_+v$ and $v = e_-v$, so $v = e_+e_-v = 0$.
3. The map $a + bg \mapsto (a + b, a - b)$ is the product of the trivial and the sign representations, so it is a homomorphism of algebras. It is bijective, with inverse $(c, d) \mapsto \tfrac{c + d}{2} + \tfrac{c - d}{2}g$.
:::

::: solution exr:msk-s4-complement
The test `TestS4ProjectionAverage` in `examples/A8/maschke/maschke_test.go` does this. It builds the $24$ matrices with `PermMat`, sets the last column of $\pi$ to $(1, 1, 1, 1)$, and calls `Conjugate`. The output has all entries $1/4$, so $\bar{\pi}(x) = \frac{x_1 + x_2 + x_3 + x_4}{4}(1, 1, 1, 1)$. `Kernel` returns three vectors of sum $0$, a basis of $V_0$. By hand: $\rho(g)\pi\rho(g)^{-1}x = x_{g(4)}(1, 1, 1, 1)$, and $g(4)$ takes each value $6$ times.
:::

::: solution exr:msk-lean
```lean
import Mathlib

example {k G V : Type*} [Field k] [Group G] [Finite G] [NeZero (Nat.card G : k)]
    [AddCommGroup V] [Module (MonoidAlgebra k G) V] (p : Submodule (MonoidAlgebra k G) V) :
    ∃ q : Submodule (MonoidAlgebra k G) V, IsCompl p q := by
  exact MonoidAlgebra.Submodule.exists_isCompl p
```
`IsCompl p q` says that $p \cap q = 0$ and $p + q = V$, so $q$ is an invariant complement. Mathlib proves the theorem by averaging a projection, as in @thm:msk-maschke, and it gives the instance `IsSemisimpleModule (MonoidAlgebra k G) V`.
:::

::: solution exr:msk-regular-wedderburn
Let $A = M_{n_1}(\mathbb{C}) \times \dots \times M_{n_r}(\mathbb{C}) \cong \mathbb{C}[G]$. Left multiplication acts on each column of a matrix separately, so $M_n(\mathbb{C})$ is the sum of its $n$ columns, each a copy of $\mathbb{C}^n$. Let $S_i = \mathbb{C}^{n_i}$, with $A$ acting through its $i$-th factor. For $v \neq 0$ and any $w$ there is a matrix $X$ with $Xv = w$, so $S_i$ is irreducible. The unit $\varepsilon_i$ of the $i$-th factor acts as $1$ on $S_i$ and as $0$ on $S_j$ for $j \neq i$, so the $S_i$ are inequivalent. If $W$ is irreducible and $w \neq 0$, then $a \mapsto aw$ maps $A = \bigoplus_i S_i^{n_i}$ onto $W$. It is nonzero on some $S_i$, and by Schur's lemma $W \cong S_i$. So $\mathbb{C}[G] \cong \bigoplus_i S_i^{\dim S_i}$.
:::

::: solution exr:msk-maschke-hom
1. Let $G$ act on $\operatorname{Hom}(V, W)$ by $g \cdot f = \rho(g)f\rho(g)^{-1}$, and on $\operatorname{End}(W)$ in the same way. Since $\rho(g)^{-1}$ maps $W$ into $W$, $(g \cdot f)|_W = g \cdot (f|_W)$. Each $h \in \operatorname{End}(W)$ is the restriction of $hq$, so restriction is onto.
2. Let $\bar{q} = \frac{1}{|G|}\sum_g g \cdot q$. It is invariant, so it is an intertwining map by @thm:rgal-hom-invariants. Its restriction is $\frac{1}{|G|}\sum_g g \cdot \mathrm{id}_W = \mathrm{id}_W$, since $\mathrm{id}_W$ is invariant. With $\pi = q$ seen as a map into $V$, $\bar{\pi}$ of @eq:msk-average-projection is $\bar{q}$ followed by the inclusion of $W$. So $\ker\bar{q}$ is an invariant complement.
:::

::: solution exr:msk-multiplicity
1. Write $V = \bigoplus_i W_i^{m_i}$ and $V' = \bigoplus_j W_j^{m'_j}$. Then $\operatorname{Hom}_G(V, V')$ is the sum of $m_im'_j$ copies of $\operatorname{Hom}_G(W_i, W_j)$, which has dimension $1$ when $i = j$ and $0$ otherwise, by A6, @thm:ssm-schur and @prop:ssm-schur-closed. So the dimension is $\sum_i m_im'_i$.
2. By @prop:msk-multiplicity-hom the condition says $m_i = m'_i$ for all $i$. Then $V \cong \bigoplus_i W_i^{m_i} \cong V'$. The converse is clear.
3. By @thm:msk-regular, $m_i = \dim W_i$, so $\dim\operatorname{End}_G(\mathbb{C}[G]) = \sum_i (\dim W_i)^2 = |G|$.
:::

::: solution exr:msk-quadrics
Use the basis $x_1^2, x_2^2, x_3^2, x_1x_2, x_1x_3, x_2x_3$. The identity has trace $6$. A transposition such as $(1\ 2)$ fixes $x_3^2$ and $x_1x_2$ and swaps the other four in pairs, so its trace is $2$. A $3$-cycle moves all six, with trace $0$. The plane has the traces $2, 0, -1$ on these classes, of sizes $1, 3, 2$. By @prop:msk-multiplicity-hom and @eq:msk-hom-dim, the multiplicities are $(6 + 3 \cdot 2)/6 = 2$ for the trivial, $(6 - 3 \cdot 2)/6 = 0$ for the sign, and $(6 \cdot 2)/6 = 2$ for the plane. The trivial component is spanned by $x_1^2 + x_2^2 + x_3^2$ and $x_1x_2 + x_1x_3 + x_2x_3$. The squares and the products each form a permutation representation on $3$ points, so the plane component is the sum of $\{\sum_i a_ix_i^2 : \sum_i a_i = 0\}$ and $\{a_3x_1x_2 + a_2x_1x_3 + a_1x_2x_3 : \sum_i a_i = 0\}$, of dimension $4$.
:::

::: solution exr:msk-maschke1899
1. Multiplying the blocks of $\rho(g)\rho(h)$ gives $A(gh) = A(g)A(h)$, $D(gh) = D(g)D(h)$ and $B(gh) = A(g)B(h) + B(g)D(h)$. Since $\det\rho(g) = \det A(g)\det D(g) \neq 0$, the blocks $A(g)$ and $D(g)$ are invertible.
2. By part 1, $A(g)B(h) = B(gh) - B(g)D(h)$, and $D(h)^{-1} = D(gh)^{-1}D(g)$. So
$$ A(g)X = \frac{1}{|G|}\sum_h B(gh)D(gh)^{-1}D(g) - B(g) = XD(g) - B(g) , $$
since $gh$ runs over $G$ when $h$ does.
3. $P^{-1} = \begin{pmatrix} I & X \\ 0 & I \end{pmatrix}$, and the upper right block of $P\rho(g)P^{-1}$ is $A(g)X + B(g) - XD(g) = 0$ by part 2. Maschke's zero block in the lower left thus forces a second zero block.
:::

::: solution exr:msk-weyl-compact
1. With $w = e^{i\varphi}$, the substitution $\theta \mapsto \theta + \varphi$ and the period $2\pi$ give $\int f(zw)\,dz = \int f(z)\,dz$.
2. Put $\langle u, v \rangle_T = \int \langle \rho(z)u, \rho(z)v \rangle\,dz$. The integrand is continuous. The form is Hermitian, and $\langle v, v \rangle_T > 0$ for $v \neq 0$, since it integrates a positive continuous function. By part 1 it is invariant. Then the proof of @cor:msk-unitary-complement shows that orthogonal complements are invariant, and induction on the dimension splits $\rho$ into irreducible pieces.
3. Since $T$ is abelian, each $\rho(w)$ commutes with all $\rho(z)$, so it is an intertwining map of an irreducible $V$. By A6, @prop:ssm-schur-closed, it is a scalar. Then every line is invariant, so $\dim V = 1$.
4. $\mathbb{Z}$ has no finite invariant average: the sum $\sum_n \langle \rho(n)u, \rho(n)v \rangle$ diverges, for example $\lVert\rho(n)e_2\rVert^2 = n^2 + 1$. By @exr:msk-integers no invariant inner product exists.
:::
