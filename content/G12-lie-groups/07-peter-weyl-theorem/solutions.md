---
title: Answers and solutions
---

## Check yourself

::: answer chk:pewe-opening
1. On the equator. A horizontal axis has $n_3 = 0$, so the height $n_3^2$ is $0$ by @eq:pewe-first-height.
2. It is the mean of $n_3^2$. The three coordinates of $\mathbf{n}$ have the same law, and $n_1^2 + n_2^2 + n_3^2 = 1$. So the mean is $\frac13$.
3. By @eq:pewe-two-turns the probability is $\int_0^{\pi/2} \frac12\sin\frac\theta2 \, d\theta = 1 - \frac{\sqrt2}2 \approx 0.2929$. For Haar measure it is $\frac1\pi(\frac\pi2 - 1) = \frac12 - \frac1\pi \approx 0.1817$.
:::

::: answer chk:pewe-orthogonality
1. By Schur's lemma each irreducible representation has dimension $1$. So it is a homomorphism $G \to U(1)$, and the theorem says that different homomorphisms $G \to U(1)$ are orthonormal in $L^2(G)$.
2. The constant $1$ is the coefficient of the trivial representation, and $\varphi$ is orthogonal to it.
3. The number $3$ is a sum of squares of whole numbers only as $1 + 1 + 1$. So $U$ has three irreducible parts, and no two of them are isomorphic.
:::

::: answer chk:pewe-convolution
1. It is the constant function with the value $\int_G h \, dg$.
2. Each point has the measure $\frac1N$, so $(T_kh)(g) = \frac1N \cdot N \cdot h(g) = h(g)$. So $T_k$ is the identity. The space $L^2(G)$ has the finite dimension $N$, and there each linear map is compact.
3. We have $(\chi_V * h)(g) = \int \chi_V(gy^{-1})\,h(y) \, dy$ and $(h * \chi_V)(g) = \int h(y)\,\chi_V(y^{-1}g) \, dy$. The elements $gy^{-1}$ and $y^{-1}g$ are conjugate, because $y(y^{-1}g)y^{-1} = gy^{-1}$. So $\chi_V$ has the same value at both.
:::

::: answer chk:pewe-theorem
1. In the formula $f_j = \lambda_j^{-1}\,k * f_j$, which shows that $f_j$ is continuous, and in the finite dimension of $E_j$. The kernel of $T_k$ can have infinite dimension.
2. If $\widehat G$ is finite, then $\mathcal{R}(G)$ is a sum of finitely many spaces $\mathcal{M}(V)$, so it has a finite dimension. But it separates the points of $G$ by part 3 of the theorem. An algebra of functions that contains the constants and separates $n$ points takes arbitrary values at these points. So its dimension is at least $n$, for each $n$.
3. $f$ is orthogonal to $\mathcal{R}(G)$, which is dense in $L^2(G)$. So $\lVert f \rVert = 0$. As $f$ is continuous and nonempty open sets have positive measure, $f = 0$.
:::

::: answer chk:pewe-faithful
1. Those with odd $m$. The element $-I$ acts by $(-1)^m$, so for even $m$ the kernel is not $\{I\}$. For odd $m$ the diagonal matrix with the entries $e^{\pm it}$ has the eigenvalues $e^{ijt}$ with $j = m, m - 2, \dots, -m$. If all of them are $1$, then $e^{it} = 1$ because $j = 1$ occurs. Each element of $SU(2)$ is conjugate to a diagonal one, so the kernel is $\{I\}$.
2. Let $(z, w)$ act on $\mathbb{C}^2$ by the diagonal matrix with the entries $z$ and $w$. A representation of dimension $1$ is a character $z^aw^b$. For $(a, b) \ne (0, 0)$ its kernel contains all $(e^{ibt}, e^{-iat})$, and for $(0, 0)$ it is the whole group. So the least dimension is $2$.
3. By Schur's lemma each element of the center acts by a scalar of absolute value $1$. So the center is isomorphic to a closed subgroup of $U(1)$. It is $U(1)$ or a finite cyclic group.
:::

::: answer chk:pewe-plancherel
1. $f$ is a class function, so $\hat f(V)$ is a scalar with the trace $\langle \chi_V, \chi_U \rangle$. Hence $\hat f(U) = \frac1{d_U}I$, and $\hat f(V) = 0$ for $V \ne U$.
2. The irreducible representations are $e^{imt}$, and $\hat f(V)$ is the number $c_m$. So it says that $\frac1{2\pi}\int_0^{2\pi} |f|^2 \, dt = \sum_m |c_m|^2$, the formula of Parseval.
3. $f$ is constant. The conjugates of the functions $\varphi$ are the coefficients of all nontrivial irreducible representations. So $f$ is orthogonal to all of these, and only the term of the trivial representation stays in its series. Then $f = \int_G f \, dg$ in $L^2(G)$, and everywhere by continuity.
:::

