---
title: Solutions
---

## Check yourself

::: answer chk:kill-opening
1. $\operatorname{ad} e$ sends $f \mapsto h$, $h \mapsto -2e$ and $e \mapsto 0$. So $(\operatorname{ad} e)^2$ sends $f$ to $-2e$ and $e$, $h$ to $0$. Its one nonzero entry is $-2$, in the row of $e$ and the column of $f$. The diagonal is $0$.
2. $\kappa(e + f, e + f) = 2\kappa(e, f) = 8$ and $\kappa(e - f, e - f) = -2\kappa(e, f) = -8$.
3. In the basis $x$, $y$, $\operatorname{ad} x = \operatorname{diag}(0, 1)$, and $\operatorname{ad} y$ sends $x \mapsto -y$ and $y \mapsto 0$. So $\kappa(x, x) = 1$, and $\kappa(x, y) = \kappa(y, y) = 0$. The matrix is $\operatorname{diag}(1, 0)$.
:::

::: answer chk:kill-trace-forms
1. The maps $x_V$ and $y_V$ are numbers, so they commute, and $[x, y]_V = x_Vy_V - y_Vx_V = 0$. So $z_V = 0$ for each $z \in [L, L]$.
2. For $z \in Z(L)$, $\operatorname{ad} z = 0$. So $\kappa(z, y) = 0$ for all $y$.
3. Yes. If $U \supseteq [L, L]$, then $[L, U] \subseteq [L, L] \subseteq U$. In $\mathfrak{b}_2$, $[L, L] = kE_{12}$. So the span of $E_{11}$ and $E_{12}$ is an ideal, and it is not $\operatorname{rad} \kappa$, since $\kappa(E_{11}, E_{11}) = 1$.
:::

::: answer chk:kill-computing
1. $h^2 = E_{11} + E_{22}$, so $\kappa(h, h) = 2n \cdot 2 = 4n$.
2. For $n \equiv 4$ modulo $5$. There $2n + 2 = 0$ in $\mathbb{F}_5$. For other $n$ the form is not $0$: for $x = E_{11} - E_{n+1,n+1}$, $\operatorname{tr}(x^2) = 2$.
3. Let $x_1 = x$ and $x_2 = y$. The only nonzero $c_{1a}^b$ is $c_{12}^2 = 1$. So the sum has one nonzero term, $c_{12}^2c_{12}^2 = 1$.
:::

::: answer chk:kill-solvability
1. $E = 2\mathbb{Q} = \mathbb{Q}$, and $f$ is fixed by the rational number $f(2)$, which can be any. For $f(2) = 1$, $y = \operatorname{diag}(1, -1)$.
2. No, since $\operatorname{tr}(E_{11}^2) = 1$. There is no contradiction: $[L, L] = 0$, and the proposition only speaks of $x \in [L, L]$.
3. Let $h = E_{11} - E_{22} = [E_{12}, E_{21}]$. Then $h \in [L, L]$ and $\kappa(h, h) = 4n \neq 0$. By @prop:kill-solvable-converse, $\mathfrak{sl}_n$ is not solvable.
:::

::: answer chk:kill-semisimplicity
1. $\kappa(t, t) = 1 + 1 = 2$. The span of $u$ and $v$ is an abelian ideal, so it lies in $\operatorname{rad} \kappa$ by @lem:kill-abelian-ideal. The rank is $1$, and $L$ is not semisimple.
2. For $z \in Z(L)$, $\operatorname{ad} z = 0$, so $z \in \operatorname{rad} \kappa = 0$.
3. Yes. Its kernel is $Z(L) = 0$.
:::

::: answer chk:kill-simple-ideals
1. Let $I$ be the ideal of dimension $3$. By @lem:kill-split, $I$ is semisimple. Each of its simple ideals has dimension at least $3$, so $I$ is simple. The same holds for $I^{\perp}$, which also has dimension $3$. So $L$ has two simple ideals and $2^2 = 4$ ideals.
2. The only ideals are $0$ and $L$. Also $L$ is not abelian, since otherwise $\operatorname{Rad} L = L \neq 0$. So $L$ is simple.
3. The kernel of $\varphi$ is $0$ or $L$. If it is $0$, then $L$ is isomorphic to a subalgebra of $K$, so it is solvable. But $\operatorname{Rad} L = 0 \neq L$. So the kernel is $L$.
:::

