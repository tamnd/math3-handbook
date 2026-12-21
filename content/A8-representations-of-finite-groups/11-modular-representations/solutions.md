---
title: Solutions
---

## Check yourself

::: answer chk:modr-opening
1. Yes. Over $\mathbb{F}_5$ the sum $3$ of $u$ is not $0$, so $u \notin V_0$, and $k^3 = L \oplus V_0$ as for $p = 2$. This also follows from @thm:msk-maschke, since $5 \nmid 6$.
2. By part 3 of @prop:modr-cyclic-p, a vector spans $J_3$ exactly when it is not in $\ker N^2$. So $3^3 - 3^2 = 18$ vectors span $J_3$.
3. By the proof of part 3 of @prop:modr-cyclic-p, a submodule of dimension $1$ is $\ker N$, the line spanned by $x - 1$. Over $\mathbb{F}_2$ the other two nonzero vectors, $1$ and $x$, are moved by $g$.
:::

::: answer chk:modr-indecomposable
1. By part 2 of @prop:modr-p-group, $J = I$ has dimension $4 - 1 = 3$. A basis is $a - 1$, $b - 1$ and $ab - 1$, the elements $g - 1$ for $g \ne 1$.
2. The ideal $P_1 = k[G]e$ has the basis $e, se$, so it has dimension $2$. The ideal $k[G](1 - e) \cong M_2(\mathbb{F}_2)$ has dimension $4$, and it is the sum of two copies of the plane $V_0$. So $6 = 2 + 2 \cdot 2$.
3. The subgroup $P = \langle g^2 \rangle$ has order $3$ and is normal. So it acts as the identity on each simple module, and the simple modules are those of $G/P \cong C_2$. Since $2$ is invertible in $\mathbb{F}_3$, $k[C_2] = k\frac{1 + h}{2} \times k\frac{1 - h}{2}$ for the generator $h$ of $C_2$. So there are two simple modules, both of dimension $1$: on one, $g$ acts as $1$, and on the other as $-1$.
:::

::: answer chk:modr-count
1. The classes of $A_4$ are those of $1$, $(1\,2)(3\,4)$, $(1\,2\,3)$ and $(1\,3\,2)$, of orders $1, 2, 3, 3$. The $3$-regular classes are those of $1$ and $(1\,2)(3\,4)$.
2. The element $g$ has the order $6$, and $g^2 = (1\,3\,2)$, $g^3 = (4\,5)$, $g^4 = (1\,2\,3)$. For $p = 2$, $g_p = (4\,5)$ and $g_{p'} = (1\,2\,3)$. For $p = 3$, $g_p = (1\,2\,3)$ and $g_{p'} = (4\,5)$. In both cases the two factors are powers of $g$, so they commute.
3. The classes of $S_5$ have the cycle types $1^5$, $2\,1^3$, $3\,1^2$, $2^2\,1$, $4\,1$, $3\,2$ and $5$, of orders $1, 2, 3, 2, 4, 6, 5$. All but the $5$-cycles are $5$-regular. So there are $6$ simple modules by @thm:modr-number-simples.
:::

::: answer chk:modr-brauer
1. Here $\varphi_V(1) = \dim V = 2$, and each $g$ has the eigenvalue $1$ twice, so $\varphi_V(g) = 2$. The trace of $1$ is $1 + 1 = 0$ in $\mathbb{F}_2$, so the trace does not see the dimension.
2. Here $a = 0$, $m = 8$ and $P = \Phi_8 = x^4 + 1$. Modulo $3$, $x^4 + 1 = (x^2 + x + 2)(x^2 + 2x + 2)$, since the product is $x^4 + 3x^3 + 6x^2 + 6x + 4$. Both factors are irreducible, since they have no root in $\mathbb{F}_3$. So $F = \mathbb{F}_9$.
3. Then every element is $p$-regular, so a Brauer character is defined on all of $G$. By @prop:modr-reduction-character, $\varphi_{\bar\rho} = \chi_\rho$ on all of $G$: the Brauer character of a reduction is the ordinary character.
:::