::: answer chk:pewe-unitary
1. Once, by @ex:pewe-regular with $d_V = 1$. The subspace consists of the constant functions.
2. In polar coordinates $f(r, \varphi - t) = e^{imt}f(r, \varphi)$. So these are the functions $f = h(r)\,e^{-im\varphi}$ with $\int_0^\infty |h(r)|^2 \, r \, dr < \infty$.
3. In the integral over $G$ in @eq:pewe-integrated, which needs the finite total mass of $\mu_G$, and in the approximation of $k$ by a representative function.
:::

::: answer chk:pewe-frobenius
1. The number is $\dim V_m^T$. The group $T$ acts on $V_m$ with the weights $m, m - 2, \dots, -m$, each once. The weight $0$ occurs exactly for even $m$. So each $V_m$ with even $m$ occurs once, and the others do not occur. This is right, because $SU(2)/T = S^2$.
2. All vectors are fixed by $H$, so $V$ occurs $d_V$ times. This is @ex:pewe-regular, for the left translations.
3. The dimension of the space of fixed vectors is the mean of $\chi_{2l}$ over $D$ (@cor:pewe-characters). A half turn has $\chi_{2l}(180^\circ) = (-1)^l$. So the number is $\frac14(2l + 1 + 3(-1)^l)$. For $l = 0, 1, 2, 3, 4$ this is $1, 0, 2, 1, 3$.
:::

::: answer chk:pewe-random-walk
1. $\chi_{2l}(180^\circ) = (-1)^l$, so $r_l = \frac{(-1)^l}{2l + 1}$. The absolute values are the same as for turns by $90^\circ$. So the walk has the same numbers $B_n$ and the same bounds.
2. Seven. We have $\frac12\sqrt{B_6} \approx 0.00206$ and $\frac12\sqrt{B_7} \approx 0.00069$.
3. $0$ or $1$. The mean of $g$ over $N$ is the orthogonal projection onto $V^N$. This space is invariant under $G$, because $N$ is normal. So it is $\{0\}$ or $V$.
:::

## Exercises

::: solution exr:pewe-circle
By @ex:pewe-circle-coefficients the irreducible representations are $e^{imt}$ with $m \in \mathbb{Z}$, and $\mathcal{M}(V) = \mathbb{C}e^{imt}$. Continuous functions on $U(1)$ are the continuous functions of period $2\pi$, and $\int_G f \, dg = \frac1{2\pi}\int_0^{2\pi} f \, dt$.

*Peter and Weyl.* Part 1: each continuous function of period $2\pi$ is a uniform limit of trigonometric polynomials. Part 2: these polynomials are dense in $L^2$. Part 3: if $0 < t < 2\pi$, then $e^{imt} \ne 1$ for some $m$, and $m = 1$ is an example.

*Fourier series.* The functions $e^{imt}$ are a complete orthonormal system. With $c_m = \frac1{2\pi}\int_0^{2\pi} f(t)\,e^{-imt} \, dt$ we have $f = \sum_m c_me^{imt}$ in $L^2$ and $\lVert f \rVert^2 = \sum_m |c_m|^2$. The coefficients of a convolution $f * h$ are the products of the coefficients of $f$ and $h$.

*Class functions.* The group is abelian, so each function is a class function. The corollary says the same as the theorem.
:::

::: solution exr:pewe-su2-entries
We need the mean of $\overline{\varphi}\,\psi$ for two entries $\varphi$, $\psi$ of the matrix. For two different entries the product is, up to sign, $\cos^2\eta$, $\sin^2\eta$ or $\cos\eta\sin\eta$ times one of the functions $e^{\pm 2i\xi}$, $e^{\pm 2i\zeta}$, $e^{\pm i\xi \pm i\zeta}$. For example, $\bar a \cdot \bar a = \cos^2\eta \, e^{-2i\xi}$ for the entries $a$ and $\bar a$, and $\bar a b = \cos\eta\sin\eta \, e^{i(\zeta - \xi)}$. The integral over $\xi$ or over $\zeta$ is $0$. This agrees with @eq:pewe-orthogonality, because for different entries $\langle v', v \rangle\langle w, w' \rangle = 0$.

For equal entries the mean is
$$ \int_0^{\pi/2} \cos^2\eta\,\sin 2\eta \, d\eta = \int_0^{\pi/2} 2\cos^3\eta\,\sin\eta \, d\eta = \tfrac12 , \qquad \int_0^{\pi/2} \sin^2\eta\,\sin 2\eta \, d\eta = \tfrac12 . $$
This is $1/d_V$ with $d_V = 2$.
:::

::: solution exr:pewe-tensor
The tensors $v \otimes w$ span $V \otimes W$. So the coefficients $\langle v \otimes w, g(v' \otimes w') \rangle = \langle v, gv' \rangle\langle w, gw' \rangle$ span $\mathcal{M}(V \otimes W)$. These are products $\varphi\psi$ of coefficients of $V$ and $W$. The functions $\varphi \in \mathcal{M}(V)$ and $\psi \in \mathcal{M}(W)$ are sums of such coefficients, so each product $\varphi\psi$ is in the span.

