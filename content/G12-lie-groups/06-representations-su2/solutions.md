---
title: Solutions
---

## Check yourself

::: answer chk:sutw-opening
1. The trace is $3$, so the form is $(x^2 + y^2 + z^2) + (2x^2 - y^2 - z^2 + 2xy)$.
2. The matrix is $\operatorname{diag}(1, 1, -2)$. A rotation keeps the form exactly if it keeps the eigenspace of $-2$, the $z$-axis. These are the turns about the $z$-axis and the turns by $180^\circ$ about the axes in the plane $z = 0$.
3. Yes. The line of $x^2 + y^2 - 2z^2$, the span of $xz$ and $yz$, and the span of $x^2 - y^2$ and $xy$ are invariant under the turns about the $z$-axis.
:::

::: answer chk:sutw-representations
1. The turn has the eigenvalues $1$, $e^{i\theta}$ and $e^{-i\theta}$. So $\chi_V = 1 + 2\cos\theta$ and $\chi_{V \otimes V} = (1 + 2\cos\theta)^2$.
2. To $\varphi \otimes w$ belongs the linear map $A(v) = \varphi(v)w$. This gives an isomorphism of $V^* \otimes W$ with the space of the linear maps, because $V$ has finite dimension. The tensor $g\varphi \otimes gw$ goes to $v \mapsto \varphi(g^{-1}v)gw = (gAg^{-1})(v)$.
3. A $G$-map is a $2 \times 2$ matrix of $G$-maps $V \to V$. By @prop:sutw-schur each is a number. So the dimension is $4$.
:::

::: answer chk:sutw-irreducible
1. The $V_m$ with even $m = 2l$. The dimensions are $2l + 1 = 1, 3, 5, \dots$
2. The weights are $3, 1, -1, -3$. By @eq:sutw-ladder $Fp_0 = \sqrt3\,p_1$ and $Ep_1 = \sqrt3\,p_0$, so $EFp_0 = 3p_0$.
3. For $m = 0$ yes. For $m \ge 1$ no: $d(t)$ takes $z_2^m$ to $e^{imt}z_2^m$, and this is not a real polynomial for small $t > 0$.
:::

::: answer chk:sutw-characters
1. By @eq:sutw-character-so3 $\chi_4 = 1 + 2\cos\theta + 2\cos 2\theta$. The values are $1 + 0 - 2 = -1$, $1 - 1 - 1 = -1$ and $1 - 2 + 2 = 1$.
2. $4\cos^2 t = e^{2it} + 2 + e^{-2it}$, so $n_2 = 1$ and $n_0 = 2$. By @eq:sutw-count it is $V_2 \oplus V_0$, which is also $V_1 \otimes V_1$.
3. No. $F(d(t)) = e^{3it} + e^{-3it}$. This is $\chi_3 - \chi_1$, and the $\chi_m$ are linearly independent. A character has no negative multiplicity.
:::

::: answer chk:sutw-clebsch-gordan
1. $V_6 \oplus V_4 \oplus V_2$ with the dimensions $7 + 5 + 3 = 15 = 5 \cdot 3$.
2. $\Omega P = 2z_1 \cdot 2w_2 = 4z_1w_2$, so $T_1P = 4z_1z_2$. Again $\Omega(4z_1w_2) = 4$, so $T_2P = 4$.
3. The last part is $V_{|m-n|}$, so exactly for $m = n$.
:::

::: answer chk:sutw-harmonics
1. $\frac12 \cdot 5 \cdot 6 = 15 = 9 + 5 + 1$, for $\mathcal{H}_4$, $|v|^2\mathcal{H}_2$ and $|v|^4\mathcal{H}_0$.
2. $L(x^2) = 2$ and $L|v|^2 = 6$. So $x^2 = \big( x^2 - \frac13|v|^2 \big) + \frac13|v|^2$.
3. Yes, one up to a factor, because the weight $0$ occurs once in $V_8$. It is $35z^4 - 30z^2|v|^2 + 3|v|^4$. On the sphere this is the function $f_4$ of @ex:sutw-sum up to a factor.
:::