::: answer chk:kill-derivations
1. $\operatorname{ad} h$ has the matrix $\operatorname{diag}(2, 0, -2)$. Let $D$ be a diagonal derivation. By @thm:kill-derivations-inner, $D = \operatorname{ad} x$, and $[x, h] = Dh$ is a multiple of $h$. For $x = \alpha e + \beta h + \gamma f$, $[x, h] = -2\alpha e + 2\gamma f$, so $\alpha = \gamma = 0$. So $D = \beta \operatorname{ad} h = \beta \operatorname{diag}(2, 0, -2)$.
2. $D = \operatorname{ad} x$ with $x \in L = [L, L]$. So $D$ is a sum of commutators $[\operatorname{ad} u, \operatorname{ad} v]$, which have trace $0$.
3. Every linear map of $k^2$ is a derivation, since all brackets are $0$. The only inner one is $0$. So the identity is an example.
:::

::: answer chk:kill-real-forms
1. The two factors are ideals and orthogonal to each other, so the signatures add: $(0, 3) + (2, 1) = (2, 4)$.
2. No to both. The signature of $\mathfrak{sl}_2(\mathbb{C})$ over $\mathbb{R}$ is $(3, 3)$. That of $\mathfrak{so}_4$ is $(0, 6)$, and that of $\mathfrak{sl}_2(\mathbb{R}) \times \mathfrak{sl}_2(\mathbb{R})$ is $(4, 2)$.
3. One positive entry, no negative entry and two zeros, since $\kappa(x, x) = (x_{11} - x_{22})^2$.
:::

## Exercises

::: solution exr:kill-b2
From the brackets of @ex:kill-b2,
$$ \operatorname{ad} E_{11} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad \operatorname{ad} E_{22} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & -1 \end{bmatrix}, \qquad \operatorname{ad} E_{12} = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ -1 & 1 & 0 \end{bmatrix} . $$
The traces of the products are $\kappa(E_{11}, E_{11}) = \kappa(E_{22}, E_{22}) = 1$ and $\kappa(E_{11}, E_{22}) = -1$. The products with $\operatorname{ad} E_{12}$ have zero diagonal. This agrees with $\kappa(x, y) = (x_{11} - x_{22})(y_{11} - y_{22})$. The radical of $\kappa$ is the plane $x_{11} = x_{22}$. But $\mathfrak{b}_2$ is solvable, so $\operatorname{Rad} \mathfrak{b}_2 = \mathfrak{b}_2$, and the two are not equal.
:::

::: solution exr:kill-heisenberg
1. Let $L^i$ be the lower central series, with $L^c = 0$. Then $\operatorname{ad} x$ sends $L^i$ into $L^{i+1}$ for every $x$. So $\operatorname{ad} x \operatorname{ad} y$ sends $L^i$ into $L^{i+2}$, and it is nilpotent. Its trace is $0$.
2. The span of $u$ and $v$ is an abelian ideal, so it lies in $\operatorname{rad} \kappa$ by @lem:kill-abelian-ideal. The map $\operatorname{ad} t$ is $\operatorname{diag}(0, 1, i)$, so $\kappa(t, t) = 1 + i^2 = 0$. So $\kappa = 0$. But $\operatorname{ad} t$ has the eigenvalue $1$, so it is not nilpotent, and $L$ is not nilpotent by @thm:nsol-engel.
:::

::: solution exr:kill-so3
The map $\operatorname{ad} u \operatorname{ad} v$ sends $w$ to $u \times (v \times w) = v(u \cdot w) - w(u \cdot v)$. The map $w \mapsto v(u \cdot w)$ has the matrix $(v_iu_j)$, with trace $u \cdot v$. The map $w \mapsto w(u \cdot v)$ is a scalar on a space of dimension $3$, with trace $3\, u \cdot v$. So $\kappa(u, v) = -2\, u \cdot v$. The matrix is $-2I$, with determinant $-8$.
:::

