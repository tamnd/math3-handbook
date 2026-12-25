---
title: Solutions
---

## Check yourself

::: answer chk:exto-opening
1. On $\mathbb{Z}/5$ the multiplication by $6$ is the identity, so its kernel is $0$. We have $\operatorname{Hom}(\mathbb{Z}/5, \mathbb{Z}/6) = 0$, so its cokernel is $0$ too.
2. On $\mathbb{Z}/6$ the multiplication by $6$ is $0$, so the kernel has $6$ elements. All $6$ elements of $\operatorname{Hom}(\mathbb{Z}/6, \mathbb{Z}/6)$ are lost. For $g = 1$ the group $E$ consists of the pairs $(y, a)$ with $y \equiv a$ modulo $6$, so $E \cong \mathbb{Z}$.
:::

::: answer chk:exto-tor
1. It is ${}_{12}(\mathbb{Z}/8) \oplus {}_{12}\mathbb{Z} \cong \mathbb{Z}/4$.
2. Use @eq:exto-tor-long-first for $0 \to I \to R \to R/I \to 0$ and $N = R/J$. The group is the kernel of $I \otimes_R R/J = I/IJ \to R/J$, and this is $(I \cap J)/IJ$.
3. $M$ in degree $0$ is a flat resolution of $M$. Use @thm:exto-tor-balance.
:::

::: answer chk:exto-ext
1. The first group is $(\mathbb{Z}/18)/12(\mathbb{Z}/18) \cong \mathbb{Z}/6$. The second is $\mathbb{Z}/6 \oplus \mathbb{Z}/18$.
2. The first groups are $\mathbb{Z}/2$ for all $i \geq 0$, since all maps of $\operatorname{Hom}(P, \mathbb{Z}/2)$ are $0$ for the resolution of @ex:exto-tor-z4. For the second, $\operatorname{Hom}(P, \mathbb{Z}/4)$ is $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \cdots$, up to signs. So the group is $\mathbb{Z}/2$ for $i = 0$ and $0$ for $i > 0$.
3. A divisible group is injective (@thm:injf-pid-divisible). It is its own injective resolution.
:::

::: answer chk:exto-extensions
1. There are $\gcd(6, 4) = 2$ classes. For $k = 0$ the group is $\mathbb{Z}/6 \oplus \mathbb{Z}/4$. For $k = 1$ we have $\gcd(6, 4, 1) = 1$, so it is $\mathbb{Z}/24$.
2. The class $2$. The extension is the pullback of the class $\pm 1 \in \operatorname{Ext}^1(\mathbb{Z}/6, \mathbb{Z}) = \mathbb{Z}/6$ along $g$. On the resolutions $g$ lifts to $3$ in degree $0$ and to $2$ in degree $1$, since $3 \cdot 4 = 6 \cdot 2$. So $g^\ast$ sends $1$ to $2$.
3. $\operatorname{Ext}^1(A, B) = 0$, so every extension by $B$ splits, and $E \cong A \oplus B$.
:::

::: answer chk:exto-yoneda
1. By exactness $B \to X_1$ is an isomorphism onto the kernel of the zero map, which is $X_1$, and $X_0 \to A$ is an isomorphism. The identity of $A$ lifts to $X_0$, so the first connecting morphism is $0$ on it, and $c(X) = 0$.
2. $\operatorname{Ext}_{\mathbb{Z}}^2(A, B) = 0$, so there is one class.
3. $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$. As in @ex:exto-algebras the augmentation $P_2 \to \mathbb{Z}/2$ is a part of the lift, and it is not a coboundary, since all differentials of $\operatorname{Hom}(P, \mathbb{Z}/2)$ are $0$.
:::

::: answer chk:exto-koszul
1. In the bases $e_1, e_2, e_3$ and $e_{12}, e_{13}, e_{23}$ the matrices are
$$ \begin{pmatrix} a & b & c \end{pmatrix}, \qquad \begin{pmatrix} -b & -c & 0 \\ a & 0 & -c \\ 0 & a & b \end{pmatrix}, \qquad \begin{pmatrix} c \\ -b \\ a \end{pmatrix} . $$
2. $H_0 = \mathbb{Z}/2$ and $H_1 = \{0, 2\} \cong \mathbb{Z}/2$. So $2$ is not regular on $\mathbb{Z}/4$.
3. Write $1 = \sum_i a_ix_i$. Each $x_i$ acts as $0$ on the homology, so $1$ acts as $0$.
:::

