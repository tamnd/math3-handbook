---
title: The polytope determines the manifold
---

Two toric manifolds with the same polytope are isomorphic. The proof first compares small pieces, and then corrects the local maps until they fit together.

Let $U$ be a relatively open subset of a Delzant polytope $\Delta$, and let $U^\circ$ be its interior in $\mathbb{R}^n$. In this section we call a continuous function $g$ on $U$ *smooth* if it is smooth on $U^\circ$ and each of its partial derivatives, of any order, extends to a continuous function on $U$. We write $\partial^\alpha g$ for the extension too. For a toric manifold $M$ with the image $\Delta$ let $M_U = \mu^{-1}(U)$.

## Functions of the squares

By @prop:delz-image the moment map has the form $\mu = \mu(x) + \sum_i a_ib_i + \sum_j s_jw_j$ with $s_j = \pi\lvert z_j\rvert^2$ in the coordinates $(q, a, z)$ near an orbit. Here the $b_i$ and $w_j$ together are a basis of $\mathbb{Z}^n$. So we have to compare functions of $(a, s)$ with functions of $(a, z)$. Let $D$ be a ball in $\mathbb{R}^r$ and $\varepsilon > 0$.

::: lemma lem:delz-even (Functions of squares) {lean="none: planned for a later Lean file of this chapter"}
1. Let $G$ be smooth on $D \times [0, \varepsilon)^m$ in the sense above. Then $h(a, z) = G(a, \pi\lvert z_1\rvert^2, \dots, \pi\lvert z_m\rvert^2)$ is a smooth function on the set where $a \in D$ and all $\pi\lvert z_j\rvert^2 < \varepsilon$.
2. Let $g(a, x)$ be smooth on $D \times (-\rho, \rho)^m$ and even in each of the variables $x_1, \dots, x_m$. Then $G(a, s) = g(a, \sqrt{s_1}, \dots, \sqrt{s_m})$ is smooth on $D \times [0, \rho^2)^m$ in the sense above.
:::

::: proof
1. Where all $z_j \ne 0$, the function $h$ is smooth. By the chain rule each partial derivative is a sum of polynomials in the real coordinates of $z$ times functions $(\partial^\alpha G)(a, \pi\lvert z_1\rvert^2, \dots)$. So it extends to a continuous function on the whole domain. Let $h_e$ be the extension of the derivative in a coordinate direction $e$. For a point $y$ and a small number $\tau$ we claim
$$ h(y + \tau e) - h(y) = \int_0^\tau h_e(y + \theta e)\,d\theta . $$
It holds if both real coordinates of each $z_j$ at $y$ are different from $0$, except for the ones in the direction $e$, because then the segment does not meet the sets $z_j = 0$. Such $y$ are dense, and both sides are continuous in $y$. So the claim holds for all $y$. Hence $\partial_eh = h_e$ everywhere. The same argument for $h_e$ and all higher derivatives shows that $h$ is smooth.
2. The function $G$ is continuous, and it is smooth where all $s_j > 0$. There, with $x_j = \sqrt{s_j}$,
$$ \partial_{s_1}G(a, s) = \frac{\partial_{x_1}g(a, x)}{2x_1} = \frac12\int_0^1 \partial_{x_1}^2g(a, \theta x_1, x_2, \dots, x_m)\,d\theta , $$
because $\partial_{x_1}g = 0$ at $x_1 = 0$. The right side is a smooth function of $(a, x)$, and it is even in each $x_j$. The same holds for the other $s_j$, and also for the derivatives in $a$. So each first derivative of $G$ is again a function of the type in the claim, and it extends continuously. By induction this holds for all derivatives.
:::

## Automorphisms

