---
title: Homogeneous spaces
---

A coadjoint orbit is a symplectic manifold on which a group acts transitively, with an equivariant moment map. This section shows that there are no other examples, up to one operation. The operation is a covering, and an example shows that we need it.

::: theorem thm:momt-homogeneous (Homogeneous Hamiltonian spaces) {lean="none: Mathlib has no moment maps"}
Let $G$ act transitively and symplectically on a nonempty symplectic manifold $(M, \omega)$ with an equivariant moment map $\mu$.

1. The image of $\mu$ is one coadjoint orbit $\mathcal{O}$, the map $\mu \colon M \to \mathcal{O}$ is a smooth covering map, and $\mu^*\omega_{\mathcal{O}} = \omega$.
2. If $M$ is connected and $\mathcal{O}$ is simply connected, then $\mu$ is a symplectomorphism from $M$ to $\mathcal{O}$.
:::

::: proof
Let $x \in M$ and $\eta = \mu(x)$. Since $\mu(g \cdot x) = g \cdot \eta$, the image is the orbit $\mathcal{O}$ of $\eta$. The orbit map $\pi_x \colon G \to M$ is a submersion (@thm:lgp-homogeneous, with a sketch of the proof in G4), and $\mu \circ \pi_x$ is the orbit map $\pi_\eta \colon G \to \mathcal{O}$ of @lem:momt-orbit. So $\mu \colon M \to \mathcal{O}$ is smooth by @cor:sie-characteristic. It takes $\xi_M(x)$ to $\xi \cdot \eta$, and by @prop:momt-poisson-map and @eq:momt-kks
$$ \omega(\xi_M, \zeta_M) = \langle\mu, [\xi, \zeta]\rangle = \omega_{\mathcal{O}}(\xi \cdot \mu, \zeta \cdot \mu) . $$
The fields $\xi_M$ span each tangent space, because $G$ acts transitively. So $\mu^*\omega_{\mathcal{O}} = \omega$. If $d\mu(\xi_M) = 0$ at $x$, then $\omega(\xi_M(x), \cdot) = 0$ and $\xi_M(x) = 0$. So $d\mu_x$ is bijective.

*Covering.* The stabilizers satisfy $G_x \subseteq G_\eta$. They have the same Lie algebra, since $\xi_M(x) = 0$ exactly if $\xi \cdot \eta = 0$. So $G_x$ is open in $G_\eta$, and the set $F = G_\eta/G_x$ is discrete. Let $\sigma \colon U \to G$ be a smooth local section of $\pi_\eta$ on a connected open set $U \subseteq \mathcal{O}$ (@thm:sie-submersion-sections). The map
$$ U \times F \to \mu^{-1}(U) , \qquad (u, hG_x) \mapsto \sigma(u)h \cdot x , $$
is smooth, and its composite with $\mu$ is the projection to $U$. It is a bijection: if $\mu(y) = u$, then $\sigma(u)^{-1} \cdot y$ lies in $\mu^{-1}(\eta) = G_\eta \cdot x$. Its derivative is bijective, because $d\mu$ is. So it is a diffeomorphism, and $U$ is evenly covered.

For part 2 let $M$ be connected. A connected covering space of a simply connected manifold has one sheet: by @cor:covr-simply-connected-lift the identity of $\mathcal{O}$ has a lift $s \colon \mathcal{O} \to M$ with $s(\eta) = x$. Then $s \circ \mu = \mathrm{id}_M$, since both sides lift $\mu$ and agree at $x$ (@prop:covr-unique-lift).
:::

We did not assume that $G$ is connected. If it is not, the orbit $\mathcal{O}$ can have several components, and each of them is covered.

::: example ex:momt-so3-homogeneous (Homogeneous spaces of the rotation group)
Let $SO(3)$ act transitively and symplectically on a connected symplectic manifold $M$ of positive dimension. The group is compact and $\mathfrak{so}(3) = [\mathfrak{so}(3), \mathfrak{so}(3)]$. So there is an equivariant moment map, by @prop:momt-existence and @thm:momt-equivariant. The orbits in $\mathfrak{so}(3)^*$ are a point and spheres, and all are simply connected. So $M$ is a sphere with the area $4\pi r$ of @ex:momt-so3, and $r$ is the only parameter.
:::