::: solution exr:kill-invariant
Let $x$ and $z$ be basis vectors with $[h, x] = \lambda x$ and $[h, z] = \mu z$. By @eq:kill-skew with $y = h$, $(\lambda + \mu)(x, z) = 0$. The numbers $\lambda$ and $\mu$ are among $2$, $0$ and $-2$. So all values on the basis are $0$ except perhaps $(e, f)$, $(f, e)$ and $(h, h)$. Now
$$ (h, h) = ([e, f], h) = (e, [f, h]) = 2(e, f), \qquad (h, h) = -([f, e], h) = -(f, [e, h]) = 2(f, e) . $$
So $(f, e) = (e, f)$ and $(h, h) = 2(e, f)$. The form $\kappa$ has $\kappa(e, f) = \kappa(f, e) = 4$ and $\kappa(h, h) = 8$. So $(\ ,\ ) = c\kappa$ with $c = \tfrac14(e, f)$. For the trace form of $k^2$, $\operatorname{tr}(ef) = 1$, and $c = \tfrac14$.
:::

::: solution exr:kill-perp
1. We have $x \in [L, L]^{\perp}$ if and only if $([x, y], z) = (x, [y, z]) = 0$ for all $y$ and $z$. The form is nondegenerate, so this holds if and only if $[x, y] = 0$ for all $y$. That is $x \in Z(L)$. The form $\operatorname{tr}(xy)$ on $\mathfrak{gl}_n$ is nondegenerate, since $\operatorname{tr}(xE_{ji}) = x_{ij}$. In characteristic $0$, $[\mathfrak{gl}_n, \mathfrak{gl}_n] = \mathfrak{sl}_n$. If $x \in \mathfrak{sl}_n^{\perp}$, then $x_{ij} = \operatorname{tr}(xE_{ji}) = 0$ for $i \neq j$, and $x_{ii} - x_{jj} = \operatorname{tr}(x(E_{ii} - E_{jj})) = 0$. So $x \in kI$. Conversely $\operatorname{tr}(cIy) = c\operatorname{tr} y = 0$ on $\mathfrak{sl}_n$. So $\mathfrak{sl}_n^{\perp} = kI$, which is the center.
2. For $x = \alpha e + \beta h + \gamma f$, $\kappa(x, h) = 8\beta$ and $\kappa(x, e) = 4\gamma$. So $U^{\perp} = \mathbb{C}e$. It is not an ideal, since $[f, e] = -h$. This does not contradict @prop:kill-perp-ideal, since $U$ is not an ideal.
:::

::: solution exr:kill-sl-n
1. Let $x = \operatorname{diag}(a_1, \dots, a_n)$ with $\sum_i a_i = 0$. On $\mathfrak{gl}_n$, $[x, E_{ij}] = (a_i - a_j)E_{ij}$. On $\mathfrak{sl}_n$, the $E_{ij}$ with $i \neq j$ have the eigenvalues $a_i - a_j$, and the diagonal matrices have the eigenvalue $0$. So
$$ \kappa(x, x) = \sum_{i,j}(a_i - a_j)^2 = 2n\sum_i a_i^2 - 2\Bigl(\sum_i a_i\Bigr)^2 = 2n\operatorname{tr}(x^2) . $$
2. A matrix $x$ with distinct eigenvalues is $gx'g^{-1}$ with $x'$ diagonal. Conjugation by $g$ is an automorphism of $\mathfrak{sl}_n$, so $\operatorname{ad} x$ is conjugate to $\operatorname{ad} x'$ and $\kappa(x, x) = \kappa(x', x')$. Also $\operatorname{tr}(x^2) = \operatorname{tr}(x'^2)$. So the polynomial $q(x) = \kappa(x, x) - 2n\operatorname{tr}(x^2)$ is $0$ wherever the discriminant $\Delta(x)$ of the characteristic polynomial is not $0$. Hence $q\Delta = 0$ at every point of $\mathfrak{sl}_n$, so $q\Delta$ is the zero polynomial. Since $\Delta \neq 0$ (some diagonal $x$ of trace $0$ has distinct entries), $q = 0$. Both forms are symmetric, and $\kappa(x, y) = \tfrac12(\kappa(x + y, x + y) - \kappa(x, x) - \kappa(y, y))$. So $\kappa(x, y) = 2n\operatorname{tr}(xy)$ for all $x$ and $y$.
:::