For $V = W = \mathbb{C}^2$ the space is the span of the products of two of the entries $a$, $b$, $-\bar b$, $\bar a$. These are, up to sign, the ten functions
$$ a^2, \; b^2, \; \bar a^2, \; \bar b^2, \; ab, \; a\bar b, \; \bar ab, \; \bar a\bar b, \; a\bar a, \; b\bar b . $$
By @eq:pewe-chi the character of $V_1 \otimes V_1$ is $(2\cos\frac\theta2)^2 = 2 + 2\cos\theta = \chi_2 + \chi_0$. So $V_1 \otimes V_1 \cong V_2 \oplus V_0$, and $\mathcal{M}(V_1 \otimes V_1)$ has the dimension $9 + 1 = 10$. Hence the ten functions are a basis. The constant $1 = a\bar a + b\bar b$ is in the span, as it must be.
:::

::: solution exr:pewe-character-convolution
@eq:pewe-character-convolution with $\varphi = \chi_{V'}$ gives $\chi_V * \chi_V = \frac1{d_V}\chi_V$, and $\chi_V * \chi_{V'} = 0$ for $V \ne V'$ in $\widehat G$.

Let $f = \sum_V a_V\chi_V$ be a finite sum. Then $f * f = \sum_V \frac{a_V^2}{d_V}\chi_V$. The characters are independent, so $f * f = f$ means that $a_V^2 = d_Va_V$ for each $V$. So $a_V$ is $0$ or $d_V$. The solutions are the sums $\sum_{V \in F} d_V\chi_V$ over the finite sets $F \subseteq \widehat G$.
:::

::: solution exr:pewe-abelian
Let $x, y \in G$ and $c = xyx^{-1}y^{-1}$. On a space of dimension $1$ the elements $x$ and $y$ act by numbers, so $c$ acts by $1$. Hence $c$ acts as the identity on each irreducible representation. By part 3 of @thm:pewe-peter-weyl $c = e$, so $xy = yx$.
:::

::: solution exr:pewe-finite
Each point has the measure $\frac1N$, and $L^2(G)$ is the space of all functions on $G$. Its dimension is $N$. By @thm:pewe-plancherel it has a basis with $d_V^2$ elements for each $V \in \widehat G$. So $\sum_V d_V^2 = N$.

A class function is a function that is constant on each conjugacy class. So the space of the class functions has the dimension $c$. By @cor:pewe-class-functions the characters $\chi_V$ with $V \in \widehat G$ are a basis of it. So $\widehat G$ has $c$ elements.

The group of the permutations of three things has $N = 6$ elements and three classes: the identity, the three transpositions and the two cycles of length $3$. The only way to write $6$ as a sum of three squares of positive whole numbers is $1 + 1 + 4$. So the dimensions are $1$, $1$ and $2$.
:::

::: solution exr:pewe-cp2
The group $SU(3)$ acts on polynomials by $(gp)(z) = p(g^{-1}z)$. Write $D = \sum_i \frac{\partial^2}{\partial z_i\partial\bar z_i}$. This is one quarter of the Laplace operator of $\mathbb{R}^6 = \mathbb{C}^3$, so it commutes with the unitary maps. Hence $\mathcal{H}_k$ is invariant.

1\. For $p = \sum c_{\alpha\beta}z^\alpha\bar z^\beta$ and $q = \sum d_{\alpha\beta}z^\alpha\bar z^\beta$ let $[p, q] = \sum \alpha!\,\beta!\;\overline{c_{\alpha\beta}}\,d_{\alpha\beta}$. This is a scalar product on the polynomials. For it the multiplication by $z_i$ is adjoint to $\frac{\partial}{\partial z_i}$, because $(\alpha_i + 1)\,\alpha! = (\alpha + \varepsilon_i)!$, where $\varepsilon_i$ is the multi-index with $1$ in place $i$. The same holds for $\bar z_i$. So the multiplication by $|z|^2 = \sum_i z_i\bar z_i$ from $\mathcal{P}_{k-1}$ to $\mathcal{P}_k$ is adjoint to $D \colon \mathcal{P}_k \to \mathcal{P}_{k-1}$. Therefore the kernel $\mathcal{H}_k$ of $D$ is the orthogonal complement of $|z|^2\mathcal{P}_{k-1}$ in $\mathcal{P}_k$.

There are $\binom{k+2}2$ monomials of degree $k$ in three variables, so $\dim\mathcal{P}_k = \binom{k+2}2^2$. The multiplication by $|z|^2$ is injective. So
$$ \dim\mathcal{H}_k = \tbinom{k+2}2^2 - \tbinom{k+1}2^2 = \tfrac{(k+1)^2}4\big( (k + 2)^2 - k^2 \big) = (k + 1)^3 . $$

