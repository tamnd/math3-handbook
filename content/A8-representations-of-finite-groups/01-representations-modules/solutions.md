---
title: Solutions
---

## Check yourself

::: answer chk:rgal-opening
1. $s_1 r = \begin{pmatrix} \tfrac{1}{2} & \tfrac{\sqrt{3}}{2} \\ \tfrac{\sqrt{3}}{2} & -\tfrac{1}{2} \end{pmatrix}$. It sends the vertex $2$ at $(-\tfrac{\sqrt{3}}{2}, -\tfrac{1}{2})$ to itself: $r$ moves $2$ to $3$, and $s_1$ moves $3$ back to $2$. This is $s_2$.
2. The traces are $3, 0, 0, 1, 1, 1$ at $1, r, r^2, s_1, s_2, s_3$. The trace counts the vertices that $g$ fixes.
3. Yes, since $\det$ is multiplicative. It takes the value $1$ on the rotations and $-1$ on the reflections, so it is the sign of the permutation of the vertices.
:::

::: answer chk:rgal-examples
1. It is $0$, since $gx = x$ forces $g = 1$.
2. $r^2 = -I$, so $r^2 s = \operatorname{diag}(-1, 1)$, the reflection in the vertical axis. It keeps the vertical line pointwise, and it also maps the horizontal line to itself.
3. The degree is $4$. A basis is $e_1 - e_2$, $e_2 - e_3$, $e_3 - e_4$, $e_4 - e_5$.
:::

::: answer chk:rgal-intertwiners
1. $f$ is linear, and $f(\rho(\sigma)x) = f(x)$ since a permutation keeps the sum, which is the trivial action on the target. The kernel is $V_0$.
2. $\zeta^{2j} = 1$ when $6 \mid 2j$, that is, $j \in \{0, 3\}$. The kernel is $\{1, g^3\}$.
3. Yes. An invariant line would be an eigenline of $s = \operatorname{diag}(1, -1)$, so the line of $e_1$ or of $e_2$. But $r$ swaps these two lines.
:::

::: answer chk:rgal-modules
1. The element $c = \sum_g g$ satisfies $hc = \sum_g hg = c = ch$ for all $h$. So $v \mapsto cv$ commutes with every $\rho(h)$, and it is linear.
2. $Z(S_3) = \{1\}$, since no element other than $1$ commutes with all of $r$, $s_1$, $s_2$, $s_3$. So it acts by the scalar $1$.
3. The basis $(1, -i)$, $(1, i)$ of @sec:rgal-intertwiners. The rotation becomes $\operatorname{diag}(i, -i)$.
:::

::: answer chk:rgal-constructions
1. The inverse transpose of $\operatorname{diag}(i, -i)$ is $\operatorname{diag}(-i, i)$.
2. The degree is $2^3 = 8$, and the trace at $r$ is $(-1)^3 = -1$.
3. $g \cdot \operatorname{id} = \rho(g)\operatorname{id}\rho(g)^{-1} = \operatorname{id}$.
:::

::: answer chk:rgal-invariants
1. $S_3$ acts on the $6$ ordered pairs with one orbit, since any pair can be moved to any other pair and the stabilizer is trivial. So the dimension is $1$.
2. $V^G = 0$, since $r$ has no eigenvalue $1$ on the plane.
3. Four, by $a \mapsto \pm 1$ and $b \mapsto \pm 1$.
:::

::: answer chk:rgal-small
1. $g \mapsto 1, i, -1, -i$. The faithful ones are $g \mapsto i$ and $g \mapsto -i$.
2. $sr = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \operatorname{diag}(\omega, \omega^2) = \begin{pmatrix} 0 & \omega^2 \\ \omega & 0 \end{pmatrix}$.
3. $0$, the line of $e_1$, and $\mathbb{F}_2^2$.
:::

## Exercises

