---
title: Symmetric pairs
---

If $M$ is symmetric and $o \in M$, the symmetry $s_o$ acts on the isometries by $\varphi \mapsto s_o \varphi s_o$. This is an involution of the group. We now go the other way, from a group with an involution to the space.

::: definition def:rsym-pair (Symmetric pair)
Let $G$ be a connected Lie group, $\sigma \colon G \to G$ a smooth homomorphism with $\sigma \circ \sigma = \mathrm{id}$ and $\sigma \ne \mathrm{id}$, and $G^\sigma = \{g \in G : \sigma(g) = g\}$, with the component $(G^\sigma)_0$ of $e$. Let $K \subseteq G$ be a compact subgroup that is an embedded submanifold, with
$$ (G^\sigma)_0 \subseteq K \subseteq G^\sigma . $$
Then $(G, K)$ with $\sigma$ is a **symmetric pair**.
:::

Let $\mathfrak{g}$ be the Lie algebra of $G$, and $\theta = d\sigma_e$. Then $\theta^2 = 1$, and $\theta$ keeps the bracket (@thm:lgp-homomorphism). Let
$$ \mathfrak{k} = \{X \in \mathfrak{g} : \theta X = X\} , \qquad \mathfrak{p} = \{X \in \mathfrak{g} : \theta X = -X\} , \qquad \mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p} . $$
For $X \in \mathfrak{k}$ we have $\sigma(\exp tX) = \exp(t\theta X) = \exp tX$, so $\exp tX \in (G^\sigma)_0 \subseteq K$. On $K$ we have $\sigma = \mathrm{id}$, so $\mathfrak{k}$ is the whole Lie algebra of $K$. The signs of $\theta$ give the table of @fig:rsym-pairs:
$$ [\mathfrak{k}, \mathfrak{k}] \subseteq \mathfrak{k} , \qquad [\mathfrak{k}, \mathfrak{p}] \subseteq \mathfrak{p} , \qquad [\mathfrak{p}, \mathfrak{p}] \subseteq \mathfrak{k} . $$ {#eq:rsym-brackets}
Let $\mathrm{Ad}(g) = d(x \mapsto gxg^{-1})_e$. For $k \in K$ we have $\sigma(kgk^{-1}) = k\sigma(g)k^{-1}$, so $\mathrm{Ad}(k)$ commutes with $\theta$ and maps $\mathfrak{p}$ to itself.

::: figure fig:rsym-pairs {fig=g8-rsym-pairs width=0.95}
(a) The table of the brackets @eq:rsym-brackets. (b) A symmetric $3 \times 3$ matrix and a skew one, as elements of $\mathfrak{p}$ and $\mathfrak{k}$ for the pair $(\mathrm{SL}(3, \mathbb{R}), \mathrm{SO}(3))$. The bracket of two symmetric matrices is skew.
:::

## The quotient as a manifold

In G4 a group acts on a given manifold. Here the manifold has to be made.

::: lemma lem:rsym-quotient (Quotients by compact subgroups)
Let $K$ be a compact subgroup of a Lie group $G$ and an embedded submanifold, and let $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p}$ for a subspace $\mathfrak{p}$. Let $\pi \colon G \to G/K$ be the projection and $o = \pi(e)$. There is exactly one structure of a smooth manifold on $G/K$ for which $\pi$ is a submersion. With it $G$ acts smoothly on $G/K$, and $Y \mapsto \pi(\exp Y)$ is a diffeomorphism from a neighbourhood of $0$ in $\mathfrak{p}$ onto a neighbourhood of $o$.
:::

::: proof
*A slice.* Let $F \colon \mathfrak{p} \times K \to G$, $F(Y, k) = \exp(Y)k$. Its derivative at $(0, e)$ is $(Y, X) \mapsto Y + X$, a bijection. Since $F(Y, kk') = F(Y, k)k'$, the derivative at $(Y, k)$ is a bijection for all $k \in K$ if $Y$ is small. Moreover $F$ is injective on $V \times K$ for a small open $V \ni 0$. If not, there are $Y_i, Y_i' \to 0$ in $\mathfrak{p}$ and $h_i \in K$ with $\exp(Y_i) h_i = \exp(Y_i')$ and $(Y_i, h_i) \ne (Y_i', e)$. Then $h_i \to e$, and $F(Y_i, h_i) = F(Y_i', e)$. This is impossible for large $i$, because $F$ is injective near $(0, e)$. So $F$ is a diffeomorphism from $V \times K$ onto an open set of $G$.