2\. The elements of $H$ are the block matrices with $A \in U(2)$ and the entry $(\det A)^{-1}$ in the place $(3, 3)$. Let $p \in \mathcal{P}_k$ be fixed by $H$. Write $p = \sum_{j,l} p_{jl}\,z_3^j\bar z_3^l$, where $p_{jl}$ is a polynomial in $z_1, z_2, \bar z_1, \bar z_2$ of degree $k - j$ in $z$ and $k - l$ in $\bar z$. The element with $A = e^{it}I$ multiplies the term $(j, l)$ by $e^{-it((k-j) - (k-l))}e^{2it(j-l)} = e^{3it(j-l)}$. So only the terms with $j = l$ occur. The elements with $A \in SU(2)$ show that $p_{jj}$ is invariant under $SU(2)$. This group is transitive on each sphere $|z_1|^2 + |z_2|^2 = r^2$. So $p_{jj}$ depends only on $r$, and it is homogeneous of degree $2(k - j)$. Hence $p_{jj} = c_j\,(|z_1|^2 + |z_2|^2)^{k-j}$. Conversely, the $k + 1$ polynomials $|z_3|^{2j}(|z_1|^2 + |z_2|^2)^{k-j}$ with $0 \le j \le k$ are fixed by $H$, and they are independent.

3\. A polynomial $p \in \mathcal{P}_k$ satisfies $p(e^{it}z) = p(z)$. So its values on the unit sphere $S^5$ are a function on $\mathbb{CP}^2$, that is, the function $g \mapsto p(g\mathbf{e}_3)$ in $L^2(G/H)$. The map from $\mathcal{P}_k$ to functions is an injective $G$-map, because $p$ is homogeneous and a polynomial that vanishes on $\mathbb{C}^3$ is $0$. On $S^5$ we have $|z|^2 = 1$. By step 1 the functions of $\mathcal{P}_k$ are the sum of those of $\mathcal{H}_0, \dots, \mathcal{H}_k$.

The union of the spaces $\mathcal{P}_k$ on $S^5$ is an algebra with the constants and with conjugates. It separates the points of $\mathbb{CP}^2$, because for a unit vector $z$ the numbers $z_i\bar z_j$ are the entries of the projection onto the line $\mathbb{C}z$. By @thm:sw-complex it is dense in $C(\mathbb{CP}^2)$, and so in $L^2(\mathbb{CP}^2)$.

The decomposition of step 1 is invariant under $G$, and $|z|^2$ is invariant. So $\dim\mathcal{H}_k^H = \dim\mathcal{P}_k^H - \dim\mathcal{P}_{k-1}^H = (k + 1) - k = 1$. Each irreducible part $W$ of $\mathcal{H}_k$ occurs in $L^2(G/H)$, so $W^H \ne \{0\}$ by @thm:pewe-frobenius. As $\dim\mathcal{H}_k^H = 1$, there is only one part, and $\mathcal{H}_k$ is irreducible. For $k \ne k'$ the dimensions are different, so $\mathcal{H}_k \not\cong \mathcal{H}_{k'}$. By Schur's lemma the orthogonal projection of $\mathcal{H}_k$ to $\mathcal{H}_{k'}$ is $0$. So the spaces are pairwise orthogonal.
:::

::: solution exr:pewe-random-angle
The law of one step is invariant under conjugation. The mean of $\chi_{2l}$ is the mean over the angle, so
$$ r_l = \frac1{2l + 1}\int_0^\pi \chi_{2l}(\theta)\,w(\theta) \, d\theta . $$
For $w = \frac1\pi$ all terms $2\cos j\theta$ of $\chi_{2l}$ have the integral $0$. So $r_l = \frac1{2l + 1}$. These are the absolute values of the factors for turns by $90^\circ$. So $B_n$ and the bound are the same.

Let $r_l = 0$ for all $l \ge 1$. The function $w_0 = (1 - \cos\theta)/\pi$ has this property too, because it belongs to Haar measure. So $\int \chi_{2l}w \, d\theta = \int \chi_{2l}w_0 \, d\theta$ for all $l \ge 0$. The functions $\chi_0$ and $\chi_{2l} - \chi_{2l-2} = 2\cos l\theta$ span all polynomials in $\cos\theta$, and by @cor:sw-trigonometric these are dense in the continuous functions on $[0, \pi]$. So $w$ and $w_0$ give each continuous function the same integral, and $w = w_0$ almost everywhere. Only for the density $(1 - \cos\theta)/\pi$ are all factors with $l \ge 1$ equal to $0$. Then one step already has the law $\mu_G$.
:::

