---
title: Solutions
---

## Check yourself

::: answer chk:jdgr-opening
1. In characteristic $5$ we have $u^m = 1 + mE_{12}$, and $m = 0$ in $k$ first for $m = 5$. So $u$ has order $5$. The powers of $2$ in $\mathbb{F}_5$ are $2$, $4$, $3$ and $1$, so $\operatorname{diag}(2, 1)$ has order $4$. The order $4$ is not $0$ in $k$, and the order $5$ is.
2. Let $A = E_{12} + E_{23}$. Then $A^2 = E_{13}$ and $A^3 = 0$, so the matrix is $v(t) = 1 + tA + \frac{t^2}{2}A^2$. Then
   $$v(s)v(t) = 1 + (s + t)A + \Big(\frac{s^2}{2} + st + \frac{t^2}{2}\Big)A^2 = v(s + t),$$
   since the terms with $A^3$ and $A^4$ are $0$. The entries of $v(t)$ are polynomials in $t$, so $v$ is a morphism, and $v(0) = 1$. The $(1, 2)$ entry of $v(t)$ is $t$, so $v$ is injective.
3. We have $(-u)^m = (-1)^m(1 + mE_{12})$. This is $1$ exactly when $m$ is even and $m = 0$ in $k$, that is, when $6$ divides $m$. So $-u$ has order $6$. Its powers for $m = 0, \dots, 5$ are $1$, $-(1 + E_{12})$, $1 + 2E_{12}$, $-1$, $1 + E_{12}$ and $-(1 + 2E_{12})$. Section 3.3 will show that $(-u)_s = -1$ and $(-u)_u = u$: the order $6$ is the product of the order $2$ of $-1$ and the order $3$ of $u$.
:::

::: answer chk:jdgr-linear
1. Let $\sigma f(x) = f(x + 1)$. It keeps the finite-dimensional space $A_{\le d}$ of the polynomials of degree at most $d$, and each polynomial lies in such a space. So $\sigma$ is locally finite. The operator $\sigma - 1$ lowers the degree, so $(\sigma - 1)^{d + 1} = 0$ on $A_{\le d}$. Hence $k[x] = A_1$, and $\sigma_s = 1$ by @lem:jdgr-locally-finite, part 1.
2. Put $y = x + 1$. Then $2x + 1 = 2y - 1$, so $\sigma f$ is the polynomial $f(2y - 1)$, and $\sigma(y^d) = (2x + 2)^d = 2^dy^d$. So the polynomials $(x + 1)^d$ with $d \ge 0$ are eigenvectors, and they form a basis of $k[x]$. Each $A_{\le d}$ is stable, so $\sigma$ is locally finite, and it is semisimple. The point $-1$ is the fixed point of $x \mapsto 2x + 1$.
3. Let $W$ be a subspace that contains $1$ and is stable under multiplication by $x$. Then $x^i \in W$ for all $i$, so $W = k[x]$, which has infinite dimension. So $1$ lies in no finite-dimensional stable subspace.
:::

::: answer chk:jdgr-jordan
1. Let $g$ have the rows $(-1, 1)$ and $(0, -1)$. Its only eigenvalue is $-1$, so $g_s = -1$, and $g_u = (-1)^{-1}g = -g$ has the rows $(1, -1)$ and $(0, 1)$. These two matrices commute, $-1$ is diagonal and $-g - 1 = -E_{12}$ is nilpotent, so this is the decomposition of @lem:tnag-jordan. The answer holds in each characteristic. In characteristic $2$ it says $g_s = 1$ and $g_u = g = 1 + E_{12}$.
2. Let $\varphi(t)$ have the rows $(t, t - 1)$ and $(0, 1)$. Then $\varphi(s)\varphi(t)$ has the rows $(st, s(t - 1) + s - 1)$ and $(0, 1)$, and $s(t - 1) + s - 1 = st - 1$. So $\varphi(s)\varphi(t) = \varphi(st)$. The entries are polynomials in $t$, and $\det \varphi(t) = t \neq 0$, so $\varphi$ is a homomorphism $\mathbb{G}_m \to \mathrm{GL}_2$. We have $\varphi(t)e_1 = te_1$ and $\varphi(t)(1, -1) = (t - t + 1, -1) = (1, -1)$. So in the basis $e_1, (1, -1)$ each $\varphi(t)$ is $\operatorname{diag}(t, 1)$. The theorem predicts this: each element of $\mathbb{G}_m = \mathrm{GL}_1$ is semisimple, and by part 2 a homomorphism maps semisimple elements to semisimple elements.
3. The conjugation $\operatorname{Int} x \colon h \mapsto xhx^{-1}$ is a homomorphism $G \to G$. By @thm:jdgr-jordan, part 2, $(\operatorname{Int} x)(g_u) = ((\operatorname{Int} x)(g))_u$, that is, $xg_ux^{-1} = (xgx^{-1})_u$.
:::

::: answer chk:jdgr-unipotent
1. Use the basis $e_2, e_1$. The matrix with the rows $(1, 0)$ and $(c, 1)$ maps $e_2$ to $e_2$ and $e_1$ to $e_1 + ce_2$. So in the basis $e_2, e_1$ it has the rows $(1, c)$ and $(0, 1)$.
2. Let $\varphi \colon U \to \mathbb{G}_m$ be a homomorphism and $u \in U$. Then $u$ is unipotent, so $\varphi(u) = \varphi(u_u) = \varphi(u)_u$ by @thm:jdgr-jordan, part 2, and $\varphi(u)$ is a unipotent element of $\mathbb{G}_m = \mathrm{GL}_1$. A unipotent $1 \times 1$ matrix is $1$. So $\varphi(u) = 1$.
3. The matrix $u$ with the rows $(0, 1)$ and $(-1, 2)$ has the trace $2$ and the determinant $1$, so it is unipotent. The matrix $u - 1$ has the rows $(-1, 1)$ and $(-1, 1)$, with the kernel spanned by $(1, 1)$. Indeed $u(1, 1) = (1, -1 + 2) = (1, 1)$.
:::