## The motions of the plane

Let $E$ be the group of the motions $x \mapsto R_\alpha x + b$ of the plane that keep the orientation, where $R_\alpha$ is the rotation by the angle $\alpha$. We write $(\alpha, b)$ for this motion, and $v \times w = v_1w_2 - v_2w_1$ for vectors in the plane. An element $(w, c)$ of the Lie algebra is the field $x \mapsto w(-x_2, x_1) + c$. An element of the dual space is a pair $(m, p) \in \mathbb{R} \times \mathbb{R}^2$ with the pairing $mw + p \cdot c$.

::: example ex:momt-plane-motions (The orbits of the motions of the plane)
The lifted action on $T^*\mathbb{R}^2$ has the moment map $(q, p) \mapsto (q \times p, p)$ by @eq:momt-lifted. It is equivariant, and $(\alpha, b)$ takes $(q, p)$ to $(R_\alpha q + b, R_\alpha p)$. We read off the coadjoint action, first for $p \ne 0$ and then for all $p$ since it is linear:
$$ (\alpha, b) \cdot (m, p) = (m + b \times R_\alpha p,\; R_\alpha p) . $$ {#eq:momt-plane-motions}
Each point $(m, 0)$ is an orbit. For $\rho > 0$ the points with $\lvert p\rvert = \rho$ form one orbit $Z_\rho$, a cylinder. On it let $p = \rho(\cos\varphi, \sin\varphi)$. The functions $m$ and $c \cdot p$ are the Hamiltonians of the rotation and of the translation by $c$. Their fields are $\partial_\varphi$ and $(c \times p)\,\partial_m$. The only $2$-form with these properties is
$$ \omega = d\varphi \wedge dm . $$ {#eq:momt-cylinder}
So $Z_\rho$ is the cotangent bundle $T^*S^1$ with the position $\varphi$ and the momentum $m$.
:::

A point of $Z_\rho$ is an oriented line in the plane. Its direction is $\frac{p}{\rho}$, and it consists of the points $q$ with $q \times p = m$. With one choice of the sign, the signed distance of the line from the origin is $\delta = \frac{m}{\rho}$, and $\omega = \rho\,d\varphi \wedge d\delta$. So the radius $\rho$ is visible as a factor when we measure lengths.

::: example ex:momt-plane-cover (The plane covers the cylinder)
Let $\tilde{E}$ be the group of the pairs $(\alpha, b)$ with $\alpha \in \mathbb{R}$ and the same product as in $E$, so without the identification of $\alpha$ and $\alpha + 2\pi$. It covers $E$, and it has the same Lie algebra. Let $u(\varphi) = (\cos\varphi, \sin\varphi)$. The group $\tilde{E}$ acts on $\mathbb{R}^2$ with the form $d\varphi \wedge dm$ by
$$ (\alpha, b) \cdot (\varphi, m) = \bigl( \varphi + \alpha,\; m + \rho\,b \times u(\varphi + \alpha) \bigr) . $$ {#eq:momt-plane-cover}
The action is transitive. The moment map $(\varphi, m) \mapsto (m, \rho u(\varphi))$ is equivariant, and it is the covering $\mathbb{R}^2 \to Z_\rho$. It is not injective, since $\varphi$ and $\varphi + 2\pi$ have the same image. If we identify $\varphi$ with $\varphi + 2\pi k$ for an integer $k \ge 1$, we get a covering with $k$ sheets.
:::

So the plane with this action is not a coadjoint orbit, but it covers one. Part 2 of @thm:momt-homogeneous does not apply, because the cylinder is not simply connected.

::: check chk:momt-homogeneous
1. In @thm:momt-homogeneous let $M$ be compact. Why is the number of the sheets of $\mu$ finite?
2. Where does the proof use that $\mu$ is equivariant?
:::
