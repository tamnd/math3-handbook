---
title: Tests for canonical maps
---

We now have three languages for one property: forms, brackets and matrices. This section shows that they agree, and then finds two large families of canonical maps.

## Three tests

::: theorem thm:cano-characterization (Tests for canonical maps) {lean="none: math3-lean proves this for symplectic manifolds that are open sets of vector spaces, not yet for all symplectic manifolds"}
Let $\Phi \colon N \to \bar{N}$ be a smooth map of symplectic manifolds of the same dimension $2n$. Then $\Phi$ is canonical if and only if it keeps all brackets,
$$ \{f \circ \Phi, g \circ \Phi\} = \{f, g\} \circ \Phi \qquad \text{for all smooth } f, g \text{ on } \bar{N} . $$ {#eq:cano-keeps-brackets}
Let $N$ and $\bar{N}$ be covered by canonical coordinates, as cotangent bundles are. Write $D$ for the matrix of partial derivatives of $\Phi$ in such coordinates, and $(Q^1, \dots, Q^n, P_1, \dots, P_n)$ for the components of $\Phi$. Then each of the following, at all points and for the coordinates of a covering, is also equivalent:

1. $D^{\mathsf T}JD = J$;
2. $DJD^{\mathsf T} = J$;
3. $\{Q^i, Q^j\} = 0$, $\{P_i, P_j\} = 0$ and $\{Q^i, P_j\} = \delta^i_j$ for all $i, j$.
:::

You prove this in @exr:cano-characterization. The third test is the one for work by hand. For $n = 1$ it is the single equation $\{Q, P\} = 1$. For example, $Q = \sqrt{2p}\,\sin q$ and $P = \sqrt{2p}\,\cos q$ on $p > 0$ have
$$ \{Q, P\} = \sqrt{2p}\cos q \cdot \frac{\cos q}{\sqrt{2p}} + \frac{\sin q}{\sqrt{2p}} \cdot \sqrt{2p}\sin q = 1 . $$
This is the map of @ex:cano-polar in other letters.

The theorem does not say that such a map is one-to-one, and @ex:cano-polar is again the example. It says that $D$ is invertible, so the inverse exists near each point, and it is canonical too.

## Hamiltonian flows

By @thm:dfm-hamiltonian-flow the flow $\theta_t$ of $X_H$ satisfies $\theta_t^*\omega = \omega$. So each $\theta_t$ is a canonical diffeomorphism from the open set of the points whose solution lives up to the time $t$ onto its image. If $X_H$ is complete, this set is all of $N$. If not, it can be smaller, or empty for some $t$.

The motion itself is thus a family of canonical maps. The shears of @ex:cano-shears are the flows of $U(q)$ and $T(p)$, taken at the time $a$. The flow of $M_3$ is the rotation of $\mathbf{q}$ and $\mathbf{p}$ together about the third axis, since by @eq:cano-angular the rates are $\{q^1, M_3\} = -q^2$, $\{q^2, M_3\} = q^1$, $\{q^3, M_3\} = 0$, and the same for $\mathbf{p}$.

Not every canonical map is a flow map. The map $z \mapsto Pz$ with $P = \operatorname{diag}(-2, -\frac12)$ is canonical. Suppose that it is $\theta_1$ for the flow of some $H$ on the plane. Then $\theta_1$ commutes with all $\theta_t$, so $\theta_t(0)$ is a fixed point of $\theta_1$. The only one is $0$, so $0$ is a rest point. Then $P = e^B$ for the matrix $B$ of the linearized field, by @thm:dep-differentiable. So $P$ is the square of the real matrix $e^{B/2}$, which commutes with $P$ and is diagonal for this reason. But $-2$ is not the square of a real number.

## Lifts of maps of the configuration space

A change of the coordinates $q$ changes the momenta too. The covector rule @eq:tgt-covector-change tells how.

::: definition def:cano-cotangent-lift (Cotangent lift) {lean="none: math3-lean has this definition for a configuration space that is an open set of a vector space, not yet for every manifold"}
Let $h \colon Q \to \bar{Q}$ be a diffeomorphism. Its **cotangent lift** is the map $\hat{h} \colon T^*Q \to T^*\bar{Q}$ with
$$ \hat{h}(q, p) = \bigl( h(q), \; p \circ (dh_q)^{-1} \bigr) . $$ {#eq:cano-lift}
:::

In coordinates the new momentum is $\bigl( Dh(q)^{-1} \bigr)^{\mathsf T}p$. The inverse is necessary, since a covector at $q$ must act on vectors at $h(q)$. So $h$ must at least be a local diffeomorphism.

::: proposition prop:cano-cotangent-lift (Lifts are canonical) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
The cotangent lift $\hat{h}$ is a diffeomorphism. It keeps the tautological one-form, $\hat{h}^*\bar\lambda = \lambda$, and so it is canonical. Moreover $\widehat{h_1 \circ h_2} = \hat{h}_1 \circ \hat{h}_2$.
:::

::: proof
The coordinate formula shows that $\hat{h}$ is smooth. The rule for compositions follows from the chain rule, and it shows that the lift of $h^{-1}$ is the inverse of $\hat{h}$. Let $\pi$ and $\bar\pi$ be the projections. Then $\bar\pi \circ \hat{h} = h \circ \pi$. For $\xi = (q, p) \in T^*Q$ and $v \in T_\xi(T^*Q)$, @def:dfm-tautological-form gives
$$ (\hat{h}^*\bar\lambda)_\xi(v) = \bar\lambda_{\hat{h}(\xi)}(d\hat{h}\,v) = p\bigl( (dh_q)^{-1}\,d\bar\pi\,d\hat{h}\,v \bigr) = p\bigl( (dh_q)^{-1}\,dh_q\,d\pi\,v \bigr) = p(d\pi\,v) = \lambda_\xi(v) . $$
With $\omega = -d\lambda$ and @thm:dfm-pullback-d we get $\hat{h}^*\bar\omega = \omega$.
:::

@fig:cano-cotangent-lift shows the lift of the circle map $h(q) = q + \frac12\sin q$, that is $\hat{h}(q, p) = \bigl( h(q), p/(1 + \frac12\cos q) \bigr)$. Where $h$ stretches the circle, the momenta get smaller, and the areas stay.

::: figure fig:cano-cotangent-lift {fig=c8-cano-cotangent-lift width=1.0}
A circle map and its lift to the cylinder $T^*S^1$, cut open at $q = \pm\pi$. (a) The graph of $h(q) = q + \frac12\sin q$. (b) A band $0 \le p \le 1$ with twelve cells of the same width. (c) The image of the band. It is lower where $h$ stretches and higher where $h$ presses the points together. Each cell keeps its area $\pi/6$.
:::

A kick $(q, p) \mapsto (q, p - U'(q))$ with $U'$ not identically $0$ is canonical but not a lift, since a lift over the identity is the identity.

## Symmetries and their functions

Let a Lie group $G$ act smoothly on $Q$ from the left, and let $\mathfrak{g}$ be its Lie algebra. For $\xi \in \mathfrak{g}$ let $\xi_Q$ be the generator on $Q$ from @eq:lgp-generator. The lifts of the maps $q \mapsto g \cdot q$ form an action of $G$ on $T^*Q$.

::: proposition prop:cano-momentum-map (The momentum map) {lean="none: math3-lean proves this for a configuration space that is an open set of a vector space, not yet for every manifold"}
For $\xi \in \mathfrak{g}$ let
$$ M_\xi(q, p) = \langle p, \xi_Q(q) \rangle . $$ {#eq:cano-momentum-map}
Then:

1. the generator of the lifted action is the Hamiltonian field $X_{M_\xi}$;
2. $\{M_\xi, M_\eta\} = M_{[\xi, \eta]}$ for $\xi, \eta \in \mathfrak{g}$;
3. if a function $H$ on $T^*Q$ is invariant under the lifted action, then every $M_\xi$ is a first integral of $X_H$.
:::

::: proof
1. Let $Y$ be the generator of the lifted action for $\xi$. Its flow consists of lifts, so it keeps $\lambda$, and $\mathcal{L}_Y\lambda = 0$. By @thm:dfm-cartan, $0 = d(\lambda(Y)) + i_Yd\lambda$, so $i_Y\omega = d(\lambda(Y))$. As $d\pi(Y) = \xi_Q$, we have $\lambda(Y) = \langle p, \xi_Q(q) \rangle = M_\xi$.

2. For a field $X$ on $Q$ write $\langle p, X \rangle = \sum p_iX^i(q)$. By @eq:cano-bracket-coordinates
$$ \{\langle p, X \rangle, \langle p, Y \rangle\} = \sum_{i, j}p_i\Bigl( \frac{\partial X^i}{\partial q^j}Y^j - \frac{\partial Y^i}{\partial q^j}X^j \Bigr) = -\langle p, [X, Y] \rangle . $$ {#eq:cano-linear-functions}
For fixed $q$ the map $g \mapsto g \cdot q$ carries the right-invariant field of $\xi$ to $\xi_Q$, since $\exp(t\xi)g \cdot q = \exp(t\xi) \cdot (g \cdot q)$. By @exr:lgp-right-invariant and part 4 of @thm:vff-bracket-jacobi, $[\xi_Q, \eta_Q] = -[\xi, \eta]_Q$. The two signs cancel.

3. $H$ is constant along the flow of $X_{M_\xi}$. So $\{H, M_\xi\} = 0$, and @prop:cano-first-integral applies.
:::

The functions $M_\xi$ together are the momentum map of @def:symn-momentum-map, now on $T^*Q$: there $p$ is $\partial L/\partial v$. Part 3 is @thm:symn-noether in the language of brackets. For $G = SO(3)$ on $\mathbb{R}^3$ and the vector $\mathbf{a}$ of a rotation, the generator is $\mathbf{a} \times \mathbf{q}$. So $M_{\mathbf{a}} = \mathbf{p} \cdot (\mathbf{a} \times \mathbf{q}) = \mathbf{a} \cdot \mathbf{M}$, and part 2 with @prop:lgp-so3-cross reads
$$ \{\mathbf{a} \cdot \mathbf{M}, \mathbf{b} \cdot \mathbf{M}\} = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{M} . $$ {#eq:cano-rotation-brackets}
This is @prop:cano-angular-brackets again.

::: check chk:cano-tests
1. Is $(q, p) \mapsto (q + p^2, p)$ canonical? Is $(q, p) \mapsto (qp, p)$ canonical on $p > 0$?
2. Find the cotangent lift of $h(q) = q^3$ on $q > 0$. Why is there no lift of $h$ on all of $\mathbb{R}$?
3. Find $M_\xi$ for the translations $\mathbf{q} \mapsto \mathbf{q} + s\mathbf{a}$ of $\mathbb{R}^3$, and for the scalings $\mathbf{q} \mapsto e^s\mathbf{q}$.
:::