::: solution exr:rgal-cyclic-shift
1. $g$ is the permutation matrix with $1$ in the places $(1, 0), (2, 1), (3, 2), (0, 3)$; $g^2$ swaps $e_0, e_2$ and $e_1, e_3$; $g^3$ is the transpose of $g$. The traces of $1, g, g^2, g^3$ are $4, 0, 0, 0$.
2. $gu_\lambda = \sum_i \lambda^{-i}e_{i+1} = \sum_j \lambda^{-(j-1)}e_j = \lambda u_\lambda$, where the shift of the index is allowed since $\lambda^{-4} = 1$.
3. The four vectors $u_1, u_i, u_{-1}, u_{-i}$ are eigenvectors of $g$ with distinct eigenvalues, so they are a basis. Each spans a line kept by $g$, and so by all of $C_4$.
:::

::: solution exr:rgal-determinant
$\det\rho(gh) = \det(\rho(g)\rho(h)) = \det\rho(g)\det\rho(h)$, and $\det\rho(g) \ne 0$, so $g \mapsto \det\rho(g)$ is a homomorphism $G \to k^{\times}$. For the triangle, rotations have determinant $1$ and reflections $-1$, so it is the sign. For the permutation matrices of $S_n$, a transposition has determinant $-1$, since it swaps two columns of $I$. The transpositions generate $S_n$, so $\det P(\sigma) = \operatorname{sgn}(\sigma)$.
:::

::: solution exr:rgal-regular-c3
In the basis $1, g, g^2$, the element $g$ sends $1 \mapsto g \mapsto g^2 \mapsto 1$, so $\rho_{\mathrm{reg}}(g) = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$, $\rho_{\mathrm{reg}}(g^2)$ is its square, and $\rho_{\mathrm{reg}}(1) = I$. The permutation $(1\ 2\ 3)$ sends $e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$, which gives the same matrices. So the linear map with $g^{j} \mapsto e_{j+1}$ is a bijective intertwining map.
:::

::: solution exr:rgal-q8-check
1. $I_i^2 = \operatorname{diag}(-1, -1)$, $J^2 = -I$ and $K^2 = \operatorname{diag}(i^2, i^2) = -I$. The products are $I_iJ = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix} = K$ and $JI_i = \begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix} = -K$.
2. The matrices $\pm I$ and $\pm I_i$ are diagonal and distinct, and $\pm J$ and $\pm K$ have zero diagonals and distinct entries. From part 1, $JK = I_i$, $KJ = -I_i$, $KI_i = J$ and $I_iK = -J$. These rules, with the squares, give every product in $Q_8$, and the matrices follow the same rules, so the map is a homomorphism. It is one-to-one since the eight matrices are distinct.
3. An invariant line is an eigenline of $I_i = \operatorname{diag}(i, -i)$, so it is the line of $e_1$ or of $e_2$. But $J$ swaps these two lines.
:::

::: solution exr:rgal-kernel-image
1. If $v - v' \in U$, then $\rho(g)v - \rho(g)v' \in U$, so the class $\rho(g)v + U$ does not depend on the choice of $v$. The map is linear, and the rules $\rho(gh) = \rho(g)\rho(h)$ and $\rho(1) = I$ pass to the classes.
2. The map $\bar f(v + \ker f) = f(v)$ is a linear bijection $V/\ker f \to \operatorname{im} f$ by the first isomorphism theorem of linear algebra. It is an intertwining map, since $\bar f(g(v + \ker f)) = f(\rho(g)v) = \sigma(g)f(v)$.
3. By @prop:rgal-kernel-image, $\ker f$ is $0$ or $V$, and $\operatorname{im} f$ is $0$ or $W$. If $f \ne 0$, then $\ker f \ne V$, so $\ker f = 0$, and $\operatorname{im} f \ne 0$, so $\operatorname{im} f = W$. Then $f$ is bijective, and its inverse is an intertwining map by @prop:rgal-kernel-image.
:::

