---
title: Solutions
---

## Check yourself

::: answer chk:lalg-opening
1. $\mathbf{e}_2 \times \mathbf{e}_3 = \mathbf{e}_1$ and $\mathbf{e}_2 \times \mathbf{e}_1 = -\mathbf{e}_3$, so the first product is $-\mathbf{e}_3$. The second is $\mathbf{0} \times \mathbf{e}_3 = \mathbf{0}$. So the cross product is not associative.
2. $hf = -f$ and $fh = f$, so $[h, f] = -2f$.
3. No. The product $XY + YX$ is commutative, not anticommutative. For $X = Y = I$ it gives $2I$, while anticommutativity would need $XX + XX = 0$. Only in characteristic $2$ do the two words agree.
:::

::: answer chk:lalg-definition
1. Anticommutativity with $y = x$ gives $[x, x] = -[x, x]$, so $2[x, x] = 0$. Since $2 \ne 0$ in $k$, $[x, x] = 0$.
2. By @prop:lalg-jacobi-basis, the triples $i < j < k$ from $\{1, 2, 3, 4\}$, so $\binom{4}{3} = 4$ triples.
3. $[2x + y, x - y] = -2[x, y] + [y, x] = -2y - y = -3y$.
:::

::: answer chk:lalg-classical
1. The six matrices $M_{ab} = E_{ba} - E_{ab}$ with $1 \le a < b \le 4$. A skew-symmetric matrix is fixed by its entries above the diagonal, so they form a basis, and $6 = 4 \cdot 3/2$.
2. $[E_{13}, E_{32}] = E_{12} - \delta_{21} E_{33} = E_{12}$, and $[E_{13}, E_{31}] = E_{11} - E_{33}$.
3. $\hat{\mathbf{v}}$ has the rows $(0, -3, 2)$, $(3, 0, -1)$ and $(-2, 1, 0)$. Then $\hat{\mathbf{v}} \mathbf{v} = (-6 + 6, 3 - 3, -2 + 2) = \mathbf{0}$, as it must be, since $\mathbf{v} \times \mathbf{v} = \mathbf{0}$.
:::

::: answer chk:lalg-ideals
1. No. $[E_{11}, E_{12} - E_{21}] = E_{12} + E_{21}$, which is symmetric and nonzero, so it is not in $\mathfrak{so}_2$.
2. If $z = ax + by$ and $[x, z] = 0$, then $by = 0$, so $b = 0$ and $z = ax$. Then $[z, y] = ay$, so $z$ is central only for $a = 0$. Hence $Z(L) = 0$.
3. Yes. It contains $n$, and every subspace that contains $n$ is an ideal, since every bracket of $\mathfrak{b}_2$ lies in $kn$.
:::

::: answer chk:lalg-homomorphisms
1. No. The determinant is not linear, since $\det(2I) = 4 \ne 2 \det I$.
2. The map is linear and keeps brackets, since brackets in $\mathfrak{b}_2$ have zero diagonal and $k \times k$ is abelian. Its kernel is the line $kn = \mathfrak{n}_2$.
3. $[L_3, L_2] = -[L_2, L_3] = -L_1$.
:::

::: answer chk:lalg-derivations
1. Let $z \in Z(L)$ and $x \in L$. Then $[x, Dz] = D[x, z] - [Dx, z] = 0 - 0 = 0$, so $Dz \in Z(L)$.
2. $D[x, y] = [Dx, y] + [x, Dy]$ is a sum of brackets, so it lies in $[L, L]$. Since $[L, L]$ is spanned by brackets and $D$ is linear, $D[L, L] \subseteq [L, L]$.
3. Every bracket is $0$, so every linear map is a derivation, and $\operatorname{Der} L = \mathfrak{gl}(L)$ has dimension $n^2$. Every $\operatorname{ad} x$ is $0$, so the only inner derivation is $0$.
:::

::: answer chk:lalg-representations
1. $\operatorname{ad} x$ sends $x \mapsto 0$ and $y \mapsto y$, so its matrix has the rows $(0, 0)$ and $(0, 1)$. $\operatorname{ad} y$ sends $x \mapsto -y$ and $y \mapsto 0$, so its matrix has the rows $(0, 0)$ and $(-1, 0)$.
2. No. Every element acts by $0$, so every line is a submodule.
3. The map is not linear in $x$, since $2x$ acts by $4$ times the action of $x$. The bracket rule fails as well. Let $\mathfrak{sl}_2$ act on $V = W = k^2$ outside characteristic $2$. On $\mathbf{e}_2 \otimes \mathbf{e}_2$, applying $f$ and then $e$ gives $\mathbf{0}$, and applying $e$ and then $f$ gives $\mathbf{e}_2 \otimes \mathbf{e}_2$. So the difference is $-\mathbf{e}_2 \otimes \mathbf{e}_2$, while $h = [e, f]$ gives $(-\mathbf{e}_2) \otimes (-\mathbf{e}_2) = \mathbf{e}_2 \otimes \mathbf{e}_2$.
:::