::: answer chk:jdgr-commutative
1. We have $g(3, 6)_s = g(3, 0)$ and $g(3, 6)_u = g(1, 6/3) = g(1, 2)$. Check: $g(3, 0)g(1, 2) = g(3, 3 \cdot 2 + 0 \cdot 1) = g(3, 6)$. We need $3 \neq 0$ in $k$, so that $g(3, 6)$ is invertible.
2. The matrix $g$ has the two eigenvalues $1$ and $2$, and $2 - 1 = 1 \neq 0$, so $g$ is diagonalizable. The matrix $h$ is diagonal. The product $gh$ has the rows $(2, 1)$ and $(0, 2)$. Its only eigenvalue is $2$, and $gh \neq 2 \cdot 1$, so $gh$ is not diagonalizable. If $\pi_s$ were a homomorphism on $B_2$, then $(gh)_s = g_sh_s = gh$, and $gh$ would be semisimple.
3. The group is commutative, since the matrices $m$ commute with each other. Let $g = \operatorname{diag}(t, m)$, and put $s = \operatorname{diag}(t, 1, 1)$ and $v = \operatorname{diag}(1, m)$. Then $g = sv = vs$, the matrix $s$ is diagonal, and $v$ is unipotent. By the uniqueness in @lem:tnag-jordan, $g_s = s$ and $g_u = v$. So $G_s = \{a = 0\}$, the matrices $\operatorname{diag}(t, 1, 1)$, and $G_u = \{t = 1\}$, the matrices $\operatorname{diag}(1, m)$. Here $G \cong \mathbb{G}_m \times \mathbb{G}_a$, as @prop:jdgr-commutative, part 3, says.
:::

::: answer chk:jdgr-characteristic
1. Put $N_0 = u - 1 = 2E_{12}$. Then $N_0^2 = 0$, so $\log u = N_0 = 2E_{12}$. Then $\varphi_u(t) = \exp(2tE_{12}) = 1 + 2tE_{12}$. Check: $\varphi_u(1) = u$.
2. Put $N = E_{12} + E_{23} + E_{34}$. Then $N^2 = E_{13} + E_{24}$, $N^3 = E_{14}$ and $N^4 = 0$. In characteristic $3$, $u^3 = 1 + N^3 = 1 + E_{14} \neq 1$ and $u^9 = 1 + N^9 = 1$, as in the proof of @prop:jdgr-char-p-unipotent. The order divides $9$ and is neither $1$ nor $3$, so it is $9$.
3. The set is the image of $\mathbb{F}_5 \subseteq \mathbb{G}_a$ under the isomorphism $a \mapsto 1 + aE_{12}$ onto $U_2$. The set $\mathbb{F}_5$ is a subgroup of $k$, so the image is a subgroup. It has $5$ points, so it is closed. A finite set with more than one point is not irreducible, so the group is not connected. It is $U_2(\mathbb{F}_5)$ of @prop:jdgr-char-p-unipotent, part 3.
:::

::: answer chk:jdgr-elements
1. Yes to both. Each element of $D_n$ is diagonal, so $(D_n)_s = D_n$. An upper triangular unipotent matrix has its eigenvalues, which are its diagonal entries, equal to $1$. So $(B_n)_u = U_n$, the zero set of the functions $x_{ii} - 1$ in $B_n$. This agrees with @prop:jdgr-closed-sets, part 1.
2. Let $g$ have the rows $(1, 1)$ and $(1, 2)$. Then $\det g = 1$ and $t = \operatorname{tr} g = 3$, so $t^2 - 4 = 5$. If $5 \neq 0$ in $k$, then by @prop:jdgr-sl2-classes, part 1, the class of $g$ is the closed set $\{h \in \mathrm{SL}_2 : \operatorname{tr} h = 3\}$, and $g$ is semisimple. If $\operatorname{char} k = 5$, then $t = 3 = -2$, and $g \neq -1$. By part 3, the class of $g$ is $C(-u)$, which is not closed: its closure contains $-1$. Indeed, in characteristic $5$ the matrix $g + 1$ has the rows $(2, 1)$ and $(1, 3)$, with the determinant $5 = 0$, so $-1$ is the only eigenvalue of $g$ and $g$ is not diagonalizable.
3. The trace of $g$ is $-2$. If $5 \neq 0$ in $k$, then $g \neq -1$, so $C(g) = C(-u)$, and $-1$ lies in its closure by @prop:jdgr-sl2-classes, part 3. If $\operatorname{char} k = 5$, then $g = -1$, and $C(g) = \{-1\}$ is closed. In both cases the semisimple element is $-1 = g_s$.
:::