*Topology.* Give $G/K$ the quotient topology. The map $\pi$ is open, since $\pi^{-1}(\pi(U)) = UK$ is open for open $U$. So $G/K$ has a countable basis. The set $\{(a, b) : a^{-1}b \notin K\}$ is open in $G \times G$, because $K$ is closed. Its image under the open map $\pi \times \pi$ is the complement of the diagonal. So $G/K$ is a Hausdorff space.

*Charts.* For $g \in G$ let $\psi_g \colon V \to G/K$, $\psi_g(Y) = g\exp(Y)K$. It is injective, continuous and open. If $g\exp(Y)K = h\exp(Y')K$, then $Y'$ is the first entry of $F^{-1}(h^{-1}g\exp(Y))$, a smooth function of $Y$. So the inverses of the $\psi_g$ form an atlas. On $gF(V \times K)$ the map $\pi$ is $gF(Y, k) \mapsto Y$ in the chart, a submersion.

*Action and uniqueness.* The map $(a, g) \mapsto \pi(ag)$ is smooth and factors through the submersion $\mathrm{id} \times \pi$. So the action is smooth by @cor:sie-characteristic. For two structures the same corollary shows that the identity of $G/K$ is a diffeomorphism.
:::

## The symmetric space of a pair

::: theorem thm:rsym-pair (Pairs give symmetric spaces)
Let $(G, K)$ be a symmetric pair, $M = G/K$, and identify $\mathfrak{p}$ with $T_oM$ by $d\pi_e$.

1. The metrics of $M$ for which $G$ acts by isometries correspond to the inner products of $\mathfrak{p}$ that $\mathrm{Ad}(K)$ keeps. There is at least one.
2. With each of these metrics $M$ is a symmetric space, and $s_o(gK) = \sigma(g)K$.
:::

::: proof
*Part 1.* For $k \in K$ and $Y \in \mathfrak{p}$ we have $k\exp(tY)K = \exp(t \, \mathrm{Ad}(k)Y)K$. So the derivative of $x \mapsto kx$ at $o$ is $\mathrm{Ad}(k)$ on $\mathfrak{p}$. If $G$ acts by isometries, $\mathrm{Ad}(K)$ keeps the inner product at $o$. Conversely let $\mathrm{Ad}(K)$ keep an inner product of $\mathfrak{p} = T_oM$. Carry it to $gK$ by $g$. The elements $gk$ give the same inner product, so it is well defined, and $G$ keeps it. Near $o$ we may take $g = \exp Y$ at $\pi(\exp Y)$. This depends smoothly on the point by @lem:rsym-quotient, so the metric is smooth.

An inner product that $\mathrm{Ad}(K)$ keeps exists. Take any inner product $\langle \, , \rangle'$ of $\mathfrak{p}$ and the mean of $\langle \mathrm{Ad}(k)X, \mathrm{Ad}(k)Y \rangle'$ over $k \in K$, with the invariant volume of the compact group $K$, as in the proof of @prop:rmet-biinvariant.

*Part 2.* The manifold $M$ is connected, since $G$ is. As $\sigma$ is the identity on $K$, the map $s(gK) = \sigma(g)K$ is well defined, and it is smooth by @cor:sie-characteristic. It has $s \circ s = \mathrm{id}$ and $s(\exp(Y)K) = \exp(-Y)K$ for $Y \in \mathfrak{p}$, so $ds_o = -1$. For $a \in G$ we have $s(ax) = \sigma(a)s(x)$. So the derivative of $s$ at $ao$ is the product of the derivatives of $a^{-1}$, of $s$ at $o$, and of $\sigma(a)$, and these are isometric. Hence $s$ is an isometry and the symmetry at $o$. The symmetry at $ao$ is $a \circ s \circ a^{-1}$.
:::

::: example ex:rsym-sphere-pair (Spheres and projective spaces)
Let $G = \mathrm{SO}(n + 1)$ with $n \ge 2$, $D = \operatorname{diag}(1, -1, \dots, -1)$ and $\sigma(g) = DgD$. The matrices with $\sigma(g) = g$ have two blocks, a number $\pm 1$ and an element of $\mathrm{O}(n)$ with the same determinant. For $K = (G^\sigma)_0 \cong \mathrm{SO}(n)$ we get $G/K = S^n$, and for $K = G^\sigma$ we get $\mathbb{R}P^n$. So one $\sigma$ can give two spaces. Here $\mathfrak{p}$ consists of the skew matrices with entries only in the first row and the first column.
:::

::: example ex:rsym-group-pair (A group as a quotient)
Let $U = \mathrm{SU}(2)$, $G = U \times U$ and $\sigma(a, b) = (b, a)$. Then $K = G^\sigma$ is the diagonal, and $(a, b)K \mapsto ab^{-1}$ is a bijection from $G/K$ onto $U$. It turns the action of $(a, b)$ into $x \mapsto axb^{-1}$. So the metrics of $G/K$ are the bi-invariant metrics of $U$. We have $\mathfrak{p} = \{(X, -X)\}$, and $(\exp X, \exp(-X))$ goes to $\exp(2X)$. The same holds for each compact connected Lie group $U$. For $\mathrm{SU}(2) = S^3$ the symmetry at $1$ is $q \mapsto q^{-1} = \bar{q}$.
:::

## Each symmetric space comes from a pair

::: proposition prop:rsym-converse (From the space to the pair)
Let $M$ be a symmetric space with $\dim M \ge 1$, and $o \in M$. Let $G$ be the component of $\mathrm{id}$ in $\operatorname{Iso}(M)$, $K = \{g \in G : go = o\}$, and $\sigma(g) = s_o g s_o$. Then $(G, K)$ is a symmetric pair, and $gK \mapsto go$ is an isometry from $G/K$ onto $M$, for the metric of $M$ carried to $G/K$.
:::

The proof uses one fact that this book states without a proof in Section 6.8: $\operatorname{Iso}(M)$ is a Lie group that acts smoothly on $M$ [@myerssteenrod1939]. This holds for the compact-open topology.

::: proof
The transvections $\tau_t$ lie in $G$, because $t \mapsto \tau_t$ is a continuous path from $\mathrm{id}$. By @thm:rsym-homogeneous each point is $\tau_t(o)$ for some transvection, so $G$ is transitive. By @thm:lgp-homogeneous $K$ is closed and a Lie subgroup, and $g \mapsto go$ is a submersion with the fibres $gK$. So $G/K \to M$ is a diffeomorphism, by @cor:sie-characteristic in both directions.

*$K$ is compact.* Let $k_i \in K$. A subsequence of the linear isometries $d(k_i)_o$ of $T_oM$ converges to some $I$. Then $k_i(\exp_o v) = \exp_o(d(k_i)_o v) \to \exp_o(Iv)$, uniformly for bounded $v$. So $k_i$ converges, uniformly on bounded sets, to a map $k$ that keeps distances. The same holds for the inverses, so $k$ is a bijection and an isometry by @thm:hori-myers-steenrod. It lies in the closed group $K$.

*The fixed group.* For $k \in K$ @eq:rsym-conjugate gives $k s_o k^{-1} = s_o$, so $K \subseteq G^\sigma$. If $g \in G^\sigma$, then $s_o(go) = go$. The point $o$ is isolated among the fixed points of $s_o$. So $\{g \in (G^\sigma)_0 : go = o\}$ is open and closed in $(G^\sigma)_0$, and it contains $e$. Hence $(G^\sigma)_0 \subseteq K$. Finally $\sigma \ne \mathrm{id}$, because $\sigma(\tau_t) = \tau_{-t}$ for the transvections along a geodesic through $o$.
:::

::: check chk:rsym-pairs
1. Which part of @eq:rsym-brackets fails for a general subgroup $K$ and a complement $\mathfrak{p}$?
2. Where does the proof of @lem:rsym-quotient use that $K$ is compact or closed?
3. In @ex:rsym-group-pair, what is the action of $K$ on $T_1U$?
:::