::: answer chk:sutw-wigner
1. For $m = 2$ and $j = k = 1$ the root is $1$. The terms are $s = 0$ with $\cos^2\frac\beta2$ and $s = 1$ with $-\sin^2\frac\beta2$. The sum is $\cos\beta = P_1(\cos\beta)$.
2. At $\beta = 0$ the matrix is the unit matrix. At $\beta = \pi$ we have $\cos\frac\beta2 = 0$, so only a term with $m - k + j = 2s$ is left. As $s \le j$ and $s \le m - k$, this needs $s = j = m - k$. So the entries with $j + k = m$ are not $0$, and they are $(-1)^k$.
3. It is the trace $\sum_j D^m_{jj}(g)$. For $m = 4$ the trace of the matrix in @eq:sutw-ninety is $\frac14 - \frac12 - \frac12 - \frac12 + \frac14 = -1$, and $1 + 2\cos 90^\circ + 2\cos 180^\circ = -1$.
:::

::: answer chk:sutw-types
1. Dimension $4$ is $V_3$, of the quaternionic type. Dimension $5$ is $V_4$, of the real type.
2. Yes. Let $K(v, w) = (-Jw, Jv)$ on $V \oplus V$. Then $K$ is antilinear and commutes with $G$, and $K^2(v, w) = (-J^2v, -J^2w) = (v, w)$. As in the proof of @prop:sutw-structure the vectors with $K(v, w) = (v, w)$ form a real space that $G$ keeps, and one of its bases is a basis of $V \oplus V$.
3. A bilinear form on $\mathbb{C}$ is $b(v, w) = cvw$, and $g$ multiplies it by $e^{2ikt}$. So the type is real for $k = 0$ and complex for $k \ne 0$.
:::

::: answer chk:sutw-computing
1. For $n = 1$ we have $x = D_{00} = 1$, and all four roots are $1$. So $D^1(g) = \begin{pmatrix} a & b \\ -\bar b & \bar a \end{pmatrix} = g$.
2. By @eq:sutw-highest $\sqrt{1 \cdot 2}\,c_1 = -\sqrt{2 \cdot 1}\,c_0$ and $\sqrt{2 \cdot 1}\,c_2 = -\sqrt{1 \cdot 2}\,c_1$. So $q_0 = \frac{1}{\sqrt3}(p_0 \otimes p_2 - p_1 \otimes p_1 + p_2 \otimes p_0)$.
3. Write all coefficients for all $r$ into a square matrix with $(a + 1)(b + 1)$ rows. Test that its rows are orthonormal. The number of rows is the dimension, so the vectors are then a basis.
:::

::: answer chk:sutw-link-a8
1. The weights of $V_4$ give the factors $e^{ik\theta}$ with $k = 2, 1, 0, -1, -2$. At multiples of $90^\circ$ the characters for $k = 2$ and $k = -2$ are equal. So there are five parts of dimension $1$: the trivial one, those of $k = 1$ and $k = -1$, and the one of $k = 2$ twice.
2. The row is $11, 1, -1, -1$, and the mean of $\chi^2$ is $\frac{1}{24}(121 + 6 + 8 + 9) = 6$. As a sum of squares $6$ is $4 + 1 + 1$ or six times $1$. The group has only $5$ classes, so it has $5$ irreducible representations. So $V_{10}$ has $2 + 1 + 1 = 4$ parts, and two of them are isomorphic.
3. The values are $13$ at $0^\circ$, $1 + 2\cos 72^\circ$ at $72^\circ$, $1 + 2\cos 144^\circ$ at $144^\circ$, and $1$ at $120^\circ$ and $180^\circ$. As $\cos 72^\circ + \cos 144^\circ = -\frac12$, the mean is $\frac{1}{60}(13 + 12 \cdot 1 + 20 + 15) = 1$.
:::

## Exercises

::: solution exr:sutw-small-products
$V_2 \otimes V_2 = V_4 \oplus V_2 \oplus V_0$, and $9 = 5 + 3 + 1$. For the second product $V_1 \otimes V_1 = V_2 \oplus V_0$, and
$$ (V_2 \oplus V_0) \otimes V_1 = V_3 \oplus V_1 \oplus V_1 , \qquad 8 = 4 + 2 + 2 . $$
:::