::: answer chk:modr-decomposition
1. The degrees are $1, 1, 2, 3, 3$. The row of $1$ is $(1, 0)$, so $\dim S_1 = 1$. The row of $\chi_2$ is $(0, 1)$, so $\dim V_0 = 2$. The rows of $\chi_3$ and $\chi_3'$ check this: $3 = 1 + 2$.
2. Evaluate $\chi(g) = \sum_j d_{\chi j}\varphi_j(g)$ at $g = 1$, and use $\varphi_j(1) = \dim S_j$.
3. The group $C_3$ has one simple module in characteristic $3$, the trivial one, by @prop:modr-p-group. Each of the three characters has degree $1$ and reduces to it. So $D$ is a column of three entries $1$.
:::

::: answer chk:modr-cartan
1. There is one simple module, the trivial one, and $P_1 = k[G]$ has $4$ trivial composition factors. So $C = (4)$. Also $D$ is a column of four entries $1$, and $D^{\mathsf T}D = (4)$.
2. With $C = \operatorname{diag}(2, 1)$, $\dim P_1 = 2 \cdot 1 = 2$ and $\dim P_{V_0} = 1 \cdot 2 = 2$. Then $n_1\dim P_1 + n_{V_0}\dim P_{V_0} = 1 \cdot 2 + 2 \cdot 2 = 6 = |S_3|$.
3. The columns of $D_{S_4, 3}$ are $(1, 0, 1, 0, 0)$, $(0, 1, 1, 0, 0)$, $(0, 0, 0, 1, 0)$ and $(0, 0, 0, 0, 1)$. Their dot products give
$$ C_{S_4, 3} = \begin{pmatrix} 2 & 1 & 0 & 0 \\ 1 & 2 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}, $$
with $\det C = 3$. The dimensions of the $P_j$ are $3, 3, 3, 3$, and $1 \cdot 3 + 1 \cdot 3 + 3 \cdot 3 + 3 \cdot 3 = 24$.
:::

::: answer chk:modr-blocks
1. One. By part 1 of @prop:modr-cyclic-p, $k[C_p] \cong k[x]/((x - 1)^p)$. An idempotent $f$ of this ring is $f(1) + (x - 1)q$, with $f(1)$ equal to $0$ or $1$. Then $f$ or $1 - f$ is nilpotent and idempotent, so it is $0$. So $1$ is the only primitive central idempotent.
2. Here $|A_4| = 4 \cdot 3$, and the degrees are $1, 1, 1, 3$. Only the character of degree $3$ has $3 \mid \chi(1)$, so it is the only one of defect zero.
3. Its degree is $1$, and $p^a \ge p$ does not divide $1$. So the condition of @thm:modr-defect-zero fails for it.
:::

## Exercises

::: solution exr:modr-s3-simples
By @sec:modr-indecomposable, $J = kN$, so $B = k[G]/J$ is semisimple of dimension $5$. Each simple module $S$ gives a factor $M_n(E)$ of $B$, where $E = \operatorname{End}_{k[G]}(S)^{\mathrm{op}}$ and $n = \dim_E S$, by @thm:artw-artin-wedderburn. This factor has dimension $n^2\dim_k E \ge 1$. The trivial module gives a factor of dimension $1$. The matrices of $S_3$ on $V_0$ span $M_2(\mathbb{F}_2)$, so every endomorphism of $V_0$ commutes with all of $M_2(\mathbb{F}_2)$ and is a scalar. So $V_0$ gives the factor $M_2(\mathbb{F}_2)$, of dimension $4$. Since $1 + 4 = 5$, there is no room for a third factor, and so no third simple module.
:::

::: solution exr:modr-a4-regular
The classes of $A_4$ are those of $1$, $(1\,2)(3\,4)$, $(1\,2\,3)$ and $(1\,3\,2)$, of sizes $1, 3, 4, 4$ and orders $1, 2, 3, 3$. The $2$-regular classes are those of orders $1, 3, 3$, three classes. The $3$-regular classes are those of orders $1, 2$, two classes. So there are $2$ simple $\overline{\mathbb{F}}_3[A_4]$-modules by @thm:modr-number-simples. They are the trivial module and the reduction of the character of degree $3$, which is simple by @thm:modr-defect-zero, since $3 \mid 3$.
:::