::: answer chk:lalg-matrix-groups
1. $e^{tL_3}$ has the rows $(\cos t, -\sin t, 0)$, $(\sin t, \cos t, 0)$ and $(0, 0, 1)$, the rotation through $t$ about the $z$ axis. Its columns are orthonormal, and its determinant is $\cos^2 t + \sin^2 t = 1$.
2. $\det e^{X} = e^{\operatorname{tr} X} \ne 0$, since the exponential function has no zeros.
3. $t^2 [e, f] = t^2 h$.
:::

## Exercises

::: solution exr:lalg-cross-basis
For $(\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ the three terms are $\mathbf{e}_1 \times (\mathbf{e}_2 \times \mathbf{e}_3) = \mathbf{e}_1 \times \mathbf{e}_1 = \mathbf{0}$, $\mathbf{e}_2 \times (\mathbf{e}_3 \times \mathbf{e}_1) = \mathbf{e}_2 \times \mathbf{e}_2 = \mathbf{0}$ and $\mathbf{e}_3 \times (\mathbf{e}_1 \times \mathbf{e}_2) = \mathbf{e}_3 \times \mathbf{e}_3 = \mathbf{0}$. The sum is $\mathbf{0}$.

For $(\mathbf{e}_1, \mathbf{e}_1, \mathbf{e}_2)$ the terms are $\mathbf{e}_1 \times \mathbf{e}_3 = -\mathbf{e}_2$, $\mathbf{e}_1 \times (\mathbf{e}_2 \times \mathbf{e}_1) = \mathbf{e}_1 \times (-\mathbf{e}_3) = \mathbf{e}_2$ and $\mathbf{e}_2 \times \mathbf{0} = \mathbf{0}$. The sum is $\mathbf{0}$ again.

The cross product is bilinear with $\mathbf{u} \times \mathbf{u} = \mathbf{0}$ (@prop:cross-rules). So @prop:lalg-jacobi-basis applies with $n = 3$. The only triple $i < j < k$ is $(1, 2, 3)$, and the first test covers it.
:::

::: solution exr:lalg-b2-table
1. By @eq:lalg-matrix-units, $[a, n] = n$, $[a, d] = 0$ and $[n, d] = E_{12} E_{22} - E_{22} E_{12} = n$. With $[u, u] = 0$ and anticommutativity, the table is: $[a, a] = 0$, $[a, n] = n$, $[a, d] = 0$; $[n, a] = -n$, $[n, n] = 0$, $[n, d] = n$; $[d, a] = 0$, $[d, n] = -n$, $[d, d] = 0$.
2. $c_{12}^{2} = 1$, $c_{21}^{2} = -1$, $c_{23}^{2} = 1$ and $c_{32}^{2} = -1$. All other constants are $0$.
3. Every bracket is a multiple of $n$, and $[a, n] = n$, so $[\mathfrak{b}_2, \mathfrak{b}_2] = kn = \mathfrak{n}_2$. For $u = \alpha a + \beta n + \gamma d$, $[a, u] = \beta n$ and $[n, u] = (\gamma - \alpha) n$. So $u$ is central exactly when $\beta = 0$ and $\alpha = \gamma$, and $Z(\mathfrak{b}_2) = kI$.
:::

::: solution exr:lalg-dimensions
By $n(n - 1)/2$: $\dim \mathfrak{so}_2 = 1$, $\dim \mathfrak{so}_3 = 3$ and $\dim \mathfrak{so}_4 = 6$. By $n(2n + 1)$: $\dim \mathfrak{sp}_4 = 10$, $\dim \mathfrak{sp}_6 = 21$ and $\dim \mathfrak{sp}_8 = 36$. Next, $\dim \mathfrak{so}_5 = 5 \cdot 4/2 = 10 = \dim \mathfrak{sp}_4$, and $\dim \mathfrak{so}_6 = 6 \cdot 5/2 = 15 = 4^2 - 1 = \dim \mathfrak{sl}_4$. The counts for $\mathfrak{so}$ assume that the characteristic is not $2$.
:::

::: solution exr:lalg-dual-module
1. Let $\mathbf{e}_1, \dots, \mathbf{e}_n$ be the standard basis, so $\varphi_j(\mathbf{e}_i) = \delta_{ij}$. Then $(x\varphi_j)(\mathbf{e}_i) = -\varphi_j(x\mathbf{e}_i) = -x_{ji}$. So $x\varphi_j = \sum_i (-x_{ji}) \varphi_i$, and the entry $(i, j)$ of the matrix is $-x_{ji}$. This is the matrix $-x^{\mathsf T}$.
2. The map is linear. Also $[-x^{\mathsf T}, -y^{\mathsf T}] = x^{\mathsf T} y^{\mathsf T} - y^{\mathsf T} x^{\mathsf T} = (yx - xy)^{\mathsf T} = -[x, y]^{\mathsf T}$, which is the image of $[x, y]$. The same computation gives $[x^{\mathsf T}, y^{\mathsf T}] = -[x, y]^{\mathsf T}$. For $x = e$ and $y = f$, $[e, f]^{\mathsf T} = h$ while $[e^{\mathsf T}, f^{\mathsf T}] = [f, e] = -h$. These differ when the characteristic is not $2$, so $x \mapsto x^{\mathsf T}$ is not a homomorphism.
:::

::: solution exr:lalg-dim-two
1. Let $u, v$ be a basis. Every bracket is a multiple of $[u, v]$, as in the proof of @prop:lalg-dim-two, and $[u, v] \ne 0$ since $L$ is not abelian. So $[L, L] = k[u, v]$, a line. Let $y = [u, v]$.
2. Since $[x, y] \in [L, L] = ky$, we have $[x, y] = cy$. If $c = 0$, then $[x, y] = 0$, and every bracket, a multiple of $[x, y]$, is $0$. This contradicts the hypothesis, so $c \ne 0$.
3. Put $x' = c^{-1} x$. Then $x', y$ is a basis and $[x', y] = y$.
4. An isomorphism $\phi$ has $\phi[x, y] = [\phi x, \phi y]$, so it maps $[L, L]$ onto $[L', L']$. The abelian algebra has $[L, L] = 0$, and the other has $[L, L]$ of dimension $1$.
:::

::: solution exr:lalg-so3-cross
For every $\mathbf{u}$,
$$ [\hat{\mathbf{v}}, \hat{\mathbf{w}}] \mathbf{u} = \mathbf{v} \times (\mathbf{w} \times \mathbf{u}) - \mathbf{w} \times (\mathbf{v} \times \mathbf{u}) = \mathbf{v} \times (\mathbf{w} \times \mathbf{u}) + \mathbf{w} \times (\mathbf{u} \times \mathbf{v}) . $$
By @eq:lalg-cross-jacobi with the letters $\mathbf{v}$, $\mathbf{w}$, $\mathbf{u}$, the right side is $-\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) = (\mathbf{v} \times \mathbf{w}) \times \mathbf{u}$. This is $\widehat{\mathbf{v} \times \mathbf{w}}\, \mathbf{u}$. Two matrices that agree on every vector are equal.
:::

::: solution exr:lalg-derived-gl
1. Always $[\mathfrak{sl}_n, \mathfrak{sl}_n] \subseteq \mathfrak{sl}_n$. Let $i \ne l$. For $n \ge 3$ choose $j$ different from $i$ and $l$. Then $E_{ij}$ and $E_{jl}$ have trace $0$, and $[E_{ij}, E_{jl}] = E_{il} - \delta_{li} E_{jj} = E_{il}$. Also $[E_{ij}, E_{ji}] = E_{ii} - E_{jj}$. These matrices span $\mathfrak{sl}_n$, by the count in the proof of @prop:lalg-derived-gl.
2. By @eq:lalg-sl2-table the brackets of basis vectors are multiples of $2e$, $-2f$ and $h$. If $2 \ne 0$, then $e$, $f$, $h$ lie in $[\mathfrak{sl}_2, \mathfrak{sl}_2]$. If $2 = 0$, every bracket is a multiple of $h$, and $[e, f] = h \ne 0$, so the derived algebra is $kh$.
3. Let $n \ge 2$. The proof of the center in @prop:lalg-derived-gl uses only the units $E_{ij}$ with $i \ne j$, which lie in $\mathfrak{sl}_n$. So an element of $\mathfrak{sl}_n$ that commutes with $\mathfrak{sl}_n$ is a scalar matrix $cI$ with $\operatorname{tr}(cI) = nc = 0$. If the characteristic does not divide $n$, this forces $c = 0$. If it divides $n$, every $cI$ has trace $0$ and is central, so $Z(\mathfrak{sl}_n) = kI$.
:::

::: solution exr:lalg-heisenberg-center
1. For $u = \alpha x + \beta y + \gamma z$, $[x, u] = \beta z$ and $[y, u] = -\alpha z$. So $u$ is central exactly when $\alpha = \beta = 0$, and $Z(L) = kz$. Every bracket is a multiple of $z$, and $[x, y] = z$, so $[L, L] = kz$.
2. In $L$, $[L, L] \subseteq Z(L)$. In $\mathfrak{b}_2$, $[\mathfrak{b}_2, \mathfrak{b}_2] = kn$ and $Z(\mathfrak{b}_2) = kI$ by @exr:lalg-b2-table, and $n \notin kI$. An isomorphism $\phi$ maps the derived algebra onto the derived algebra. It also maps the center onto the center, since $[\phi u, \phi w] = \phi[u, w]$ and $\phi$ is onto. So it keeps the property $[L, L] \subseteq Z(L)$, and $L \not\cong \mathfrak{b}_2$.
:::

::: solution exr:lalg-der-two
Let $D$ be linear with $Dx = ax + by$ and $Dy = cx + dy$. The rule for the pairs $(x, x)$ and $(y, y)$ holds since both sides are $0$, and the pair $(y, x)$ follows from $(x, y)$ by anticommutativity. For $(x, y)$, $D[x, y] = Dy = cx + dy$, and
$$ [Dx, y] + [x, Dy] = a[x, y] + d[x, y] = (a + d) y . $$
So $c = 0$ and $a = 0$. The derivations are the maps $Dx = by$, $Dy = dy$ with $b$ and $d$ free, a space of dimension $2$.

Now $\operatorname{ad} x$ sends $x \mapsto 0$ and $y \mapsto y$, which is $b = 0$, $d = 1$. And $\operatorname{ad} y$ sends $x \mapsto -y$ and $y \mapsto 0$, which is $b = -1$, $d = 0$. So the derivation with parameters $b, d$ is $d \operatorname{ad} x - b \operatorname{ad} y$, and every derivation is inner.
:::

::: solution exr:lalg-gl-split
1. Write $\pi(x) = x - \tfrac{1}{n}(\operatorname{tr} x) I$, which has trace $0$. The map $\Phi(x) = (\pi(x), \operatorname{tr} x)$ is linear, and $(y, c) \mapsto y + \tfrac{c}{n} I$ is an inverse. Since $I$ is central, $[\pi(x), \pi(x')] = [x, x']$. Since $[x, x']$ has trace $0$, $\pi[x, x'] = [x, x']$ and $\operatorname{tr}[x, x'] = 0$. So $\Phi[x, x'] = ([x, x'], 0) = ([\pi x, \pi x'], [\operatorname{tr} x, \operatorname{tr} x'])$, the bracket in $\mathfrak{sl}_n \times k$.
2. By @prop:lalg-derived-gl, which holds over every field, $[\mathfrak{gl}_2, \mathfrak{gl}_2] = \mathfrak{sl}_2$ has dimension $3$. In $\mathfrak{sl}_2 \times k$ the bracket is $([y, y'], 0)$, so the derived algebra is $[\mathfrak{sl}_2, \mathfrak{sl}_2] \times 0 = kh \times 0$ by @exr:lalg-derived-gl. It has dimension $1$. An isomorphism keeps the dimension of the derived algebra, so the algebras are not isomorphic. The map of part 1 is not defined here, since $n = 2 = 0$ in $k$.
:::

::: solution exr:lalg-sl2-simple
1. By @eq:lalg-sl2-table, $[h, e] = 2e$, $[h, h] = 0$ and $[h, f] = -2f$. The values $2$, $0$, $-2$ are different when $2 \ne 0$, since $2 - (-2) = 4$.
2. $[h, x] = 2ae - 2cf$ and $[h, [h, x]] = 4ae + 4cf$. Both lie in $I$. Then $[h, [h, x]] + 2[h, x] = 8ae$ and $[h, [h, x]] - 2[h, x] = 8cf$ lie in $I$. Since $8 \ne 0$, $ae \in I$ and $cf \in I$, and so $bh = x - ae - cf \in I$.
3. If $x \ne 0$, one of $a$, $b$, $c$ is not $0$, so one of $e$, $h$, $f$ lies in $I$. If $e \in I$, then $h = [e, f] \in I$ and $f = -\tfrac12 [h, f] \in I$. If $f \in I$, then $h = [e, f] \in I$ and $e = \tfrac12 [h, e] \in I$. If $h \in I$, then $e = \tfrac12 [h, e]$ and $f = -\tfrac12 [h, f]$ lie in $I$. In each case $I = \mathfrak{sl}_2$. Since $\mathfrak{sl}_2$ is not abelian, it is simple.
4. In characteristic $2$, $[e, f] = h$, $[e, h] = -[h, e] = -2e = 0$ and $[f, h] = 2f = 0$. These are the brackets $[x, y] = z$, $[x, z] = 0$, $[y, z] = 0$ of @def:lalg-heisenberg.
:::

::: solution exr:lalg-so4
1. The map $(a, b, M) \mapsto aM - Mb$ is linear in $(a, b)$ and in $M$. For $(a, b)$ and $(a', b')$,
$$ \rho(a, b)\rho(a', b')M - \rho(a', b')\rho(a, b)M = (aa' - a'a)M - M(bb' - b'b) , $$
since the terms $aMb'$ and $a'Mb$ cancel. This is $\rho([a, a'], [b, b'])M$, and $([a, a'], [b, b'])$ is the bracket in $\mathfrak{sl}_2 \times \mathfrak{sl}_2$.
2. $\beta$ is bilinear, and symmetric since $\operatorname{tr}(MN) = \operatorname{tr}(NM)$. If $M$ has the eigenvalues $\lambda$ and $\mu$, then $\beta(M, M) = (\lambda + \mu)^2 - \lambda^2 - \mu^2 = 2\lambda\mu = 2 \det M$. In the basis $E_{11}, E_{12}, E_{21}, E_{22}$, the only nonzero values on basis pairs are $\beta(E_{11}, E_{22}) = \beta(E_{22}, E_{11}) = 1$ and $\beta(E_{12}, E_{21}) = \beta(E_{21}, E_{12}) = -1$. This matrix has determinant $1$, so $\beta$ is nondegenerate.
3. $\operatorname{tr}(M \operatorname{adj} N) = \operatorname{tr} M \operatorname{tr} N - \operatorname{tr}(MN) = \beta(M, N)$. So
$$ \beta(aM - Mb, M) = \operatorname{tr}(aM \operatorname{adj} M) - \operatorname{tr}(b (\operatorname{adj} M) M) = (\det M)(\operatorname{tr} a - \operatorname{tr} b) = 0 . $$
4. Put $x = \rho(a, b)$, and expand $\beta(x(M + N), M + N) = 0$ with part 3. The terms with only $M$ or only $N$ vanish, so $\beta(xM, N) + \beta(xN, M) = 0$. By symmetry this is the condition of @def:lalg-classical, so $x \in \mathfrak{so}(W, \beta)$. If $\rho(a, b) = 0$, then $M = I$ gives $a = b$, and then $aM = Ma$ for all $M$. By @prop:lalg-derived-gl, $a$ is a scalar matrix, and $\operatorname{tr} a = 0$ gives $a = 0$. So $\rho$ is injective. Both algebras have dimension $6$, by @prop:lalg-classical-dimensions, so $\rho$ is an isomorphism. Over $\mathbb{C}$ the algebra of a nondegenerate symmetric form on a space of dimension $4$ is a copy of $\mathfrak{so}_4$, by the remark on congruent matrices in Section 1.3.
:::

::: solution exr:lalg-heisenberg-der
Write $Dx = a_1 x + a_2 y + a_3 z$, $Dy = b_1 x + b_2 y + b_3 z$ and $Dz = c_1 x + c_2 y + c_3 z$. For the pair $(x, y)$, $Dz = [Dx, y] + [x, Dy] = a_1 z + b_2 z$, since $z$ is central. So $Dz = (a_1 + b_2) z$. For the pairs $(x, z)$ and $(y, z)$ both sides are $0$, since $[x, z] = [y, z] = 0$ and $Dz \in kz$. So the derivations are the maps with $a_1, a_2, a_3, b_1, b_2, b_3$ free and $Dz = (a_1 + b_2) z$. This is a space of dimension $6$, which matches the output of @alg:lalg-derivations.

For $u = \alpha x + \beta y + \gamma z$, $\operatorname{ad} u$ sends $x \mapsto -\beta z$, $y \mapsto \alpha z$ and $z \mapsto 0$. So the inner derivations are the maps with $a_1 = a_2 = b_1 = b_2 = 0$, a space of dimension $2$.

Every derivation maps $kz$ into itself, so it induces a linear map $\bar D$ of $L/kz$, with $\bar D \bar x = a_1 \bar x + a_2 \bar y$ and $\bar D \bar y = b_1 \bar x + b_2 \bar y$. The four entries $a_1, a_2, b_1, b_2$ are free, so every matrix in $\mathfrak{gl}_2$ occurs. The kernel is the set of derivations with $a_1 = a_2 = b_1 = b_2 = 0$, which is the space of inner derivations.
:::

::: solution exr:lalg-so3-sl2r
1. For $y \in L$, $\operatorname{ad} \phi(x)(\phi y) = [\phi x, \phi y] = \phi[x, y]$. So $\operatorname{ad} \phi(x) = \phi \circ \operatorname{ad} x \circ \phi^{-1}$. Similar maps have the same characteristic polynomial and the same eigenvalues.
2. $[h, e] = 2e$ with $e \ne 0$.
3. By @prop:lalg-so3-cross and part 1, it is enough to work in $\mathbb{R}^3$ with the cross product, where $\operatorname{ad} \mathbf{v}$ is $\mathbf{w} \mapsto \mathbf{v} \times \mathbf{w}$. Suppose $\mathbf{v} \times \mathbf{w} = \lambda \mathbf{w}$ with $\lambda$ real and $\mathbf{w} \ne \mathbf{0}$. Take the dot product with $\mathbf{w}$: $\lambda\, \mathbf{w} \cdot \mathbf{w} = (\mathbf{v} \times \mathbf{w}) \cdot \mathbf{w} = 0$. Since $\mathbf{w} \cdot \mathbf{w} > 0$, $\lambda = 0$.

An isomorphism $\phi : \mathfrak{sl}_2(\mathbb{R}) \to \mathfrak{so}_3$ would give an element $\phi(h)$ whose $\operatorname{ad}$ has the real eigenvalue $2$, by parts 1 and 2. Part 3 rules this out.
:::

::: solution exr:lalg-dim-three
First the list has no repeats. The derived algebras have dimensions $0$ for item 1, $1$ for items 2 and 3, $2$ for items 4 and 5, and $3$ for item 6. In item 2 the derived algebra $kz$ is central, while in item 3 it is $ky$ with $[x, y] = y \ne 0$. Items 4 and 5 are compared at the end of the case $\dim L' = 2$. Each item is a Lie algebra by @prop:lalg-jacobi-basis, with one test on $x, y, z$. For item 4 this test is $[x, 0] + [y, -y - z] + [z, y] = 0$, and item 5 is the same with $az$ in place of $y + z$.

Case $\dim L' = 0$. Then $L$ is abelian.

Case $\dim L' = 1$, with $L' = \mathbb{C} w$. Every bracket is a multiple of $w$. Suppose first that $w$ is central. Choose $u, v$ with $[u, v] = w$. If $w = \alpha u + \beta v$, then $0 = [u, w] = \beta w$ and $0 = [v, w] = -\alpha w$, so $w = 0$, which is false. So $u, v, w$ is a basis with the brackets of the Heisenberg algebra. Suppose next that $w$ is not central, and choose $x$ with $[x, w] \ne 0$. Then $[x, w] = cw$ with $c \ne 0$, and after scaling $x$, $[x, w] = w$. The map $\operatorname{ad} x$ has image $\mathbb{C} w$, so its kernel is a plane through $x$. Choose $z_0$ in it with $x, z_0$ independent, and write $[w, z_0] = \gamma w$. Then $z = z_0 + \gamma x$ has $[x, z] = 0$ and $[w, z] = \gamma w - \gamma w = 0$. The vectors $x, w, z$ form a basis, since $w$ is not in the kernel of $\operatorname{ad} x$. So $z$ is central, and $x, w, z$ has the brackets of $L_2 \times \mathbb{C}$.

Case $\dim L' = 2$. First, $L'$ is abelian. Each element of $L'$ is a sum of brackets, and $\operatorname{tr} \operatorname{ad}[u, v] = \operatorname{tr}[\operatorname{ad} u, \operatorname{ad} v] = 0$, so $\operatorname{ad} u$ has trace $0$ for $u \in L'$. If $L'$ were not abelian, by @prop:lalg-dim-two it would have a basis $y, z$ with $[y, z] = z$. The map $\operatorname{ad} y$ sends $L$ into $L'$, so its trace is the trace of its restriction to $L'$, which sends $y \mapsto 0$ and $z \mapsto z$. That trace is $1 \ne 0$, a contradiction.

Now choose $x \notin L'$, so $L = \mathbb{C} x \oplus L'$. Since $L'$ is abelian, $L' = [L, L] = [x, L']$. So the restriction $A$ of $\operatorname{ad} x$ to $L'$ maps $L'$ onto $L'$ and is invertible. If $A$ is not diagonalizable, it has a Jordan basis $y, z$ with $Ay = \lambda y$ and $Az = y + \lambda z$, where $\lambda \ne 0$. Replace $x$ by $\lambda^{-1} x$ and $y$ by $\lambda^{-1} y$. This gives item 4. If $A$ is diagonalizable with the eigenvalues $\lambda$ and $\mu$, both nonzero, replace $x$ by $\lambda^{-1} x$. This gives item 5 with $a = \mu/\lambda$. Swapping the roles of $\lambda$ and $\mu$ gives $1/a$.

To compare, let $\phi : L \to M$ be an isomorphism of two such algebras. It maps $L'$ onto $M'$, and $\phi(x) = cx_M + m$ with $c \ne 0$ and $m \in M'$. Since $M'$ is abelian, $\operatorname{ad} \phi(x)$ restricted to $M'$ is $c$ times the restriction of $\operatorname{ad} x_M$. So $A_L$ is similar to $c A_M$. A Jordan block is not similar to a diagonal matrix, so item 4 differs from every $L_a$. And $\operatorname{diag}(1, a)$ is similar to $c \operatorname{diag}(1, b)$ exactly when $\{1, a\} = \{c, cb\}$, that is, when $b = a$ or $b = 1/a$.

Case $\dim L' = 3$, so $L' = L$. If $z \ne 0$ were central, $L/\mathbb{C} z$ would be a Lie algebra of dimension $2$ equal to its own derived algebra. This is impossible, since in dimension $2$ every bracket is a multiple of one bracket. So $Z(L) = 0$, and every $\operatorname{ad} x$ with $x \ne 0$ is nonzero. Every $\operatorname{ad} x$ has trace $0$, as in the previous case, and $\operatorname{ad} x(x) = 0$. So its eigenvalues are $0$, $\lambda$, $-\lambda$ for some $\lambda \in \mathbb{C}$.

Suppose some $x$ has $\lambda \ne 0$. After scaling, $\lambda = 2$. Let $y$ and $z$ be eigenvectors for $2$ and $-2$. Then $x, y, z$ is a basis, and the kernel of $\operatorname{ad} x$ is $\mathbb{C} x$. By @eq:lalg-jacobi-leibniz, $[x, [y, z]] = [2y, z] + [y, -2z] = 0$, so $[y, z] = cx$. If $c = 0$, then $L' = \mathbb{C} y + \mathbb{C} z$, which is false. Put $e = c^{-1} y$, $h = x$ and $f = z$. Then $[h, e] = 2e$, $[h, f] = -2f$ and $[e, f] = h$, so $L \cong \mathfrak{sl}_2$.

Suppose instead that $\lambda = 0$ for every $x$. Then every $\operatorname{ad} x$ is nilpotent. Take $x \ne 0$. If $\operatorname{ad} x$ has rank $2$, its kernel is $\mathbb{C} x$, and it is one Jordan block of size $3$. Then the image of $(\operatorname{ad} x)^2$ is its kernel $\mathbb{C} x$. So some $v$ has $[x, [x, v]] = x$. Put $w = [x, v]$: then $[w, x] = -x$, and $\operatorname{ad} w$ has the eigenvalue $-1$, a contradiction. If $\operatorname{ad} x$ has rank $1$, its image is a line $\mathbb{C} u$ with $u = [x, v]$. If $u = dx$, then $\operatorname{ad} v$ has the eigenvalue $-d \ne 0$ on $x$, a contradiction. Otherwise $[x, u] = 0$, since a nilpotent map of rank $1$ kills its image. Then $x, u, v$ is a basis. Write $[u, v] = \alpha x + \beta u + \gamma v$. The map $\operatorname{ad} u$ kills $x$ and $u$ and sends $v$ to $[u, v]$, so its trace is $\gamma$, and $\gamma = 0$. Now every bracket lies in the span of $u$ and $x$, so $\dim L' \le 2$, a contradiction.
:::

::: solution exr:lalg-su2
1. From the series of @def:matrix-exponential, $(e^{tx})^{*} = e^{tx^{*}} = e^{-tx} = (e^{tx})^{-1}$. By @prop:lalg-det-exp, $\det e^{tx} = e^{t \operatorname{tr} x} = 1$. So $e^{tx} \in SU(2)$. The conditions are real linear, so $\mathfrak{su}_2$ is a real space. It is closed under the bracket: $[x, y]^{*} = [y^{*}, x^{*}] = [-y, -x] = -[x, y]$, and $\operatorname{tr}[x, y] = 0$. A matrix in $\mathfrak{su}_2$ has the rows $(ia, b + ic)$ and $(-b + ic, -ia)$ with $a, b, c$ real, so the dimension is $3$.
2. $\sigma_1 \sigma_2 = i\sigma_3$ and $\sigma_2 \sigma_1 = -i\sigma_3$, so $[\sigma_1, \sigma_2] = 2i\sigma_3$. In the same way $[\sigma_2, \sigma_3] = 2i\sigma_1$ and $[\sigma_3, \sigma_1] = 2i\sigma_2$. Then $[u_1, u_2] = (-\tfrac{i}{2})^2 \cdot 2i\sigma_3 = -\tfrac{i}{2}\sigma_3 = u_3$, and the other two rules follow in the same way.
3. $u_1$ has the rows $(0, -\tfrac{i}{2})$ and $(-\tfrac{i}{2}, 0)$. $u_2$ has the rows $(0, -\tfrac12)$ and $(\tfrac12, 0)$. $u_3 = \operatorname{diag}(-\tfrac{i}{2}, \tfrac{i}{2})$. These are the cases $c = -\tfrac12$, $b = -\tfrac12$ and $a = -\tfrac12$ of part 1, so they form a basis. The linear map with $u_k \mapsto L_k$ keeps the brackets $[L_1, L_2] = L_3$, $[L_2, L_3] = L_1$ and $[L_3, L_1] = L_2$, so it is an isomorphism onto $\mathfrak{so}_3$.
4. $-I$ is unitary with $\det(-I) = 1$, and it commutes with everything. Let $g \in SO(3)$ be central. It commutes with $R_1 = \operatorname{diag}(1, -1, -1)$, so it maps the eigenspace $\mathbb{R} \mathbf{e}_1$ of $R_1$ into itself. With $\operatorname{diag}(-1, 1, -1)$ and $\operatorname{diag}(-1, -1, 1)$ the same holds for $\mathbf{e}_2$ and $\mathbf{e}_3$. So $g = \operatorname{diag}(d_1, d_2, d_3)$ with $d_i = \pm 1$. The matrix $P$ with $P\mathbf{e}_1 = \mathbf{e}_2$, $P\mathbf{e}_2 = \mathbf{e}_3$, $P\mathbf{e}_3 = \mathbf{e}_1$ lies in $SO(3)$. Then $gP\mathbf{e}_1 = d_2 \mathbf{e}_2$ and $Pg\mathbf{e}_1 = d_1 \mathbf{e}_2$, so $d_1 = d_2$, and in the same way $d_2 = d_3$. Since $\det(-I) = -1$ for $3 \times 3$ matrices, $g = I$. An isomorphism of groups maps the center onto the center, but the center of $SU(2)$ has at least the two elements $\pm I$, and that of $SO(3)$ has only one.
:::

::: solution exr:lalg-sl3-compute
Of the $64$ ordered pairs, $42$ have a nonzero bracket. The others are the $8$ pairs $(u, u)$, the pairs $(h_1, h_2)$ and $(h_2, h_1)$, and $12$ ordered pairs of units such as $[E_{12}, E_{13}] = 0$. There are $44$ nonzero constants. Each nonzero bracket has one nonzero constant, except $[E_{13}, E_{31}] = h_1 + h_2$ and $[E_{31}, E_{13}] = -h_1 - h_2$, which have two. The nonzero values are $1$, $-1$, $2$ and $-2$. For example $[h_1, E_{12}] = 2E_{12}$, $[h_1, E_{13}] = E_{13}$ and $[E_{12}, E_{21}] = h_1$. Then @alg:lalg-jacobi tests all $512$ ordered triples and finds no failure. The test `TestSL3Jacobi` in `examples/A9/brackets` checks these counts.
:::

::: solution exr:lalg-cross-lean
```lean
import Mathlib

open Matrix

example (u v w : Fin 3 → ℝ) :
    u ⨯₃ (v ⨯₃ w) + v ⨯₃ (w ⨯₃ u) + w ⨯₃ (u ⨯₃ v) = 0 := by
  exact jacobi_cross u v w
```

The term `jacobi_cross u v w` is @eq:lalg-cross-jacobi in Mathlib.
:::