::: solution exr:pewe-countable
By @cor:pewe-faithful we may take $G$ as a closed subgroup of $U(n)$. Let $Q$ be the set of all polynomials in the entries $g_{ij}$ and $\overline{g_{ij}}$ whose coefficients have rational real and imaginary parts. This set is countable. The polynomials with arbitrary complex coefficients are an algebra with constants and conjugates that separates the points of $G$. So they are dense in $C(G)$ by @thm:sw-complex. The entries have absolute value at most $1$. So a small change of the coefficients changes a polynomial little in the maximum norm, and $Q$ is dense in $C(G)$ too.

By @thm:rmk-cc-dense $C(G)$ is dense in $L^2(G)$, so $Q$ is dense in $L^2(G)$. Put $Q$ in a sequence, and leave out each element that is a linear combination of the elements before it. Then apply the method of Gram and Schmidt. The result is a countable orthonormal system with a dense span, so it is complete.
:::

::: solution exr:pewe-infinite-torus
An element of $G$ is a sequence $z = (z_1, z_2, \dots)$ in $S^1$. For $m = (m_1, \dots, m_r) \in \mathbb{Z}^r$ the function $\chi_m(z) = z_1^{m_1} \cdots z_r^{m_r}$ is a continuous homomorphism $G \to U(1)$. Products and conjugates of such functions are again of this kind, and they separate the points of $G$. So their span is dense in $C(G)$ by @thm:sw-complex, and it is dense in $L^2(G)$.

$G$ is abelian, so each irreducible representation has dimension $1$. If one of them were not isomorphic to a $\chi_m$, then its character would be orthogonal to all $\chi_m$, and it would be $0$. This is a contradiction. So $\widehat G$ is the set of the $\chi_m$, for all $r$.

A representation $V$ of finite dimension is a sum of finitely many $\chi_m$. So there is $r$ such that only the coordinates $z_1, \dots, z_r$ act on $V$. The element with $z_{r+1} = -1$ and all other coordinates $1$ acts as the identity. So $V$ is not faithful.
:::

::: solution exr:pewe-even
If $\varphi$ is a coefficient of a representation $V$ of $SO(3)$, then $\varphi \circ \rho$ is a coefficient of the representation of $SU(2)$ on $V$ through $\rho$. It is even because $\rho(-g) = \rho(g)$. The map is injective because $\rho$ is surjective.

Let $\psi \in \mathcal{R}(SU(2))$ be even, and write $\psi = \sum_m \psi_m$ with $\psi_m \in \mathcal{M}(V_m)$. As $-I$ acts on $V_m$ by $(-1)^m$, we have $\psi_m(-g) = (-1)^m\psi_m(g)$. So $0 = \psi(g) - \psi(-g) = 2\sum_{m \text{ odd}} \psi_m(g)$. The $\psi_m$ are pairwise orthogonal, so $\psi_m = 0$ for odd $m$. For even $m$ the representation $V_m$ comes from a representation of $SO(3)$, so $\psi_m = \varphi_m \circ \rho$ with $\varphi_m \in \mathcal{R}(SO(3))$. Hence $\psi = \big( \sum_m \varphi_m \big) \circ \rho$.

In the same way an odd function in $\mathcal{R}(SU(2))$ is a sum of coefficients of the $V_m$ with odd $m$, and all these coefficients are odd. So exactly the $V_m$ with odd $m$, of even dimension, occur.
:::

::: solution exr:pewe-limit
By @lem:pewe-small-kernel there is for each $j \ge 1$ a representation $U_j$ whose kernel is contained in the ball of radius $\frac1j$ about $e$. Let $N_j$ be the kernel of $U_1 \oplus \dots \oplus U_j$. These are closed normal subgroups with $N_j \supseteq N_{j+1}$, and $\bigcap_j N_j = \{e\}$. With an invariant scalar product we get an injective continuous homomorphism from $G/N_j$ to a unitary group. $G/N_j$ is compact, so this is a homeomorphism onto its image, which is a closed subgroup and a compact Lie group (@thm:gsub-closed-subgroup).

Let $L$ be the group of the sequences in the exercise, as a subspace of the product of the groups $G/N_j$. The map $\Phi(g) = (gN_1, gN_2, \dots)$ is a continuous homomorphism to $L$. Its kernel is $\bigcap_j N_j = \{e\}$, so $\Phi$ is injective.

$\Phi$ is surjective: let $(x_j) \in L$. Each $x_j$ is a coset of $N_j$, so it is a nonempty compact subset of $G$. That $x_{j+1}$ goes to $x_j$ means $x_{j+1} \subseteq x_j$. So $x_1 \supseteq x_2 \supseteq \cdots$ are nonempty compact sets, and their intersection contains some $g$. Then $gN_j = x_j$ for all $j$.

So $\Phi$ is a continuous bijection from a compact space to a Hausdorff space. Its inverse is continuous.
:::

::: solution exr:pewe-uniform
Let the sequence be uniformly distributed, and let $\varphi$ be a coefficient of a nontrivial irreducible representation. Then $\int_G \varphi \, dg = 0$, because $\varphi$ is orthogonal to the constants. So the means of $\varphi(x_n)$ tend to $0$.