::: answer chk:exto-global
1. They are $2$, $0$ and $1$.
2. $k[x, y]/(x)$ has the resolution $S \xrightarrow{x} S$. It is not projective, since $x$ kills it and $S$ has no zero divisors.
3. A module over $k[x]/(x^2)$ is a module over $k[x]$, and there it has a free resolution of length $1$. But the terms $k[x]$ of this resolution are not modules over $k[x]/(x^2)$.
:::

::: answer chk:exto-hilbert
1. It is $0 \to S(-a) \xrightarrow{f} S$, with the series $(1 - u^a)/(1 - u)^n$.
2. $\beta_{ii} = \binom{3}{i}$, so $1, 3, 3, 1$, and all others are $0$.
3. $\beta_{00} = 1$, $\beta_{12} = 3$ and $\beta_{23} = 2$.
:::

::: answer chk:exto-kunneth
1. $H_n(C \otimes \mathbb{Z}/2) = \mathbb{Z}/2$ for $n = 0, 1, 2$, where the last one is $\operatorname{Tor}_1(\mathbb{Z}/2, \mathbb{Z}/2)$. In cohomology $H^0 = \mathbb{Z}$, $H^1 = 0$ and $H^2 = \operatorname{Ext}^1(\mathbb{Z}/2, \mathbb{Z}) = \mathbb{Z}/2$. All other groups are $0$.
2. It is $0$, since the tensor product and $\operatorname{Tor}_1$ of $\mathbb{Z}/3$ and $\mathbb{Z}/5$ are $0$.
3. Submodules of flat modules are flat, and submodules of projective modules are projective. So $B$ and $Z$ are flat or projective, and they give a resolution of $H(C)$ of length $1$.
:::

## Exercises

::: solution exr:exto-table
Use @prop:exto-tor-z and @eq:exto-ext-cyclic. For $(\mathbb{Z}/12, \mathbb{Z}/18)$ the groups $\operatorname{Tor}_0$, $\operatorname{Tor}_1$, $\operatorname{Ext}^0$ and $\operatorname{Ext}^1$ are all isomorphic to $\mathbb{Z}/6$. For $(\mathbb{Z}/12, \mathbb{Z})$ we have $\operatorname{Tor}_0 = \mathbb{Z}/12$, $\operatorname{Tor}_1 = 0$, $\operatorname{Ext}^0 = 0$ and $\operatorname{Ext}^1 = \mathbb{Z}/12$. For $(\mathbb{Z}, \mathbb{Z}/12)$ we have $\operatorname{Tor}_0 = \operatorname{Ext}^0 = \mathbb{Z}/12$. All other groups are $0$.
:::

::: solution exr:exto-sums
Let $Q \to N$ be a projective resolution. Then $M \otimes_R Q \cong \bigoplus_a (M_a \otimes_R Q)$ as complexes (@prop:tnsm-direct-sums). Kernels and images of a direct sum of complexes are the direct sums, so homology keeps direct sums. For $M = R$ the complex is $Q$, with $\operatorname{Tor}_0 = N$ and $\operatorname{Tor}_i = 0$ for $i > 0$. So for a free module with a basis $J$ we get $\bigoplus_J N$ in degree $0$ and $0$ in other degrees.
:::

::: solution exr:exto-koszul-two
The complex is $S \to S^2 \to S$ with $d(e_{12}) = xe_2 - ye_1$, $d(e_1) = x$ and $d(e_2) = y$. So $d^2(e_{12}) = xy - yx = 0$.

Let $M = S/(xy)$. Then $H_0 = M/(x, y)M = k$. An element $m$ with $xm = ym = 0$ is $0$: if $xf$ and $yf$ are in $(xy)$, then $y \mid f$ and $x \mid f$. So $H_2 = 0$. By @cor:exto-koszul-tor $H_1 = \operatorname{Tor}_1^S(k, M)$, and the resolution $S \xrightarrow{xy} S$ of $M$ gives $k$. A cycle is $ye_1$, since $d(ye_1) = xy = 0$ in $M$. It is not a boundary: the boundaries are the elements $c(xe_2 - ye_1)$, and $c$ would have the constant term $-1$, which gives $cxe_2 \neq 0$. Also $xe_2$ is a cycle, in the same class.
:::