::: solution exr:modr-c3-radical
By part 2 of @prop:modr-p-group, $J = I$ has the basis $g - 1$, $g^2 - 1$. Since $3 = 0$ in $\mathbb{F}_3$,
$$ (g - 1)^2 = g^2 - 2g + 1 = g^2 + g + 1 = (g^2 - 1) + (g - 1) . $$
So $g - 1$ and $(g - 1)^2$ lie in $J$, and they are the images of the basis $g - 1$, $g^2 - 1$ under the matrix $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, which is invertible. So they are a basis of $J$.
:::

::: solution exr:modr-c7
Modulo $2$, $x^7 - 1 = (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1)$, a product of distinct irreducible factors. So by the Chinese remainder theorem $\mathbb{F}_2[C_7] \cong \mathbb{F}_2[x]/(x^7 - 1)$ is the product of the three fields $\mathbb{F}_2$, $\mathbb{F}_2[x]/(x^3 + x + 1)$ and $\mathbb{F}_2[x]/(x^3 + x^2 + 1)$. These fields, with $g$ acting as $x$, are the three simple modules.

On the trivial module, $\varphi(g) = 1$. On the second module, extended to $F = \mathbb{F}_2[x]/(x^3 + x + 1)$, the eigenvalues of $g$ are the roots $\bar x, \bar x^2, \bar x^4$ of $x^3 + x + 1$. So $\varphi(g) = \zeta + \zeta^2 + \zeta^4 = (-1 + i\sqrt 7)/2$. The third polynomial is the reverse of the second, so its roots are the inverses $\bar x^6, \bar x^5, \bar x^3$. So $\varphi(g) = \zeta^3 + \zeta^5 + \zeta^6 = (-1 - i\sqrt 7)/2$.

To check the values, let $\eta = \zeta + \zeta^2 + \zeta^4$ and $\eta' = \zeta^3 + \zeta^5 + \zeta^6$. Then $\eta + \eta' = -1$, and $\eta\eta' = 3 + (\zeta + \dots + \zeta^6) = 2$. So $\eta$ and $\eta'$ are the roots of $x^2 + x + 2$, and $\operatorname{Im}\eta = \sin\frac{2\pi}{7} + \sin\frac{4\pi}{7} - \sin\frac{6\pi}{7} > 0$.
:::

::: solution exr:modr-cyclic-snf
Let $V$ be a finite dimensional $k[G]$-module. Let $x$ act on $V$ as $g$. This makes $V$ a finitely generated $k[x]$-module, and its $k[x]$-submodules are its $k[G]$-submodules. By A4, @thm:snf-elementary, $V \cong \bigoplus_i k[x]/(q_i^{e_i})$ with monic irreducible $q_i$, and the list of the $q_i^{e_i}$ is unique up to order. By part 1 of @prop:modr-cyclic-p, $(x - 1)^p$ kills $V$, so it kills each summand, and $q_i^{e_i}$ divides $(x - 1)^p$. So $q_i = x - 1$ and $e_i \le p$, and the summand is $J_{e_i}$. Two $k[G]$-modules are isomorphic exactly when they are isomorphic as $k[x]$-modules. So the numbers of summands $J_j$ are unique.
:::

::: solution exr:modr-p-group-count
The orbits of $G$ on $V$ have sizes that divide $|G|$, so each size is $1$ or a multiple of $p$. The fixed vectors are the orbits of size $1$. So the number of fixed vectors is $|V| = p^d$ modulo $p$, which is $0$ since $d \ge 1$. As $0$ is fixed, there are at least $p - 1 \ge 1$ nonzero fixed vectors.