::: answer chk:jdgr-next
1. The exponential and the logarithm (@eq:jdgr-exp-log), @prop:jdgr-char-zero-unipotent and @ex:jdgr-u3-log need characteristic $0$. @prop:jdgr-char-p-unipotent and @ex:jdgr-order-four need characteristic $p$. The other results, @thm:jdgr-jordan, @prop:jdgr-lie, @thm:jdgr-kolchin, @cor:jdgr-unipotent-nilpotent, @prop:jdgr-commutative, @prop:jdgr-closed-sets and @prop:jdgr-sl2-classes, hold in each characteristic. Some examples exclude a characteristic only to make a matrix invertible.
2. Let $\operatorname{char} k = p > 0$, and let $G = \mathbb{F}_p \subseteq \mathbb{G}_a$, the zero set of $t^p - t$. It is commutative and unipotent, so $G_u = G$, and it has $p$ points, so it is not connected. In characteristic $0$ no example exists, since each unipotent group is connected (@prop:jdgr-char-zero-unipotent, part 3).
3. Let $G = \mathbb{G}_m \times U_3$, as the closed subgroup of the matrices $\operatorname{diag}(t, u)$ in $\mathrm{GL}_4$. It is not unipotent: for $t \neq 1$ the element $\operatorname{diag}(t, 1)$, with $1$ the unit of $U_3$, is semisimple and not $e$. It is not commutative, since $1 + E_{12}$ and $1 + E_{23}$ do not commute in $U_3$. It is nilpotent: $G \supseteq \{1\} \times Z \supseteq \{1\}$, with $Z = \{1 + cE_{13}\}$ the centre of $U_3$, is a central series, since $(G, G) = \{1\} \times (U_3, U_3) \subseteq \{1\} \times Z$ by the proof of @cor:jdgr-unipotent-nilpotent.
:::

## Exercises

::: solution exr:jdgr-triangular
Let $\operatorname{char} k \neq 2$. The matrix $g$ is upper triangular with the diagonal entries $1$ and $-1$, and $1 \neq -1$. So it has two different eigenvalues and is diagonalizable, with the eigenvectors $e_1$ and $(1, -2)$: indeed $g(1, -2) = (1 - 2, 2) = -(1, -2)$. Hence $g_s = g$ and $g_u = 1$. The diagonal part $\operatorname{diag}(1, -1)$ is not $g$, as in @ex:jdgr-borel.

Let $\operatorname{char} k = 2$. Then $-1 = 1$, so $g = 1 + E_{12}$ is unipotent. Hence $g_s = 1$ and $g_u = g$.
:::

::: solution exr:jdgr-trace-test
For $g \in \mathrm{GL}_2$ the characteristic polynomial is $\chi_g = x^2 - (\operatorname{tr} g)x + \det g$. The matrix $g$ is unipotent exactly when $1$ is its only eigenvalue, that is, when $\chi_g = (x - 1)^2 = x^2 - 2x + 1$; then $(g - 1)^2 = 0$ by the theorem of Cayley and Hamilton. This says $\operatorname{tr} g = 2$ and $\det g = 1$.

In $\mathrm{GL}_3$ the characteristic polynomial has a third coefficient, the sum of the three principal $2 \times 2$ minors, and the trace and the determinant do not fix it. Let $\operatorname{char} k \notin \{2, 3\}$ and $g = \operatorname{diag}(-\frac{1}{2}, -\frac{1}{2}, 4)$. Then $\operatorname{tr} g = -1 + 4 = 3$ and $\det g = \frac{1}{4} \cdot 4 = 1$. The matrix $g$ is semisimple, and $g \neq 1$ since $-\frac{1}{2} = 1$ would give $3 = 0$. Only $e$ is both semisimple and unipotent, so $g$ is not unipotent.
:::

::: solution exr:jdgr-finite-order
By @prop:lnag-embedding there is an injective rational representation $r$ of $G$. Then $r(g)^m = 1$, so the minimal polynomial of $r(g)$ divides $f = x^m - 1$. We have $f' = mx^{m-1}$ with $m \neq 0$ in $k$, so the only root of $f'$ is $0$, and $f(0) = -1 \neq 0$. So $f$ and $f'$ have no common root, and $f$ has $m$ different roots. The minimal polynomial of $r(g)$ then has different roots, so $r(g)$ is diagonalizable, and $g$ is semisimple by @thm:jdgr-jordan.

The condition on $m$ is needed. In characteristic $p > 1$ the element $u = 1 + E_{12}$ has the order $p$, and $p = 0$ in $k$. It is unipotent and $u \neq 1$, so it is not semisimple.
:::

::: solution exr:jdgr-unipotent-images
*Closed subgroups.* Let $K \subseteq H$ be a closed subgroup and $i \colon K \to H$ the inclusion. By @thm:jdgr-jordan, part 2, $i(h_u) = i(h)_u$ for $h \in K$. So the parts of $h$ in $K$ and in $H$ are the same, and $h$ is unipotent in $K$ exactly when it is unipotent in $H$.

*Images.* By @prop:lnag-image, $\varphi(U)$ is a closed subgroup of $H$. For $u \in U$ we have $\varphi(u) = \varphi(u_u) = \varphi(u)_u$ by @thm:jdgr-jordan, part 2. So $\varphi(u)$ is unipotent in $H$, and then in $\varphi(U)$.

