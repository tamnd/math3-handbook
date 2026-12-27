---
title: Other levels and stages
---

The theorem of the last sections reduces at the value $0$ or at a central value. For a group that is not commutative most values are not central. We also ask what happens if we divide in two steps, or if we take a cotangent bundle at a value other than $0$.

## Any value of the moment map

Let the compact group $G$ act on $(M, \omega)$ with the equivariant moment map $\mu$, and let $\eta \in \mathfrak{g}^*$. If $\eta$ is not central, then $G$ does not keep the level $\mu^{-1}(\eta)$. Only the stabilizer $G_\eta$ for the coadjoint action does. A trick brings $\eta$ back to $0$. Let $\mathcal{O}$ be the coadjoint orbit of $\eta$ with its form $\omega_{\mathcal{O}}$ (@thm:momt-kks), and let $\mathcal{O}^-$ be the same manifold with the form $-\omega_{\mathcal{O}}$. The inclusion is a moment map for $\omega_{\mathcal{O}}$, so its negative is one for $-\omega_{\mathcal{O}}$. Then $G$ acts on $M \times \mathcal{O}^-$ by $g(x, \zeta) = (gx, g \cdot \zeta)$, with the equivariant moment map
$$ \nu(x, \zeta) = \mu(x) - \zeta . $$ {#eq:redu-shifted}

::: proposition prop:redu-shifting (The shifting trick) {lean="none: Mathlib has no moment maps and no coadjoint orbits"}
Let $\mu^{-1}(\eta)$ be nonempty. The group $G_\eta$ acts freely on $\mu^{-1}(\eta)$ exactly if $G$ acts freely on $\nu^{-1}(0)$. In this case $\mu^{-1}(\eta)/G_\eta$ is a manifold of the dimension
$$ \dim M - \dim G - \dim G_\eta , $$ {#eq:redu-shifted-dimension}
and it has exactly one form $\omega_\eta$ whose pullback to $\mu^{-1}(\eta)$ is the restriction of $\omega$. The map $x \mapsto (x, \eta)$ induces a symplectomorphism from $(\mu^{-1}(\eta)/G_\eta, \omega_\eta)$ to $(M \times \mathcal{O}^-)//G$.
:::

::: proof
*Freeness.* Let $\nu(x, \zeta) = 0$ and $\zeta = h \cdot \eta$. The stabilizer of $(x, \zeta)$ is conjugate to that of $h^{-1}(x, \zeta) = (h^{-1}x, \eta)$. So we look at a point $(x, \eta)$ with $\mu(x) = \eta$. If $gx = x$, then $g \cdot \eta = \mu(gx) = \eta$. So the stabilizer of $(x, \eta)$ in $G$ is the stabilizer of $x$ in $G_\eta$.

*The quotient.* At a point of $\mu^{-1}(\eta)$ the stabilizer in $G$ is trivial, so $\mu$ is a submersion there, and $\mu^{-1}(\eta)$ is an embedded submanifold of dimension $\dim M - \dim G$. The closed subgroup $G_\eta$ is a compact Lie group (@thm:lgp-closed-subgroup and the text after it). It acts freely on the level, so @thm:redu-quotient gives the manifold and the dimension.

*The map.* Let $j(x) = (x, \eta)$. It maps $\mu^{-1}(\eta)$ into $\nu^{-1}(0)$ and orbits of $G_\eta$ into orbits of $G$. So it induces a smooth map $\bar j$ of the quotients. Each orbit in $\nu^{-1}(0)$ contains a point $(x, \eta)$, and two such points of one orbit differ by an element of $G_\eta$. So $\bar j$ is bijective. If $v$ is tangent to $\mu^{-1}(\eta)$ and $(v, 0)$ is tangent to a $G$-orbit, then $(v, 0) = (\xi_M(x), \xi \cdot \eta)$ for some $\xi$. So $\xi \in \mathfrak{g}_\eta$, and $v$ is tangent to the orbit of $G_\eta$. Hence $d\bar j$ is injective. The two dimensions are equal, since $\dim\mathcal{O} = \dim G - \dim G_\eta$. So $\bar j$ is a diffeomorphism.

*The form.* The form $\omega_{\mathcal{O}}$ is $0$ on the constant second component, so $j^*(\omega \oplus -\omega_{\mathcal{O}})$ is the restriction of $\omega$. So the pullback of the reduced form by $\bar j$ is the form $\omega_\eta$ of the proposition, and it is unique as in @lem:redu-basic-forms.
:::

We write $M//_\eta G$ for this reduced space. For a central $\eta$ the orbit is a point, and we are back at @eq:redu-central-level.

::: example ex:redu-angular-momentum (A given angular momentum)
Let $M = T^*\mathbb{R}^3$ with the group $SO(3)$ and $\mu(q, p) = q \times p$. Let $\eta \ne 0$. Where $q \times p = \eta$, the vectors $q$ and $p$ are independent, so only $I$ keeps both. The stabilizer $G_\eta$ consists of the rotations around $\eta$. So we fix three numbers and divide by one circle, and the dimension is $6 - 3 - 1 = 2$. The motion in the plane orthogonal to $\eta$ is described by the distance $r = \lvert q\rvert$ and its momentum (@exr:redu-central-force).
:::

## Two groups, one after the other

Let $G = G_1 \times G_2$ be a product of compact groups. Its moment map has two components $\mu = (\mu_1, \mu_2)$, the moment maps of $G_1$ and $G_2$. The coadjoint action of $(g_1, g_2)$ on $\mathfrak{g}_1^* \oplus \mathfrak{g}_2^*$ is $(g_1 \cdot \eta_1, g_2 \cdot \eta_2)$. Since $\mu$ is equivariant, $\mu_2$ does not change under $G_1$, and $\mu_1$ does not change under $G_2$.

::: theorem thm:redu-stages (Reduction in stages) {lean="none: Mathlib has no moment maps and no quotient manifolds"}
Let $G = G_1 \times G_2$ act on $(M, \omega)$ with the equivariant moment map $\mu = (\mu_1, \mu_2)$. Let $G_1$ act freely on $\mu_1^{-1}(0)$, let $G$ act freely on $\mu^{-1}(0)$, and let $\mu^{-1}(0)$ be nonempty. Then $G_2$ acts on $M_1 = M//G_1$ with an equivariant moment map $\bar\mu_2$ that comes from $\mu_2$. It acts freely on $\bar\mu_2^{-1}(0)$, and
$$ (M//G_1)//G_2 \cong M//(G_1 \times G_2) $$ {#eq:redu-stages}
as symplectic manifolds.
:::

::: proof
Let $\pi_1 \colon \mu_1^{-1}(0) \to M_1$ be the projection and $\omega_1$ the form of $M_1$. The actions of $G_1$ and $G_2$ commute, and $G_2$ keeps $\mu_1^{-1}(0)$. So $G_2$ acts on $M_1$ with $g_2\pi_1(x) = \pi_1(g_2x)$. This action is smooth by @cor:sie-characteristic, because $G_2 \times \mu_1^{-1}(0) \to G_2 \times M_1$ is a surjective submersion. It keeps $\omega_1$, since $\pi_1^*\omega_1$ is the restriction of $\omega$.

The function $\mu_2$ is invariant under $G_1$, so $\mu_2 = \bar\mu_2 \circ \pi_1$ on $\mu_1^{-1}(0)$ with a smooth map $\bar\mu_2$. For $\xi \in \mathfrak{g}_2$ the map $d\pi_1$ takes $\xi_M$ to $\xi_{M_1}$, so
$$ \pi_1^*\bigl( \omega_1(\xi_{M_1}, \cdot) \bigr) = \omega(\xi_M, \cdot) = d\langle\mu_2, \xi\rangle = \pi_1^*\,d\langle\bar\mu_2, \xi\rangle $$
on the level. As $\pi_1^*$ is injective, $\bar\mu_2$ is a moment map. It is equivariant because $\mu_2$ is.

The preimage of $\bar\mu_2^{-1}(0)$ under $\pi_1$ is $\mu^{-1}(0)$. If $g_2\pi_1(x) = \pi_1(x)$ for a point $x$ of $\mu^{-1}(0)$, then $g_2x = g_1x$ for some $g_1 \in G_1$. So $(g_1^{-1}, g_2)$ keeps $x$, and $g_2 = e$. So the action on $\bar\mu_2^{-1}(0)$ is free.

The composite $\mu^{-1}(0) \to \bar\mu_2^{-1}(0) \to M_1//G_2$ is a surjective submersion, and its fibers are the orbits of $G$. So it induces a diffeomorphism from $M//G$ to $M_1//G_2$. The pullbacks of both reduced forms to $\mu^{-1}(0)$ are the restriction of $\omega$, so the diffeomorphism keeps the forms.
:::

If $G$ acts freely on $\mu^{-1}(0)$, it does not follow that $G_1$ acts freely on the larger set $\mu_1^{-1}(0)$. This is why the theorem asks for both.

## A magnetic field from a level

The circle $S^1 = \mathbb{R}/\mathbb{Z}$ acts freely on a manifold $Q$. Let $\xi_Q$ be the field of the generator $1 \in \mathbb{R}$, so its flow has the period $1$. The moment map on $T^*Q$ is $\mu(q, p) = p(\xi_Q(q))$. At the level $0$ the reduced space is $T^*B$ with $B = Q/S^1$. What is it at a level $c \ne 0$?

A *connection form* here is a $1$-form $\alpha$ on $Q$ that is invariant under the circle and satisfies $\alpha(\xi_Q) = 1$. For an invariant metric $\langle\cdot, \cdot\rangle$ on $Q$ the form $\alpha = \langle\xi_Q, \cdot\rangle/\langle\xi_Q, \xi_Q\rangle$ is one. By Cartan's formula (@thm:dfm-cartan) $i_{\xi_Q}d\alpha = \mathcal{L}_{\xi_Q}\alpha - d(1) = 0$. So $d\alpha$ is basic, and
$$ d\alpha = \rho^*\beta $$ {#eq:redu-curvature}
for exactly one closed $2$-form $\beta$ on $B$, where $\rho \colon Q \to B$ is the projection (@lem:redu-basic-forms).

::: proposition prop:redu-magnetic (The magnetic term) {lean="none: Mathlib has no symplectic form on a cotangent bundle"}
Let $\alpha$ be a connection form on $Q$ with $d\alpha = \rho^*\beta$. For each $c \in \mathbb{R}$ the reduced space $T^*Q//_cS^1$ is symplectomorphic to $T^*B$ with the form
$$ \omega_B - c\,\tau^*\beta , $$ {#eq:redu-magnetic}
where $\omega_B = -d\lambda_B$ is the canonical form and $\tau \colon T^*B \to B$ is the projection.
:::

::: proof
The map $A(q, p) = (q, p + c\,\alpha_q)$ is a diffeomorphism from $\mu^{-1}(0)$ to $\mu^{-1}(c)$, since $\alpha(\xi_Q) = 1$. It commutes with the circle, since $\alpha$ is invariant. Let $\tau_Q \colon T^*Q \to Q$ be the projection. By the definition of the tautological form $A^*\lambda = \lambda + c\,\tau_Q^*\alpha$, so
$$ A^*\omega = \omega - c\,\tau_Q^*d\alpha = \omega - c\,\tau_Q^*\rho^*\beta $$ {#eq:redu-momentum-shift}
on $\mu^{-1}(0)$. The map $\Psi$ of @thm:redu-cotangent satisfies $\Psi^*\omega_B = \omega$ on $\mu^{-1}(0)$ and $\tau \circ \Psi = \rho \circ \tau_Q$. So the right side is $\Psi^*(\omega_B - c\,\tau^*\beta)$. Hence $\Psi \circ A^{-1} \colon \mu^{-1}(c) \to T^*B$ has the orbits as fibers, and it pulls the form @eq:redu-magnetic back to the restriction of $\omega$.
:::

The reduced space does not depend on $\alpha$, but its identification with $T^*B$ does. Another connection form is $\alpha' = \alpha + \rho^*a$ with a $1$-form $a$ on $B$, and $\beta' = \beta + da$. The two identifications differ by the map $\bar p \mapsto \bar p - c\,a$ of $T^*B$. So only the class of $\beta$ has a meaning.

::: example ex:redu-magnetic-plane (A charged particle in the plane)
Let $Q = \mathbb{R}^2 \times S^1$ with the coordinates $(x, y, \theta)$, $\theta \in \mathbb{R}/\mathbb{Z}$, and $\alpha = d\theta + \frac{b}{2}(x\,dy - y\,dx)$ with a constant $b$. Then $\beta = b\,dx \wedge dy$. For $h = \frac12(p_x^2 + p_y^2)$ and the form @eq:redu-magnetic the equations are
$$ x' = p_x , \quad y' = p_y , \quad p_x' = cb\,p_y , \quad p_y' = -cb\,p_x . $$ {#eq:redu-magnetic-motion}
The velocity turns with the constant angular speed $cb$, so the orbits are circles. This is the motion of a particle with charge $c$ in a constant magnetic field $b$. The charge is the value of the moment map of a hidden circle.
:::

::: check chk:redu-stages
1. Let $G = SO(3)$ act freely on $\mu^{-1}(\eta)$ with $\eta \ne 0$. What is $\dim M//_\eta G$?
2. In @thm:redu-stages let $M_2 = M//G_2$. Which further hypothesis do you need for $M_2//G_1$?
3. Verify the third equation of @eq:redu-magnetic-motion from $\omega(X_h, \cdot) = dh$.
:::