::: solution exr:kill-gl-n
By @prop:kill-sl-n, $\kappa(x, y) = 2\operatorname{tr}((nx - (\operatorname{tr} x)I)y)$. The form $\operatorname{tr}(xy)$ is nondegenerate on $\mathfrak{gl}_n$. In characteristic $2$, $\kappa = 0$ and the radical is $\mathfrak{gl}_n$. In the other cases, $x \in \operatorname{rad} \kappa$ if and only if $nx = (\operatorname{tr} x)I$. If $n \neq 0$ in $k$, then $x$ is a scalar matrix, and every $x = cI$ satisfies $ncI = (nc)I$. So the radical is $kI$. This covers characteristic $0$ and the odd $p$ that do not divide $n$. If the odd prime $p$ divides $n$, the condition is $\operatorname{tr} x = 0$, and the radical is $\mathfrak{sl}_n$.

The dimensions of $\mathfrak{sl}_n$ and $kI$ add up to $n^2$. So the sum is direct and equal to $\mathfrak{gl}_n$ if and only if $I \notin \mathfrak{sl}_n$, that is, $n \neq 0$ in $k$. This holds in every characteristic that does not divide $n$, also for $p = 2$.
:::

::: solution exr:kill-real-forms
1. Here $\kappa(x, x) = 2n\operatorname{tr}(x^2)$. For a symmetric $x \neq 0$, $\operatorname{tr}(x^2) = \sum_{i,j} x_{ij}^2 > 0$. For a skew-symmetric $x \neq 0$, $\operatorname{tr}(x^2) = -\sum_{i,j} x_{ij}^2 < 0$. If $x$ is symmetric and $y$ skew-symmetric, then $\operatorname{tr}(xy) = \operatorname{tr}((xy)^{\mathsf T}) = \operatorname{tr}(y^{\mathsf T}x^{\mathsf T}) = -\operatorname{tr}(yx)$, so $\operatorname{tr}(xy) = 0$. Every matrix is the sum of a symmetric and a skew-symmetric one, and the second has trace $0$. So $\mathfrak{sl}_n(\mathbb{R})$ is the orthogonal sum of the symmetric matrices of trace $0$ and the skew-symmetric matrices. The dimensions are $\tfrac12n(n + 1) - 1$ and $\tfrac12n(n - 1)$.
2. In $\mathfrak{sl}_2(\mathbb{R})$ the span of $h$ and $e$ is a subalgebra, since $[h, e] = 2e$. In $\mathfrak{so}_3 = \mathbb{R}^3$ with the cross product, let $u$ and $v$ be a basis of a plane $U$. Then $u \times v \neq 0$ is orthogonal to $U$, so it is not in $U$. So $U$ is not a subalgebra.
:::

::: solution exr:kill-affine
Write $x = (a, v)$ and $y = (b, w)$. Then $[x, y] = (ab - ba, aw - bv)$. So $V = \{(0, v)\}$ is an ideal, and $\operatorname{ad} x$ acts on $V$ as $a$ and on $L/V \cong \mathfrak{sl}_2$ as $\operatorname{ad} a$. In a basis of $L$ that extends a basis of $V$, the matrix of $\operatorname{ad} x \operatorname{ad} y$ has two diagonal blocks, with the traces $\operatorname{tr}(ab)$ and $4\operatorname{tr}(ab)$. So $\kappa(x, y) = 5\operatorname{tr}(ab)$.

The form $\operatorname{tr}(ab)$ is nondegenerate on $\mathfrak{sl}_2$, so $\operatorname{rad} \kappa = V$, of dimension $2$. The ideal $V$ is abelian, so $V \subseteq \operatorname{Rad} L$. The image of $\operatorname{Rad} L$ in $L/V \cong \mathfrak{sl}_2$ is a solvable ideal, so it is $0$. So $\operatorname{Rad} L = V$.

Since $[\mathfrak{sl}_2, \mathfrak{sl}_2] = \mathfrak{sl}_2$, $[L, L]$ contains all $(a, 0)$. Also $[h, E_{13}] = E_{13}$ and $[h, E_{23}] = -E_{23}$. So $[L, L] = L$.
:::