::: solution exr:sutw-character-value
$\chi_3 = \sin\pi/\sin\frac\pi4 = 0$. From the weights $3, 1, -1, -3$ we get $2\cos\frac{3\pi}4 + 2\cos\frac\pi4 = -\sqrt2 + \sqrt2 = 0$. The element $d(\pi/4)$ goes to the turn by $90^\circ$.
:::

::: solution exr:sutw-descend
Exactly the $V_m$ with even $m$ (@thm:sutw-irreducible): the element $-1$ must act as $1$, and it acts on $V_m$ by $(-1)^m$. On $V_m \otimes V_n$ it acts by $(-1)^{m+n}$. So $V_1 \otimes V_1 = V_2 \oplus V_0$ is a representation of $SO(3)$, and $V_1 \otimes V_2 = V_3 \oplus V_1$ is not.
:::

::: solution exr:sutw-trace
The trace is $6$, so the matrix is $2I + \begin{pmatrix} 0 & 1 & 0 \\ 1 & -2 & 3 \\ 0 & 3 & 2 \end{pmatrix}$. The form of the second part is $-2y^2 + 2z^2 + 2xy + 6yz$. Its Laplacian is $-4 + 4 = 0$, so it is in $\mathcal{H}_2$. The form of the first part is $2|v|^2$, which is in $|v|^2\mathcal{H}_0$. It is not harmonic, but on the sphere it is the constant $2 \in \mathcal{H}_0$.
:::

::: solution exr:sutw-squares
Let $(sP)(z, w) = P(w, z)$. The exchange of $z$ and $w$ changes the sign of $\Omega$, so $\Omega^r(sP) = (-1)^rs(\Omega^rP)$. For $w = z$ this gives $T_r(sP) = (-1)^rT_rP$. So for alternating $P$ and even $r$, and for symmetric $P$ and odd $r$, $T_rP = 0$.

Hence the isomorphism of @thm:sutw-clebsch-gordan takes $\operatorname{Sym}^2 V_m$ into the sum of the $V_{2m-2r}$ with even $r$, and $\Lambda^2 V_m$ into the sum of those with odd $r$. It is onto, so both restrictions are onto.
:::

::: solution exr:sutw-cubic
As in @ex:sutw-cubic the part in $|v|^2\mathcal{H}_1$ is $\frac{1}{10}|v|^2Lp$. For $p = x^2y$ we have $Lp = 2y$, so $x^2y = \big( x^2y - \frac15y|v|^2 \big) + \frac15y|v|^2$. The polynomial $xyz$ is harmonic.

A basis of $\mathcal{H}_3$ is
$$ xyz , \quad x(y^2 - z^2) , \; y(z^2 - x^2) , \; z(x^2 - y^2) , \quad x^3 - \tfrac35x|v|^2 , \; y^3 - \tfrac35y|v|^2 , \; z^3 - \tfrac35z|v|^2 . $$
All seven are harmonic. The monomials of $x(y^2 - z^2)$ and $x^3 - \frac35x|v|^2$ are $x^3$, $xy^2$ and $xz^2$, and no other polynomial of the list contains them. These two are independent, and the same holds for $y$ and $z$. So the seven are independent, and $\dim\mathcal{H}_3 = 7$. A turn by $90^\circ$ about an axis takes $x, y, z$ to a permutation of $\pm x, \pm y, \pm z$. So it permutes the list up to signs.
:::

::: solution exr:sutw-elastic-law
The space of the symmetric matrices is $V_4 \oplus V_0$ (with complex coefficients), and it is self-dual. The coefficients form
$$ \operatorname{Sym}^2(V_4 \oplus V_0) = \operatorname{Sym}^2 V_4 \oplus (V_4 \otimes V_0) \oplus \operatorname{Sym}^2 V_0 = (V_8 \oplus V_4 \oplus V_0) \oplus V_4 \oplus V_0 $$
by @exr:sutw-squares. The dimensions are $9 + 5 + 1 + 5 + 1 = 21$. There are two copies of $V_0$, so the invariant quadratic forms have the dimension $2$. The forms $(\operatorname{tr} S)^2$ and $\operatorname{tr}(S^2)$ are invariant, and they are independent: only the first one is $0$ on all matrices with trace $0$.
:::