::: solution exr:rgal-dual-tensor-hom
1. In bases, $g$ sends the $m \times n$ matrix $F$ to $\sigma(g)F\rho(g^{-1})$. The coefficient of $E_{ij}$ in $\sigma(g)E_{ij}\rho(g^{-1})$ is $\sigma(g)_{ii}\rho(g^{-1})_{jj}$. Summing over $i$ and $j$ gives $\operatorname{tr}\sigma(g) \cdot \operatorname{tr}\rho(g^{-1})$.
2. Let $e_1, \dots, e_n$ be a basis with dual basis $e_i^{*}$, and $t = \sum_i e_i^{*} \otimes e_i$. Then $\Phi(t)(v) = \sum_i e_i^{*}(v)e_i = v$, so $\Phi(t) = \operatorname{id}$. Since $g\operatorname{id} = \rho(g)\rho(g)^{-1} = \operatorname{id}$ and $\Phi$ is an intertwining bijection, $gt = t$.
:::

::: solution exr:rgal-linear-d4-q8
For $D_4$, $srs^{-1}r^{-1} = r^{-2} = r^2$, so $r^2 \in D_4'$. The subgroup $N = \{1, r^2\}$ is central, so it is normal. In $D_4/N$ the images $\bar r$ and $\bar s$ commute, since their commutator is $\bar r^2 = 1$, and they generate it. So $D_4/N$ is abelian, $D_4' \subseteq N$ by A3, @prop:hom-abelianization, and $D_4' = N$. The quotient has order $4$, and its elements $\bar r, \bar s, \bar r\bar s$ have square $1$, so it is $C_2 \times C_2$. Its linear characters are the four maps $\bar r \mapsto \pm 1$, $\bar s \mapsto \pm 1$, and by @prop:rgal-linear-abelianization these give the four linear characters of $D_4$.

For $Q_8$, $iji^{-1}j^{-1} = ij(-i)(-j) = (ij)^2 = k^2 = -1$, so $-1 \in Q_8'$. The subgroup $\{\pm 1\}$ is central, and in the quotient $\bar i\bar j = \bar k = \bar j\bar i$ since $ji = -k$. So the quotient is abelian, $Q_8' = \{\pm 1\}$, and $Q_8/Q_8'$ has order $4$ with $\bar i^2 = \bar j^2 = 1$. It is $C_2 \times C_2$, and $Q_8$ has four linear characters, with $i \mapsto \pm 1$ and $j \mapsto \pm 1$.
:::

::: solution exr:rgal-standard-s4
Let $U \ne 0$ be a subrepresentation of $V_0$ and $w \in U$ with $w \ne 0$. The coordinates of $w$ add up to $0$ and are not all $0$, so they are not all equal: $w_i \ne w_j$ for some $i, j$. The transposition $(i\ j)$ swaps the coordinates $i$ and $j$, so $w - (i\ j)w = (w_i - w_j)(e_i - e_j)$. This lies in $U$, so $e_i - e_j \in U$. A permutation $\pi$ sends $e_i - e_j$ to $e_{\pi(i)} - e_{\pi(j)}$, so every $e_a - e_b$ lies in $U$. These span $V_0$, so $U = V_0$. The argument works for every $n \ge 2$ over every field whose characteristic does not divide $n$. That condition is needed for the step "not all equal": if the characteristic divides $n$, then $(1, \dots, 1) \in V_0$.
:::