::: solution exr:exto-free-quotient
$\mathbb{Z}$ is projective, so $\operatorname{Ext}^1(\mathbb{Z}, B) = 0$ and all extensions split. The classes of extensions of $\mathbb{Z}/m$ by $B$ are the elements of $B/mB$. So there are $m$ classes for $B = \mathbb{Z}$, one class for $B = \mathbb{Q}$ and $m$ classes for $B = \mathbb{Z}/m$.
:::

::: solution exr:exto-filtered
Let $P \to M$ be a flat resolution, and let $N$ be the filtered colimit of the modules $N_\lambda$. The tensor product keeps colimits, so $P \otimes_R N$ is the filtered colimit of the complexes $P \otimes_R N_\lambda$. By @prop:lexh-filtered homology keeps filtered colimits. So $\operatorname{Tor}_i^R(M, N)$ is the colimit of the groups $\operatorname{Tor}_i^R(M, N_\lambda)$ by @thm:exto-tor-balance. If all $N_\lambda$ are flat, $\operatorname{Tor}_1^R(M, N) = 0$ for all $M$, and $N$ is flat by @thm:exto-flat.
:::

::: solution exr:exto-four
By @ex:exto-cyclic the group for $k$ is $\mathbb{Z}/g \oplus \mathbb{Z}/(mn/g)$ with $g = \gcd(m, n, k)$.

1. There are two classes. For $k = 0$ we get $\mathbb{Z}/2 \oplus \mathbb{Z}/4$, and for $k = 1$ we get $\mathbb{Z}/8$.
2. There are four classes, with $\operatorname{Ext}^1 \cong \mathbb{Z}/4$. For $k = 0$ the group is $\mathbb{Z}/4 \oplus \mathbb{Z}/4$, for $k = 1$ and $k = 3$ it is $\mathbb{Z}/16$, and for $k = 2$ it is $\mathbb{Z}/2 \oplus \mathbb{Z}/8$. The class $k = 2$ has order $2$, and it is the only one. The sum of two extensions with the group $\mathbb{Z}/16$ has $k = 2$ when the two classes are equal and $k = 0$ when they are not. So its group is $\mathbb{Z}/2 \oplus \mathbb{Z}/8$ or $\mathbb{Z}/4 \oplus \mathbb{Z}/4$.
:::

::: solution exr:exto-truncated
The resolution of $k$ has $P_n = R$ for all $n \geq 0$, with $d_n = x$ for odd $n$ and $d_n = x^2$ for even $n > 0$. All maps of $\operatorname{Hom}(P, k)$ are $0$, so $\operatorname{Ext}_R^n(k, k) = k$ for every $n \geq 0$. Let $\pi_n \in \operatorname{Ext}^n$ be the class of the augmentation $P_n = R \to k$, and put $\xi = \pi_1$, $\eta = \pi_2$.

The identities $P_{n+2} \to P_n$ form a morphism $\tilde\eta\colon P \to P[2]$ over $\eta$. So $\pi_n\eta = \pi_{n+2}$, and $\eta^m = \pi_{2m}$ and $\xi\eta^m = \pi_{2m+1}$.

A lift $\tilde\xi\colon P \to P[1]$ of $\xi$ consists of $s_n\colon P_{n+1} \to P_n$ with $s_0 = 1$ and $s_{n-1}d_{n+1} = -d_ns_n$, since $P[1]$ has the differential $-d$. We can take $s_n = 1$ for even $n$ and $s_n = -x$ for odd $n$: for odd $n$ both sides are $x^2$, and for even $n > 0$ both sides are $-x^2$. So $\xi\xi$ is the class of $P_2 \xrightarrow{-x} P_1 \to k$, which is $0$. And $\eta\xi$ is the class of $P_3 \xrightarrow{1} P_2 \to k$, which is $\pi_3 = \xi\eta$. So the Ext algebra has the basis $\eta^m, \xi\eta^m$ with $\xi^2 = 0$ and $\xi\eta = \eta\xi$. This is $k[\xi, \eta]/(\xi^2)$.
:::

::: solution exr:exto-order
$R$ has no zero divisors, so $x$ is injective on $R$. On $R/(x) = k[y, z]$ the other two elements act as $y$ and $z$, and these form a regular sequence. In the other order, $z(1 - x) \cdot y = z \cdot y(1 - x)$ is $0$ in $R/(y(1 - x))$, and $y$ is not $0$ there. So the second element is not injective, and the sequence is not regular.

