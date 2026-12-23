---
title: The largest part that is a rotation
---

A system may have some eigenfunctions, but not enough of them for a basis. Let $H_d$ be the closed linear span of all eigenfunctions in $L^2(\mu)$, and let $H_c$ be its orthogonal complement.

::: lemma lem:kpm-algebra (The σ-algebra of the eigenfunctions)
For each system the family $\mathcal{K} = \{ A \in \mathcal{B} : 1_A \in H_d \}$ is a σ-algebra with $T^{-1}\mathcal{K} \subseteq \mathcal{K}$, and $H_d = L^2(X, \mathcal{K}, \mu)$.
:::

::: proof
*Products.* Let $f$ be an eigenfunction. Then $\lvert f \rvert \circ T = \lvert f \rvert$ almost everywhere, so $f 1_{\{ \lvert f \rvert \le c \}}$ is an eigenfunction or $0$, and it tends to $f$ in $L^2$ for $c \to \infty$. So the span $E$ of the bounded eigenfunctions is dense in $H_d$. It is closed under products and conjugates. Let $u, v \in H_d$ be bounded, and let $u_j \to u$ and $v_k \to v$ in $L^2$ with $u_j, v_k \in E$. For fixed $k$ we have $u_j v_k \to u v_k$, so $u v_k \in H_d$. Then $u v_k \to uv$, so $uv \in H_d$.

*A σ-algebra.* Since $1 \in H_d$, the family $\mathcal{K}$ contains $X$ and the complements of its sets. By the first step it contains intersections of two sets. An increasing union of sets of $\mathcal{K}$ is a limit in $L^2$, so it is in $\mathcal{K}$. And $1_{T^{-1}A} = U1_A \in H_d$ for $A \in \mathcal{K}$.

*The space.* Simple functions of $\mathcal{K}$ are in $H_d$, so $L^2(X, \mathcal{K}, \mu) \subseteq H_d$. For the converse it is enough to take a bounded real $u \in H_d$, because $E$ is dense and contains the conjugates of its functions. Polynomials in $u$ are in $H_d$ by the first step. By @thm:sw-weierstrass so is $\varphi(u)$ for continuous $\varphi$. The function $1_{\{u > c\}}$ is a bounded limit of such functions, so $\{ u > c \} \in \mathcal{K}$ for each $c$.
:::

So $(X, \mathcal{K}, \mu, T)$ is a system, and the identity is a factor map to it from $(X, \mathcal{B}, \mu, T)$.

::: definition def:kpm-kronecker (Kronecker factor)
The **Kronecker factor** of a system $(X, \mathcal{B}, \mu, T)$ is the system $(X, \mathcal{K}, \mu, T)$, where $\mathcal{K}$ is the σ-algebra of the sets $A \in \mathcal{B}$ with $1_A \in H_d$.
:::

::: theorem thm:kpm-kronecker (The largest factor with discrete spectrum)
Let $(X, \mathcal{B}, \mu, T)$ be a system, invertible or not.

1. The Kronecker factor has discrete spectrum. If $\varphi$ is a factor map from $X$ to a system $(Y, \mathcal{C}, \nu, S)$ with discrete spectrum, then $\varphi^{-1}(C) \in \mathcal{K}$ for each $C \in \mathcal{C}$.
2. Let $T$ be ergodic and $L^2(\mu)$ separable, and let $\theta$ be the factor map of @lem:kpm-map to the rotation $R_a$ of $G_\Lambda$. Then $H_d = \{ F \circ \theta : F \in L^2(\nu) \}$. So $\mathcal{K}$ consists, up to null sets, of the sets $\theta^{-1}(B)$ with $B$ a Borel set of $G_\Lambda$.
3. $T$ is weakly mixing exactly if $\mu(A)$ is $0$ or $1$ for each $A \in \mathcal{K}$.
:::

::: proof
1. By @lem:kpm-algebra the eigenfunctions are functions in $L^2(X, \mathcal{K}, \mu)$ with a dense span. If $g$ is an eigenfunction of $S$, then $g \circ \varphi$ is one of $T$. The map $g \mapsto g \circ \varphi$ is an isometry, so it maps $L^2(\nu)$ into $H_d$. In particular $1_{\varphi^{-1}(C)} = 1_C \circ \varphi \in H_d$.
2. The map $F \mapsto F \circ \theta$ is an isometry and sends $\chi_\lambda$ to $g_\lambda$. The $\chi_\lambda$ have a dense span in $C(G_\Lambda)$, so in $L^2(\nu)$, and the $g_\lambda$ have a dense span in $H_d$. If $1_A = F \circ \theta$ almost everywhere, then $A$ is $\theta^{-1}(F^{-1}(1))$ up to a null set.
3. By @thm:wmx-eigenfunctions $T$ is weakly mixing exactly if $H_d$ consists of the constants.
:::

So the Kronecker factor of an ergodic standard system is a rotation of a compact group.

::: proposition prop:kpm-splitting (The two parts of $L^2$)
For each system and each $f \in L^2(\mu)$ the following are equivalent.

1. $f \in H_c$.
2. The measure $\sigma_f$ has no atoms.
3. $\langle U^n f, g \rangle \to 0$ in density for each $g \in L^2(\mu)$.
:::

The proof is @exr:kpm-splitting.

::: example ex:kpm-skew (A skew product)
Let $\alpha$ be irrational and $F(x, y) = (x + \alpha, y + x)$ on $\mathbb{T}^2$. The waves $e_{(k,l)}(x, y) = e^{2\pi i(kx + ly)}$ satisfy $U e_{(k,l)} = e^{2\pi i k\alpha} \, e_{(k + l, l)}$. For $l = 0$ these are eigenfunctions. Now let $l \ne 0$. The wave numbers $(k + nl, l)$ with $n \in \mathbb{Z}$ are all different, so $\langle U^n e_{(k,l)}, e_{(k,l)} \rangle = 0$ for $n \ne 0$. So these waves have the spectral measure $m$. The closed span of the waves with $l \ne 0$ is a sum of cyclic subspaces $Z(e_{(k,l)})$ with $0 \le k < \lvert l \rvert$. By @prop:kpm-cyclic and @lem:kpm-sums the spectral measure of each of its functions has a density. So this space is $H_c$ by @prop:kpm-splitting, and $H_d$ consists of the functions of $x$. The Kronecker factor is the rotation by $\alpha$, with $\theta(x, y) = x$ (@fig:kpm-kronecker). The maximal spectral type is the class of $m + \sum_k 2^{-\lvert k \rvert} \delta_{k\alpha}$.
:::

::: figure fig:kpm-kronecker {fig=n16-kpm-kronecker width=0.95}
The skew product $F(x, y) = (x + \alpha, y + x)$ with $\alpha = \sqrt2 - 1$. Left: a vertical strip and its first two images. Right: the correlations of $e^{2\pi i x}$ (real part) and of $e^{2\pi i y}$.
:::

::: check chk:kpm-kronecker
1. Find the Kronecker factor of the cat map.
2. What is the Kronecker factor of the product of an irrational rotation and the cat map?
3. Let $T$ be the identity. Find $H_d$ and $\mathcal{K}$.
:::