::: solution exr:kill-compute-sl3
The program returns the matrix of @fig:kill-gram-sl3. The test `TestSL3Gram` of the package compares each entry with $6\operatorname{tr}(xy)$ and checks the determinant. All entries are $0$ or $\pm 6$ or $12$, so they are $0$ modulo $2$ and modulo $3$, and the rank is $0$ there. Modulo $5$ the determinant is $-3 \cdot 6^8 \equiv -3 \neq 0$, so the rank is $8$.
:::

::: solution exr:kill-lean
```lean
import Mathlib

example (K L : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [FiniteDimensional K L]
    (h : ∀ x : L, ∀ y ∈ LieAlgebra.derivedSeries K L 1, killingForm K L x y = 0) :
    LieAlgebra.IsSolvable L := by
  exact LieAlgebra.isSolvable_of_killingForm_apply_lie_eq_zero h
```

Lean finds the field $K$ from the type of `h`. The first entry of the form runs over $L$ and the second over $[L, L]$. The form is symmetric, so this is the hypothesis of @cor:kill-solvable-killing.
:::

::: solution exr:kill-char-two
By @prop:kill-sl-n, $\kappa(x, y) = 6\operatorname{tr}(xy) = 0$. Let $I$ be an abelian ideal of $\mathfrak{sl}_3$, and suppose that $x \in I$ and $x \neq 0$. For $y \in \mathfrak{sl}_3$, $[x, y] \in I$, so $[x, [x, y]] = 0$. In characteristic $2$,
$$ [x, [x, y]] = x^2y - 2xyx + yx^2 = x^2y - yx^2 = [x^2, y] . $$
So $x^2$ commutes with every $E_{ij}$, $i \neq j$. These generate all matrices, since $E_{ii} = E_{ij}E_{ji}$. So $x^2 = cI_3$ for some $c \in K$.

Over an algebraic closure let $c = b^2$. Then $(x - b)^2 = x^2 - b^2 = 0$, so $b$ is the only eigenvalue of $x$, and $\operatorname{tr} x = 3b = b$. But $\operatorname{tr} x = 0$. So $b = 0$ and $x^2 = 0$.

A $3 \times 3$ matrix $x \neq 0$ with $x^2 = 0$ has rank $1$, and $x = gE_{12}g^{-1}$ for an invertible $g$ over $K$. Conjugation by $g^{-1}$ is an automorphism of $\mathfrak{sl}_3$. It sends $I$ to an abelian ideal $I'$ that contains $E_{12}$. Then $I'$ also contains $z = [E_{21}, E_{12}] = E_{22} - E_{11}$. By the argument above, applied to $I'$ and $z$, $z^2 = 0$. But $z^2 = E_{11} + E_{22} \neq 0$. This is a contradiction. So $\mathfrak{sl}_3$ has no nonzero abelian ideal, and it is semisimple by @prop:nsol-no-abelian.
:::

::: solution exr:kill-trace-lemma
1. As before, $x = s + n$ with $s = \operatorname{diag}(a_1, \dots, a_m)$. For $y = \operatorname{diag}(\overline{a_1}, \dots, \overline{a_m})$, $[y, E_{ij}] = (\overline{a_i} - \overline{a_j})E_{ij}$, and $\overline{a_i} - \overline{a_j} = \overline{a_i - a_j}$ depends only on $a_i - a_j$. So there is a polynomial $r$ with $r(a_i - a_j) = \overline{a_i - a_j}$ and $r(0) = 0$, and $\operatorname{ad} y = r(\operatorname{ad} s)$. As in the proof in the text, $\operatorname{ad} s$ is a polynomial in $\operatorname{ad} x$ without constant term when $x \neq 0$. So $\operatorname{ad} y$ sends $B$ into $A$, and $y \in M$. Also $y$ is a polynomial in $s$, so $ny$ is nilpotent. The hypothesis gives $0 = \operatorname{tr}(xy) = \sum_i a_i\overline{a_i} = \sum_i |a_i|^2$. So every $a_i$ is $0$, and $x = n$.
2. Choose a basis of $V$. Then $A$, $B$ and $M$ are spaces of matrices over $k$. Let $A'$, $B'$ be the complex spans of $A$ and $B$ in $\mathfrak{gl}_m(\mathbb{C})$, and let $M'$ be the space of the complex $z$ with $[z, B'] \subseteq A'$. The condition $[z, B] \subseteq A$ is a system of homogeneous linear equations with coefficients in $k$: apply linear functions over $k$ that cut out $A$ to the brackets with a basis of $B$. The same equations define $M'$ over $\mathbb{C}$. Elimination gives a basis of the solutions over $k$ that is also a basis over $\mathbb{C}$. So $M'$ is the complex span of $M$. If $x \in M$ and $\operatorname{tr}(xy) = 0$ for all $y \in M$, then this holds for all $y \in M'$. By the lemma over $\mathbb{C}$, $x$ is nilpotent.
:::