::: solution exr:rgal-tensor-square
1. The swap $\tau$ commutes with $g$, so $\mathrm{Sym}$ and $\mathrm{Alt}$ are subrepresentations by @prop:rgal-kernel-image. By A2, @prop:wedge-tensor-square, $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$ as vector spaces, so also as representations.
2. Let $A = \rho(g)$ and let $T = A \otimes A$. The trace of $T$ on $V \otimes V$ is $(\operatorname{tr}A)^2$. The trace of $\tau T$ is $\sum_{i, j} (\tau T)_{(i,j),(i,j)} = \sum_{i,j} a_{ji}a_{ij} = \operatorname{tr}(A^2)$. On $\mathrm{Sym}$, $\tau T = T$, and on $\mathrm{Alt}$, $\tau T = -T$. So $\operatorname{tr}T|_{\mathrm{Sym}} + \operatorname{tr}T|_{\mathrm{Alt}} = (\operatorname{tr}A)^2$ and $\operatorname{tr}T|_{\mathrm{Sym}} - \operatorname{tr}T|_{\mathrm{Alt}} = \operatorname{tr}(A^2)$. Hence the trace on $\mathrm{Sym}$ is $\tfrac{1}{2}((\operatorname{tr}A)^2 + \operatorname{tr}A^2)$ and on $\mathrm{Alt}$ it is $\tfrac{1}{2}((\operatorname{tr}A)^2 - \operatorname{tr}A^2)$.
3. For the triangle, $(\operatorname{tr}, \operatorname{tr}(g^2))$ is $(2, 2)$ at $1$, $(-1, -1)$ at $r$ and $(0, 2)$ at $s_1$. The traces on $\mathrm{Sym}$ are $3, 0, 1$ and on $\mathrm{Alt}$ they are $1, 1, -1$, as in @sec:rgal-constructions.
:::

::: solution exr:rgal-lift-s4
1. A representation $\rho$ with $N \subseteq \ker\rho$ is constant on the cosets of $N$, so $\bar\rho(gN) = \rho(g)$ is well defined, and it is a homomorphism since $\rho$ is one. This inverts lifting. The two representations have the same space and the same set of maps $\rho(g)$, so they have the same subrepresentations, and one is irreducible exactly when the other is.
2. The map $S_4 \to S_3$ sends $(1\ 2)$ to a transposition, $(1\ 2\ 3)$ to a $3$-cycle, $(1\ 2)(3\ 4)$ to $1$, and $(1\ 2\ 3\ 4)$ to a transposition, since it swaps $\{12|34\}$ and $\{14|23\}$ and keeps $\{13|24\}$. The traces are $0$, $-1$, $2$ and $0$. $V$ is not faithful, since its kernel is $V_4$. By part 1 and @prop:rgal-s3-irreducible it is irreducible.
:::

::: solution exr:rgal-cube-diagonals
The test `TestCubeDiagonals` in `examples/A8/fingroup/fingroup_test.go` does this. It lists the $8$ vertices of $[-1, 1]^3$ and writes the two turns as permutations of the vertices. Then `Closure` finds $24$ rotations. Each diagonal is named by its vertex with first coordinate $1$. A rotation sends the diagonal of $v$ to the diagonal of its image. `CheckRep` with the two $4 \times 4$ matrices of the generators returns all $24$ matrices and confirms a representation. The $24$ matrices are distinct, as @sec:rgal-examples proved. The traces are the numbers of fixed diagonals. The trace is $4$ once, at the identity, and $2$ six times, at the half turns about the axes through the midpoints of opposite edges. It is $1$ eight times, at the third turns, and $0$ nine times, at the six quarter turns and the three half turns about the face axes.
:::

::: solution exr:rgal-lean-inverse
```lean
import Mathlib

example {k G V : Type*} [CommRing k] [Group G] [AddCommGroup V] [Module k V]
    (ρ : Representation k G V) (g : G) : ρ g⁻¹ * ρ g = 1 := by
  rw [← map_mul, inv_mul_cancel, map_one]
```
The first rewrite turns $\rho(g^{-1})\rho(g)$ into $\rho(g^{-1}g)$, the second turns $g^{-1}g$ into $1$, and the third uses $\rho(1) = 1$.
:::