Conversely, let the means tend to $0$ for all these $\varphi$. For the constant $1$ all means are $1$. Each $\psi \in \mathcal{R}(G)$ is a linear combination of $1$ and of functions $\varphi$ of this kind, so $\frac1N\sum_{n \le N} \psi(x_n) \to \int_G \psi \, dg$. For $f \in C(G)$ and $\varepsilon > 0$ choose $\psi \in \mathcal{R}(G)$ with $\lVert f - \psi \rVert_\infty \le \varepsilon$ (@thm:pewe-peter-weyl). Then
$$ \Big| \frac1N\sum_{n \le N} f(x_n) - \int_G f \, dg \Big| \le 2\varepsilon + \Big| \frac1N\sum_{n \le N} \psi(x_n) - \int_G \psi \, dg \Big| , $$
and the right side is less than $3\varepsilon$ for large $N$.

For $x = e^{i\alpha} \in U(1)$ and $m \ne 0$ we need the means of $x^{mn}$. If $x^m \ne 1$, then $\big| \sum_{n \le N} x^{mn} \big| \le 2/|x^m - 1|$, and the means tend to $0$. If $x^m = 1$, then all means are $1$. So $x, x^2, x^3, \dots$ is uniformly distributed exactly if $x$ is not a root of unity, that is, if $\frac\alpha{2\pi}$ is irrational.
:::

::: solution exr:pewe-dense
1\. The powers of $x$ commute with each other. If they were dense, then all elements of $SU(2)$ would commute, by continuity. But $ij = k$ and $ji = -k$.

2\. We have $(3 + 4i)^2 = -7 + 24i = (3 + 4i) + 5(-2 + 4i)$. Let $(3 + 4i)^n = (3 + 4i) + 5u$, where $u$ has whole coordinates. Then
$$ (3 + 4i)^{n+1} = (3 + 4i)^2 + 5u(3 + 4i) = (3 + 4i) + 5\big( -2 + 4i + u(3 + 4i) \big) . $$
So by induction all $(3 + 4i)^n - (3 + 4i)$ with $n \ge 1$ have coordinates divisible by $5$. If $a^n = 1$ with $n \ge 1$, then $(3 + 4i)^n = 5^n$ would have coordinates divisible by $5$, and so would $3 + 4i$. This is false.

So $a = e^{i\alpha}$ is not a root of unity. By @exr:pewe-uniform its powers are uniformly distributed on the circle $C_i = \{\cos t + i\sin t\}$, and so they are dense in it. The same calculation with $j$ in place of $i$ shows that the powers of $b$ are dense in $C_j = \{\cos t + j\sin t\}$.

Let $H$ be the closure of the set of all products of powers $a^n$ and $b^n$ with $n \in \mathbb{Z}$. This set is a subgroup, so $H$ is a closed subgroup, and it is a Lie group (@thm:gsub-closed-subgroup). It contains $C_i$ and $C_j$. So its Lie algebra contains $i$ and $j$ and also $[i, j] = ij - ji = 2k$. This is the whole Lie algebra of $SU(2)$, so $H$ contains a neighborhood of $1$. Hence $H$ is open. It is also closed, and $SU(2) = S^3$ is connected. So $H = SU(2)$. Negative powers are not necessary, because $a^{-1}$ and $b^{-1}$ are limits of positive powers.
:::

::: solution exr:pewe-tannaka
*Step 1: sums and fixed vectors.* The inclusions of $V$ and $V'$ in $V \oplus V'$ are $G$-maps. So $u_{V \oplus V'} = u_V \oplus u_{V'}$. If each $g \in G$ acts as the identity on $W$, then each $w \in W$ gives a $G$-map $\mathbb{C} \to W$, $c \mapsto cw$. So $u_Ww = w$, and $u_W = I$.

*Step 2: $u_V$ is unitary.* Choose an invariant scalar product on $V$. The map $s \colon \overline V \otimes V \to \mathbb{C}$, $s(\bar v \otimes w) = \langle v, w \rangle$, is linear, and it is a $G$-map. So
$$ \langle u_Vv, u_Vw \rangle = s\big( u_{\overline V}\bar v \otimes u_Vw \big) = s\big( u_{\overline V \otimes V}(\bar v \otimes w) \big) = u_{\mathbb{C}}\,s(\bar v \otimes w) = \langle v, w \rangle . $$

*Step 3: $u_V = \rho(g)$ for some $g$.* Here $\rho \colon G \to U(V)$ is the representation. Let $K = \rho(G)$ and $u = u_V$, and suppose that $u \notin K$. Then $K$ and $Ku$ are disjoint compact subsets of $U(V)$. The function that is $0$ on $K$ and $1$ on $Ku$ is continuous on $K \cup Ku$. By @thm:sw-complex there is a polynomial $F$ in the matrix entries and their conjugates such that $|F| \le \frac14$ on $K$ and $|F - 1| \le \frac14$ on $Ku$.