Now let $k$ have characteristic $p$, and let $S$ be a simple $k[G]$-module. Take $s \ne 0$ in $S$, and let $V$ be the $\mathbb{F}_p$-span of the finite set $Gs$. It is a finite $\mathbb{F}_p$-space, not $0$, and $G$ maps it into itself. So it has a fixed vector $v \ne 0$. The space $S^G$ of the fixed vectors of $S$ is a submodule, and $v \in S^G$. So $S^G = S$, and $G$ acts on $S$ as the identity. Then each line of $S$ is a submodule, so $\dim S = 1$, and $S$ is the trivial module.
:::

::: solution exr:modr-s3-reduction
Each $v \in \mathbb{Z}^3$ is $(v - (\sum_i v_i)e_3) + (\sum_i v_i)e_3$, so $\mathbb{Z}^3 = L \oplus \mathbb{Z}e_3$. Thus $L/pL$ maps injectively into $\mathbb{F}_p^3$, onto the plane $V_0$ of sum $0$. Its character is $\chi_2$.

For $p = 3$, $u = (1, 1, 1)$ lies in $V_0$, and $0 \subset ku \subset V_0$ is a composition series, since both factors have dimension $1$. The group acts on $ku$ as the identity. On $V_0/ku$, the vector $(1, -1, 0)$ is a basis. The transposition $(1\,2)$ sends it to its negative. The $3$-cycle sends it to $(0, 1, -1)$ or $(-1, 0, 1)$, which differ from it by $-u$ or $u$, since $3 = 0$. So $V_0/ku$ is the sign module. The factors $1$ and $\operatorname{sgn}$ give the row $(1, 1)$ of $\chi_2$ in $D_{S_3, 3}$.

For $p = 2$, $L/2L \cong V_0$ is simple by @sec:modr-opening. This gives the row $(0, 1)$ of $\chi_2$ in $D_{S_3, 2}$.
:::

::: solution exr:modr-coprime-brauer
Since $p \nmid |G|$, every element is $p$-regular. By @cor:modr-coprime, each simple module $S_j$ is $\bar\chi$ for exactly one $\chi \in \operatorname{Irr}(G)$. By @prop:modr-reduction-character, $\varphi_j = \chi$ on all of $G$. So $\varphi_j$ is an irreducible character, and $\varphi_1, \dots, \varphi_l$ are distinct irreducible characters.

Let $V$ be a $k[G]$-module. By @thm:msk-maschke, $V \cong S_1^{m_1} \oplus \dots \oplus S_l^{m_l}$, so $\varphi_V = \sum_j m_j\varphi_j$. By the orthogonality relations of Chapter 3, $m_j = \langle \varphi_V, \varphi_j \rangle$. So $\varphi_V$ determines the numbers $m_j$, and so $V$ up to isomorphism.
:::

::: solution exr:modr-cyclic-cartan
Write $G = P \times H$ with $P \cong C_p$ and $H \cong C_m$. By part 3 of @prop:modr-p-group, $P$ acts as the identity on each simple module, so the simple modules are those of $H$. Since $p \nmid m$, the polynomial $x^m - 1$ has $m$ distinct roots in $k$, and $k[H] \cong k[x]/(x^m - 1) \cong k^m$. So there are $l = m$ simple modules $S_\lambda$, all of dimension $1$, with $P$ acting as $1$ and a generator $h$ of $H$ acting as an $m$th root of unity $\lambda$. This agrees with @thm:modr-number-simples: the $p$-regular elements are those of $H$.

The irreducible characters are the $pm$ products $\alpha \times \psi$ with $\alpha \in \operatorname{Irr}(P)$ and $\psi \in \operatorname{Irr}(H)$, all of degree $1$. The reduction of $\alpha \times \psi$ is $S_\lambda$ with $\lambda = \theta(\psi(h))$, since $\theta(\alpha(a))$ is a $p$th root of unity in characteristic $p$, so it is $1$. So $D$ has $pm$ rows with one entry $1$ each, and the column of each $S_\lambda$ has $p$ entries $1$. Then $C = D^{\mathsf T}D = pI_m$.

