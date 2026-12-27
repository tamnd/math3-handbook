---
title: The local normal form
---

Let $T = \mathbb{R}^k/\mathbb{Z}^k$ be a torus with the Lie algebra $\mathfrak{t} = \mathbb{R}^k$. We write $\mathfrak{t}^* = \mathbb{R}^k$ with the lattice $\mathbb{Z}^k$, and $\langle a, \xi\rangle$ for the pairing of $a \in \mathfrak{t}^*$ and $\xi \in \mathfrak{t}$. In this chapter each $T$-action on a symplectic manifold is smooth and keeps the form. The action does not have to be effective.

## Weights

Vectors $w_1, \dots, w_m \in \mathbb{Z}^k$ define an action on $\mathbb{C}^m$ with a moment map:
$$ (t \cdot z)_j = e^{-2\pi i\langle w_j, t\rangle}z_j , \qquad \mu(z) = \pi\sum_{j = 1}^m \lvert z_j\rvert^2\,w_j . $$ {#eq:delz-linear-model}
We call the $w_j$ the *weights* of the action. For $m = k$ and the standard basis this is the action of @ex:momt-torus. The general case follows from @prop:momt-linear, or from the field $-2\pi i\langle w_j, \xi\rangle z_j$ in each coordinate.

::: lemma lem:delz-weights (Weights of a representation) {lean="none: planned for a later Lean file of this chapter"}
Let $H$ be a compact commutative Lie group that acts on a symplectic vector space $(V, \omega)$ of dimension $2m$ by linear symplectic maps. Then there is a linear isomorphism $A \colon \mathbb{C}^m \to V$ with $A^*\omega = \omega_0$ in which each element of $H$ becomes a diagonal unitary matrix. If $H = T$, the action becomes @eq:delz-linear-model for some weights $w_1, \dots, w_m \in \mathbb{Z}^k$.
:::

::: proof
The mean of an inner product over $H$ is an inner product that $H$ keeps. By @prop:slin-polar-structure it gives a compatible complex structure $J$, and $H$ commutes with $J$. So $H$ consists of unitary maps of the complex space $(V, J)$ with the Hermitian product that belongs to $\omega$ and $J$ (@prop:slin-unitary). These maps commute, so there is a common orthonormal basis of eigenvectors (@thm:spec-commuting). It defines $A$, and $A^*\omega = \omega_0$ by @lem:slin-unitary-basis.

Let $H = T$. On a basis vector $T$ acts by a smooth homomorphism $\chi$ from $T$ to the unit circle. For $\xi \in \mathfrak{t}$ the function $s \mapsto \chi(s\xi)$ is a homomorphism, so its derivative is a constant times the function. Hence $\chi(\xi) = e^{-2\pi i\langle w, \xi\rangle}$ with $w \in \mathfrak{t}^*$. Since $\chi = 1$ on $\mathbb{Z}^k$, the numbers $\langle w, e_i\rangle$ are integers, and $w \in \mathbb{Z}^k$.
:::

## Near a fixed point

::: theorem thm:delz-normal-form (Normal form at a fixed point) {lean="none: Mathlib has no symplectic manifolds"}
Let $T$ act on $(M, \omega)$ with a moment map $\mu$, let $\dim M = 2n$, and let $x$ be a fixed point. Then there are weights $w_1, \dots, w_n \in \mathbb{Z}^k$, a ball $B \subseteq \mathbb{C}^n$ around $0$ and an equivariant symplectic embedding $F \colon B \to M$ onto an open neighborhood of $x$ with $F(0) = x$ and
$$ \mu(F(z)) = \mu(x) + \pi\sum_{j = 1}^n \lvert z_j\rvert^2\,w_j . $$ {#eq:delz-normal-form}
:::

::: proof
The group $T$ acts on $T_xM$ by the derivatives at $x$. Take $A \colon \mathbb{C}^n \to T_xM$ from @lem:delz-weights. Choose a metric on $M$ that $T$ keeps, a mean as in @eq:darb-mean. Its exponential map satisfies $t \cdot \exp_x(v) = \exp_x(t \cdot v)$ by @eq:darb-exp. So $F_0 = \exp_x \circ A$ is equivariant on a small ball. It is a diffeomorphism onto an open set, and $dF_0 = A$ at $0$.

The form $F_0^*\omega$ is invariant and symplectic, and at $0$ it is equal to $\omega_0$. By @cor:darb-equivariant with $Q = \{0\}$ there is an equivariant diffeomorphism $\varphi$ of neighborhoods of $0$ with $\varphi(0) = 0$ and $\varphi^*F_0^*\omega = \omega_0$. Let $F = F_0 \circ \varphi$ on a small ball $B$. Then $\mu \circ F$ and the right side of @eq:delz-normal-form are moment maps of the same action on $B$. They agree at $0$, so they are equal by @prop:momt-existence.
:::

Two consequences are immediate. The set of the fixed points near $x$ is the subspace of the $z$ with $z_j = 0$ for each $w_j \ne 0$. On this subspace $\mu$ is constant.

## Near an orbit

Let $x$ be any point and let $H$ be its stabilizer, with the Lie algebra $\mathfrak{h}$ and the identity component $H_0$. We write $\mathfrak{h}^\circ \subseteq \mathfrak{t}^*$ for the set of the $a$ that vanish on $\mathfrak{h}$. The group $H$ can be disconnected. For the weight $2$ on $\mathbb{C}$ each point $z \ne 0$ has the stabilizer $\{0, \frac12\}$.

::: lemma lem:delz-subtorus (Complements of a torus) {lean="none: planned for a later Lean file of this chapter"}
There is a torus $K \subseteq T$ with $T = K \times H_0$, and $\mathbb{Z}^k = (\mathfrak{k} \cap \mathbb{Z}^k) \oplus (\mathfrak{h} \cap \mathbb{Z}^k)$. The group $\Gamma = K \cap H$ is finite, and $H = \Gamma \times H_0$.
:::

::: proof
The map $\mathfrak{h} \to H_0$ is onto with the kernel $\Lambda = \mathfrak{h} \cap \mathbb{Z}^k$. Since $H_0$ is compact, $\Lambda$ spans $\mathfrak{h}$. If $pv \in \Lambda$ for $v \in \mathbb{Z}^k$ and an integer $p \ne 0$, then $v \in \mathfrak{h}$, so $\mathbb{Z}^k/\Lambda$ has no torsion. It is free by @cor:fab-torsion-free. Lifts of a basis span a complement $\Lambda'$ of $\Lambda$ in $\mathbb{Z}^k$. Let $\mathfrak{k}$ be the span of $\Lambda'$ and $K = \mathfrak{k}/\Lambda'$. The compact group $H$ has finitely many components. Each of them meets $K$ in one point, because $H_0$ is the second factor of $T$.
:::

We split $\mathfrak{t}^* = \mathfrak{h}^\circ \oplus \mathfrak{k}^\circ$ and identify $\mathfrak{k}^* = \mathfrak{h}^\circ$ and $\mathfrak{h}^* = \mathfrak{k}^\circ$. Let $r = \dim K$ be the dimension of the orbit of $x$. Choose a basis of $\mathfrak{k} \cap \mathbb{Z}^k$, and let $q_1, \dots, q_r$ and $a_1, \dots, a_r$ be the coordinates on $K$ and $\mathfrak{k}^*$.

::: corollary cor:delz-orbit-form (Normal form near an orbit) {lean="none: Mathlib has no symplectic manifolds"}
There are weights $w_1, \dots, w_{n - r} \in \mathfrak{h}^*$ of $H_0$, balls $D \subseteq \mathfrak{k}^*$ and $B \subseteq \mathbb{C}^{n - r}$ around $0$, and a map $F \colon K \times D \times B \to M$ with $F(0, 0, 0) = x$ and these properties.

1. $F$ is a local diffeomorphism onto an invariant open set, and $F^*\omega = \sum_i dq_i \wedge da_i + \omega_0$.
2. $F(q + s, a, h \cdot z) = (s + h) \cdot F(q, a, z)$ for $s \in K$ and $h \in H_0$.
3. $\mu(F(q, a, z)) = \mu(x) + a + \pi\sum_j \lvert z_j\rvert^2\,w_j$.
4. $\Gamma$ acts on $\mathbb{C}^{n - r}$ by diagonal unitary matrices. Two points have the same image under $F$ exactly if they are $(q, a, z)$ and $(q - \gamma, a, \gamma \cdot z)$ with $\gamma \in \Gamma$.
:::

::: proof
*The tangent space.* Let $W = T_x(T \cdot x) = \{\xi_M(x) : \xi \in \mathfrak{k}\}$. It is isotropic by @prop:momt-torus-orbits. The group $H$ acts on $T_xM$, and it fixes each vector of $W$ because $T$ is commutative. Choose $J$ as in the proof of @lem:delz-weights, compatible and invariant under $H$. Then $H$ fixes the vectors of $JW$ too. The space $JW$ is isotropic, $W \cap JW = 0$, and $\omega$ pairs $W$ with $JW$ without kernel. So there is exactly one linear map $L \colon \mathfrak{k}^* \to JW$ with
$$ \omega(\xi_M(x), La) = \langle a, \xi\rangle , \qquad \xi \in \mathfrak{k} . $$ {#eq:delz-l-map}
Let $V = (W \oplus JW)^\omega$. It is a symplectic space of dimension $2(n - r)$ that $H$ keeps, and $T_xM = W \oplus JW \oplus V$. @lem:delz-weights gives $A \colon \mathbb{C}^{n - r} \to V$, for which $H_0$ acts by weights and $\Gamma$ by diagonal unitary matrices.

*A first map.* With an invariant metric let $F_0(q, a, z) = q \cdot \exp_x(La + Az)$ for small $a$ and $z$. Since $h \in H$ fixes $x$ and $La$, property 2 holds for $F_0$. Also $F_0(q - \gamma, a, \gamma \cdot z) = F_0(q, a, z)$. At $(0, 0, 0)$ the derivative of $F_0$ maps $(\xi, a, z)$ to $\xi_M(x) + La + Az$. This is an isomorphism, and by @eq:delz-l-map it pulls $\omega$ back to $\omega_1 = \sum_i dq_i \wedge da_i + \omega_0$. Both $F_0^*\omega$ and $\omega_1$ are invariant under $K$, so they agree at all points of $Q = K \times \{0\} \times \{0\}$.

*The correct map.* The compact group $K \times H_0 \times \Gamma$ acts near $Q$, where $\gamma$ acts by $(q, a, z) \mapsto (q - \gamma, a, \gamma \cdot z)$. It keeps $Q$ and both forms. By @cor:darb-equivariant there is an equivariant diffeomorphism $\varphi$ of neighborhoods of $Q$ with $\varphi^*F_0^*\omega = \omega_1$ that is the identity on $Q$. Let $F = F_0 \circ \varphi$, on a set $K \times D \times B$ with small balls. This gives properties 1 and 2 and one half of 4. In property 3 both sides are moment maps for $\omega_1$ on a connected set, and they agree at $(0, 0, 0)$.

*The other half of 4.* Suppose that it fails for all small $D$ and $B$. Then there are points $p_j$ and $p'_j$ with the same image that are not related by $\Gamma$, and their coordinates $a$ and $z$ tend to $0$. Pass to a subsequence with $p_j \to (q, 0, 0)$ and $p'_j \to (q', 0, 0)$. Then $q \cdot x = q' \cdot x$, so $q' = q - \gamma$ with $\gamma \in \Gamma$. Apply $\gamma^{-1}$ to the $p'_j$. Now both sequences have the same limit, and $F$ is injective near it. So the points are equal for large $j$, a contradiction.
:::

## The local cone

Let $C_x \subseteq \mathfrak{t}^*$ be the set
$$ C_x = \mathfrak{h}^\circ + \Bigl\{ \sum_j s_jw_j : s_j \ge 0 \Bigr\} . $$ {#eq:delz-local-cone}
It is a convex cone, and it contains the subspace $\mathfrak{h}^\circ$ (@fig:delz-cones).

::: figure fig:delz-cones {fig=g16-delz-cones width=0.95}
Local cones for an effective action of $T^2$ on a manifold of dimension $4$. The point is $\mu(x)$. (a) A fixed point with the weights $w_1$ and $w_2$. (b) The stabilizer is a circle with the weight $w_1$, and the line is $\mathfrak{h}^\circ$. (c) The stabilizer is trivial, and the cone is the whole plane.
:::

::: lemma lem:delz-cone-open (Sums of weights) {lean="none: planned for a later Lean file of this chapter"}
Let $v_1, \dots, v_m \in \mathbb{R}^k$ and $L(s) = \sum_j s_jv_j$ for $s \in [0, \infty)^m$.

1. There is a constant $R$ such that each $c$ in the image of $L$ is $c = L(s)$ with $\lvert s\rvert \le R\lvert c\rvert$. So the image is closed.
2. $L$ is an open map onto its image.
:::

::: proof
1. Write $c = L(s)$ with as few positive $s_j$ as possible. Then the $v_j$ with $s_j > 0$ are linearly independent. If not, there is a relation $\sum_j \lambda_jv_j = 0$ among them with some $\lambda_j > 0$. Subtract from $s$ the largest multiple of $\lambda$ that keeps all coordinates $\ge 0$. This makes one more coordinate zero, a contradiction. For an independent family the coefficients depend linearly on $c$. There are finitely many families, so one constant $R$ is enough for all. If $c_i = L(s_i)$ converges, the $s_i$ are bounded, and a subsequence has a limit.
2. Let $c = L(s)$ and let $c_i \to c$ be points of the image. We look for $s_i \to s$ with $L(s_i) = c_i$. The vector $c_i - c$ is a sum of the $v_1, \dots, v_m$ and $-c$ with coefficients $\ge 0$. By part 1 for these $m + 1$ vectors, $c_i - c = L(u_i) - \lambda_ic$ with $u_i \to 0$, $\lambda_i \to 0$ and $\lambda_i \ge 0$. So $c_i = L\bigl((1 - \lambda_i)s + u_i\bigr)$, and for $\lambda_i \le 1$ this is a point of $[0, \infty)^m$.
:::

::: corollary cor:delz-local-cone (The local cone) {lean="none: Mathlib has no moment maps"}
Let $T$ act on $M$ with a moment map $\mu$, and let $x \in M$. Then $C_x$ is a closed convex cone. Each neighborhood of $x$ contains an open neighborhood $U$ of $x$ with these properties.

1. $\mu(U) \subseteq \mu(x) + C_x$, and $\mu \colon U \to \mu(x) + C_x$ is an open map.
2. For each value $c$ the set $U \cap \mu^{-1}(c)$ is connected.
:::

::: proof
The cone $C_x$ is the image of the map $L$ of @lem:delz-cone-open for the vectors $w_j$ and $\pm b_i$, where the $b_i$ are a basis of $\mathfrak{h}^\circ$. So it is closed.

Take $F$ from @cor:delz-orbit-form. Near $(0, 0, 0)$ it is a diffeomorphism. Let $P \subseteq K$ and $D' \subseteq D$ be small balls around $0$, and let $B' = \{z : \pi\sum_j \lvert z_j\rvert^2 < \varepsilon\}$. Put $U = F(P \times D' \times B')$. In these coordinates $\mu$ is the composite of three open maps. The first maps $(q, a, z)$ to $(a, z)$, and the second maps $(a, z)$ to $(a, s)$ with $s_j = \pi\lvert z_j\rvert^2$. The third is the map $(a, s) \mapsto \mu(x) + a + \sum_j s_jw_j$. It is open onto $\mu(x) + C_x$ by @lem:delz-cone-open, because $\mathfrak{t}^* = \mathfrak{h}^\circ \oplus \mathfrak{h}^*$. The sets $D'$ and $B'$ are open, so property 1 follows.

A fiber in $U$ is a product. The point $a$ is fixed, $q$ runs through $P$, and $z$ runs through the points of $B'$ with $\sum_j \pi\lvert z_j\rvert^2w_j = b$ for a fixed $b$. The set
$$ S = \Bigl\{ s \in [0, \infty)^{n - r} : \sum_j s_jw_j = b , \ \sum_j s_j < \varepsilon \Bigr\} $$
is convex. The points $z$ are the image of $S \times (\mathbb{R}/2\pi\mathbb{Z})^{n - r}$ under $z_j = \sqrt{s_j/\pi}\,e^{i\theta_j}$, which is continuous. So the fiber is connected.
:::

The image near $\mu(x)$ depends on the Lie algebra $\mathfrak{h}$ and its weights only. The finite group $\Gamma$ does not change it.

::: check chk:delz-normal-form
1. The circle acts on $\mathbb{C}^2$ with the weights $1$ and $-1$. What is $C_0$? What is the fiber $\mu^{-1}(0)$, and is it connected?
2. A circle acts on $\mathbb{C} \times \mathbb{C}$ with the weights $2$ and $1$. Find $H$, $\Gamma$ and the action of $\Gamma$ on $\mathbb{C}^{n - r}$ at the point $(1, 0)$.
3. Which property of @cor:delz-local-cone fails for the function $(x, y) \mapsto x^2 - y^2$ on $\mathbb{R}^2$ near the origin?
:::