As in the proof of @prop:pewe-algebra there is a sum $W$ of tensor products of copies of $V$ and $\overline V$ and of trivial representations $\mathbb{C}$, and there are $p, q \in W$, such that
$$ F(x) = \langle p, x_Wq \rangle \qquad \text{for all } x \in U(V) . $$
Here $x_W$ is the map on $W$ that we get from $x$ on $V$, $\bar x$ on $\overline V$ and $1$ on $\mathbb{C}$. For $x = \rho(g)$ this is $g|_W$. For $x = u$ it is $u_W$, by the assumptions and Step 1. So for $x = \rho(g)u$ it is $g|_Wu_W$.

The mean $P = \int_G g|_W \, dg$ is the projection onto the space $W^G$ of the fixed vectors, and it is a $G$-map. So $Pu_W = u_WP$, and $u_WP = P$ by Step 1. Hence
$$ \int_G F(\rho(g)u) \, dg = \langle p, Pu_Wq \rangle = \langle p, Pq \rangle = \int_G F(\rho(g)) \, dg . $$
The left side has a distance of at most $\frac14$ from $1$, and the right side has a distance of at most $\frac14$ from $0$. This is a contradiction. So $u_V \in \rho(G)$.

*Step 4: one $g$ for all $V$.* For each $V$ let $K_V$ be the set of all $g \in G$ with $g|_V = u_V$. It is closed, and it is not empty by Step 3. By Step 1 $K_{V_1} \cap \dots \cap K_{V_r} = K_{V_1 \oplus \dots \oplus V_r}$, so finitely many of these sets have a common point. As $G$ is compact, all of them have a common point $g$. Then $u_V = g|_V$ for all $V$.

*Uniqueness.* If $g$ and $g'$ have this property, then $g^{-1}g'$ acts as the identity on each $V$. So $g = g'$ by part 3 of @thm:pewe-peter-weyl.
:::

::: solution exr:pewe-planes
Let $h$ be one step, and $T = \operatorname{tr} h = n - 2a$. The law of $h$ does not change if we conjugate $h$ by an element of $O(n)$. We take $n \ge 10$.

1\. The mean of $h$ on $\mathbb{C}^n$ commutes with $O(n)$. A matrix that commutes with all diagonal matrices with entries $\pm 1$ is diagonal. If it commutes with the permutation matrices too, it is a scalar. So the mean is $r_1I$ with $r_1 = 1 - \frac{2a}n$. The steps are independent, so the mean of the product is $r_1^mI$, and its trace $nr_1^m$ is the mean of $T_m$.

2\. Identify $\mathbb{C}^n \otimes \mathbb{C}^n$ with the $n \times n$ matrices $X$, where $h$ acts by $hXh^{\top}$. The trace of this action is $T^2$. The three invariant parts are $\mathbb{C}I$, the antisymmetric matrices $\Lambda$ and the symmetric matrices $S$ of trace $0$. Let $Q$ be the mean of the action of $h$.

*$Q$ is a scalar on $\Lambda$.* The diagonal matrix with the entries $\varepsilon_i = \pm 1$ multiplies $E_{ij} - E_{ji}$ by $\varepsilon_i\varepsilon_j$. These functions of $\varepsilon$ are different for different pairs $i < j$. So $Q$ is diagonal in this basis. The permutation matrices permute the basis up to sign, so all diagonal entries are equal.

*$Q$ is a scalar on $S$.* In the same way $Q$ is a scalar $s$ on the span of the $E_{ij} + E_{ji}$ with $i < j$. The turn by $45^\circ$ in the plane of the first two coordinates takes $E_{11} - E_{22}$ to $E_{12} + E_{21}$. So $Q = s$ on $E_{11} - E_{22}$ too, and by permutations on each $E_{ii} - E_{jj}$. These matrices span the diagonal matrices of trace $0$.

*The scalars.* The eigenvalues of $h$ are $e^{i\theta}$, $e^{-i\theta}$ and $n - 2$ times $1$. The traces on $\Lambda$ and $S$ are the sums of products of two eigenvalues. With $d_\Lambda = \frac{n(n-1)}2$ and $d_S = \frac{(n-1)(n+2)}2$ they are $d_\Lambda - 2(n - 2)a$ and
$$ d_S - 2(1 - \cos 2\theta) - 2(n - 2)a = d_S - 2a(n + 2 - 2a) , $$
because $1 - \cos 2\theta = 2\sin^2\theta = 2a(2 - a)$. So the scalars are
$$ r_\Lambda = 1 - \frac{4a(n - 2)}{n(n - 1)} , \qquad r_S = 1 - \frac{4a(n + 2 - 2a)}{(n - 1)(n + 2)} , $$
and the mean of $T_m^2$ is $1 + d_\Lambda r_\Lambda^m + d_Sr_S^m$.