Directly, let $e_\lambda \in k[H]$ be the idempotent that acts as $1$ on $S_\lambda$ and as $0$ on the others. Then $P_\lambda = k[G]e_\lambda \cong k[P] \otimes S_\lambda$ has dimension $p$, and all its $p$ composition factors are $S_\lambda$, as @thm:modr-cdc predicts.
:::

::: solution exr:modr-klein
Put $X = a - 1$ and $Y = b - 1$. Then $X(u, w) = (0, u)$ and $Y(u, w) = (0, Nu)$. So $X^2 = Y^2 = XY = YX = 0$. In characteristic $2$ this gives $a^2 = 1 + 2X + X^2 = 1$, $b^2 = 1$ and $ab = 1 + X + Y = ba$. So $V$ is a $k[G]$-module.

Let $\phi(u, w) = (Au + Bw, S u + Tw)$ be a linear map. It commutes with $a$ and $b$ exactly when it commutes with $X$ and $Y$. Now $X\phi(u, w) = (0, Au + Bw)$ and $\phi X(u, w) = (Bu, Tu)$. These agree for all $u, w$ exactly when $B = 0$ and $A = T$. Then $Y\phi(u, w) = (0, NTu)$ and $\phi Y(u, w) = (0, TNu)$, so $TN = NT$.

Let $v = e_n$, so that $v, Nv, \dots, N^{n-1}v$ is a basis. Write $Tv = q(N)v$ for a polynomial $q$. Then $TN^iv = N^iTv = q(N)N^iv$ for each $i$, so $T = q(N)$. So each endomorphism has the form $(u, w) \mapsto (Tu, Tw + Su)$ with $T$ a polynomial in $N$, and each $S$ occurs.

Let $E$ be such an endomorphism with $E^2 = E$. Then $E^2(u, w) = (T^2u, T^2w + (ST + TS)u)$, so $T^2 = T$. Write $T = c_0 + c_1N + \dots$ with $c_i \in k$. Then $c_0^2 = c_0$. If $c_0 = 0$, then $T$ is nilpotent, and $T = T^{2^r} = 0$ for large $r$. If $c_0 = 1$, then $T$ is invertible, and $T^2 = T$ gives $T = 1$. If $T = 0$, then $E^2 = 0$, so $E = 0$. If $T = 1$, then $E^2(u, w) = (u, w + 2Su) = (u, w)$, so $E = 1$. A decomposition $V = V_1 \oplus V_2$ with $V_1, V_2 \ne 0$ would give a projection $E \ne 0, 1$. So $V$ is indecomposable, of dimension $2n$.
:::