::: solution exr:kill-simple-ideals
The space $S$ is an ideal, so $L = S \oplus S^{\perp}$ and $S \cap S^{\perp} = 0$ by @lem:kill-split. Suppose that $S^{\perp} \neq 0$. Let $J$ be a nonzero ideal of $L$ inside $S^{\perp}$ of the least dimension. By @lem:kill-split every ideal of $J$ is an ideal of $L$, so $J$ has only the ideals $0$ and $J$. It is not abelian, by @prop:nsol-no-abelian. So $J$ is a simple ideal, and $J \subseteq S$. Then $J \subseteq S \cap S^{\perp} = 0$, a contradiction. So $S^{\perp} = 0$ and $S = L$.

Let $S_1, \dots, S_r$ be different simple ideals. For $i \neq j$, $S_i \cap S_j$ is an ideal of $S_i$ and of $S_j$. If it is not $0$, it is equal to both, which is not possible. So $[S_i, S_j] \subseteq S_i \cap S_j = 0$. Let $x \in S_1 \cap (S_2 + \dots + S_r)$. Then $[x, S_1] = 0$, since $x$ is a sum of elements of $S_2, \dots, S_r$. So $x$ lies in the center of $S_1$, which is an ideal of $S_1$ and not $S_1$, so it is $0$. The same holds for each $S_i$ in the place of $S_1$. So the sum is direct, and there are only finitely many simple ideals. For uniqueness, the $L_i$ are here all the simple ideals. The claim that $\kappa(L_i, L_j) = 0$ follows as in the text.
:::

::: solution exr:kill-classical
1. We have $M_{12}^2 = -E_{11} - E_{22}$, so $\operatorname{tr}(M_{12}^2) = -2$. By multiplication of matrix units, for $j \ge 3$, $[M_{12}, M_{1j}] = M_{2j}$ and $[M_{12}, M_{2j}] = -M_{1j}$. Also $[M_{12}, M_{ab}] = 0$ for $a, b \ge 3$, and $[M_{12}, M_{12}] = 0$. So $(\operatorname{ad} M_{12})^2$ is $-1$ on the $2(n - 2)$ vectors $M_{1j}$, $M_{2j}$ and $0$ on the others. Its trace is $-2(n - 2)$.

   Let $\{a, b\} \neq \{c, d\}$. Then some index lies in exactly one of the two sets, say $a$. Let $g$ be the diagonal matrix with $-1$ in the place $a$ and $1$ in the others. The map $x \mapsto gxg^{-1}$ is an automorphism of $\mathfrak{so}_n$, since $g$ is orthogonal. It sends $M_{ab}$ to $-M_{ab}$ and $M_{cd}$ to $M_{cd}$. An automorphism preserves $\kappa$ (@prop:kill-iso), so $\kappa(M_{ab}, M_{cd}) = -\kappa(M_{ab}, M_{cd}) = 0$. In the same way $\operatorname{tr}(M_{ab}M_{cd}) = 0$. A permutation matrix is orthogonal too. Conjugation with one sends $M_{12}$ to any $M_{ab}$, so $\kappa(M_{ab}, M_{ab}) = -2(n - 2)$ and $\operatorname{tr}(M_{ab}^2) = -2$. So $\kappa$ and $(n - 2)\operatorname{tr}(xy)$ agree on a basis.