3\. *A bound for the variance.* We have $r_1^2 = 1 - \frac{4a}n + \frac{4a^2}{n^2}$ and $0 < a \le 2$. A calculation gives
$$ r_\Lambda - r_1^2 = \frac{4a}{n(n - 1)} - \frac{4a^2}{n^2} \le \frac{16}{n^2} , \qquad r_S - r_1^2 = -\frac{4a}{n(n - 1)} + \frac{8a^2}{(n - 1)(n + 2)} - \frac{4a^2}{n^2} \le \frac{16}{n^2} . $$
For $n \ge 10$ the numbers $r_1$, $r_\Lambda$ and $r_S$ are positive. So both $r_\Lambda^m$ and $r_S^m$ are at most
$$ r_1^{2m}\Big( 1 + \frac{16}{n^2r_1^2} \Big)^m \le r_1^{2m}\exp\Big( \frac{16m}{n^2r_1^2} \Big) . $$
As $m \le \frac{n\log n}{2a}$, the exponent tends to $0$ as $n \to \infty$. Let $M_n = nr_1^m$ be the mean of $T_m$. As $d_\Lambda + d_S = n^2 - 1$, the variance of $T_m$ is at most $1 + \delta_nM_n^2$ with $\delta_n \to 0$.

*The mean.* We have $\log M_n = \log n + m\log(1 - \frac{2a}n) = \log n - \frac{2am}n + O(\frac m{n^2})$. By the choice of $m$ this tends to $c$. So $M_n \to e^c$.

*Haar measure.* For random $g \in SO(n)$ with this law, multiply from the left by a diagonal matrix with $-1$ in two places. This shows that $g_{ii}$ has the mean $0$, and so has $g_{ii}g_{jj}$ for $i \ne j$. The mean of $g_{ii}^2$ is $\frac1n$. So the trace has the mean $0$ and the variance $1$.

*The test.* Let $A$ be the set of the rotations with trace greater than $\frac12M_n$. By Chebyshev's inequality $\mu_{SO(n)}(A) \le 4/M_n^2$. The probability that $T_m \le \frac12M_n$ is at most $4(1 + \delta_nM_n^2)/M_n^2$. So the distance is at least $1 - \frac8{M_n^2} - 4\delta_n$, and this tends to $1 - 8e^{-2c}$.
:::

::: solution exr:pewe-sixty
By @eq:pewe-chi $(2l + 1)r_l = \sin((2l + 1)30^\circ)/\sin 30^\circ$. These numbers repeat with the period $6$: $1, 2, 1, -1, -2, -1$. So the factors for $l = 0, \dots, 11$ are
$$ 1, \; \tfrac23, \; \tfrac15, \; -\tfrac17, \; -\tfrac29, \; -\tfrac1{11}, \; \tfrac1{13}, \; \tfrac2{15}, \; \tfrac1{17}, \; -\tfrac1{19}, \; -\tfrac2{21}, \; -\tfrac1{23} . $$
For $n = 1$ the sum $B_1 = \sum_{l \ge 1} ((2l + 1)r_l)^2$ is infinite, and there is no bound. The function `Bound` gives the other values:

| $n$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\frac12\sqrt{B_n}$ | $0.7566$ | $0.4483$ | $0.2965$ | $0.1975$ | $0.1317$ | $0.0878$ | $0.0585$ | $0.0390$ | $0.0260$ |

So by the bound the distance is at most $0.05$ after $9$ turns. With turns by $90^\circ$ it is $0.0606$ after three turns and $0.0190$ after four, so four turns are enough. The reason is the factor $r_1$, which is $\frac23$ for $60^\circ$ and $\frac13$ for $90^\circ$.
:::

::: solution exr:pewe-lean
The sum $s = \sum_g \rho(g)v$ is fixed by each $h \in G$, because $hg$ runs over all elements of $G$ with $g$. So $s = 0$, and $\sum_g f(\rho(g)v) = f(s) = 0$. For $V$ irreducible and nontrivial and $f(w) = \langle u, w \rangle$ this says that the mean of the matrix coefficient $\langle u, gv \rangle$ is $0$.

```lean
import Mathlib.Basic.Complex.Basic
import Mathlib.RepresentationTheory.Basic

example {G V : Type*} [Group G] [Fintype G] [AddCommGroup V] [Module ℂ V]
    (ρ : Representation ℂ G V) (h0 : ∀ w, (∀ g, ρ g w = w) → w = 0)
    (f : V →ₗ[ℂ] ℂ) (v : V) : ∑ g, f (ρ g v) = 0 := by
  have h : ∑ g, ρ g v = 0 := by
    apply h0
    intro k
    rw [map_sum, ← Equiv.sum_comp (Equiv.mulLeft k) (fun g => ρ g v)]
    simp [map_mul]
  rw [← map_sum, h, map_zero]
```
:::
