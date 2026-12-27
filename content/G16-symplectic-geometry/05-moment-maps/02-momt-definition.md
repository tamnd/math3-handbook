---
title: Definition and existence
---

In this section $G$ is a Lie group with the Lie algebra $\mathfrak{g}$, and $(M, \omega)$ is a symplectic manifold. Let $G$ act smoothly on $M$ from the left (@def:lgp-smooth-action), and write $\theta_g(x) = g \cdot x$. An element $\xi \in \mathfrak{g}$ gives a field on $M$,
$$ \xi_M(x) = \frac{d}{dt}\Big|_{t = 0} \exp(t\xi) \cdot x . $$ {#eq:momt-field}
G4 writes $V_\xi$ (@eq:lgp-generator). It is linear in $\xi$, and its flow is $\theta_{\exp(t\xi)}$. The group also acts on $\mathfrak{g}$. Let $\operatorname{Ad}_g \colon \mathfrak{g} \to \mathfrak{g}$ be the derivative of $h \mapsto ghg^{-1}$ at $e$. For matrices $\operatorname{Ad}_g\xi = g\xi g^{-1}$. By @thm:lgp-homomorphism $\exp(t\operatorname{Ad}_g\xi) = g\exp(t\xi)g^{-1}$.

::: lemma lem:momt-fields (The fields of an action) {lean="none: Mathlib has no exponential map of a Lie group"}
For $g \in G$ and $\xi, \zeta \in \mathfrak{g}$:

1. $d\theta_g(\xi_M(x)) = (\operatorname{Ad}_g\xi)_M(g \cdot x)$ for each $x \in M$;
2. $\frac{d}{dt}\big|_{t = 0}\operatorname{Ad}_{\exp(t\xi)}\zeta = [\xi, \zeta]$;
3. $[\xi_M, \zeta_M] = -[\xi, \zeta]_M$.
:::

::: proof
For part 1 differentiate $g\exp(t\xi) \cdot x = \exp(t\operatorname{Ad}_g\xi) \cdot (g \cdot x)$ at $t = 0$.

For part 2 let $E$ and $F$ be the left-invariant fields on $G$ with the values $\xi$ and $\zeta$ at $e$. The flow of $E$ is $g \mapsto g\exp(t\xi)$. By @prop:vff-lie-derivative $[E, F]_e$ is the derivative at $t = 0$ of the vector that we get from $F$ at $\exp(t\xi)$ by the right translation with $\exp(-t\xi)$. The curve $s \mapsto \exp(t\xi)\exp(s\zeta)\exp(-t\xi)$ shows that this vector is $\operatorname{Ad}_{\exp(t\xi)}\zeta$.

For part 3 use @prop:vff-lie-derivative on $M$. The flow of $\xi_M$ is $\theta_{\exp(t\xi)}$. By part 1 the vector in that formula is $(\operatorname{Ad}_{\exp(-t\xi)}\zeta)_M(x)$. By part 2 its derivative at $t = 0$ is $-[\xi, \zeta]_M(x)$.
:::

The minus sign in part 3 is not a choice. It holds for each left action.

## The definition

::: definition def:momt-moment-map (Moment map) {lean="none: Mathlib has no symplectic manifolds"}
An action of $G$ on $(M, \omega)$ is a **symplectic action** if $\theta_g^*\omega = \omega$ for each $g \in G$. A **moment map** of a symplectic action is a smooth map $\mu \colon M \to \mathfrak{g}^*$ with
$$ d\langle\mu, \xi\rangle = \omega(\xi_M, \cdot) \qquad \text{for each } \xi \in \mathfrak{g} . $$ {#eq:momt-moment-map}
:::

We write $\mu_\xi = \langle\mu, \xi\rangle$ for the function $x \mapsto \langle\mu(x), \xi\rangle$. The equation says that $\xi_M$ is the Hamiltonian field of $\mu_\xi$. Some books put a minus sign in the definition or in the field of a function, so compare the signs before you use a formula from a book.

The group acts on $\mathfrak{g}^*$ from the left by $(g \cdot \eta)(\xi) = \eta(\operatorname{Ad}_{g^{-1}}\xi)$. This is the *coadjoint action*, as in @prop:symn-equivariance.

::: definition def:momt-hamiltonian-action (Hamiltonian action) {lean="none: Mathlib has no symplectic manifolds"}
A moment map is *equivariant* if $\mu(g \cdot x) = g \cdot \mu(x)$ for all $g \in G$ and $x \in M$. A **Hamiltonian group action** is a symplectic action that has an equivariant moment map.
:::

For a commutative group the coadjoint action is trivial. Then equivariant means that $\mu$ is constant on each orbit.

## Existence

The group keeps $\omega$, so each $\xi_M$ is a symplectic field, and the form $\omega(\xi_M, \cdot)$ is closed. A moment map exists if and only if all these forms are exact. Indeed, choose a function $\mu_{\xi_i}$ with $d\mu_{\xi_i} = \omega((\xi_i)_M, \cdot)$ for each $\xi_i$ of a basis of $\mathfrak{g}$, and extend $\xi \mapsto \mu_\xi$ linearly.

::: proposition prop:momt-existence (Existence and uniqueness) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Let $G$ act symplectically on $(M, \omega)$.

1. If $H^1(M; \mathbb{R}) = 0$, the action has a moment map.
2. If $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$, the action has a moment map.
3. If $M$ is connected and $\mu$ is a moment map, the moment maps are the maps $\mu + \eta$ with a constant $\eta \in \mathfrak{g}^*$.
:::

::: proof
In part 1 each closed $1$-form is exact. For part 2 write an element of a basis of $\mathfrak{g}$ as $\sum_k [\zeta_k, \chi_k]$. By @lem:momt-fields its field is $-\sum_k [(\zeta_k)_M, (\chi_k)_M]$. By @prop:hflw-commutator this is the Hamiltonian field of the function $\sum_k \omega\bigl((\zeta_k)_M, (\chi_k)_M\bigr)$. For part 3, the difference of two moment maps has the differential $0$ in each component, and $M$ is connected.
:::

The condition $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$ holds for $SU(2)$, $SO(3)$ and $SL(2, \mathbb{R})$, as @eq:lgp-so3-brackets and @eq:lgp-sl2-brackets show. It fails for each torus of positive dimension, whose bracket is $0$.

::: theorem thm:momt-equivariant (Compact groups) {lean="none: Mathlib has no symplectic manifolds"}
Let $G$ be compact, and let $\mu$ be a moment map of a symplectic action of $G$ on $(M, \omega)$. Then the action has an equivariant moment map $\bar\mu$. If $M$ is connected, the equivariant moment maps are the maps $\bar\mu + \eta$ with $\eta \in \mathfrak{g}^*$ fixed by the coadjoint action.
:::

::: proof
For $g \in G$ let $\mu^g(x) = g \cdot \mu(g^{-1} \cdot x)$. We claim that $\mu^g$ is a moment map. Put $\xi' = \operatorname{Ad}_{g^{-1}}\xi$. Then $\mu^g_\xi = \mu_{\xi'} \circ \theta_{g^{-1}}$, and for $v \in T_xM$
$$ d\mu^g_\xi(v) = \omega\bigl( \xi'_M(g^{-1} \cdot x), d\theta_{g^{-1}}v \bigr) = \omega\bigl( d\theta_g\,\xi'_M(g^{-1} \cdot x), v \bigr) = \omega(\xi_M(x), v) . $$
The second step uses $\theta_g^*\omega = \omega$, and the third one is part 1 of @lem:momt-fields. Now take the mean as in @eq:darb-mean, with the left-invariant volume form $\nu$ of total mass $1$:
$$ \bar\mu(x) = \int_G g \cdot \mu(g^{-1} \cdot x)\,\nu(g) . $$ {#eq:momt-mean}
The map is smooth, since the integrand is smooth in $(g, x)$ and $G$ is compact. The equation @eq:momt-moment-map is linear in $\mu$, so it holds for the mean. For $h \in G$
$$ h \cdot \bar\mu(h^{-1} \cdot x) = \int_G hg \cdot \mu\bigl( (hg)^{-1} \cdot x \bigr)\,\nu(g) = \bar\mu(x) , $$
because $\nu$ is left-invariant. So $\bar\mu$ is equivariant. The last statement follows from part 3 of @prop:momt-existence: $\bar\mu + \eta$ is equivariant exactly if $g \cdot \eta = \eta$ for all $g$.
:::

The group does not have to be connected. For a compact group the only obstacle to a Hamiltonian action is therefore the first step, the exactness of the forms $\omega(\xi_M, \cdot)$.

## Exact forms and lifted actions

::: proposition prop:momt-exact (Exact symplectic forms) {lean="none: Mathlib has no symplectic manifolds"}
Let $\omega = -d\lambda$ on $M$, and let $\theta_g^*\lambda = \lambda$ for each $g \in G$. Then $\mu_\xi = \lambda(\xi_M)$ defines an equivariant moment map.
:::

::: proof
The flow of $\xi_M$ keeps $\lambda$. So $0 = L_{\xi_M}\lambda = d(\lambda(\xi_M)) + i_{\xi_M}d\lambda$ by @thm:dfm-cartan, and therefore $d\mu_\xi = i_{\xi_M}\omega$. With $\xi' = \operatorname{Ad}_{g^{-1}}\xi$ the invariance of $\lambda$ and @lem:momt-fields give
$$ \mu_\xi(g \cdot x) = \lambda\bigl( \xi_M(g \cdot x) \bigr) = \lambda\bigl( d\theta_g\,\xi'_M(x) \bigr) = \lambda(\xi'_M(x)) = \mu_{\xi'}(x) , $$
and this is the equivariance.
:::

Let $G$ act on a manifold $Q$. The lifted action on $T^*Q$ keeps the tautological form $\lambda$ (@prop:cano-cotangent-lift). The field $\xi_{T^*Q}$ projects to $\xi_Q$, and so
$$ \mu_\xi(q, p) = p\bigl( \xi_Q(q) \bigr) . $$ {#eq:momt-lifted}
This is the function $M_\xi$ of @prop:cano-momentum-map. C8 also defines a [[momentum-map|momentum map]] on $TQ$ from a Lagrangian (@def:symn-momentum-map). The Legendre map $p = \partial L/\partial v$ takes one formula to the other. So the momentum map of C8 is the moment map of a lifted action, and the moment map is defined for each symplectic manifold.

::: example ex:momt-two-body (Momentum and angular momentum)
Two bodies in space have $Q = \mathbb{R}^3 \times \mathbb{R}^3$. A motion $x \mapsto Rx + b$ of space acts on both positions. For the translations $\xi_Q = (c, c)$ with $c \in \mathbb{R}^3$, and for the rotations around $a$ it is $(a \times q_1, a \times q_2)$. By @eq:momt-lifted the values of $\mu$ are the pairs $(L, P)$ with
$$ P = p_1 + p_2 , \qquad L = q_1 \times p_1 + q_2 \times p_2 , $$ {#eq:momt-two-body}
paired with $(a, c)$ by $a \cdot L + c \cdot P$. If a motion $(R, b)$ acts on the state, $P$ becomes $RP$, and $L$ becomes $RL + b \times RP$. So the angular momentum changes under a translation if $P \ne 0$. This is no fault of $\mu$: the formula is the coadjoint action of the group of motions. The two bodies attract each other with a potential $U(\lvert q_1 - q_2 \rvert)$, and $P$ and $L$ are constant along the motion. The last statement is a case of Noether's theorem (@thm:momt-noether).
:::

::: check chk:momt-definition
1. A torus acts on $\mathbb{R}^{2n}$ by symplectomorphisms. Why is there a moment map, and why is there an equivariant one?
2. In @prop:momt-exact add a closed $1$-form $\beta$ that $G$ keeps to $\lambda$. How does $\mu$ change if $M$ is connected?
:::