The two Koszul complexes are isomorphic, since the order of the factors does not matter. By @thm:exto-koszul-regular the homology is $0$ in positive degrees. In degree $0$ it is $R/(x, y(1 - x), z(1 - x)) = R/(x, y, z) = k$.
:::

::: solution exr:exto-product-ring
A module over $R \times R'$ is a direct sum $M \oplus M'$ of an $R$-module and an $R'$-module, given by the idempotents $(1, 0)$ and $(0, 1)$. Homomorphisms are pairs of homomorphisms. So $M \oplus M'$ is projective exactly when $M$ and $M'$ are, and resolutions are pairs of resolutions. Hence $\operatorname{pd}(M \oplus M') = \max(\operatorname{pd} M, \operatorname{pd} M')$. Take the supremum over all pairs.
:::

::: solution exr:exto-two-quadrics
1. The polynomials $q_1$ and $q_3$ are irreducible and not proportional, and $S$ has unique factorization. So $q_3f \in (q_1)$ gives $f \in (q_1)$, and $q_1, q_3$ is a regular sequence. By @thm:exto-koszul-regular the resolution is $0 \to S(-4) \to S(-2)^2 \to S$, and it is minimal. The series is $(1 - 2u^2 + u^4)/(1 - u)^4 = (1 + u)^2/(1 - u)^2$.
2. The coefficients of $(1 + u)^2/(1 - u)^2$ are $1$ for $j = 0$ and $(j + 1) + 2j + (j - 1) = 4j$ for $j \geq 1$. The difference to $3j + 1$ is $j - 1$ for $j \geq 1$. The line $y = z = 0$ is in the zero set of $q_1$ and $q_3$, but $q_2 = xw$ is not $0$ on it. A line has $j + 1$ monomials of degree $j$. It meets the cubic in the two points $(1 : 0 : 0 : 0)$ and $(0 : 0 : 0 : 1)$, and $j - 1 = (j + 1) - 2$.
:::

::: solution exr:exto-yoneda-product
*Part 1.* The product is a composition in $\mathsf{K}$, and $\alpha \mapsto \tilde\alpha$ is an isomorphism of groups. So the product is additive in both factors. Let $\gamma \in \operatorname{Ext}^r(C, D)$, and let $\tilde\beta\colon Q \to U[q]$ be over $\beta$ for a projective resolution $U \to C$. Then $\tilde\beta[p]\tilde\alpha$ is over $\beta\alpha$. So both $(\gamma\beta)\alpha$ and $\gamma(\beta\alpha)$ are the class of $\gamma[p + q]\,\tilde\beta[p]\,\tilde\alpha$. The identity of $P$ is over $1_A$, so $\alpha 1_A = \alpha$. The element $1_B$ is the augmentation $Q \to B$, and its composition with $\tilde\alpha$ is $\alpha$. So $1_B\alpha = \alpha$.

*Part 2.* Let $\varphi\colon P \to X$ and $\psi\colon Q \to Y$ be lifts. So $\varphi_p\colon P_p \to B$ and $\psi_q\colon Q_q \to C$, and by @lem:exto-yoneda-class $c(X) = \varepsilon_p[\varphi_p]$ and $c(Y) = \varepsilon_q[\psi_q]$. Since $\varphi_pd = 0$ and the $P_{p+j}$ are projective, there are $t_j\colon P_{p+j} \to Q_j$ with $\varepsilon t_0 = \varphi_p$ and $dt_j = t_{j-1}d$.

The complex $Q[p]$ has the differential $(-1)^pd$. So the maps $(-1)^{pj}t_j$ form a morphism $P \to Q[p]$ over $[\varphi_p]$. Hence
$$ c(Y)c(X) = \varepsilon_p\varepsilon_q(-1)^{pq}[\psi_qt_q] . $$
On the other side, $\varphi_0, \dots, \varphi_{p-1}, \psi_0t_0, \dots, \psi_{q-1}t_{q-1}, \psi_qt_q$ is a lift for $Y \circ X$. The only new condition is at the joint: the map $Y_0 \to B \to X_{p-1}$ sends $\psi_0t_0$ to the image of $\varepsilon t_0 = \varphi_p$ in $X_{p-1}$, and this is $\varphi_{p-1}d$. So $c(Y \circ X) = \varepsilon_{p+q}[\psi_qt_q]$. The two results agree, since
$$ \frac{(p + q)(p + q + 1)}{2} = \frac{p(p + 1)}{2} + \frac{q(q + 1)}{2} + pq . $$
:::

::: solution exr:exto-multiplicity
Let $K$ be the kernel of $x$ on $M$. It is finitely generated. A finitely generated module has finite length exactly when every prime ideal that contains its annihilator is maximal. If a prime ideal $\mathfrak{p}$ contains the annihilator of $K$, then $x \in \mathfrak{p}$ and $M_{\mathfrak{p}} \neq 0$. By Nakayama's lemma $(M/xM)_{\mathfrak{p}} \neq 0$, so $\mathfrak{p}$ is maximal. Hence $K$ has finite length.

Let $T_n$ be the kernel of $x^n$ on $M$. The $T_n$ increase, so $T_n = T$ for all large $n$. The multiplication by $x^n$ gives a surjection $M/xM \to x^nM/x^{n+1}M$. An element $m$ is in its kernel when $x^nm = x^{n+1}m'$, that is, when $m \in T_n + xM$. So the kernel is $(T + xM)/xM \cong T/(T \cap xM)$. If $xm \in T$, then $m \in T_{n+1} = T$, so $T \cap xM = xT$. It follows that
$$ \ell(M/x^{n+1}M) - \ell(M/x^nM) = \ell(x^nM/x^{n+1}M) = \ell(M/xM) - \ell(T/xT) . $$
All these lengths are finite, by induction on $n$. The module $T$ has finite length: each $T_{i+1}/T_i$ embeds in $K$ by $x^i$. So the kernel $K$ and the cokernel $T/xT$ of $x$ on $T$ have the same length. Finally $H_0(x; M) = M/xM$ and $H_1(x; M) = K$.
:::

::: solution exr:exto-flat-sequences
1. The kernel of $M \otimes_R N' \to M \otimes_R N$ is a quotient of $\operatorname{Tor}_1^R(M, N'') = 0$ by @eq:exto-tor-long. In the same sequence $\operatorname{Tor}_2^R(M, N'') = 0 \to \operatorname{Tor}_1^R(M, N') \to \operatorname{Tor}_1^R(M, N) \to 0$. So one of the two is $0$ for all $M$ exactly when the other is.
2. Let $Z^i$ be the cocycles. Since $C$ is acyclic, $0 \to Z^i \to C^i \to Z^{i+1} \to 0$ is exact. For large $i$ we have $Z^i = 0$. By descending induction and part 1 all $Z^i$ are flat, and these sequences stay exact after $M \otimes_R -$. So $M \otimes_R C$ is made of short exact sequences, and it is acyclic.
3. Let $R = \mathbb{Z}/4$ and $C^i = R$ for all $i \in \mathbb{Z}$, with $d = 2$. This is acyclic. After the tensor product with $\mathbb{Z}/2$ all differentials are $0$.
:::