2. The elements of $\mathfrak{sp}_{2n}$ have the blocks $a$, $b$ in the upper rows and $c$, $-a^{\mathsf T}$ in the lower rows, with $b$ and $c$ symmetric. So $\operatorname{ad} x$ has the eigenvalues $t_i - t_j$ for all pairs $(i, j)$, from $a$, and $t_i + t_j$ and $-(t_i + t_j)$ for $i \le j$, from $b$ and $c$. Let $P = \sum_i t_i^2$ and $Q = (\sum_i t_i)^2$. Then
$$ \sum_{i,j}(t_i - t_j)^2 = 2nP - 2Q, \qquad 2\sum_{i \le j}(t_i + t_j)^2 = \sum_{i,j}(t_i + t_j)^2 + \sum_i(2t_i)^2 = 2nP + 2Q + 4P . $$
The sum is $\kappa(x, x) = (4n + 4)P$. Since $\operatorname{tr}(x^2) = 2P$, this is $(2n + 2)\operatorname{tr}(x^2)$, as in part 2 of the proposition.
:::

::: solution exr:kill-derivations-inner
1. The map $x \mapsto \operatorname{tr}(D \operatorname{ad} x)$ is a linear function on $L$. Since $\kappa$ is nondegenerate, it is $\kappa(d, \cdot)$ for one $d \in L$. Then $\operatorname{tr}(E \operatorname{ad} x) = \operatorname{tr}(D \operatorname{ad} x) - \kappa(d, x) = 0$ for all $x$. The map $E$ is a derivation, so $\operatorname{ad}(Ex) = [E, \operatorname{ad} x]$ by @eq:kill-der-ad. The form $\operatorname{tr}(ab)$ on $\mathfrak{gl}(L)$ is invariant, and
$$ \kappa(Ex, y) = \operatorname{tr}([E, \operatorname{ad} x]\operatorname{ad} y) = \operatorname{tr}(E[\operatorname{ad} x, \operatorname{ad} y]) = \operatorname{tr}(E \operatorname{ad}[x, y]) = 0 . $$
So $Ex = 0$ for all $x$, since $\kappa$ is nondegenerate. Hence $D = \operatorname{ad} d$.
2. The map $\operatorname{ad} m$ sends the ideal $L$ into $L$, and it is a derivation of $L$. By part 1 there is $x \in L$ with $[m, y] = [x, y]$ for all $y \in L$. So $m - x \in C$, and $M = L + C$. Also $L \cap C = Z(L) = 0$. The space $C$ is an ideal of $M$, by the Jacobi identity: for $c \in C$, $m \in M$ and $y \in L$, $[[m, c], y] = [m, [c, y]] - [c, [m, y]] = 0$.
:::

