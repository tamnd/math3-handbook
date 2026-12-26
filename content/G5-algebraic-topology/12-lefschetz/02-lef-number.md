---
title: The Lefschetz number
---

The examples of Section 12.1 suggest one number for each map. This section defines it, shows that it depends only on the homotopy class, and computes it from the cells.

## The definition

Homology with coefficients in $\mathbb{Q}$ is that of Section 9.2. If $X$ is a finite CW complex, each $H_k(X; \mathbb{Q})$ is a vector space of finite dimension, and it is $0$ for $k > \dim X$. By @thm:coh-uct-homology and $\operatorname{Tor}(A, \mathbb{Q}) = 0$, it is $H_k(X) \otimes \mathbb{Q}$, of dimension the Betti number $b_k(X)$ (@def:shom-betti). The same holds for a retract $X$ of a finite CW complex $Y$. Indeed $r i = \mathrm{id}$ makes $H_k(X)$ a direct summand of $H_k(Y)$, for the inclusion $i$ and the retraction $r$.

::: definition def:lef-number (Lefschetz number)
Let $X$ be a space whose rational homology groups $H_k(X; \mathbb{Q})$ have finite dimension and vanish for large $k$. The **Lefschetz number** of a map $f \colon X \to X$ is
$$ L(f) = \sum_{k \ge 0} (-1)^k \operatorname{tr} \big( f_* \colon H_k(X; \mathbb{Q}) \to H_k(X; \mathbb{Q}) \big) . $$ {#eq:lef-number}
:::

::: lean def:lef-number
:::

Let $F_k = H_k(X) / T_k$ for the torsion subgroup $T_k$, a free group of rank $b_k$. The map $f_*$ sends $T_k$ into $T_k$, so it induces a map of $F_k$, with an integer matrix in a basis of $F_k$. That basis is also a basis of $H_k(X) \otimes \mathbb{Q}$, where $f_*$ has the same matrix. So $L(f)$ is the alternating sum of the traces of $f_*$ on the free parts of $H_k(X)$, and it is an integer.

::: proposition prop:lef-homotopy-invariance (Rules for the Lefschetz number) {lean="none: this library has not stated it yet"}
Let $X$ and $Y$ be as in @def:lef-number.

1. If $f \simeq g \colon X \to X$, then $L(f) = L(g)$.
2. $L(\mathrm{id}_X) = \sum_k (-1)^k b_k(X)$, which is $\chi(X)$ for a finite CW complex $X$.
3. If $X$ is path-connected and $f$ is homotopic to a constant map, then $L(f) = 1$.
4. For maps $h \colon X \to Y$ and $g \colon Y \to X$, $L(g h) = L(h g)$.
:::

::: proof
Part 1 holds since $f_* = g_*$ (@thm:shom-homotopy-invariance), and the same proof works with $\mathbb{Q}$ coefficients. In part 2 each trace is $\operatorname{tr} \mathrm{id} = b_k$, and @eq:cell-euler-betti gives $\chi(X)$. In part 3 a constant map $c$ factors through a point, so $c_* = 0$ on $H_k$ for $k > 0$. On $H_0(X; \mathbb{Q}) \cong \mathbb{Q}$, spanned by the class of a point, $c_*$ is the identity. So $L(c) = 1$, and part 1 gives $L(f) = 1$. Part 4 is rule 1 of Section 12.1, $\operatorname{tr}(g_* h_*) = \operatorname{tr}(h_* g_*)$, in each degree.
:::

For the maps of Section 12.1, $L(f_d) = 1 - d$, $L(\rho) = 2$, $L(a) = 0$ and $L(\tau) = 0$. For a map $f \colon S^n \to S^n$ with $n \ge 1$,
$$ L(f) = 1 + (-1)^n \deg f . $$ {#eq:lef-sphere}
For the Klein bottle $K$, $H_1(K; \mathbb{Q}) \cong \mathbb{Q}$ and $H_2(K; \mathbb{Q}) = 0$, by @prop:shom-klein. So $L(f) = 1 - t$, where $f$ multiplies $H_1(K; \mathbb{Q})$ by $t$, and $L(\mathrm{id}_K) = 0 = \chi(K)$.

## The Hopf trace formula

The definition uses homology. The chain groups are often easier, since a map acts on them by explicit matrices. The next lemma is linear algebra.

::: lemma lem:lef-chain-trace (Traces on a chain complex) {lean="none: this library has not stated it yet"}
Let $C$ be a chain complex of vector spaces over $\mathbb{Q}$, with $\dim C_k < \infty$ for all $k$ and $C_k = 0$ for $k < 0$ and $k > N$. Let $\varphi \colon C \to C$ be a chain map, and $\varphi_*$ the induced map on $H_k(C)$. Then
$$ \sum_{k=0}^{N} (-1)^k \operatorname{tr} \varphi_k = \sum_{k=0}^{N} (-1)^k \operatorname{tr} \varphi_* |_{H_k(C)} . $$ {#eq:lef-chain-trace}
:::

::: proof
Let $Z_k = \ker \partial_k$ and $B_k = \operatorname{im} \partial_{k+1}$, so $B_k \subseteq Z_k \subseteq C_k$ and $H_k(C) = Z_k / B_k$. Since $\partial \varphi = \varphi \partial$, the map $\varphi_k$ sends $Z_k$ into $Z_k$ and $B_k$ into $B_k$. By rule 2 of Section 12.1, applied to $Z_k \subseteq C_k$ and to $B_k \subseteq Z_k$,
$$ \operatorname{tr} \varphi_k = \operatorname{tr} \varphi_k |_{B_k} + \operatorname{tr} \varphi_* |_{H_k(C)} + \operatorname{tr} \bar{\varphi}_k , $$
where $\bar{\varphi}_k$ is the map induced on $C_k / Z_k$. The boundary $\partial_k$ induces an isomorphism $C_k / Z_k \to B_{k-1}$, and $\partial_k \varphi_k = \varphi_{k-1} \partial_k$. So $\bar{\varphi}_k$ and $\varphi_{k-1}|_{B_{k-1}}$ are conjugate, and they have the same trace. Write $\beta_k = \operatorname{tr} \varphi_k |_{B_k}$, with $\beta_{-1} = \beta_N = 0$. Then $\operatorname{tr} \varphi_k = \operatorname{tr} \varphi_* |_{H_k(C)} + \beta_k + \beta_{k-1}$. In the alternating sum each $\beta_k$ occurs with the signs $(-1)^k$ and $(-1)^{k+1}$, so it cancels.
:::

Let $X$ be a finite CW complex and $f \colon X \to X$ a cellular map. By @def:cell-cellular-map, $f$ induces a chain map $f_k$ of the cellular chain complex $C^{\mathrm{CW}}(X)$, and its maps on homology are $f_*$ under the isomorphism of @thm:cell-cellular-singular. Choose an orientation of each cell, so that $C^{\mathrm{CW}}_k(X) = \mathbb{Z}^{c_k}$ and $f_k$ is an integer matrix.

::: theorem thm:lef-hopf-trace (The Hopf trace formula) {lean="none: the statement uses the cellular chain complex, which this library has not defined yet"}
Let $X$ be a finite CW complex of dimension $N$, and let $f \colon X \to X$ be a cellular map. Then
$$ L(f) = \sum_{k=0}^{N} (-1)^k \operatorname{tr} \big( f_k \colon C^{\mathrm{CW}}_k(X) \to C^{\mathrm{CW}}_k(X) \big) . $$ {#eq:lef-hopf-trace}
:::

::: proof
Let $C = C^{\mathrm{CW}}(X) \otimes \mathbb{Q}$, with the chain map $f_k \otimes 1$. Its matrices are those of $f_k$, so the left side of @eq:lef-chain-trace is the right side of @eq:lef-hopf-trace. The complex $C^{\mathrm{CW}}(X)$ is free, so @thm:coh-uct-homology gives $H_k(C) \cong H_k^{\mathrm{CW}}(X) \otimes \mathbb{Q}$, naturally, since the Tor term vanishes. With @thm:cell-cellular-singular this is $H_k(X) \otimes \mathbb{Q} \cong H_k(X; \mathbb{Q})$, and the maps correspond to $f_*$. So the right side of @eq:lef-chain-trace is $L(f)$.
:::

In the matrix of $f_k$, the diagonal entry at a cell $e$ is the degree with which $f$ maps $e$ onto itself. So $L(f)$ only sees cells that $f$ maps over themselves. Here is the computation as a procedure.

::: algorithm alg:lef-number (Lefschetz number of a cellular map)
1. input: the boundary matrices $D_1, \ldots, D_N$ of a finite chain complex of free groups, and integer matrices $F_0, \ldots, F_N$ of a chain map $F$
2. check that $D_k F_k = F_{k-1} D_k$ for $1 \le k \le N$, and stop if one fails
3. return $\sum_{k=0}^{N} (-1)^k \operatorname{tr} F_k$
:::

The function `Number` of `examples/G5/lefschetz/lefschetz.go` follows @alg:lef-number. The function `HomologyTraces` computes the same sum from bases of the rational homology. On the cellular complex of $S^2$ with one $0$-cell and one $2$-cell, the identity has the matrices $(1)$ and $(1)$, and `Number` returns $2$.

::: example ex:lef-rp2-cells (Maps of the projective plane)
Give $\mathbb{R}P^2$ its cells $e_0$, $e_1$, $e_2$, with $d_1 = 0$ and $d_2 = 2$ (@prop:cell-rpn). A cellular map $f$ has $f_0 = (1)$, $f_1 = (m)$ and $f_2 = (n)$ for integers $m$ and $n$. The relation $d_2 f_2 = f_1 d_2$ reads $2 n = 2 m$, so $m = n$. Then @eq:lef-hopf-trace gives $L(f) = 1 - m + m = 1$, as $H_k(\mathbb{R}P^2; \mathbb{Q})$ is $\mathbb{Q}$ for $k = 0$ and $0$ otherwise.
:::

::: check chk:lef-number
1. Compute $L(f)$ for $f \colon S^1 \vee S^1 \to S^1 \vee S^1$ that sends the loop $a$ to $a b$ and the loop $b$ to $b$, with the base point fixed.
2. Show that $L(f) = 1 - \deg f$ for each map $f$ of $S^1$, with @eq:lef-sphere.
3. Show that $L(f)$ is the same for all maps of a contractible space $X$.
:::
