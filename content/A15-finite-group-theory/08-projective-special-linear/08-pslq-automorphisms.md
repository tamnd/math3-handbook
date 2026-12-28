---
title: Automorphisms
---

In Section 7.7 the outer automorphism group measured how many groups lie closely above a simple group. For $\mathrm{PSL}_n(q)$ there are three natural kinds of automorphisms that are not inner.

::: definition def:pslq-automorphisms (Diagonal, field and graph automorphisms) {lean="none: not in Mathlib"}
Let $q = p^f$ and $\varphi(x) = x^p$. The following maps are automorphisms of $\mathrm{SL}_n(q)$. They map scalar matrices to scalar matrices, so they give automorphisms of $\mathrm{PSL}_n(q)$.

1. A *diagonal automorphism* is $g \mapsto hgh^{-1}$ with a diagonal matrix $h \in \mathrm{GL}_n(q)$.
2. A **field automorphism** applies a power $\varphi^j$ to all entries of $g$.
3. The **graph automorphism** is $g \mapsto (g^T)^{-1}$, where $g^T$ is the transposed matrix.
:::

The diagonal matrices and $\mathrm{SL}_n(q)$ generate $\mathrm{GL}_n(q)$. So the diagonal and the inner automorphisms generate the group of the conjugations with elements of $\mathrm{PGL}_n(q)$. The graph automorphism sends the stabilizer of a point to the stabilizer of a subspace of dimension $n - 1$. The word *graph* refers to a symmetry of a diagram with $n - 1$ vertices in a row, which one attaches to the group. For $n = 2$ we get nothing new:
$$
(g^T)^{-1} = JgJ^{-1} \quad\text{with } J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \text{ and } g \in \mathrm{SL}_2(q) .
$$ {#eq:pslq-inverse-transpose}

## The case n = 2

Let $\mathrm{P}\Gamma\mathrm{L}_2(q)$ be the group of the permutations
$$
x \mapsto \frac{a\varphi^j(x) + b}{c\varphi^j(x) + d}, \qquad ad - bc \ne 0, \quad 0 \le j < f,
$$ {#eq:pslq-semilinear}
of the projective line over $\mathbb{F}_q$, where $\varphi(\infty) = \infty$. It is a group, because $\varphi^jg\varphi^{-j}$ is the map $g$ with $\varphi^j$ applied to its coefficients. If $\varphi^j \in \mathrm{PGL}_2(q)$, then $\varphi^j = 1$, because only the identity in $\mathrm{PGL}_2(q)$ fixes $0$, $1$ and $\infty$. So $\mathrm{P}\Gamma\mathrm{L}_2(q)$ has $f\,q(q^2 - 1)$ elements.

::: theorem thm:pslq-aut-two (Automorphisms in dimension two) {lean="none: not in Mathlib"}
Let $q = p^f \ge 2$ and $G = \mathrm{PSL}_2(q)$. Let $d = \gcd(2, q - 1)$, which is not the matrix entry above. For each automorphism $\alpha$ of $G$ there is exactly one $\tau \in \mathrm{P}\Gamma\mathrm{L}_2(q)$ with $\alpha(g) = \tau g\tau^{-1}$ for all $g \in G$. So
$$
\operatorname{Aut}(G) \cong \mathrm{P}\Gamma\mathrm{L}_2(q) \qquad\text{and}\qquad \operatorname{Aut}(G)/\operatorname{Inn}(G) \cong \mathbb{Z}/d \times \mathbb{Z}/f .
$$ {#eq:pslq-out-two}
:::

::: proof
*Plan of the proof.* An automorphism permutes the Sylow $p$-subgroups, and these correspond to the points of the projective line. So it comes from a permutation of the points. After multiplication with an element of $\mathrm{PGL}_2(q)$ this permutation fixes $\infty$, $0$ and $1$. Then we show that it respects sums and products. We do not need the list of all subgroups.

*Step 1: a permutation of the points.* The automorphism $\alpha$ maps a subgroup of order $q$ to a subgroup of order $q$. So it permutes the Sylow $p$-subgroups. By @thm:pslq-partition these are the groups $U_x$, and $x \mapsto U_x$ is a bijection, because $x$ is the only point fixed by $U_x$. Define $\sigma$ by $\alpha(U_x) = U_{\sigma(x)}$. This is a permutation of $X$. We have $gU_xg^{-1} = U_{gx}$, so
$$
U_{\sigma(gx)} = \alpha(gU_xg^{-1}) = \alpha(g)U_{\sigma(x)}\alpha(g)^{-1} = U_{\alpha(g)\sigma(x)} .
$$
Hence $\sigma g = \alpha(g)\sigma$ as permutations, that is, $\alpha(g) = \sigma g\sigma^{-1}$. If $\sigma'$ has the same property, then $\rho = \sigma^{-1}\sigma'$ commutes with all elements of $G$. So $\rho$ maps the only fixed point of $U_x$ to itself, for each $x$, and $\rho = 1$. Therefore $\sigma$ is unique.

So $\operatorname{Aut}(G)$ is isomorphic to the group $\mathcal{N}$ of the permutations of $X$ that normalize $G$. The group $\mathcal{N}$ contains $\mathrm{PGL}_2(q)$. It also contains $\varphi$, because $\varphi$ maps squares to squares.

*Step 2: three fixed points.* Let $\sigma \in \mathcal{N}$. As $\mathrm{PGL}_2(q)$ is 3-transitive (@prop:prim-pgl2), there is an $h \in \mathrm{PGL}_2(q)$ such that $\tau = h\sigma$ fixes $\infty$, $0$ and $1$. We must show that $\tau$ is a power of $\varphi$.

*Step 3: sums.* As $\tau$ normalizes $G$ and fixes $\infty$, it normalizes $U_\infty$. So for each $b \in \mathbb{F}_q$ there is a $b'$ with $\tau(x + b) = \tau(x) + b'$ for all $x$. With $x = 0$ we get $b' = \tau(b)$. So $\tau(x + b) = \tau(x) + \tau(b)$.

*Step 4: products.* In the same way $\tau$ normalizes $G_{0,\infty} = \{x \mapsto sx : s \in S\}$. So for $s \in S$ there is an $s'$ with $\tau(sx) = s'\tau(x)$ for all $x$. With $x = 1$ we get $s' = \tau(s)$. So $\tau(sx) = \tau(s)\tau(x)$ if $s$ is a square. Now let $c \in \mathbb{F}_q$ be arbitrary. If $q$ is even, $c$ is a square. If $q$ is odd, then
$$
c = \Bigl(\frac{c + 1}{2}\Bigr)^2 - \Bigl(\frac{c - 1}{2}\Bigr)^2
$$ {#eq:pslq-difference-squares}
is a difference of squares, and Step 3 gives $\tau(cx) = \tau(c)\tau(x)$ again. So $\tau$ is an automorphism of the field $\mathbb{F}_q$. By @prop:pslq-finite-field it is a power of $\varphi$.

*Step 5: the quotient.* We have shown $\mathcal{N} = \mathrm{P}\Gamma\mathrm{L}_2(q)$. The inner automorphisms correspond to $G$. Let $\zeta$ generate $\mathbb{F}_q^\times$, and let $\delta(x) = \zeta x$. The quotient $\mathrm{PGL}_2(q)/G$ has order $d$ and is generated by $\delta$. We have $\varphi\delta\varphi^{-1}(x) = \zeta^px$, and $\zeta^p/\zeta = \zeta^{p-1}$ is a square. For odd $p$ the exponent $p - 1$ is even, and for $p = 2$ each element is a square. So $\delta$ and $\varphi$ commute modulo $G$. As no power of $\varphi$ other than 1 lies in $\mathrm{PGL}_2(q)$, the quotient $\mathcal{N}/G$ is the direct product of the groups generated by $\delta$ and $\varphi$.
:::

The proof works for each $q$, also for the solvable groups with $q = 2$ and $3$. For $q = 5$ it gives $\operatorname{Aut}(A_5) \cong \mathrm{PGL}_2(5)$, a group of order 120. By @thm:gfit-aut-symmetric it is $S_5$.

::: example ex:pslq-ten-points (Three groups of order 720)
Let $q = 9$, so $d = f = 2$ and $G = \mathrm{PSL}_2(9) \cong A_6$. The automorphism group $\mathrm{P}\Gamma\mathrm{L}_2(9)$ has 1440 elements, and $\mathrm{P}\Gamma\mathrm{L}_2(9)/G \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. So there are exactly three groups of order 720 between $G$ and $\mathrm{P}\Gamma\mathrm{L}_2(9)$, see @fig:pslq-automorphisms:

1. $\mathrm{PGL}_2(9)$ contains $x \mapsto \zeta x$, where $\zeta = 1 + i$ is not a square.
2. The second group contains $x \mapsto x^3$. It is $S_6$. For $S_6$ acts faithfully on the ten bisections in the proof of @thm:pslq-isomorphisms, and there $(a_1\, a_2)$ acts as $r + si \mapsto -r + si = -(r + si)^3$. As $-1 = i^2$ is a square, this map lies in $G$ times $x \mapsto x^3$.
3. The third group contains $x \mapsto \zeta x^3$. It is called $M_{10}$.

So the groups of @ex:gfit-a6 have become concrete. In @exr:pslq-m10 we show that no two of them are isomorphic. The automorphism $x \mapsto \zeta x$ of $A_6$ is not induced by $S_6$. This is the exceptional automorphism of @thm:gfit-s6, seen on the projective line.
:::

::: figure fig:pslq-automorphisms {fig=a15-pslq-automorphisms width=0.8}
The groups between $\mathrm{PSL}_2(9)$ and $\mathrm{P}\Gamma\mathrm{L}_2(9)$. Each line is an inclusion of index 2, and its label is a map that generates the larger group together with the smaller one. Here $\zeta = 1 + i$ generates $\mathbb{F}_9^\times$.
:::

## The general case

For $n \ge 3$ the graph automorphism is not a product of the other kinds (@exr:pslq-inverse-transpose). Schreier and van der Waerden proved that there is nothing else: each automorphism of $\mathrm{PSL}_n(q)$ is a product of an inner, a diagonal, a field and a graph automorphism [@schreierwaerden1928]. So the quotient $\operatorname{Aut}/\operatorname{Inn}$ has order $2df$ with $d = \gcd(n, q - 1)$. We do not prove this here. We can test it with two isomorphisms: for $\mathrm{PSL}_3(2) \cong \mathrm{PSL}_2(7)$ and for $\mathrm{PSL}_4(2) \cong A_8$ both sides say 2.

The [[schur-multiplier]] of $\mathrm{PSL}_n(q)$ is also known. If $\mathrm{PSL}_n(q)$ is simple, then $\mathrm{SL}_n(q)$ is a perfect central extension of it with a kernel of order $d$. In most cases it is the largest one, so the multiplier is cyclic of order $d$. There are a few exceptions with small $n$ and $q$, where the multiplier is larger [@wilson2009, Chapter 3]. For $n = 2$ the study of this question goes back to Schur [@schur1907]. We do not prove these facts here. For $\mathrm{PSL}_2(5) \cong A_5$ we have $d = 2$, and this agrees with @prop:tnsf-a5-cover. The same group is $\mathrm{PSL}_2(4)$, where $d = 1$. So $q = 4$ is one of the exceptions.

::: check chk:pslq-automorphisms
1. What is the order of the automorphism group of $\mathrm{PSL}_2(8)$? For which $q \le 13$ is each automorphism of $\mathrm{PSL}_2(q)$ inner?
2. Let $g$ be a transvection with the center $\langle a \rangle$ and the axis $\ker f$, for a linear form $f$. What are the center and the axis of $(g^T)^{-1}$?
3. The map $\tau(x) = x^5$ of $\mathbb{F}_7$ fixes 0 and 1 and respects products. Why is it not one of the maps $\tau$ in the proof?
:::