*Products.* Let $w = (u, u') \in U \times U'$, and let $\mathrm{pr}_1$ and $\mathrm{pr}_2$ be the projections. They are homomorphisms, so $\mathrm{pr}_1(w_s) = (\mathrm{pr}_1 w)_s = u_s = e$, and in the same way $\mathrm{pr}_2(w_s) = u'_s = e$. So $w_s = (e, e)$, and $w$ is unipotent.
:::

::: solution exr:jdgr-dim-zero-unipotent
By @exr:lnag-dim-zero, a group of dimension $0$ is finite, and a connected group of dimension $0$ is trivial. In characteristic $0$ a unipotent group is connected by @prop:jdgr-char-zero-unipotent, part 3, so a unipotent group of dimension $0$ is trivial.

In characteristic $p > 0$ the group $U_2(\mathbb{F}_p) = \{1 + aE_{12} : a \in \mathbb{F}_p\}$ has $p$ elements, and it is unipotent by @prop:jdgr-char-p-unipotent, part 3. It has dimension $0$, since it is finite.
:::

::: solution exr:jdgr-ad-semisimple
The matrix of $\operatorname{Ad}(g)$ in the basis of the $E_{ij}$ has entries that are polynomials in the entries of $g$ and in $1/\det g$, and $\operatorname{Ad}(gh) = \operatorname{Ad}(g)\operatorname{Ad}(h)$. So $\operatorname{Ad} \colon \mathrm{GL}_n \to \mathrm{GL}(\mathfrak{gl}_n)$ is a homomorphism of algebraic groups. By @thm:jdgr-jordan, part 2,

$$\operatorname{Ad}(g)_s = \operatorname{Ad}(g_s), \qquad \operatorname{Ad}(g)_u = \operatorname{Ad}(g_u).$$

We need one fact: a matrix $z$ with $zX = Xz$ for all $X \in \mathfrak{gl}_n$ is a scalar. Indeed, $zE_{ii} = E_{ii}z$ says that the $i$-th row and the $i$-th column of $z$ are $0$ outside the diagonal, and $zE_{ij} = E_{ij}z$ gives $z_{ii} = z_{jj}$.

*Semisimple.* If $g$ is semisimple, then $\operatorname{Ad}(g) = \operatorname{Ad}(g_s) = \operatorname{Ad}(g)_s$ is semisimple. Directly: for $g = xdx^{-1}$ with $d = \operatorname{diag}(d_1, \dots, d_n)$ the matrices $xE_{ij}x^{-1}$ form a basis of eigenvectors, with the eigenvalues $d_id_j^{-1}$. Conversely, let $\operatorname{Ad}(g)$ be semisimple. Then $\operatorname{Ad}(g_u) = \operatorname{Ad}(g)_u = 1$, so $g_u$ commutes with all matrices and is a scalar $c \cdot 1$. It is unipotent, so $c = 1$. Hence $g = g_s$.

*Unipotent.* The operator $\operatorname{Ad}(g)$ is unipotent exactly when $\operatorname{Ad}(g_s) = \operatorname{Ad}(g)_s = 1$, that is, when $g_s = c \cdot 1$ is a scalar. Then $g = cg_u$ with $g_u$ unipotent. Conversely, if $g = cu$ with $u$ unipotent, then $c \cdot 1$ is semisimple and commutes with $u$, so $g_s = c \cdot 1$ by the uniqueness in @lem:tnag-jordan, and $\operatorname{Ad}(g) = \operatorname{Ad}(u)$ is unipotent. So for $n \ge 2$ the operator $\operatorname{Ad}$ sees $g$ only up to a scalar, and its kernel is the group of the scalar matrices.
:::

::: solution exr:jdgr-orthogonal
*The three rules.* Let $g = g_sg_u$ as in @lem:tnag-jordan, with $g_s = xdx^{-1}$ and $d$ diagonal.

- Transpose: $g^{\mathsf T} = g_u^{\mathsf T}g_s^{\mathsf T} = g_s^{\mathsf T}g_u^{\mathsf T}$, since $g_s$ and $g_u$ commute. The matrix $g_s^{\mathsf T} = (x^{\mathsf T})^{-1}dx^{\mathsf T}$ is diagonalizable, and $g_u^{\mathsf T} - 1 = (g_u - 1)^{\mathsf T}$ is nilpotent.
- Inverse: $g^{-1} = g_s^{-1}g_u^{-1}$, and the two factors commute. The matrix $g_s^{-1} = xd^{-1}x^{-1}$ is diagonalizable, and $g_u^{-1} - 1 = -g_u^{-1}(g_u - 1)$ is the product of two commuting matrices, one of them nilpotent, so it is nilpotent.
- Conjugation: $ygy^{-1} = (yg_sy^{-1})(yg_uy^{-1})$, the factors commute, $yg_sy^{-1} = (yx)d(yx)^{-1}$, and $yg_uy^{-1} - 1 = y(g_u - 1)y^{-1}$ is nilpotent.

In each case the uniqueness in @lem:tnag-jordan gives the rule, for the semisimple and for the unipotent part.

*The parts lie in the group.* The condition $g^{\mathsf T}Bg = B$ says $g = B^{-1}(g^{\mathsf T})^{-1}B$. Apply the three rules to the right side:

$$g_s = \big(B^{-1}(g^{\mathsf T})^{-1}B\big)_s = B^{-1}\big((g_s)^{\mathsf T}\big)^{-1}B.$$

So $g_s^{\mathsf T}Bg_s = B$, and in the same way $g_u^{\mathsf T}Bg_u = B$. For a symmetric $B$ this is the orthogonal group, and for $B = J_m$ it is the symplectic group. @thm:jdgr-jordan, part 3, gives the same result for each closed subgroup, with no computation.
:::

::: solution exr:jdgr-noncommutative-semisimple
Let $P = \{x_1 + x_2 + x_3 = 0\}$ with the basis $f_1 = e_1 - e_2$ and $f_2 = e_2 - e_3$. The $3$-cycle $c \colon e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$ maps $f_1$ to $f_2$ and $f_2$ to $e_3 - e_1 = -f_1 - f_2$. The transposition $\tau$ of $e_1$ and $e_2$ maps $f_1$ to $-f_1$ and $f_2$ to $e_1 - e_3 = f_1 + f_2$. So their matrices are

$$c = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}, \qquad \tau = \begin{pmatrix} -1 & 1 \\ 0 & 1 \end{pmatrix}, \qquad c\tau = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}, \qquad \tau c = \begin{pmatrix} 1 & 0 \\ 1 & -1 \end{pmatrix}.$$