::: solution exr:kill-char-poly
1. Let $p_j(x) = \operatorname{tr}((\operatorname{ad} x)^j)$. By Newton's identities, each $c_i$ is a polynomial in $p_1, \dots, p_i$ with rational coefficients. So it is enough to show that $p_j$ is invariant. Put $a = \operatorname{ad} x$ and $b = \operatorname{ad} y$. Then $\operatorname{ad}(x + s[y, x]) = a + s[b, a]$. By the product rule and $\operatorname{tr}(uv) = \operatorname{tr}(vu)$, the derivative of $\operatorname{tr}((a + s[b, a])^j)$ at $s = 0$ is
$$ j\operatorname{tr}(a^{j-1}[b, a]) = j\operatorname{tr}(a^{j-1}ba) - j\operatorname{tr}(a^{j-1}ab) = j\operatorname{tr}(a^jb) - j\operatorname{tr}(a^jb) = 0 . $$
With the eigenvalues $\lambda_i$ of $\operatorname{ad} x$, $c_2 = \sum_{i<j}\lambda_i\lambda_j = \tfrac12(p_1^2 - p_2)$, and $p_2(x) = \kappa(x, x)$. If $L = [L, L]$, then $\operatorname{ad} x$ is a sum of commutators, so $p_1 = 0$ and $c_2(x) = -\tfrac12\kappa(x, x)$.
2. First let $x = \operatorname{diag}(a_1, a_2, a_3)$. The eigenvalues of $\operatorname{ad} x$ are $0$ twice and $\pm(a_i - a_j)$ for $i < j$. Let $u_1, u_2, u_3$ be the three squares $(a_i - a_j)^2$. Then $\det(T - \operatorname{ad} x) = T^2(T^2 - u_1)(T^2 - u_2)(T^2 - u_3)$, and
$$ c_2 = -(u_1 + u_2 + u_3), \qquad c_4 = u_1u_2 + u_1u_3 + u_2u_3, \qquad c_6 = -u_1u_2u_3 . $$
Here $a_1 + a_2 + a_3 = 0$ and $p = a_1a_2 + a_1a_3 + a_2a_3$. So $\sum_i a_i^2 = -2p$, and $u_1 + u_2 + u_3 = 2\sum_i a_i^2 - 2p = -6p$. This gives $c_2 = 6p$. The product $u_1u_2u_3$ is the discriminant $-4p^3 - 27q^2$ of $T^3 + pT - q$, so $c_6 = 4p^3 + 27q^2$.

   For $c_4$, let $l$ be the third index. Then $(a_i - a_j)^2 = (a_i + a_j)^2 - 4a_ia_j = a_l^2 - 4a_ia_j$, and $a_ia_j = p - a_l(a_i + a_j) = p + a_l^2$. So the square is $-3a_l^2 - 4p$. The sum of the products of two of the numbers $-3a_l^2 - 4p$ is $9\sum_{l<m}a_l^2a_m^2 + 24p\sum_l a_l^2 + 48p^2$. With $\sum_{l<m}a_l^2a_m^2 = p^2 - 2a_1a_2a_3(a_1 + a_2 + a_3) = p^2$, this is $9p^2 - 48p^2 + 48p^2 = 9p^2$.

   Both sides of the three equations are unchanged by conjugation, so they hold for all $x$ with distinct eigenvalues. They are polynomials, so they hold for all $x \in \mathfrak{sl}_3$, as in the solution of @exr:kill-sl-n.

   Suppose that $F(c_2, c_6) = 0$ on $\mathfrak{sl}_3$ for a polynomial $F$ in two variables. Each pair $(p, q) \in \mathbb{C}^2$ belongs to some $x \in \mathfrak{sl}_3$, for example the companion matrix of $T^3 + pT - q$. For given complex numbers $r$ and $s$ take $p = r/6$ and $q$ with $27q^2 = s - 4p^3$. So $F(r, s) = 0$ for all $r$ and $s$, and $F = 0$.
:::

::: solution exr:kill-cartan-thesis
1. Put $J = I \cap I^{\perp}$. It is an ideal by @prop:kill-perp-ideal. Let $x, y \in J$ and $z \in L$. Then $\kappa([x, y], z) = \kappa(x, [y, z]) = 0$, since $x \in I^{\perp}$ and $[y, z] \in I$. So $[x, y] \in \operatorname{rad} \kappa = 0$, and $J$ is abelian. By @lem:kill-abelian-ideal, $J \subseteq \operatorname{rad} \kappa = 0$.
2. Use induction on $\dim L$. Let $I$ be a nonzero ideal of $L$ of the least dimension. By part 1 and the dimension formula, $L = I \oplus I^{\perp}$, and $[I, I^{\perp}] \subseteq I \cap I^{\perp} = 0$. So every ideal of $I$ is an ideal of $L$, and the same holds for $I^{\perp}$. The ideal $I$ is not abelian, by @lem:kill-abelian-ideal. So $I$ is simple. If $I^{\perp} \neq 0$, its Killing form is the restriction of $\kappa$ (@prop:kill-ideal-restriction). It is nondegenerate, since $L$ is the orthogonal sum of $I$ and $I^{\perp}$. By induction $I^{\perp}$ is a direct sum of simple ideals, and these are ideals of $L$.
3. In Section 4.6 the hypothesis is $\operatorname{Rad} L = 0$. There $I \cap I^{\perp}$ has the Killing form $0$, and @cor:kill-solvable-killing, which needs characteristic $0$, makes it solvable. The nondegeneracy of $\kappa$ also comes from Cartan's criterion. With the hypothesis that $\kappa$ is nondegenerate, a short computation with brackets is enough, and the field does not matter. The price is a stronger hypothesis: by @exr:kill-char-two, in characteristic $2$ a semisimple algebra can have $\kappa = 0$.
:::