::: solution exr:exto-p-inverted
Let $F$ be free with the basis $e_0, e_1, \dots$ and $F'$ free with the basis $f_0, f_1, \dots$. The sequence
$$ 0 \to F' \to F \to \mathbb{Z}[1/p] \to 0, \qquad f_n \mapsto e_n - pe_{n+1}, \quad e_n \mapsto p^{-n} , $$
is exact. The first map is injective, because the last coefficient of the image is $-p$ times the last coefficient of the element. Modulo its image every element of $F$ is an integer multiple $ae_N$ of one basis element, and $ap^{-N} = 0$ only for $a = 0$.

So $\operatorname{Ext}^1(\mathbb{Z}[1/p], \mathbb{Z})$ is the cokernel of the map $(a_n) \mapsto (a_n - pa_{n+1})$ on the group of all integer sequences. Send a sequence $(c_n)$ to $\sum_n p^nc_n \in \mathbb{Z}_p$ modulo $\mathbb{Z}$. This is onto, since every $p$-adic integer has such an expansion. For $c_n = a_n - pa_{n+1}$ the partial sums are $a_0 - p^{N+1}a_{N+1}$, so the sum is $a_0 \in \mathbb{Z}$. Conversely, let $\sum_n p^nc_n = a_0$ be an integer. Then $a_0 - c_0 - pc_1 - \dots - p^nc_n$ is an integer that $p^{n+1}$ divides in $\mathbb{Z}_p$, so also in $\mathbb{Z}$. Let $a_{n+1}$ be the quotient. Then $c_n = a_n - pa_{n+1}$ for all $n$. So the kernel is the image, and the cokernel is $\mathbb{Z}_p/\mathbb{Z}$.
:::