So $c\tau \neq \tau c$. The kernel of $S_3 \to \mathrm{GL}_2$ is a normal subgroup, so it is $1$, the group $A_3$ of the $3$-cycles, or $S_3$. It does not contain $c$, so it is $1$, and $G \cong S_3$. The group $G$ is finite, so it is closed.

The elements of $G$ have the orders $1$, $2$ and $3$, and these are not $0$ in $k$. By @exr:jdgr-finite-order all elements of $G$ are semisimple. If $yGy^{-1} \subseteq D_2$ for some $y$, then $G$ would be commutative. So $G$ is not conjugate to a subgroup of $D_2$. @lem:jdgr-common-basis needs operators that commute with each other, and $c$ and $\tau$ do not. So for groups that are not commutative, "all elements are semisimple" does not give a common diagonal form.

The condition on the characteristic is needed. In characteristic $3$ we have $\chi_c = x^2 + x + 1 = (x - 1)^2$, so $c \neq 1$ is unipotent. In characteristic $2$ the matrix $\tau = 1 + E_{12}$ is unipotent.
:::

::: solution exr:jdgr-order-unipotent
Write $u = 1 + N$ with $N$ nilpotent. The Jordan blocks of $u$ and of $N$ have the same sizes. A nilpotent Jordan block of size $l$ has its $(l - 1)$-th power $\neq 0$ and its $l$-th power $0$. Since $N$ is block diagonal with its Jordan blocks, $N^j = 0$ exactly when $j \ge m$.

By the proof of @prop:jdgr-char-p-unipotent, part 1, $u^{p^r} = 1 + N^{p^r}$ for each $r$. This is $1$ for $p^r \ge n$, so the order of $u$ divides a power of $p$, and it is a power $p^r$. Then $u^{p^r} = 1$ exactly when $N^{p^r} = 0$, that is, when $p^r \ge m$. So the order is $p^r$ for the least $r$ with $p^r \ge m$. Since $u \neq 1$, we have $m \ge 2$ and $r \ge 1$.

For example, in characteristic $2$ one block of size $3$ gives the order $4$ (@ex:jdgr-order-four), and in characteristic $3$ one block of size $4$ gives the order $9$ (@chk:jdgr-characteristic). In characteristic $p$ the order is $p$ exactly when all blocks have a size at most $p$.
:::

::: solution exr:jdgr-sl2-cone
A $2 \times 2$ matrix $N$ is nilpotent exactly when $\chi_N = x^2$, that is, when $\operatorname{tr} N = 0$ and $\det N = 0$. A matrix with the trace $0$ has the rows $(a, b)$ and $(c, -a)$, and its determinant is $-a^2 - bc$. So the nilpotent matrices are the matrices of this form with $a^2 + bc = 0$. For such $N$,

$$\det(1 + N) = (1 + a)(1 - a) - bc = 1 - (a^2 + bc) = 1,$$

so $1 + N \in \mathrm{SL}_2$, and $1 + N$ is unipotent. Conversely, for $g \in (\mathrm{SL}_2)_u$ the matrix $g - 1$ is nilpotent. So $N \mapsto 1 + N$ is a bijection onto $(\mathrm{SL}_2)_u$. It and its inverse $g \mapsto g - 1$ are given by polynomials, so it is an isomorphism of varieties, as in @prop:jdgr-closed-sets, part 3.