::: solution exr:rgal-abelian-closed
1. If $\dim V = 1$, every nonzero vector works. Otherwise, if every map in the set is a scalar, any $v \ne 0$ works. If not, let $T$ be a map in the set that is not a scalar. It has an eigenvalue $\lambda$, since $k$ is algebraically closed, and $E = \ker(T - \lambda I)$ satisfies $0 \ne E \ne V$. For $S$ in the set and $v \in E$, $TSv = STv = \lambda Sv$, so $SE \subseteq E$. By induction the maps restricted to $E$ have a common eigenvector, and it is a common eigenvector in $V$.
2. Let $V$ be irreducible. The maps $\rho(g)$ commute, so they have a common eigenvector $v$, and the line of $v$ is a subrepresentation. So $V$ is that line.
3. $A = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ has $A^2 = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$ and $A^3 = I$ over $\mathbb{F}_2$, so $g \mapsto A$ is a representation. Its characteristic polynomial is $x^2 + x + 1$, which has no root in $\mathbb{F}_2$, so $A$ has no eigenvector and no invariant line. So the representation is irreducible of degree $2$, and part 2 fails over the field $\mathbb{F}_2$, which is not algebraically closed.
:::

::: solution exr:rgal-p-group
1. Since $k$ has characteristic $p$, it holds $\mathbb{F}_p$. The span $W$ of the finitely many vectors $gv$ has dimension $d \ge 1$ over $\mathbb{F}_p$, so $|W| = p^d$. Each $\rho(h)$ is $\mathbb{F}_p$-linear and permutes the vectors $gv$, so it maps $W$ into itself, and $G$ acts on the set $W$.
2. By A3, @prop:act-fixed-points-mod-p, $|W^G| \equiv |W| = p^d \equiv 0 \pmod p$. The vector $0$ is fixed, so $|W^G| \ge 1$ and then $|W^G| \ge p \ge 2$. So there is a fixed vector $w \ne 0$, and $w \in V^G$.
3. If $V$ is irreducible, $V^G$ is a nonzero subrepresentation, so $V = V^G$, and each $g$ acts on $V$ as the identity. Then each line is a subrepresentation, so $\dim V = 1$ and $V$ is the trivial representation.
:::

::: solution exr:rgal-faithful-cyclic
Let $\rho$ be faithful and irreducible. By @thm:rgal-abelian-degree-one it has degree $1$, so $\rho$ is a one-to-one homomorphism $G \to \mathbb{C}^{\times}$, and $H = \rho(G)$ has $m = |G|$ elements. By Lagrange, each $z \in H$ has $z^m = 1$. The polynomial $z^m - 1$ has exactly the $m$ roots $e^{2\pi i j/m}$. So $H$ is the set of these roots, which is the cyclic group generated by $e^{2\pi i/m}$, and $G \cong H$ is cyclic. Conversely, $C_n$ has the faithful representation $g \mapsto \zeta$, so every cyclic group has one.
:::

::: solution exr:rgal-klein-f2
1. $\mathrm{GL}_2(\mathbb{F}_2)$ has $6$ elements: $I$, the three matrices given, and $\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$. The last two have order $3$, as in @exr:rgal-abelian-closed. The three given matrices square to $I$. For two of them, the product is one of the elements of order $3$, and the product in the other order is its inverse, which is the other element of order $3$. So no two commute.
2. A homomorphism sends $a$ and $b$ to commuting matrices with square $I$. By part 1 the pair $(\rho(a), \rho(b))$ is $(I, I)$, or $(t, I)$, $(I, t)$ or $(t, t)$ for one of the three matrices $t$. Each of these pairs gives a homomorphism, since $C_2 \times C_2$ only needs $a^2 = b^2 = 1$ and $ab = ba$. That makes $1 + 3 \cdot 3 = 10$.
3. Let $t \ne I$ with $t^2 = I$. Over $\mathbb{F}_2$, $(t - I)^2 = t^2 - I = 0$, so $t - I$ has rank $1$, and its kernel is a line $L_t$, which is the only eigenline of $t$. So a nontrivial homomorphism keeps $L_t$ and no other line, and $L_t$ has no invariant complement. Equivalent representations have the same kernel, which is one of the three subgroups of order $2$, $\langle b \rangle$, $\langle a \rangle$ or $\langle ab \rangle$. Two representations with the same kernel differ in the choice of $t$, and the three matrices $t$ are conjugate in $\mathrm{GL}_2(\mathbb{F}_2)$, since this group acts on the three nonzero vectors as $S_3$. So there are exactly $3$ classes.
:::

