---
title: Solutions
---

## Check yourself

::: answer chk:plyi-opening
1. $ab = E_{12} E_{21} = E_{11}$ and $ba = E_{21} E_{12} = E_{22}$. So $c = E_{11} - E_{22}$ and $c^2 = E_{11} + E_{22} = I$. This agrees with $c^2 = -\det(c) \, I$ and $\det(c) = -1$.
2. As in part 1, $c = E_{11} - E_{22}$ and $c^2 = E_{11} + E_{22}$, which is not $I$ in $M_3(\mathbb{Q})$. Then $c^2 E_{13} = E_{13}$ and $E_{13} c^2 = 0$, so $c^2 e - e c^2 = E_{13} \neq 0$.
3. By @eq:plyi-two-by-two with $\operatorname{Tr}(a) = 0$, $a^2 = -\det(a) \, I$.
:::

::: answer chk:plyi-identities
1. Yes: $x_1 x_2 + x_2 x_1 \neq 0$ in $\mathbb{F}_2\langle X \rangle$, and its value is $2ab = 0$. No: the value of $x_1^2$ at $1$ is $1 \neq 0$.
2. With $y = x_3$ we get $g = (x_1 + x_3)^2 x_2 - x_1^2 x_2 - x_3^2 x_2 = x_1 x_3 x_2 + x_3 x_1 x_2$. So $g$ has the two words $x_1 x_3 x_2$ and $x_3 x_1 x_2$, both with coefficient $1$. It is already multilinear.
3. Let $u = \alpha + \beta a$ and $v = \gamma + \delta a$ with scalars $\alpha, \beta, \gamma, \delta$. Both are polynomials in $a$, so $uv = vu$.
:::

::: answer chk:plyi-lower-bound
1. The staircase is $E_{11}, E_{12}, E_{22}, E_{23}, E_{33}$, and its product is $E_{13}$. No other order gives a nonzero product, by @prop:plyi-staircase, part 1.
2. It says that $M_3(k)$ satisfies no identity of degree at most $5$. With @thm:plyi-amitsur-levitzki the least degree is $6$.
3. $E_{12} E_{21} = E_{11}$ and $E_{11} E_{11} = E_{11}$, but the third factor $E_{11}$ ends at $1$ and the fourth factor $E_{22}$ starts at $2$. So the test fails at the fourth factor, and the product is $0$.
:::

::: answer chk:plyi-amitsur-levitzki
1. For $n = 1$ the matrices are elements of $C$, and @eq:plyi-rosset says $(a_1 e_1 + a_2 e_2)^2 = (a_1 a_2 - a_2 a_1) e_1 e_2$. The theorem says that $C = M_1(C)$ satisfies $s_2$, which holds since $C$ is commutative.
2. $\chi(x) = \det \begin{pmatrix} x - 1 & 0 \\ 0 & x \end{pmatrix} = x^2 - x$, so $c_2 = 1$, $c_1 = -1$ and $c_0 = 0$. For $n = 2$ and $k = 1$, @eq:plyi-newton says $(2 - 1) c_1 = -c_2 \operatorname{Tr}(b)$, that is, $-1 = -1$.
3. $\operatorname{Tr}(I) = 2 = 0$ and $I^2 = I$, so $\operatorname{Tr}(b) = \operatorname{Tr}(b^2) = 0$, but $b^2 = I \neq 0$. Here $\chi = (x - 1)^2 = x^2 + 1$, so $c_1 = 0$ and $c_0 = 1$, and Cayley and Hamilton gives $b^2 + I = 0$. The last step needs $n c_0 = 0 \Rightarrow c_0 = 0$, a division by $n = 2$, which is $0$ in $\mathbb{F}_2$.
:::

::: answer chk:plyi-kaplansky
1. $V = \mathbb{C}^3$ is a faithful simple module, with $D = \mathbb{C}$ and $m = 3$. The center is $F = \mathbb{C} I \cong \mathbb{C}$, and $r = 1$, so $n = 3$ and $\dim_F A = 9$. The dimension over $\mathbb{R}$ is $18$, which is not a square; the theorem measures the dimension over the center. The identity $s_6$ of degree $d = 6$ gives $2n = 6 \leq d$.
2. $D$ is left primitive with $m = 1$, so $\dim D = r^2$ over its center with $2r \leq 4$. If $r = 1$, then $D$ equals its center and satisfies $s_2$. So $r = 2$, and the dimension is $4$, as for $\mathbb{H}$.
3. $V$ is a faithful simple $\operatorname{End}_k(V)$-module: each nonzero vector is sent to each vector by some linear map. Its division ring is $k$, and $\dim V_k$ is infinite. If $\operatorname{End}_k(V)$ had an identity, @lem:plyi-primitive-bound, part 2, would make this dimension finite.
:::