::: solution exr:sutw-y-turn
Let $g = r(\beta)$, $c = \cos\beta$ and $s = \sin\beta$. Then $g$ takes $\mathbf{e}_1$ to $(c, 0, -s)$, keeps $\mathbf{e}_2$ and takes $\mathbf{e}_3$ to $(s, 0, c)$. The function $gz$ has at $v$ the value $\langle \mathbf{e}_3, g^{-1}v \rangle = \langle g\mathbf{e}_3, v \rangle = sx + cz$. In the same way $gx = cx - sz$ and $gy = y$. With $x = \frac{1}{\sqrt2}(p_2 - p_0)$ the column $k = 1$ is
$$ gp_1 = -\tfrac{s}{\sqrt2}\,p_0 + c\,p_1 + \tfrac{s}{\sqrt2}\,p_2 . $$
From $gp_0 = -\frac{1}{\sqrt2}(cx - sz - iy)$ and $iy = \frac{1}{\sqrt2}(p_0 + p_2)$ we get $gp_0 = \frac{1+c}2p_0 + \frac{s}{\sqrt2}p_1 + \frac{1-c}2p_2$. The column $k = 2$ follows in the same way from $p_2 = \frac{1}{\sqrt2}(x + iy)$. So
$$ D^2(r(\beta)) = \begin{pmatrix} \frac{1+c}2 & -\frac{s}{\sqrt2} & \frac{1-c}2 \\ \frac{s}{\sqrt2} & c & -\frac{s}{\sqrt2} \\ \frac{1-c}2 & \frac{s}{\sqrt2} & \frac{1+c}2 \end{pmatrix} . $$
:::

::: solution exr:sutw-casimir-polynomials
Write $x_1, x_2, x_3$ for the coordinates and $\partial_i$ for the derivatives. The fields $\pm Y_k$ are $x_i\partial_j - x_j\partial_i$ with $i < j$. The product rule gives
$$ (x_i\partial_j - x_j\partial_i)^2 = x_i^2\partial_j^2 + x_j^2\partial_i^2 - 2x_ix_j\partial_i\partial_j - x_i\partial_i - x_j\partial_j . $$
We add the three squares. The first two terms give $|v|^2L - \sum_i x_i^2\partial_i^2$, and the last two give $-2\mathcal{E}$. So the sum is $|v|^2L - \sum_{i,j} x_ix_j\partial_i\partial_j - 2\mathcal{E}$. As $\mathcal{E}^2 = \sum_{i,j} x_ix_j\partial_i\partial_j + \mathcal{E}$, we get
$$ C = \sum_k Y_k^2 = |v|^2L - \mathcal{E}^2 - \mathcal{E} . $$
For $p \in \mathcal{H}_l$ we have $Lp = 0$ and $\mathcal{E}p = lp$. So $Cp = -(l^2 + l)p$.
:::

::: solution exr:sutw-u2
Let $V$ be irreducible under $U(2)$. The scalar matrices $\lambda \in U(1)$ commute with $U(2)$, so they act by numbers (@prop:sutw-schur), and by @ex:sutw-circle the number is $\lambda^n$ with $n \in \mathbb{Z}$. Each $g \in U(2)$ is $\lambda h$ with $\lambda^2 = \det g$ and $h \in SU(2)$. So $SU(2)$ has the same invariant subspaces as $U(2)$, and $V \cong V_m$ as a representation of $SU(2)$. The element $-1$ is in both groups, so $(-1)^n = (-1)^m$.

Conversely, for $m \ge 0$ and $k \in \mathbb{Z}$ let $U(2)$ act on the polynomials of degree $m$ by $(gp)(z) = (\det g)^k\,p(g^{-1}z)$. This is $V_m$ on $SU(2)$, and $\lambda$ acts by $\lambda^{2k-m}$. Each $n$ with $n \equiv m \pmod 2$ occurs for exactly one $k$. The pair $(m, n)$ determines $V$, because $g = \lambda h$. So the list is complete, and different pairs $(m, k)$ give representations that are not isomorphic.
:::