::: solution exr:rgal-schur1905
1. The kernel of $P$ is a subspace of $\mathbb{C}^m$ kept by every $\rho(g)$, since $P\rho(g)v = \sigma(g)Pv$. Likewise the image of $P$ is kept by every $\sigma(g)$. By irreducibility, $\ker P$ is $0$ or $\mathbb{C}^m$, and $\operatorname{im}P$ is $0$ or $\mathbb{C}^n$. If $P \ne 0$, then $P$ is one-to-one and onto, so $m = n$ and $P$ is invertible. If $\sigma = \rho$, let $c$ be an eigenvalue of $P$. Then $P - cI$ satisfies the same condition and is not invertible, so $P - cI = 0$.
2. For $h \in G$, $\sigma(h)P = \sum_g \sigma(hg)X\rho(g^{-1})$. Put $g' = hg$, so that $g^{-1} = g'^{-1}h$. Then $\sigma(h)P = \sum_{g'} \sigma(g')X\rho(g'^{-1})\rho(h) = P\rho(h)$.
3. Take $X = E_{jk}$. The entry $(i, l)$ of $P = \sum_g \sigma(g)E_{jk}\rho(g^{-1})$ is $\sum_g \sigma(g)_{ij}\rho(g^{-1})_{kl}$. If $\rho$ and $\sigma$ are not equivalent, then $P$ cannot be invertible, so $P = 0$. If $\sigma = \rho$, then $P = cI$, and $mc = \operatorname{tr}P = \sum_g \operatorname{tr}(E_{jk}) = |G|\delta_{jk}$. So the entry $(i, l)$ is $c\delta_{il} = \tfrac{|G|}{m}\delta_{il}\delta_{jk}$. These are the orthogonality relations for matrix entries, the start of Chapter 3.
:::

::: solution exr:rgal-q8-real
1. Let $U \ne 0$ be a subrepresentation and $u \in U$ with $u \ne 0$. Then $u, iu, ju, ku \in U$. Right multiplication by $u$ is an invertible $\mathbb{R}$-linear map of $\mathbb{H}$, since $u$ has the inverse $\bar u/|u|^2$, and it sends the basis $1, i, j, k$ to $u, iu, ju, ku$. So these four span $\mathbb{H}$, and $U = \mathbb{H}$.
2. A right multiplication $x \mapsto xq$ commutes with left multiplications, since the product is associative, so it is an intertwining map. Conversely, let $f$ be an intertwining map and $q = f(1)$. Then $f(i) = f(i \cdot 1) = iq$, $f(j) = jq$ and $f(k) = kq$, so $f(x) = xq$ by linearity. The right multiplications form a ring isomorphic to $\mathbb{H}^{\mathrm{op}} \cong \mathbb{H}$ (by $x \mapsto \bar x$), a division ring that is not commutative. Schur's lemma over $\mathbb{R}$ gives a division ring, not always $\mathbb{R}$.
3. By A6, @prop:artw-rq8, $\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}$, which has five simple modules: four of dimension $1$ and $\mathbb{H}$. By @thm:rgal-modules, $Q_8$ has five irreducible representations over $\mathbb{R}$: the four linear characters with $i, j \mapsto \pm 1$, and the representation $\mathbb{H}$ of degree $4$ of part 1.
:::