::: answer chk:plyi-shirshov
1. In $abc$ the three blocks must be $a$, $b$, $c$, and the order $bac$ is larger than $abc$. So $abc$ is not $3$-divisible. In $cba$ we have $c > b > a$, and every other order starts with a smaller letter or has $c$ first and then $a$. So $cba$ is $3$-divisible.
2. $P(0) = 1$ and $P(n) = 2$ for $n \geq 1$: a factor of length $n \geq 1$ is fixed by its first letter. The factor $ba$ of length $2$ does not contain $ab$, and both factors $aba$ and $bab$ of length $3$ do. So the least $L(ab)$ is $3$.
3. In the case of few factors, @lem:plyi-periodic with $n = m$ would give a period $u$ with $\lvert u \rvert \leq m$. For $m = d$ the hypothesis says nothing about words of length $d$, so $u(y)$ need not be algebraic.
:::

::: answer chk:plyi-nil
1. $(x_1 + x_2)^2 = x_1^2 + 2 x_1 x_2 + x_2^2 = 2 x_1 x_2$, and $(x_1 + x_2)^3 = 2 x_1^2 x_2 + 2 x_1 x_2^2 = 0$. The square is $0$ exactly when $k$ has characteristic $2$.
2. If $A$ has no $1$, then $x$ need not be a product $ax$. For example, in the algebra $kx$ with $x^2 = 0$, we have $Ax = 0$. The proof uses $x$ only as the first argument of $h$, and it treats the case $\lambda = 0$ apart. It needs only that $\lambda$ is a left ideal inside $L$.
3. Only $0$. Let $L$ be a nonzero left ideal, and let $a \in L$ have an entry $\alpha = a_{il} \neq 0$. Then $b = E_{li} a = \sum_j a_{ij} E_{lj}$ lies in $L$. Since $E_{lj} E_{lj'} = \delta_{jl} E_{lj'}$, we get $b^2 = a_{il} \sum_{j'} a_{ij'} E_{lj'} = \alpha b$. So $b^e = \alpha^{e-1} b \neq 0$ for all $e \geq 1$, and $L$ is not nil. This agrees with @prop:plyi-semiprime: $M_2(k)$ is simple, so it is semiprime, and it satisfies $s_4$.
:::

::: answer chk:plyi-kurosh
1. A product of $r$ strictly upper triangular matrices has entry $0$ at $(i, j)$ unless $j - i \geq r$. So every product of $n$ elements is $0$, and $N^n = 0$; in particular $a^n = 0$ for all $a \in N$. So $N$ satisfies $x_1 x_2 \cdots x_n$, of degree $n$.
2. $\varphi(x_1^2) = (x_1 x_2 - x_2 x_1)^2 = x_1 x_2 x_1 x_2 - x_1 x_2 x_2 x_1 - x_2 x_1 x_1 x_2 + x_2 x_1 x_2 x_1$.
3. $N^1$ satisfies no identity. If it satisfied $f$, then the constant term of $f$ would be $0$, and the subalgebra $N$ would satisfy $f$. Then $N$ would have finite dimension by @prop:plyi-kurosh, part 2. So the hypothesis of @thm:plyi-shirshov fails.
:::

::: answer chk:plyi-next
1. If $f, g \in \operatorname{Id}(A)$ and $\lambda \in k$, the values of $f + g$ and $\lambda f$ are sums and multiples of $0$. For any $p \in k\langle X \rangle$ the value of $pf$ is the value of $p$ times the value of $f$, which is $0$; so $pf$ and $fp$ lie in $\operatorname{Id}(A)$.
2. In the free algebra the value of $f \in P_n$ at $x_1, \dots, x_n$ is $f$ itself. So $P_n \cap \operatorname{Id}(A) = 0$ and $c_n(A) = n!$. In a commutative $A$ the value of $f = \sum_\sigma \alpha_\sigma x_{\sigma(1)} \cdots x_{\sigma(n)}$ is $(\sum_\sigma \alpha_\sigma) a_1 \cdots a_n$. At $a_1 = \dots = a_n = 1$ this is $\sum_\sigma \alpha_\sigma$. So $f \in \operatorname{Id}(A)$ exactly when $\sum_\sigma \alpha_\sigma = 0$. This is a subspace of dimension $n! - 1$, and $c_n(A) = 1$.
3. If $c_1(A) = 0$, then $x_1 \in \operatorname{Id}(A)$, so every $a \in A$ is $0$. Conversely, on $A = 0$ every polynomial vanishes, so $P_n \subseteq \operatorname{Id}(A)$ and $c_n(A) = 0$.
:::

## Exercises

::: solution exr:plyi-commutator-square
The traces of $ab$ and $ba$ agree, so $u$ has trace $0$, and so do $v$ and $u + v$. By @chk:plyi-opening, part 3, $u^2 = \alpha I$, $v^2 = \beta I$ and $(u + v)^2 = \gamma I$ for some $\alpha, \beta, \gamma \in C$. Since $(u + v)^2 = u^2 + uv + vu + v^2$, we get $uv + vu = (\gamma - \alpha - \beta) I$.
:::

::: solution exr:plyi-s2
1. The value of $s_2$ at $(a, b)$ is $ab - ba$.
2. The value at $x_1 = x_2 = 1$ is $(1 + \alpha) 1 = 0$. Since $A \neq 0$, the map $k \to A$ is injective, so $\alpha = -1$. Then $ab - ba = 0$ for all $a, b$.
:::

::: solution exr:plyi-triangular
For $a, b \in T_2(C)$ the diagonal entries of $ab - ba$ are $a_{11} b_{11} - b_{11} a_{11} = 0$ and $a_{22} b_{22} - b_{22} a_{22} = 0$. So $ab - ba = t E_{12}$ for some $t \in C$. The product of two such matrices is $t t' E_{12} E_{12} = 0$.

$M_2(C)$ does not satisfy it. With $u = E_{12} E_{21} - E_{21} E_{12} = E_{11} - E_{22}$, the value at $(E_{12}, E_{21}, E_{12}, E_{21})$ is $u^2 = I \neq 0$.
:::

::: solution exr:plyi-standard-next
1. Group the terms of $s_{m+1}$ by $i = \sigma(1)$. Such a $\sigma$ is the letter $i$ followed by an order $\rho$ of the other $m$ indices. The pairs $(1, t)$ with $\sigma(1) > \sigma(t)$ are $i - 1$ in number, since exactly $i - 1$ indices are smaller than $i$. The other inversions of $\sigma$ are those of $\rho$, in the order of the remaining indices. So $\operatorname{sgn} \sigma = (-1)^{i-1} \operatorname{sgn} \rho$, and the terms with $\sigma(1) = i$ add up to $(-1)^{i-1} x_i \, s_m(x_1, \dots, \widehat{x_i}, \dots, x_{m+1})$.
2. Each summand has the value $a_i \cdot 0 = 0$. No $1$ is used.
:::

::: solution exr:plyi-cube
Let $Q(a, b, c)$ be the alternating sum of the hint. For $S \subseteq \{a, b, c\}$, the cube of the sum of the members of $S$ is the sum of all words of length $3$ in the letters of $S$. A word whose set of letters is $T$ occurs in the terms for the sets $S \supseteq T$, with the signs $(-1)^{3 - \lvert S \rvert}$. These signs add up to $(1 - 1)^{3 - \lvert T \rvert}$, which is $0$ unless $T = \{a, b, c\}$. So $Q(a, b, c) = g(a, b, c)$. If $A$ satisfies $x_1^3$, every cube in $Q$ is $0$, and $A$ satisfies $g$.

Conversely, $g(a, a, a) = 6 a^3$. If $k$ has characteristic $0$ or $p \geq 5$, then $6$ is invertible in $k$, so $a^3 = 0$. Only this direction uses the characteristic. In characteristic $2$ or $3$ it fails: $k$ itself satisfies $g$, since $g(a, b, c) = 6abc = 0$, but not $x_1^3$.
:::

::: solution exr:plyi-square-zero
By @ex:plyi-linearize-square, $uv = -vu$ for all $u, v \in N$. So $abc = a(bc) = -(bc)a = -bca$. Also $abc = -(ba)c = -b(ac) = b(ca) = bca$. Hence $2 bca = 0$, and $bca = 0$, since $2$ is invertible. As $a, b, c$ are arbitrary, all products of three elements are $0$.

If $N$ had a $1$, then $1 = 1^2 = 0$ and $N = 0$. In characteristic $2$ the conclusion fails. Over $\mathbb{F}_2$, let $N$ be the span of the $e_S$ with $S \neq \varnothing$ in the exterior algebra on $e_1, e_2, e_3$. It is commutative (@ex:plyi-exterior), and $e_S e_S = 0$ for $S \neq \varnothing$. So $a^2 = \sum_S c_S^2 e_S e_S + 2(\dots) = 0$ for all $a \in N$, but $e_1 e_2 e_3 \neq 0$.
:::

::: solution exr:plyi-same-multilinear
1. The scalar matrices $\kappa I$ with $\kappa \in K$ are central in $M_n(K)$, so $f$ is $K$-linear in each argument. The units $E_{ij}$ span $M_n(K)$ over $K$. So $f$ is an identity of $M_n(K)$ exactly when its values at all lists of units are $0$. The same holds for $M_n(k)$ over $k$. The values at units are the same matrices in both rings, since $M_n(k) \subseteq M_n(K)$.
2. $x_1^2 - x_1$, as in @ex:plyi-lost-identity.
:::

::: solution exr:plyi-weyl-char-p
1. By @lem:weya-brackets, $[\partial, x^p] = p x^{p-1} = 0$ and $[\partial^p, x] = p \partial^{p-1} = 0$. So $x$ and $\partial^p$ commute. The subalgebra $R$ is spanned by the products of $x$ and $\partial^p$, and these products commute, so $R$ is commutative. It is spanned by the $x^a \partial^{pb}$.

2. Induction on $j$. The case $j = 0$ is clear. By @lem:weya-brackets, $\partial x^{a'} = x^{a'} \partial + a' x^{a'-1}$ for every $a'$. So multiplying $x^a \partial^j + \sum c \, x^{a'} \partial^{j'}$ on the left by $\partial$ gives $x^a \partial^{j+1}$ plus terms with exponents of $\partial$ at most $j$.

Hence $e_{j,a,b} = \partial^j x^a \partial^{pb}$ is $x^a \partial^{j + pb}$ plus terms $x^{a'} \partial^{c'}$ with $c' < j + pb$. Division with remainder makes $(j, a, b) \mapsto (a, j + pb)$ a bijection onto all pairs $(a, c)$ with $a, c \geq 0$. *Independent:* in a relation $\sum \lambda_{j,a,b} e_{j,a,b} = 0$ with some $\lambda \neq 0$, let $c$ be the largest value of $j + pb$ with $\lambda_{j,a,b} \neq 0$. The terms with $\partial^c$ come only from the $e_{j,a,b}$ with $j + pb = c$, and they are $\sum_a \lambda_{j,a,b} x^a \partial^c$. This is not $0$ by @prop:weya-basis, a contradiction. *Spanning:* by induction on $c$, $x^a \partial^c$ is $e_{j,a,b}$ minus a combination of $x^{a'} \partial^{c'}$ with $c' < c$. So the $e_{j,a,b}$ form a basis. Since $R$ is spanned by the $x^a \partial^{pb}$, we get $A_1 = \bigoplus_{j=0}^{p-1} \partial^j R$, and $r \mapsto \partial^j r$ is injective. So $A_1$ is free over $R$ with the basis $1, \partial, \dots, \partial^{p-1}$.

3. $L_u(vr) = uvr = L_u(v) r$. Also $L_{uu'} = L_u L_{u'}$, $L_{u + u'} = L_u + L_{u'}$ and $L_1 = \mathrm{id}$, and $u \mapsto L_u$ is injective, since $L_u(1) = u$. Write $\varphi(\partial^j) = \sum_i \partial^i r_{ij}$ for an $R$-linear $\varphi$. Since $R$ is commutative, $\varphi \mapsto (r_{ij})$ is a ring isomorphism from $\operatorname{End}_R(A_1)$ onto $M_p(R)$: for $\psi$ with matrix $(r'_{lj})$, $\varphi \psi (\partial^j) = \sum_l \varphi(\partial^l) r'_{lj} = \sum_i \partial^i \sum_l r_{il} r'_{lj}$.

4. $M_p(R)$ satisfies $s_{2p}$ by @thm:plyi-amitsur-levitzki, so its subring $A_1$ does too, by @prop:plyi-standard, part 4.
:::

::: solution exr:plyi-finite-module
Let $A = Z a_1 + \dots + Z a_n$. For $z \in Z$, the element $z$ commutes with all factors, so $s_{n+1}(\dots, z b, \dots) = z \, s_{n+1}(\dots, b, \dots)$. With additivity in each argument, it is enough to show $s_{n+1}(a_{j_1}, \dots, a_{j_{n+1}}) = 0$. Two of the $n + 1$ indices agree, and part 1 of @prop:plyi-standard gives $0$.
:::

::: solution exr:plyi-exterior-infinite
1. As in Step 2 of the proof of @thm:plyi-amitsur-levitzki, $e_{\sigma(1)} \cdots e_{\sigma(m)} = \operatorname{sgn}(\sigma) \, e_1 \cdots e_m$. So $s_m(e_1, \dots, e_m) = \sum_\sigma \operatorname{sgn}(\sigma)^2 e_1 \cdots e_m = m! \, e_1 \cdots e_m$.

We show that $e_1 \cdots e_m \neq 0$. Let $V_m$ be the span of $e_1, \dots, e_m$, and $\pi : V \to V_m$ the linear map that fixes $e_1, \dots, e_m$ and sends the other $e_i$ to $0$. By A6, @thm:talg-universal, $\pi$ gives a homomorphism $T(V) \to \Lambda(V_m)$. It sends $v \otimes v$ to $\pi(v) \wedge \pi(v) = 0$, so it factors through $\Lambda(V)$ (A6, @def:talg-exterior-algebra). It sends $e_1 \cdots e_m$ to $e_1 \wedge \dots \wedge e_m$, a basis vector by A6, @thm:talg-exterior-basis. So $e_1 \cdots e_m \neq 0$, and $m! \neq 0$ in characteristic $0$. Hence $E$ does not satisfy $s_m$, for every $m$.

2. $p! = 0$ in $\mathbb{F}_p$, so $s_p(e_1, \dots, e_p) = 0$; the argument of part 1 breaks down. For $p = 2$, $E$ is commutative by @ex:plyi-exterior, so it satisfies $s_2$.
:::

::: solution exr:plyi-group-algebra
1. Each $g \in G$ is $g_i h$ for exactly one $i$ and one $h \in H$. So the basis $G$ of $k[G]$ is the disjoint union of the sets $g_i H$, and $k[G] = \bigoplus_i g_i k[H]$. The map $h \mapsto g_i h$ sends the basis $H$ of $k[H]$ onto the basis $g_i H$ of $g_i k[H]$, so $r \mapsto g_i r$ is a bijection $k[H] \to g_i k[H]$. So $g_1, \dots, g_n$ is a basis of $k[G]$ over $k[H]$.
2. As in parts 3 and 4 of @exr:plyi-weyl-char-p, $u \mapsto L_u$ embeds $k[G]$ into $\operatorname{End}_{k[H]}(k[G]) \cong M_n(k[H])$. The ring $k[H]$ is commutative, since $H$ is abelian. So $M_n(k[H])$ satisfies $s_{2n}$ by @thm:plyi-amitsur-levitzki, and so does $k[G]$.
:::

::: solution exr:plyi-domain-ore
Let $f$ be an identity of $R$. Suppose that $a, b \in R$ generate a free algebra. Then the image of $k\langle x, y \rangle \to R$ is a subalgebra of $R$ isomorphic to $k\langle x, y \rangle$. It satisfies $f$ by @prop:plyi-standard, part 4, against @prop:plyi-no-identity, part 1. So no two elements of $R$ generate a free algebra, and @thm:oreq-jategaonkar says that $R$ is a left and right Ore domain.
:::

::: solution exr:plyi-compute
1. The center $\mathbb{Q} I$ makes $f$ linear in each argument, and the four units span $M_2(\mathbb{Q})$. So $f$ vanishes on $M_2(\mathbb{Q})$ exactly when it vanishes at all $4^m$ lists of units. At a list $(E_{i_1 j_1}, \dots, E_{i_m j_m})$, the value is $\sum_\sigma \alpha_\sigma E_{i_{\sigma(1)} j_{\sigma(1)}} \cdots E_{i_{\sigma(m)} j_{\sigma(m)}}$. Each product is $0$ or a unit. Its four entries are linear forms in the $\alpha_\sigma$, so we get $4 \cdot 4^m$ equations in $m!$ unknowns.
2. For $m \leq 3$ the only solution is $0$. This also follows from @prop:plyi-staircase, part 3, since a nonzero solution is an identity of degree less than $4$. For $m = 4$ the program finds a space of dimension $1$, and its basis vector is a multiple of $(\operatorname{sgn} \sigma)_\sigma$. So it is spanned by $s_4$, which is a solution by @ex:plyi-four-orders. `TestMultilinearM2` checks these results with exact rational arithmetic, and `TestMultilinearSmall` checks the case $M_1(\mathbb{Q}) = \mathbb{Q}$.
:::

::: solution exr:plyi-standard-exact
For $m \geq 2n$: $M_n(C)$ satisfies $s_{2n}$ by @thm:plyi-amitsur-levitzki, and then $s_{2n+1}, s_{2n+2}, \dots$ by @exr:plyi-standard-next. For $m < 2n$: the coefficient of $x_1 \cdots x_m$ in $s_m$ is $1$, and all coefficients are $\pm 1 \in C$. So @prop:plyi-staircase, part 2, gives $s_m(y_1, \dots, y_m) = E_{1, \lfloor m/2 \rfloor + 1} \neq 0$.
:::

::: solution exr:plyi-trails
1. By definition $s_{2n}(a_1, \dots, a_{2n}) = \sum_\sigma \operatorname{sgn}(\sigma) \, a_{\sigma(1)} \cdots a_{\sigma(2n)}$. A product of units $E_{i_{\sigma(1)} j_{\sigma(1)}} \cdots E_{i_{\sigma(2n)} j_{\sigma(2n)}}$ is not $0$ exactly when each arrow ends where the next one starts. Then $\sigma$ is a trail from $u = i_{\sigma(1)}$ to $v = j_{\sigma(2n)}$, and the product is $E_{uv}$. Collect the terms by $(u, v)$.
2. (b) gives (a): take $C = \mathbb{Z}$ and use part 1. (a) gives (b): the scalars $cI$ are central, so $s_{2n}$ is $C$-linear in each argument, and the units span $M_n(C)$. So it is enough to take $2n$ units. If two of them agree, the value is $0$ by @prop:plyi-standard, part 1. Otherwise they form a list $\Gamma$ of distinct arrows, and the value is the image of $\sum T_{uv}(\Gamma) E_{uv} = 0$ under $M_n(\mathbb{Z}) \to M_n(C)$.
3. Number the arrows $\gamma_1, \dots, \gamma_6$ in the given order. Apart from the loops $(2, 2)$ and $(3, 3)$, the only arrow into $2$ is $(1, 2)$, and the only arrow into $3$ is $(2, 3)$. So the loop $(2, 2)$ comes right after $(1, 2)$, before $(2, 3)$; in the same way $(3, 3)$ comes right after $(2, 3)$, before $(3, 1)$. A trail from $1$ starts with $(1, 1)$ or with $(1, 2)$. So there are two trails: $\gamma_1 \gamma_2 \gamma_3 \gamma_4 \gamma_5 \gamma_6$, with $\sigma = \mathrm{id}$ and sign $+1$, and $\gamma_2 \gamma_3 \gamma_4 \gamma_5 \gamma_6 \gamma_1$, with $5$ inversions and sign $-1$. Both end at $1$. So $T_{11}(\Gamma) = 1 - 1 = 0$.
:::

::: solution exr:plyi-lean
```lean
example {R : Type*} [Ring R] :
    (∀ a b : R, a * b - b * a = 0) ↔ ∀ a b : R, a * b = b * a := by
  simp only [sub_eq_zero]
```

The Mathlib lemma `sub_eq_zero` says `a - b = 0 ↔ a = b`. The tactic `simp only` rewrites with it under the two quantifiers. Then both sides of `↔` are the same statement, and `simp` closes the goal.
:::