*The polynomial is irreducible.* A factorization of the homogeneous polynomial $a^2 + bc$ has two linear factors $(\alpha a + \beta b + \gamma c)(\alpha' a + \beta' b + \gamma' c)$. The coefficient of $b^2$ gives $\beta\beta' = 0$. We may take $\beta = 0$; then the coefficient $\beta'\gamma$ of $bc$ is $1$, so $\beta' \neq 0$ and $\gamma \neq 0$, and the coefficient $\gamma\gamma'$ of $c^2$ gives $\gamma' = 0$. The coefficient $\alpha\beta'$ of $ab$ gives $\alpha = 0$, and the coefficient $\alpha'\gamma$ of $ac$ gives $\alpha' = 0$. Then the coefficient $\alpha\alpha'$ of $a^2$ is $0$, not $1$. This argument works in each characteristic.

So the ideal $(a^2 + bc)$ of $k[a, b, c]$ is prime, and by the Nullstellensatz it is the ideal of its zero set $Z$. Hence $Z$ is irreducible, and $k[Z] = k[a, b, c]/(a^2 + bc)$. In its field of fractions $c = -a^2/b$, and $a$ and $b$ are algebraically independent, since no nonzero element of $k[a, b]$ is a multiple of $a^2 + bc$. So $\dim Z = 2$. This agrees with part 3 of @exr:lnag-nilpotent-orbits for $n = 2$: the orbit of $E_{12}$ has the dimension $n^2 - n = 2$.
:::

::: solution exr:jdgr-compute
The package computes with exact elements of $\mathbb{F}_7$. The call `Decompose(F, g)`, with `F = hopf.NewFp(7)`, returns $g_s$ and $g_u$. It first finds the characteristic polynomial $\chi$ with `CharPoly` and its radical $P = \operatorname{rad}\chi$, the product of the different monic irreducible factors, with `Radical`. Then it runs Newton's method $S \mapsto S - P(S)P'(S)^{-1}$ from $S = g$. This gives a polynomial $S$ in $g$ with $P(S) = 0$ and $S - g$ nilpotent. Since $P$ has different roots, $S$ is semisimple, and $S$ commutes with $g$. So $S = g_s$ by the uniqueness in @thm:minp-jordan-chevalley, applied over an algebraic closure of $\mathbb{F}_7$, where the characteristic polynomial splits. The entries of $S$ lie in $\mathbb{F}_7$ also when the eigenvalues are not in $\mathbb{F}_7$. Finally $g_u = g_s^{-1}g$. The test `TestExercise` checks the values below. The test `TestRandom` checks the method on random matrices over $\mathbb{Q}$ and over $\mathbb{F}_p$ for $p = 2, 3, 5, 7$. The tests `TestSymplectic` (for $p = 2, 3, 5, 7$) and `TestOrthogonal` (for $p = 3, 5, 7$) check that the parts of a symplectic or orthogonal matrix are again symplectic or orthogonal.

The functions print a polynomial with the constant term first.

| Matrix | Rows | Characteristic polynomial |
| --- | --- | --- |
| $g$ | $(4, 2, 4, 4)$, $(5, 2, 3, 3)$, $(5, 2, 4, 2)$, $(3, 3, 3, 4)$ | $x^4 + 2x^2 + 1 = (x^2 + 1)^2$ |
| $g_s$ | $(4, 2, 3, 4)$, $(4, 3, 1, 4)$, $(5, 2, 4, 2)$, $(4, 2, 4, 3)$ | $(x^2 + 1)^2$ |
| $g_u$ | $(3, 5, 3, 5)$, $(1, 0, 1, 6)$, $(0, 0, 1, 0)$, $(1, 6, 2, 0)$ | $(x - 1)^4$ |
| $h$ | $(5, 6, 6, 0)$, $(1, 0, 6, 3)$, $(6, 1, 4, 4)$, $(4, 3, 6, 6)$ | $x^4 + 6x^3 + 6x + 1 = (x - 1)^2(x - 2)(x - 4)$ |
| $h_s$ | $(5, 3, 2, 5)$, $(1, 2, 4, 2)$, $(6, 1, 4, 4)$, $(4, 0, 2, 4)$ | $(x - 1)^2(x - 2)(x - 4)$ |
| $h_u$ | $(1, 3, 4, 2)$, $(0, 6, 2, 1)$, $(0, 0, 1, 0)$, $(0, 3, 4, 3)$ | $(x - 1)^4$ |

1. For $g$ the radical is $x^2 + 1$. The squares in $\mathbb{F}_7$ are $0$, $1$, $2$ and $4$, so $-1 = 6$ is not a square, and $x^2 + 1$ is irreducible over $\mathbb{F}_7$. We have $g_s^2 + 1 = 0$. So the eigenvalues of $g_s$ are the roots $\pm i$ of $x^2 + 1$, and they are not in $\mathbb{F}_7$. Hence $g_s$ is not diagonalizable over $\mathbb{F}_7$. Over $\mathbb{F}_{49} = \mathbb{F}_7(i)$ its minimal polynomial $x^2 + 1 = (x - i)(x + i)$ has two different roots, so $g_s$ is diagonalizable there. The matrix $g$ itself is not semisimple: $g^2 + 1$ has the rank $2$.
2. The matrix $g_u - 1$ has the rank $2$ and its square is $0$, so $g_u$ has two Jordan blocks of size $2$. Then $g_u^7 = 1 + (g_u - 1)^7 = 1$, as @prop:jdgr-char-p-unipotent, part 1, predicts for $7 \ge 4$, and by @exr:jdgr-order-unipotent the order is $7$.
3. The matrices $h$, $h_s$ and $h_u$ satisfy $x^{\mathsf T}Jx = J$. The matrix $h_s - 1$ has the rank $2$, and $h_s - 2$ and $h_s - 4$ have the rank $3$, so $h_s$ has the eigenvalues $1, 1, 2, 4$ in $\mathbb{F}_7$ and is diagonalizable over $\mathbb{F}_7$. The eigenvalues $2$ and $4 = 2^{-1}$ form a pair, as they must for a symplectic matrix. The matrix $h_u - 1$ has the rank $1$ and the square $0$. The test builds $h = ydvy^{-1}$ with $d = \operatorname{diag}(2, 1, 4, 1)$, $v = 1 + E_{24}$ and $y$ a product of three symplectic transvections, and it checks $h_s = ydy^{-1}$ and $h_u = yvy^{-1}$.

The semisimple parts of $g$ and $h$ are not their diagonal parts. The method needs no eigenvalues, so it works over the field of the entries, also for $g$, whose eigenvalues lie only in $\mathbb{F}_{49}$.
:::

::: solution exr:jdgr-lean
```lean
import Mathlib

example (f : Module.End ℚ (Fin 3 → ℚ)) :
    ∃ n s : Module.End ℚ (Fin 3 → ℚ),
      IsNilpotent n ∧ s.IsSemisimple ∧ Commute n s ∧ f = n + s := by
  obtain ⟨n, hn, s, hs, hnil, hss, hf⟩ := f.exists_isNilpotent_isSemisimple
  have hsf : Commute s f := (Algebra.commute_of_mem_adjoin_self hs).symm
  exact ⟨n, s, hnil, hss, (Algebra.commute_of_mem_adjoin_singleton_of_commute hn hsf).symm, hf⟩
```

The field $\mathbb{Q}$ is perfect and $\mathbb{Q}^3$ has finite dimension, so `Module.End.exists_isNilpotent_isSemisimple` applies. It gives $n$ and $s$ with `hn : n ∈ Algebra.adjoin ℚ {f}` and `hs : s ∈ Algebra.adjoin ℚ {f}`, so both are polynomials in $f$, as in @thm:minp-jordan-chevalley. An element of the subalgebra generated by $f$ commutes with $f$ (`Algebra.commute_of_mem_adjoin_self`), so $s$ commutes with $f$. An element of the subalgebra generated by $f$ commutes with each element that commutes with $f$ (`Algebra.commute_of_mem_adjoin_singleton_of_commute`), so $n$ commutes with $s$. The proof was checked with Mathlib on our test machine.
:::

::: solution exr:jdgr-burnside-real
1. We have $J^2 = -1$, so $(a + bJ)(c + dJ) = (ac - bd) + (ad + bc)J$, and $A$ is a subalgebra with $1 \in A$. It has dimension $2$, and $\operatorname{End}(\mathbb{R}^2)$ has dimension $4$, so $A \neq \operatorname{End}(\mathbb{R}^2)$. A line $\mathbb{R}v$ stable under $A$ would be stable under $J$, and $v$ would be a real eigenvector of $J$. But $\chi_J = x^2 + 1$ has no real root. So $\mathbb{R}^2$ is a simple $A$-module, and the conclusion of @lem:jdgr-burnside fails. The step that fails is Schur's lemma in the form of @prop:ssm-schur-closed: the map $J$ is $A$-linear, since $A$ is commutative, but it is not a real scalar.
2. The group $\{1 + tE_{12}\}$ fixes $e_1$. Now let $F$ be a field, let $\Gamma \subseteq \mathrm{GL}_n(F)$ be a group of unipotent matrices, and let $K$ be an algebraic closure of $F$. For a field $L \supseteq F$ let $V_L$ be the set of the $v \in L^n$ with $(\gamma - 1)v = 0$ for all $\gamma \in \Gamma$. The rows of all the matrices $\gamma - 1$ span a subspace of $F^n$. Choose finitely many $\gamma_1, \dots, \gamma_r$ whose rows span it, and stack the matrices $\gamma_i - 1$ into one matrix $M$ over $F$. Each row of each $\gamma - 1$ is an $F$-linear combination of the rows of $M$, so $V_L = \{v \in L^n : Mv = 0\}$, and $\dim_L V_L = n - \operatorname{rank} M$. The rank is found by row reduction inside $F$, so it is the same over $F$ and over $K$. Hence $\dim_F V_F = \dim_K V_K$. The group $\Gamma \subseteq \mathrm{GL}_n(K)$ consists of unipotent matrices, so $V_K \neq 0$ by @thm:jdgr-kolchin, part 1. So $V_F \neq 0$, and $\Gamma$ fixes a nonzero vector of $F^n$. The induction in the proof of part 2 then works over $F$, and gives a basis of $F^n$ in which $\Gamma$ is upper triangular with $1$ on the diagonal.
:::

::: solution exr:jdgr-unipotent-variety
1. By the proof of @cor:jdgr-unipotent-nilpotent, the entry $(N^m)_{ij}$ is $0$ unless $j - i \ge m$. The entry $(N^{n-1})_{1n}$ is the sum of the products $N_{1l_1}N_{l_1l_2} \cdots N_{l_{n-2}n}$ with $1 < l_1 < \dots < l_{n-2} < n$, and the only such chain is $l_i = i + 1$. So $N^{n-1} = \big(\prod_i N_{i, i+1}\big)E_{1n} \neq 0$, while $N^n = 0$. So the Jordan form of $N$ has one block of size $n$, and $N = x(u_0 - 1)x^{-1}$ for some $x$. Hence $1 + N \in C(u_0)$. The set $O$ of the $N \in \mathfrak{n}_n$ with $\prod_i N_{i, i+1} \neq 0$ is a nonempty open subset of the irreducible variety $\mathfrak{n}_n \cong k^{n(n-1)/2}$, so it is dense. Hence $1 + O$ is dense in $1 + \mathfrak{n}_n = U_n$, and $U_n \subseteq \overline{C(u_0)}$.
2. Let $Z = \overline{C(u_0)}$. Each conjugation is a homeomorphism of $\mathrm{GL}_n$ that maps $C(u_0)$ onto itself, so it maps $Z$ onto itself. Each unipotent matrix $g$ is conjugate to an element of $U_n$, by @thm:jdgr-kolchin, part 2, for the group of the powers of $g$. So $(\mathrm{GL}_n)_u \subseteq Z$. Conversely, $(\mathrm{GL}_n)_u$ is closed (@prop:jdgr-closed-sets, part 1) and contains $C(u_0)$, so $Z \subseteq (\mathrm{GL}_n)_u$. The class $C(u_0)$ is the image of the irreducible variety $\mathrm{GL}_n$ under the morphism $x \mapsto xu_0x^{-1}$, so it is irreducible, and so is its closure $Z = (\mathrm{GL}_n)_u$.
3. By @prop:jdgr-closed-sets, part 3, the map $N \mapsto 1 + N$ carries the orbit of $u_0 - 1$, one Jordan block of size $n$, onto $C(u_0)$, and it keeps dimensions. By @exr:lnag-nilpotent-orbits, part 3, this orbit has the dimension $n^2 - n$. The class is open and dense in its closure $(\mathrm{GL}_n)_u$ (@prop:lnag-orbit, part 1), so $\dim (\mathrm{GL}_n)_u = n^2 - n$. For $n = 2$ this is the cone of @exr:jdgr-sl2-cone, since a unipotent matrix has the determinant $1$.
:::

::: solution exr:jdgr-gln-classes
1. Write $g = xJx^{-1}$ with $J$ in Jordan form, $J = D + M$, where $D$ is the diagonal part and $M$ has its nonzero entries, all equal to $1$, on the superdiagonal. On each Jordan block $D$ is a scalar, so $D$ and $M$ commute, and $J_s = D$. By the conjugation rule, $g_s = xDx^{-1}$. For $s \neq 0$ let $d(s) = \operatorname{diag}(1, s^{-1}, \dots, s^{1-n})$. Then $(d(s)Jd(s)^{-1})_{ij} = s^{j-i}J_{ij}$, so $d(s)Jd(s)^{-1} = D + sM$. The map $\beta(s) = x(D + sM)x^{-1}$ is a morphism $k \to \mathrm{GL}_n$, since $\det(D + sM) = \det D \neq 0$. For $s \neq 0$ its value is $(xd(s))J(xd(s))^{-1} \in C(g)$. The set $k \setminus \{0\}$ is dense in $k$, so, as in the proof of @prop:jdgr-sl2-classes,
   $$g_s = \beta(0) \in \beta\big(\overline{k \setminus \{0\}}\big) \subseteq \overline{\beta(k \setminus \{0\})} \subseteq \overline{C(g)}.$$
2. Let $m(x) = (x - \lambda_1) \cdots (x - \lambda_r)$ and let $Z$ be the set of the $y \in \mathrm{GL}_n$ with $\chi_y = \chi_g$ and $m(y) = 0$. The coefficients of $\chi_y$ and the entries of $m(y)$ are polynomials in the entries of $y$, so $Z$ is closed. Each conjugate of $g$ lies in $Z$. Conversely, let $y \in Z$. The polynomial $m$ has different roots and $m(y) = 0$, so $y$ is diagonalizable, with eigenvalues among the $\lambda_i$. The multiplicity of $\lambda_i$ is its multiplicity in $\chi_y = \chi_g$. So $y$ and $g$ are conjugate to the same diagonal matrix, and $y \in C(g)$. Hence $C(g) = Z$ is closed.
3. If $g$ is semisimple, then $C(g)$ is closed by part 2. If $C(g)$ is closed, then $g_s \in C(g)$ by part 1, so $g = yg_sy^{-1}$ for some $y$, and $g$ is semisimple as a conjugate of a semisimple matrix. For $g = u$ unipotent this gives again that $\{1\}$ is the only closed unipotent class, as in @exr:lnag-nilpotent-orbits.
:::

::: solution exr:jdgr-log-unipotent
1. The set $\mathcal{N} = \{N : N^n = 0\}$ is closed in $\mathfrak{gl}_n$, and $(\mathrm{GL}_n)_u = \{g : (g - 1)^n = 0\}$ is closed in $\mathrm{GL}_n$. On these sets $\exp N = \sum_{m < n} N^m/m!$ and $\log g = \sum_{0 < m < n} (-1)^{m+1}(g - 1)^m/m$ are given by polynomials, so they are morphisms. They are inverse to each other by @eq:jdgr-exp-log and the substitution rule of Section 3.6.
2. Let $u \in U$ and $N = \log u$. By @prop:jdgr-char-zero-unipotent, part 1, and its proof, $\exp(tN) \in U$ for all $t \in k$. Let $f \in J_U$. The function $f$ is a polynomial in the entries and in $1/\det$, and $\det \exp(tN) = 1$. So $F(t) = f(\exp(tN))$ is a polynomial in $t$, with the value $0$ at each $t \in k$. Since $k$ is infinite, $F = 0$ in $k[t]$. Apply the ring homomorphism $k[t] \to k[\varepsilon]$ with $t \mapsto \varepsilon$ and $\varepsilon^2 = 0$. It maps $\exp(tN)$ to $1 + \varepsilon N$, and $f$ commutes with it, so $f(1 + \varepsilon N) = 0$. This holds for all $f \in J_U$, so $N \in \mathfrak{u}$ by @thm:lnag-lie-algebra, part 1.
3. By step 2, $\log(U) \subseteq \mathfrak{u}$. By step 1, $\log$ is an isomorphism of $(\mathrm{GL}_n)_u$ onto the closed set $\mathcal{N}$, and $U$ is closed in $(\mathrm{GL}_n)_u$, so $\log(U)$ is closed in $\mathfrak{gl}_n$, and it is isomorphic to $U$. By @prop:jdgr-char-zero-unipotent, part 3, the group $U$ is connected, so it is irreducible (@thm:lnag-identity-component). So $\log(U)$ is a closed irreducible subset of the linear space $\mathfrak{u}$, and $\dim \log(U) = \dim U = \dim \mathfrak{u}$ by @thm:lnag-lie-algebra, part 2. A closed irreducible subset of an irreducible variety of the same dimension is the whole variety. So $\log(U) = \mathfrak{u}$. Then $\exp$ maps $\mathfrak{u}$ onto $U$, and the restrictions of $\exp$ and $\log$ are inverse morphisms between the closed sets $\mathfrak{u}$ and $U$.

For example, for $U = U_3$ we get $\mathfrak{u} = \mathfrak{n}_3$, the strictly upper triangular matrices, and @ex:jdgr-u3-log computes $\log$ on it. Milne proves this result, and the fact that $\exp$ is an isomorphism of groups when $U$ is commutative [@milne2015a, Proposition 15.31]. In characteristic $p$ the series do not exist, and the result fails: the group $U_2(\mathbb{F}_p)$ of @prop:jdgr-char-p-unipotent, part 3, has $p$ points, but its Lie algebra has the dimension $0$ by @thm:lnag-lie-algebra, part 2.
:::