An *isomorphism over $U$* between two toric manifolds $M$ and $M'$ with the same image $\Delta$ is a diffeomorphism $\Phi \colon M_U \to M'_U$ that is equivariant and symplectic and satisfies $\mu' \circ \Phi = \mu$. For $M = M'$ we call it an *automorphism over $U$*. A smooth function $f$ on $U$ defines a map
$$ A_f \colon M_U \to M_U , \qquad A_f(x) = \nabla f(\mu(x)) \cdot x . $$ {#eq:delz-automorphism}
Here $\nabla f(a) \in \mathbb{R}^n = \mathfrak{t}$ acts through its class in $T^n$. So $A_f$ turns each fiber by an amount that depends on the fiber.

::: lemma lem:delz-local-automorphisms (Automorphisms over a convex set) {lean="none: Mathlib has no symplectic manifolds"}
Let $U \subseteq \Delta$ be relatively open.

1. For each smooth $f$ on $U$ the map $A_f$ is an automorphism over $U$, and $A_f \circ A_g = A_{f + g}$.
2. If $U$ is convex and nonempty, each automorphism over $U$ is equal to $A_f$ for a smooth function $f$ on $U$.
:::

::: proof
*Part 1.* By @lem:delz-even the map $\nabla f \circ \mu$ is smooth, so $A_f$ is smooth. It is equivariant because $T^n$ is commutative, and it keeps $\mu$. Hence $A_f(A_g(x)) = \nabla f(\mu(x)) \cdot \nabla g(\mu(x)) \cdot x$, and $A_{-f}$ is the inverse of $A_f$. It remains to show $A_f^*\omega = \omega$. The set $M_{U^\circ}$ is dense in $M_U$, because in the coordinates $(q, a, z)$ it is the set where all $z_j \ne 0$. Over $U^\circ$ all stabilizers are trivial. So @cor:delz-orbit-form gives coordinates $(q, a)$ with $\omega = \sum_i dq_i \wedge da_i$ and $\mu = \mu(x) + a$. In them $A_f$ adds $\partial_if$ to $q_i$, and
$$ A_f^*\omega - \omega = \sum_{i, j} \partial_j\partial_if\,da_j \wedge da_i = 0 . $$

*Part 2.* Let $\varphi$ be an automorphism over $U$. Each fiber of $\mu$ is an orbit, so $\varphi$ maps each orbit to itself.

*Step 1. A map to the torus.* We show that $\varphi(x) = \theta(\mu(x)) \cdot x$ for a continuous map $\theta \colon U \to T^n$ whose local lifts to $\mathbb{R}^n$ are smooth. Over $U^\circ$ the torus acts freely, so there is at most one such $\theta$ on $U^\circ$, and by continuity on $U$. Hence it suffices to find $\theta$ near $\mu(x)$ for each $x \in M_U$.

Take the coordinates $F \colon K \times D \times B \to M$ of @prop:delz-image near $x$, with weights $w_1, \dots, w_m$ that are a basis. We choose $D$ and $B$ so small that the image lies in $M_U$. The image is a union of orbits, so $\varphi$ maps it to itself. We write
$$ \varphi(F(0, a, z)) = F(\kappa(a, z), a, \zeta(a, z)) $$
with smooth maps $\kappa$ and $\zeta$. The stabilizer $H$ acts on $\mathbb{C}^m$ as the group of all diagonal unitary matrices. Since $\varphi$ is equivariant, $\kappa(a, h \cdot z) = \kappa(a, z)$ and $\zeta(a, h \cdot z) = h \cdot \zeta(a, z)$ for $h \in H$. Also $\lvert\zeta_j\rvert = \lvert z_j\rvert$, because $\varphi$ keeps $\mu$.

Now let $z = x' \in \mathbb{R}^m$ be real. An element $h$ can change the sign of one coordinate $x'_i$. So $\kappa(a, x')$ is even in each $x'_i$, and $\zeta_j(a, x')$ is odd in $x'_j$ and even in the others. As $\zeta_j = 0$ for $x'_j = 0$, we get
$$ \zeta_j(a, x') = x'_jg_j(a, x') , \qquad g_j(a, x') = \int_0^1 (\partial_{x'_j}\zeta_j)(a, x'_1, \dots, \theta x'_j, \dots, x'_m)\,d\theta . $$
The function $g_j$ is smooth and even in each variable, and $\lvert g_j\rvert = 1$. For small $D$ and $B$ we can lift $\kappa$ to $\mathfrak{k}$ and write $g_j = e^{-2\pi i\theta_j}$ with smooth lifts. The lifts are even too. For if $x'_i$ changes its sign, a lift changes by a constant, and this constant is $0$ at $x'_i = 0$. By @lem:delz-even the lifts are smooth functions of $a$ and $s_j = \pi(x'_j)^2$, and so of the point $\mu \in U$. Let $\theta \in \mathfrak{t} = \mathfrak{k} \oplus \mathfrak{h}$ have the part $\kappa$ in $\mathfrak{k}$ and the part in $\mathfrak{h}$ on which $w_j$ has the value $\theta_j$. Then $\varphi(y) = \theta(\mu(y)) \cdot y$ for $y = F(0, a, x')$. Each orbit in the image contains such a point, and both sides are equivariant. So the formula holds for all $y$ in the image of $F$.

*Step 2. A gradient.* The convex set $U$ is simply connected, so $\theta$ has a continuous lift $\hat\theta \colon U \to \mathbb{R}^n$ (@cor:covr-simply-connected-lift). It is smooth, since it differs from the local lifts by constants. Over $U^\circ$ the calculation of Part 1 gives
$$ 0 = \varphi^*\omega - \omega = \sum_i d\hat\theta_i \wedge da_i , $$
so $\partial_j\hat\theta_i = \partial_i\hat\theta_j$ on $U^\circ$. Fix $a_0 \in U^\circ$ and let
$$ f(a) = \int_0^1 \langle a - a_0, \hat\theta(a_0 + r(a - a_0))\rangle\,dr , \qquad a \in U . $$
On the convex open set $U^\circ$ this is the usual formula for a primitive, and $\nabla f = \hat\theta$. The function $f$ is continuous on $U$, and $\hat\theta$ is smooth there, so $f$ is smooth on $U$. Hence $\varphi = A_f$.
:::

::: example ex:delz-sphere-twist (Automorphisms of the sphere)
Let $M = S^2$ with the area $c$ and $\Delta = [0, c]$. An automorphism turns each circle of latitude by an angle that depends on the height $a$. The angle in turns is $f'(a)$. At the poles there is no condition other than smoothness. Each smooth function $\hat\theta$ on $[0, c]$ is an $f'$, so each such twist is symplectic. For $n = 2$ there is a condition: the two angles are the partial derivatives of one function.
:::

## The uniqueness theorem

::: theorem thm:delz-uniqueness (Delzant) {lean="none: Mathlib has no symplectic manifolds"}
Let $(M, \omega, \mu)$ and $(M', \omega', \mu')$ be symplectic toric manifolds with the same image $\Delta$. Then there is an equivariant symplectic diffeomorphism $\Phi \colon M \to M'$ with $\mu' \circ \Phi = \mu$.
:::

::: proof
*Step 1. Local isomorphisms.* Let $a \in \Delta$, and choose points $x \in M$ and $x' \in M'$ over $a$. By @thm:delz-convexity the cones $C_x$ and $C_{x'}$ are both the cone $C$ of $\Delta$ at $a$. The largest subspace in $C_x$ is $\mathfrak{h}^\circ$, because the weights are independent modulo $\mathfrak{h}^\circ$. So $x$ and $x'$ have stabilizers with the same Lie algebra. The stabilizers are connected, hence equal. In $\mathfrak{t}^*/\mathfrak{h}^\circ = \mathfrak{h}^*$ the image of $C$ is spanned by the weights. They are a basis of the lattice, so they are the primitive vectors on the edges of this cone. Thus $x$ and $x'$ have the same weights up to the order. We choose the same torus $K$, the same basis of its lattice, and small balls $D$ and $B$ for both. Then the maps $F$ and $F'$ of @cor:delz-orbit-form have the same formulas for the form, the action and the moment map. The image of $F$ is $M_U$ for a neighborhood $U$ of $a$ in $\Delta$, since it is open and a union of fibers. The image of $F'$ is $M'_U$ for the same $U$. So $F' \circ F^{-1}$ is an isomorphism over $U$.

*Step 2. Boxes.* A box is a product $I = I_1 \times \dots \times I_n$ of bounded open intervals. By @thm:cpt-lebesgue-number there is a $\delta > 0$ such that there is an isomorphism over $\Delta \cap I$ for each box $I$ with sides shorter than $\delta$. For $0 \le j \le n$ let $S_j$ be this statement:

*There is an isomorphism over $\Delta \cap I$ for each box $I$ in which $I_{j + 1}, \dots, I_n$ are shorter than $\delta$.*

There is no condition on $I_1, \dots, I_j$. We know $S_0$, and $S_n$ for a large box is the theorem. It remains to prove $S_j$ from $S_{j - 1}$ for $1 \le j \le n$ (@fig:delz-corrections).

*Step 3. One direction.* Let $I$ be a box as in $S_j$, and let $I_j = (t_0, t_L)$. Choose $t_0 < t_1 < \dots < t_L$ with $L \ge 2$ and steps shorter than $\delta/2$. For $1 \le l < L$ let
$$ U_l = \{ a \in \Delta \cap I : t_{l - 1} < a_j < t_{l + 1} \} , \qquad V_l = \{ a \in \Delta \cap I : a_j < t_{l + 1} \} . $$
By $S_{j - 1}$ there is an isomorphism $\Phi_l$ over each $U_l$. We construct isomorphisms $\Psi_l$ over $V_l$ one after another. The last one is an isomorphism over $V_{L - 1} = \Delta \cap I$. Let $\Psi_1 = \Phi_1$. Suppose that we have $\Psi_l$. Then $V_{l + 1} = V_l \cup U_{l + 1}$, and
$$ V_l \cap U_{l + 1} = \{ a \in \Delta \cap I : t_l < a_j < t_{l + 1} \} . $$
If this set is empty, $\Psi_l$ and $\Phi_{l + 1}$ define $\Psi_{l + 1}$. If not, it is convex, and $\Phi_{l + 1}^{-1} \circ \Psi_l$ is an automorphism of $M$ over it. By @lem:delz-local-automorphisms it is $A_f$ with a smooth function $f$ on the overlap. Take a small $\eta > 0$ and a smooth function $\chi$ of one variable with $\chi = 1$ on $(-\infty, t_l + \eta]$ and $\chi = 0$ on $[t_{l + 1} - \eta, \infty)$. Let $\chi f$ be the function $a \mapsto \chi(a_j)f(a)$ on the overlap, and define
$$ \Psi_{l + 1} = \begin{cases} \Psi_l & \text{over } a_j < t_l + \eta , \\ \Phi_{l + 1} \circ A_{\chi f} & \text{over } t_l < a_j < t_{l + 1} , \\ \Phi_{l + 1} & \text{over } a_j > t_{l + 1} - \eta . \end{cases} $$ {#eq:delz-correction}
Where the first two sets meet, $\chi f = f$ and $\Phi_{l + 1} \circ A_f = \Psi_l$. Where the last two meet, $\chi f = 0$. So $\Psi_{l + 1}$ is well defined on $M_{V_{l + 1}}$. It is a bijection onto $M'_{V_{l + 1}}$, because it is one over each of the three sets and keeps the moment map. It is equivariant, symplectic and a local diffeomorphism, because these are local properties.
:::

::: figure fig:delz-corrections {fig=g16-delz-corrections width=0.95}
The step of the proof in the direction $a_1$. (a) The sets $V_l$ and $U_{l + 1}$ in the polygon, with the overlap shaded darker. (b) The function $\chi$ of $a_1$ is $1$ near $t_l$ and $0$ near $t_{l + 1}$, so the corrected map joins $\Psi_l$ to $\Phi_{l + 1}$.
:::

The proof works because $f$ is a function. A cutoff function times $f$ is again a function, and it gives an automorphism. For $n \ge 2$ a cutoff of the angles $\nabla f$ is in general not a gradient, and then the map is not symplectic.

::: corollary cor:delz-classification (Classification) {lean="none: Mathlib has no symplectic manifolds"}
The map $(M, \omega, \mu) \mapsto \mu(M)$ is a bijection from the symplectic toric manifolds of dimension $2n$, up to isomorphisms over the whole polytope, to the Delzant polytopes in $\mathbb{R}^n$.
:::

::: proof
The image is a Delzant polytope by @prop:delz-image. Each one occurs by @thm:delz-construction, and only once by @thm:delz-uniqueness.
:::

Delzant proved this in 1988 [@delzant1988]. If we do not fix the constant in the moment map, the polytope is determined up to a translation. If we also allow an automorphism of the torus $T^n$, it is determined up to a matrix in $GL_n(\mathbb{Z})$. The theorem does not say when two toric manifolds are symplectomorphic without regard to the action. The next section has examples.

::: check chk:delz-uniqueness
1. Let $f(a) = \frac12a_1$ on a Delzant polygon. What is $A_f$? For which linear $f$ is $A_f$ the identity?
2. Where does Step 3 use that the overlap is convex?
3. The ring image of @fig:delz-components belongs to $T^2 \times R$. Find an automorphism over the ring that is not of the form $A_f$.
:::