::: solution exr:exto-whitehead
Let $A' \subseteq A$. By @eq:exto-ext-long-first and @cor:exto-pid the map $\operatorname{Ext}^1(A, \mathbb{Z}) \to \operatorname{Ext}^1(A', \mathbb{Z})$ is onto. So $\operatorname{Ext}^1(A', \mathbb{Z}) = 0$ for every subgroup. If $A$ had an element of order $n > 1$, then $\operatorname{Ext}^1(\mathbb{Z}/n, \mathbb{Z}) = \mathbb{Z}/n$ would be $0$. So $A$ is torsion-free, and finitely generated torsion-free groups are free.

For countable $A$ the answer is yes, by a theorem of Stein. Shelah showed that the usual axioms of set theory do not decide the question for groups with $\aleph_1$ elements [@shelah1974]. With Gödel's axiom $V = L$ every such group is free. With Martin's axiom and the negation of the continuum hypothesis there is a group that is not free.
:::

::: solution exr:exto-monomial
Suppose that $(x_1 \cdots x_d)^t \in (x_1^{t+1}, \dots, x_d^{t+1})$. In $M = R/(x_2^{t+1}, \dots, x_d^{t+1})$ we have $x_1^t(x_2 \cdots x_d)^t = x_1^{t+1}m$ for some $m \in M$. The element $x_1$ is regular on $M$, since $x_2^{t+1}, \dots, x_d^{t+1}, x_1$ is a regular sequence. So $(x_2 \cdots x_d)^t \in x_1M$, which means $(x_2 \cdots x_d)^t \in (x_1, x_2^{t+1}, \dots, x_d^{t+1})$. Repeat this with $x_2$, and so on. After $d$ steps $1 \in (x_1, \dots, x_d)$, a contradiction.

A *big Cohen-Macaulay module* is a module $M$, which need not be finitely generated, with $M \neq (x_1, \dots, x_d)M$ on which $x_1, \dots, x_d$ is a regular sequence. The argument works with $M$ in place of $R$ when the powers are also regular in every order on $M$, and one can arrange this by completion. So the conjecture follows from the existence of such modules. Hochster built them for rings that contain a field. André proved the direct factor conjecture, which is equivalent to the monomial conjecture, for all rings, and he found big Cohen-Macaulay algebras in mixed characteristic [@andre2018].
:::

::: solution exr:exto-cycles
For $p = 2$ and $p = 3$ the program gives the same numbers $\beta_{ij}$. Here $\beta_{00} = 1$, and the other nonzero numbers are in the table.

| $n$ | $\beta_{ij}$ |
| --- | --- |
| 3 | $\beta_{12} = 3$, $\beta_{23} = 2$ |
| 4 | $\beta_{12} = 4$, $\beta_{23} = 4$, $\beta_{34} = 1$ |
| 5 | $\beta_{12} = 5$, $\beta_{23} = 5$, $\beta_{35} = 1$ |
| 6 | $\beta_{12} = 6$, $\beta_{23} = 6$, $\beta_{24} = 3$, $\beta_{35} = 6$, $\beta_{46} = 2$ |
| 7 | $\beta_{12} = 7$, $\beta_{23} = 7$, $\beta_{24} = 7$, $\beta_{35} = 14$, $\beta_{46} = 7$, $\beta_{57} = 1$ |
| 8 | $\beta_{12} = 8$, $\beta_{23} = 8$, $\beta_{24} = 12$, $\beta_{35} = 24$, $\beta_{46} = 12$, $\beta_{58} = 1$ |

The last module is $S(-n)$ for $n = 4, 5, 7, 8$. For $n = 3$ and $n = 6$ it is $S(-n)^2$. This suggests that the multiples of $3$ are the exceptions.
:::

::: solution exr:exto-lean
The group `ZMod n` is cyclic, and Mathlib counts the kernel of multiplication by $m$ on a finite cyclic group. The rest is the size of `ZMod n` and the order of the two numbers in the gcd.

```lean
import Mathlib

theorem card_ker (m n : ℕ) [NeZero n] :
    Nat.card {x : ZMod n // m • x = 0} = Nat.gcd m n := by
  have h := IsAddCyclic.card_nsmulAddMonoidHom_ker (G := ZMod n) m
  rw [Nat.card_zmod] at h
  rw [Nat.gcd_comm, ← h]
  rfl
```
:::