::: solution exr:modr-abelian-count
Let $P$ be the set of the elements of $p$-power order and $H$ the set of the $p$-regular elements. Since $G$ is abelian, both are subgroups, and $g \mapsto (g_p, g_{p'})$ gives $G = P \times H$, with $p \nmid |H|$.

By part 3 of @prop:modr-p-group, $P$ acts as the identity on each simple $k[G]$-module. So the simple $k[G]$-modules are the simple $k[H]$-modules, made into $k[G]$-modules through $G \to G/P \cong H$. By @thm:msk-maschke, $k[H]$ is semisimple. It is commutative, and $k$ is algebraically closed, so by @cor:artw-closed it is a product of copies of $k$, one for each simple module. So there are $\dim k[H] = |H|$ simple modules.

In an abelian group each class is one element. So the number of $p$-regular classes is $|H|$, and the two numbers agree.
:::

::: solution exr:modr-defect-column
Let $\psi \in \operatorname{Irr}(G)$ with $\psi \ne \chi$. By @thm:modr-defect-zero, $\psi$ is not in the block of $\chi$. The factors of $\bar\psi$ lie in the block of $\psi$, and $S$ lies in the block of $\chi$. So $d_{\psi S} = 0$. Since $\bar\chi = S$, $d_{\chi S} = 1$. So the column of $S$ is $1$ in the row of $\chi$ and $0$ elsewhere.

In the proof of @thm:modr-defect-zero, $k[G]\bar e \cong M_n(k)$. As a left module this is $S^n$, and $S \cong k[G]\varepsilon$ for the idempotent $\varepsilon$ that maps to $E_{11}$. So $S$ is a principal indecomposable module with the top $S$, and $P_S = S$ by the uniqueness in @prop:jrad-pim-simple. Then $c_{SS} = 1$ and $c_{TS} = 0$ for $T \ne S$. The column of $S$ in $D$ has the dot product $1$ with itself and $0$ with each other column, so $D^{\mathsf T}D$ gives the same entries.

For $S_3$ at $p = 2$, $|G|_2 = 2$ divides $\chi_2(1) = 2$. The elements of even order are the transpositions, and $\chi_2((1\,2)) = 0$.
:::

::: solution exr:modr-a4-cartan
Here $n = 12$, $\zeta = e^{2\pi i/12}$ and $P = \Phi_{12} = x^4 - x^2 + 1 \equiv (x^2 + x + 1)^2$ modulo $2$. So $F = \mathbb{F}_4$. Let $r = (1\,2\,3)$. By @sec:modr-count, the simple modules are $S_0, S_1, S_2$, of dimension $1$, with $V_4$ acting as $1$ and $r$ as $\omega^j$ on $S_j$. Choose $\omega$ so that $\iota(\omega) = \varepsilon = e^{2\pi i/3}$. On the $2$-regular classes of $1$, $r$ and $r^2$, the Brauer characters are $\varphi_j = (1, \varepsilon^j, \varepsilon^{2j})$.

The irreducible characters are $\lambda_0, \lambda_1, \lambda_2$ of degree $1$, through $A_4/V_4 \cong C_3$, and $\psi$ of degree $3$. On these classes, $\lambda_j = \varphi_j$, and $\psi = (3, 0, 0) = \varphi_0 + \varphi_1 + \varphi_2$, since $1 + \varepsilon + \varepsilon^2 = 0$. So
$$ D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 1 & 1 \end{pmatrix}, \qquad C = D^{\mathsf T}D = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}, $$
with $\det C = 4$. Each $P_j$ has dimension $2 + 1 + 1 = 4$, and $3 \cdot 4 = 12$.

To find them, put $e_j = 1 + \omega^{-j}r + \omega^{-2j}r^2$. Since $3 = 1$ in $k$, $e_j^2 = 3e_j = e_j$, $e_0 + e_1 + e_2 = 1$, and $e_je_{j'} = 0$ for $j \ne j'$. So $k[G] = k[G]e_0 \oplus k[G]e_1 \oplus k[G]e_2$. Since $re_j = \omega^je_j$, the ideal $k[G]e_j$ has the basis $ve_j$ for $v \in V_4$, so it has dimension $4$. A map $\phi: k[G]e_j \to S_i$ is fixed by $\phi(e_j) = e_j\phi(e_j)$, which lies in $e_jS_i$. The element $e_j$ acts on $S_i$ as $1 + \omega^{i-j} + \omega^{2(i-j)}$, which is $1$ for $i = j$ and $0$ otherwise. So $S_j$ is the only simple quotient of $k[G]e_j$. By A6, @thm:flen-krull-schmidt, $k[G]e_j$ is a sum of some of the $P_i$, and so all of them are $P_j$. Comparing dimensions, $k[G]e_j \cong P_j$. Its factors are $S_j$ twice and the other two once.
:::

::: solution exr:modr-cauchy-binet
Let $D$ be an $r \times l$ matrix with $r \ge l$. The Cauchy-Binet formula gives $\det D^{\mathsf T}D = \sum_K (\det D_K)^2$, over the sets $K$ of $l$ rows, where $D_K$ is the square matrix of these rows.

For $S_4$ at $p = 2$, the rows are $r_1 = r_2 = (1, 0)$, $r_3 = (0, 1)$ and $r_4 = r_5 = (1, 1)$. The minors of the pairs $\{1, 2\}$ and $\{4, 5\}$ are $0$. The pairs $\{i, 3\}$ and $\{i, j\}$ with $i \in \{1, 2\}$ and $j \in \{4, 5\}$ give $1$, six pairs in all. The pairs $\{3, 4\}$ and $\{3, 5\}$ give $-1$. So $\det C = 6 + 2 = 8$.

For $S_3$ at $p = 3$, the rows are $(1, 0)$, $(0, 1)$, $(1, 1)$. The three minors are $1$, $1$ and $-1$, so $\det C = 3$.
:::

::: solution exr:modr-reciprocity
1. The module $P_j$ is a summand of $k[G]$, and $\operatorname{Hom}_{k[G]}(k[G], M) \cong M$ is exact in $M$. So $M \mapsto \operatorname{Hom}_{k[G]}(P_j, M)$ is exact, and its dimension adds along a composition series of $M$. A map $P_j \to S_i$ kills $JP_j$, since $J$ acts as $0$ on $S_i$. So $\operatorname{Hom}(P_j, S_i) \cong \operatorname{Hom}(S_j, S_i)$, which has dimension $1$ for $i = j$ and $0$ otherwise, by Schur's lemma over the algebraically closed field $k$. Adding up gives the claim.
2. Let $\bar\chi$ be a reduction of $\chi$. By step 1, $\dim_k \operatorname{Hom}_{k[G]}(P_j, \bar\chi) = d_{\chi j}$. So $\langle \Phi_j, \chi \rangle = d_{\chi j}$. The irreducible characters are an orthonormal basis of the class functions (@thm:chor-basis), so $\Phi_j = \sum_\chi \langle \Phi_j, \chi \rangle\chi = \sum_\chi d_{\chi j}\chi$.
3. The lift of $P_j$ is a representation over $R$ whose reduction is $P_j$. By @prop:modr-reduction-character, $\varphi_{P_j} = \Phi_j$ on the $p$-regular elements. The factors of $P_j$ give $\varphi_{P_j} = \sum_i c_{ij}\varphi_i$. By step 2 and the definition of $D$, on the $p$-regular elements
$$ \Phi_j = \sum_\chi d_{\chi j}\chi = \sum_\chi d_{\chi j}\sum_i d_{\chi i}\varphi_i = \sum_i (D^{\mathsf T}D)_{ij}\varphi_i . $$
The $\varphi_i$ are linearly independent by @thm:modr-brauer-basis, so $c_{ij} = (D^{\mathsf T}D)_{ij}$.
:::

::: solution exr:modr-brauer-nesbitt
1. Let $g$ act on $S$ by $\rho(g)$. Since $g_{p'}$ is $p$-regular, $\rho(g_{p'})$ is diagonalizable, as in @sec:modr-brauer. Since $g_p$ commutes with $g_{p'}$, $\rho(g_p)$ maps each eigenspace $S_\lambda$ of $\rho(g_{p'})$ into itself. If $g_p$ has order $p^b$, then $(\rho(g_p) - 1)^{p^b} = \rho(g_p)^{p^b} - 1 = 0$. So all eigenvalues of $\rho(g_p)$ on $S_\lambda$ are $1$, and its trace there is $\dim S_\lambda$. On $S_\lambda$, $\rho(g) = \lambda\rho(g_p)$, so $\operatorname{tr}_S(g) = \sum_\lambda \lambda\dim S_\lambda = \operatorname{tr}_S(g_{p'})$.
2. For $p$-regular $g$, $\varphi_j(g) = \sum_i \iota(\lambda_i)$, so $\theta(\varphi_j(g)) = \sum_i \lambda_i = \operatorname{tr}_{S_j}(g)$. Apply $\theta$ to $\sum_j c_j\varphi_j(g) = 0$. This gives $\sum_j \theta(c_j)\operatorname{tr}_{S_j}(g) = 0$ for $p$-regular $g$, and so for all $g$ by step 1. By linearity, $\sum_j \theta(c_j)\operatorname{tr}_{S_j}(a) = 0$ for all $a \in k[G]$. By @cor:artw-closed, $k[G]/J \cong \prod_i \operatorname{End}_k(S_i)$. So some $a$ acts on $S_j$ as a matrix of rank $1$ and trace $1$, and as $0$ on the other $S_i$. This gives $\theta(c_j) = 0$.
3. The values of the $\varphi_j$ lie in $\mathbb{Z}[\zeta]$. Suppose they are linearly dependent over $\mathbb{C}$. The rank of the matrix of their values is the same over $\mathbb{Q}(\zeta)$ as over $\mathbb{C}$, since Gaussian elimination stays in $\mathbb{Q}(\zeta)$. So there is a relation with coefficients in $\mathbb{Q}(\zeta)$, not all $0$. Clearing denominators gives one with $c_j \in \mathbb{Z}[\zeta] \subseteq R$. Write each nonzero $c_j$ as $u_j\pi^{e_j}$, let $e$ be the least $e_j$, and divide the relation by $\pi^e$. The new coefficients lie in $R$, and one of them is a unit $u_j$, with $\theta(u_j) \ne 0$. This contradicts step 2. So the $\varphi_j$ are linearly independent. If $V$ has $S_j$ as a factor $m_j$ times, then $\varphi_V = \sum_j m_j\varphi_j$, and the independence recovers the $m_j$ from $\varphi_V$.
:::

::: solution exr:modr-specht
The tests `TestS4` and `TestS5` in `examples/A8/modular/modular_test.go` do this with `Specht` and `Decompose`. For $S_4$ they give the matrices of @prop:modr-small and @sec:modr-cartan, with $\det C = 8$ at $p = 2$ and $3$ at $p = 3$.

For $S_5$, take the Specht modules of the partitions $5$, $1^5$, $4\,1$, $2\,1^3$, $3\,2$, $2^2\,1$ and $3\,1^2$, of degrees $1, 1, 4, 4, 5, 5, 6$. At $p = 2$ there are $3$ simple modules, of dimensions $1, 4, 4$, and
$$ D_{S_5, 2} = \begin{pmatrix} 1 & 1 & 0 & 0 & 1 & 1 & 2 \\ 0 & 0 & 1 & 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 1 & 1 \end{pmatrix}^{\mathsf T}, \qquad C = \begin{pmatrix} 8 & 0 & 4 \\ 0 & 2 & 0 \\ 4 & 0 & 3 \end{pmatrix}, $$
with $\det C = 2(24 - 16) = 16$. The two modules of degree $5$ have the factors $1$ and the second module of dimension $4$, and the module of degree $6$ has the factors $1, 1$ and that module.

At $p = 3$ there are $5$ simple modules, of dimensions $1, 1, 4, 4, 6$. The Specht modules of degree $1$, $4$ and $6$ stay simple. The module of $3\,2$ has the factors $\operatorname{sgn}$ and the reduction of $4\,1$, and the module of $2^2\,1$ has the factors $1$ and the reduction of $2\,1^3$. So
$$ C_{S_5, 3} = \begin{pmatrix} 2 & 0 & 0 & 1 & 0 \\ 0 & 2 & 1 & 0 & 0 \\ 0 & 1 & 2 & 0 & 0 \\ 1 & 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}, \qquad \det C = 3 \cdot 3 \cdot 1 = 9 . $$
The character of degree $6$ has defect zero, as @thm:modr-defect-zero predicts, since $3 \mid 6$.
:::

::: solution exr:modr-frobenius-lean
```lean
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Data.ZMod.Basic

example {R : Type*} [CommRing R] (p : ℕ) [Fact p.Prime] [CharP R p] (x y : R) :
    (x + y) ^ p = x ^ p + y ^ p :=
  add_pow_char ..

example (p : ℕ) [Fact p.Prime] (x y : ZMod p) : (x + y) ^ p = x ^ p + y ^ p :=
  add_pow_char ..

example (p : ℕ) : (p : ZMod p) = 0 :=
  ZMod.natCast_self p
```
The first two proofs use `add_pow_char`, which needs `CharP R p` and a prime $p$. For `ZMod p`, Lean finds `CharP (ZMod p) p` by itself. The third is `ZMod.natCast_self`, which holds for every $p$, prime or not.
:::