::: solution exr:sutw-catalan
The integral is the multiplicity of $V_0$ in $V_1^{\otimes 2n}$, so it is the dimension of the space of the invariant vectors. By @thm:sutw-integration it is
$$ \frac2\pi\int_0^\pi (2\cos t)^{2n}\sin^2 t \, dt = \frac1\pi\int_0^\pi \big( e^{it} + e^{-it} \big)^{2n}(1 - \cos 2t) \, dt . $$
In $(e^{it} + e^{-it})^{2n}$ the constant term is $\binom{2n}n$, and $e^{2it}$ and $e^{-2it}$ have the coefficient $\binom{2n}{n-1}$. So the integral is $\binom{2n}n - \binom{2n}{n-1} = \binom{2n}n\big( 1 - \frac{n}{n+1} \big) = \frac{1}{n+1}\binom{2n}n$. The first values are $1, 2, 5, 14, 42$ for $n = 1, \dots, 5$.

For uniform $t$ the mean is $\binom{2n}n$. This is a different number: it is the dimension of the space of the weight $0$.
:::

::: solution exr:sutw-so4
*Part 1.* The vector $p_i \otimes p_j$ is an eigenvector of $(d(t), d(t'))$ with the value $e^{i(m-2i)t + i(n-2j)t'}$, where the first $i$ in each term of the exponent is the imaginary unit. Different pairs of indices give different functions. So an invariant subspace $U \ne 0$ contains some $p_i \otimes p_j$, and by the ladder maps of both factors it contains all of them.

Let $V$ be irreducible of finite dimension. The first factor $SU(2) \times 1$ has an irreducible subspace in $V$, say $V_m$. Let $W$ be the space of the maps $A \colon V_m \to V$ that commute with the first factor. The second factor acts on $W$ by $A \mapsto hA$, because it commutes with the first one. $W \ne 0$ contains some irreducible $V_n$. Then $v \otimes A \mapsto Av$ is a map $V_m \otimes V_n \to V$ that commutes with both factors. It is not $0$, so it is bijective (@prop:sutw-schur). The pair $(m, n)$ is unique, because the first factor acts on $V_m \otimes V_n$ as $n + 1$ copies of $V_m$, and the second one as $m + 1$ copies of $V_n$.

*Part 2.* The kernel of the map onto $SO(4)$ is $\{\pm(1, 1)\}$, and $(-1, -1)$ acts on $V_m \otimes V_n$ by $(-1)^{m+n}$. So the condition is that $m + n$ is even. On $\mathbb{R}^4$, the space of the quaternions, $(p, q)$ acts by $x \mapsto px\bar q$. Here $(-1, 1)$ and $(1, -1)$ act by $-1$. So in each irreducible part of $\mathbb{C}^4$ both $m$ and $n$ are odd, and its dimension is at least $4$. Hence $\mathbb{C}^4 \cong V_1 \otimes V_1$.

*Part 3.* The exchange of the two factors of $(V_1 \otimes V_1) \otimes (V_1 \otimes V_1)$ is the product $ss'$. Here $s$ exchanges the two spaces $V_1$ of the first group, and $s'$ those of the second one. The product is $-1$ exactly where one of $s$, $s'$ is $1$ and the other is $-1$. So
$$ \Lambda^2(V_1 \otimes V_1) = (\operatorname{Sym}^2 V_1 \otimes \Lambda^2 V_1) \oplus (\Lambda^2 V_1 \otimes \operatorname{Sym}^2 V_1) = (V_2 \otimes V_0) \oplus (V_0 \otimes V_2) . $$
Both parts have the dimension $3$, and they are not isomorphic.
:::

::: solution exr:sutw-curvature
The first two rules say that $R$ is a symmetric bilinear form on $\Lambda^2\mathbb{R}^3$, which has dimension $3$. These forms have the dimension $6$.

The third rule follows from the first two. Let $B(x, y, z, w)$ be its left side. It does not change if we permute $x, y, z$ cyclically. For $y = x$ it is $0 + R(x, z, x, w) + R(z, x, x, w) = 0$. So $B$ is alternating in $x, y, z$, and it is enough to take $x, y, z = \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ and $w$ one of them. By the cyclic symmetry let $w = \mathbf{e}_1$. With $R_{ijkl} = R(\mathbf{e}_i, \mathbf{e}_j, \mathbf{e}_k, \mathbf{e}_l)$ the sum is
$$ R_{1231} + R_{2311} + R_{3121} = R_{1231} + 0 + R_{2131} = 0 , $$
where $R_{3121} = R_{2131}$ is the exchange of the pairs, and $R_{2131} = -R_{1231}$.

The cross product gives an isomorphism $\Lambda^2\mathbb{R}^3 \to \mathbb{R}^3$ that commutes with $SO(3)$. So $R$ corresponds to a quadratic form on $\mathbb{R}^3$, and these split as $1 + 5$ (@prop:sutw-five).
:::

::: solution exr:sutw-triple
The dimension of the space of the invariant vectors is the multiplicity of $V_0$. By @thm:sutw-clebsch-gordan $V_a \otimes V_b$ is the sum of the $V_n$ with $n = a + b, a + b - 2, \dots, |a - b|$, and $V_n \otimes V_c$ contains $V_0$ exactly if $n = c$, and then once. So there is an invariant vector $v \ne 0$ exactly if $a + b + c$ is even and $|a - b| \le c \le a + b$, and it is unique up to a factor.

Let $[z, w] = z_1w_2 - z_2w_1$. It does not change under a common substitution with determinant $1$. In the case above the exponents in
$$ [z, w]^{(a+b-c)/2} \, [w, u]^{(b+c-a)/2} \, [u, z]^{(c+a-b)/2} $$
are integers $\ge 0$. The polynomial has the degrees $a$ in $z$, $b$ in $w$ and $c$ in $u$. It is invariant, and it is not $0$ as a product of polynomials that are not $0$.
:::

::: solution exr:sutw-hermite
By @cor:sutw-multiplicity it is enough to compare the characters on $d(t)$, so we count weights. $\operatorname{Sym}^n V_m$ has the basis of the products $p_{i_1}p_{i_2}\cdots p_{i_n}$ with $m \ge i_1 \ge \dots \ge i_n \ge 0$. The weight of this product is $\sum_k (m - 2i_k) = mn - 2(i_1 + \dots + i_n)$. The numbers $i_1 \ge \dots \ge i_n$ form a partition of their sum $s$ with at most $n$ parts, each at most $m$. So the weight $mn - 2s$ occurs as often as there are such partitions.

For $\operatorname{Sym}^m V_n$ we count the partitions of $s$ with at most $m$ parts, each at most $n$. Draw a partition as rows of cells and exchange rows and columns. This is a bijection between the two sets, and $s$ stays the same. So each weight occurs equally often. (The same partitions occur in @exr:sltw-partitions-in-a-box.)
:::

::: solution exr:sutw-coefficients
*The map.* For $p \in V_M$ let
$$ \Phi(p) = (z_1w_2 - z_2w_1)^r \, \frac{(a-r)!}{M!}\Big( w_1\frac{\partial}{\partial z_1} + w_2\frac{\partial}{\partial z_2} \Big)^{b-r}p . $$
It has the degree $a$ in $z$ and $b$ in $w$, because $M - (b - r) + r = a$. As in the proof of @prop:sutw-recursion it is a $G$-map, and the first factor is invariant. The derivative in the direction $w$ of $\ell(z)^n$ is $n\,\ell(w)\ell(z)^{n-1}$. So $\Phi(\ell^M) = (z_1w_2 - z_2w_1)^r\,\ell(z)^{a-r}\ell(w)^{b-r}$.

*The coefficients.* Take $\ell(z) = \sigma z_2 - \tau z_1$ with parameters $\sigma, \tau$. By @eq:sutw-basis
$$ \ell^M = \sum_j \binom Mj \sigma^{M-j}\tau^jz_2^{M-j}(-z_1)^j = \sum_j \sigma^{M-j}\tau^j \, \frac{M!}{\sqrt{(M-j)!\,j!}} \, p_j . $$
We expand $\Phi(\ell^M)$ too. We take $\tau$ from $x$ factors of $\ell(z)^{a-r}$ and from $j - x$ factors of $\ell(w)^{b-r}$, and we write
$$ (z_1w_2 - z_2w_1)^r = \sum_s \binom rs (-1)^s(-z_1)^sw_2^s \, z_2^{r-s}(-w_1)^{r-s} . $$
The power of $-z_1$ is $i = x + s$, and the power of $-w_1$ is $j - x + r - s = j + r - i = k$. The monomial $z_2^{a-i}(-z_1)^i$ is $\sqrt{(a-i)!\,i!}\,p_i$, and the same holds for $w$. We compare the coefficients of $\sigma^{M-j}\tau^j$. The coefficient of $p_i \otimes p_k$ in $\Phi(p_j)$ is
$$ \frac{\sqrt{(M-j)!\,j!\,(a-i)!\,i!\,(b-k)!\,k!}}{M!} \sum_s (-1)^s \binom rs \binom{a-r}{i-s} \binom{b-r}{j-i+s} . $$

*The norm.* $\Phi^*\Phi$ is a $G$-map of $V_M$, so it is a number $\nu^2$, and $|\Phi(p_j)| = \nu$ for all $j$. For $j = 0$ only $s = i$ and $k = r - i$ give a term. So
$$ \nu^2 = \frac{1}{M!}\sum_{i=0}^r \binom ri^2 (a-i)!\,i!\,(b-r+i)!\,(r-i)! = \frac{(r!)^2(a-r)!\,(b-r)!}{M!} \sum_{i=0}^r \binom{a-i}{r-i}\binom{b-r+i}{i} . $$
The last sum is the coefficient of $x^r$ in $(1 - x)^{-(a-r+1)}(1 - x)^{-(b-r+1)} = (1 - x)^{-(M+2)}$. This is $\binom{M+1+r}{r} = \binom{a+b-r+1}{r}$.

*The same basis.* The vectors $\Phi(p_j)/\nu$ are orthonormal, and $F$ moves them as in @eq:sutw-ladder. The coefficient of $p_0 \otimes p_r$ in $\Phi(p_0)$ has the term $s = 0$ only, so it is positive. By the uniqueness of $q_0$ they are the vectors $q_j$ of @alg:sutw-cg-coefficient.
:::

::: solution exr:sutw-forms-table
The linear forms have the weights $2, 0, -2$. A monomial with $i$ factors of the weight $2$ and $j$ factors of the weight $-2$ has the weight $2(i - j)$. The function `FormParts` of the package `examples/G12/su2` counts these for $i + j \le d$ and takes the differences of @eq:sutw-count. The result is

| $d$ | parts $V_m$, by $m$ |
| --- | --- |
| $1$ | $2$ |
| $2$ | $0, 4$ |
| $3$ | $2, 6$ |
| $4$ | $0, 4, 8$ |
| $5$ | $2, 6, 10$ |
| $6$ | $0, 4, 8, 12$ |
| $7$ | $2, 6, 10, 14$ |
| $8$ | $0, 4, 8, 12, 16$ |
| $9$ | $2, 6, 10, 14, 18$ |
| $10$ | $0, 4, 8, 12, 16, 20$ |

These are the parts $\mathcal{H}_d, |v|^2\mathcal{H}_{d-2}, \dots$ with $\mathcal{H}_l \cong V_{2l}$, each one once.
:::

::: solution exr:sutw-lean
We write $(m + 2)t = (m + 1)t + t$ and $mt = (m + 1)t - t$. The two addition formulas have the sum $2\sin((m + 1)t)\cos t$, and $\sin 2t = 2\sin t\cos t$.

```lean
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

open Real

example (m : ℕ) (t : ℝ) (ht : sin t ≠ 0) :
    sin (2 * t) / sin t * (sin ((m + 1) * t) / sin t) =
      sin ((m + 2) * t) / sin t + sin (m * t) / sin t := by
  have h1 : sin ((m + 2) * t) = sin ((m + 1) * t) * cos t + cos ((m + 1) * t) * sin t := by
    rw [← sin_add]
    ring_nf
  have h2 : sin (m * t) = sin ((m + 1) * t) * cos t - cos ((m + 1) * t) * sin t := by
    rw [← sin_sub]
    ring_nf
  rw [h1, h2, sin_two_mul]
  field_simp
  ring
```
:::
