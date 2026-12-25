---
title: Harmonic forms
---

## The equation

::: definition def:boch-harmonic (Harmonic form)
A form $\omega$ with $\Delta_H\omega = 0$ is a **harmonic form on a Riemannian manifold**. The space of the harmonic $k$-forms of $M$ is $\mathcal{H}^k(M)$.
:::

A harmonic function in this sense is one with $\Delta f = 0$.

::: proposition prop:boch-closed-coclosed (Closed and coclosed)
Let $M$ be compact. Then $\Delta_H\omega = 0$ if and only if $d\omega = 0$ and $\delta\omega = 0$.
:::

::: proof
If $\Delta_H\omega = 0$, then both terms in @eq:boch-energy are $0$. The converse is clear.
:::

In particular a harmonic function on a compact connected $M$ is constant. On $\mathbb{R}$ the function $x$ is harmonic, but $dx \ne 0$. So $M$ must be compact here.

::: proposition prop:boch-shortest (The shortest form of a class)
Let $M$ be compact, and let $\omega$ be a closed $k$-form.

1. If $\omega$ is harmonic, then $\|\omega + d\alpha\|^2 = \|\omega\|^2 + \|d\alpha\|^2$ for each $\alpha \in \Omega^{k-1}(M)$. So $\omega$ is the only form of its class with the least norm $\|\cdot\|$, and the class has no other harmonic form.
2. If no form of its class has a smaller norm, then $\omega$ is harmonic.
:::

::: proof
1. $(\omega, d\alpha) = (\delta\omega, \alpha) = 0$. This gives the formula, and $\|\omega + d\alpha\| > \|\omega\|$ if $d\alpha \ne 0$. A second harmonic form of the class would also be the only shortest one.

2. Let $\alpha = \delta\omega$. The function $\|\omega + t \, d\alpha\|^2$ of $t$ has a minimum at $t = 0$. Its derivative there is $2(\omega, d\alpha) = 2\|\delta\omega\|^2$. So $\delta\omega = 0$.
:::

In the space of forms, a class is an affine subspace, and the harmonic form is the foot of the perpendicular from $0$ (@fig:boch-shortest). "Shortest" is meant for the integral. At single points another form of the class can be shorter.

::: figure fig:boch-shortest {fig=g8-boch-shortest width=1.0}
The class of $dx$ on the torus $\mathbb{R}^2/\mathbb{Z}^2$ with the flat metric. (a) The forms $\omega_t = dx + t\eta$ with $\eta = d\big( \frac{\sqrt2}{2\pi} \sin 2\pi x \big)$ in the plane of the orthonormal forms $dx$ and $\eta$. Here $\|\omega_t\|^2 = 1 + t^2$. (b) The length $|\omega_t|$ at the points $(x, y)$, for $t = 0$ and $t = 0.6$. For $t = 0.6$ it goes down to $0.151$, but $\|\omega_t\| = 1.166$.
:::

## The theorem of Hodge

::: theorem thm:boch-hodge (Hodge)
Let $M$ be a compact Riemannian manifold. Each class in $H^k(M)$ contains exactly one harmonic form. So $\mathcal{H}^k(M) \cong H^k(M)$, and $\dim \mathcal{H}^k(M) = b_k(M)$.
:::

::: proof
*At most one.* This is @prop:boch-shortest.

*At least one.* We may treat each component of $M$ separately. For oriented $M$ we state this part without a proof [@demailly2012, Chapter VI, Theorem 3.17]. The difficulty is to find a minimum of the norm that is a smooth form.

Now let $M$ be connected and not orientable, and let $\pi \colon \tilde{M} \to M$ be the orientation cover (@prop:stk-double-cover) with the metric of @prop:rmet-covering-metric. Let $\sigma$ be the isometry of $\tilde{M}$ that exchanges the two sheets. For a closed form $\eta$ on $M$ let $\tilde{\omega}$ be the harmonic form in the class of $\pi^*\eta$. Since $\sigma^*\pi^*\eta = \pi^*\eta$, the harmonic form $\sigma^*\tilde{\omega}$ is in the same class. So $\sigma^*\tilde{\omega} = \tilde{\omega}$, and $\tilde{\omega} = \pi^*\omega$ for a form $\omega$ on $M$. It is harmonic, because $\pi$ is a local isometry. Let $\pi^*(\omega - \eta) = d\beta$. Then also $\pi^*(\omega - \eta) = d\big( \frac12 (\beta + \sigma^*\beta) \big)$, and this mean is $\pi^*\gamma$ for a form $\gamma$ on $M$. So $\omega - \eta = d\gamma$.
:::

The planned volume G15 proves the stated part. We say in each case whether we use it. The left side of $\dim \mathcal{H}^k = b_k$ contains the metric, and the right side does not. This is the source of all theorems on $b_k$ in this chapter.

## Three cases by hand

::: example ex:boch-torus (Flat tori)
Let $T = \mathbb{R}^n/\Lambda$ be a flat torus, and $x^i$ the coordinates of $\mathbb{R}^n$. The forms $dx^I = dx^{i_1} \wedge \dots \wedge dx^{i_k}$ are parallel, so all derivatives fall on the coefficients. By @lem:boch-d, @eq:boch-codifferential and the rule $i_{e_j}(dx^i \wedge \alpha) + dx^i \wedge i_{e_j}\alpha = \delta_{ij} \alpha$
$$ \Delta_H \Big( \sum_I f_I \, dx^I \Big) = -\sum_I (\Delta f_I) \, dx^I . $$ {#eq:boch-flat}
Hence $\omega$ is harmonic exactly if each $f_I$ is constant. So $\dim \mathcal{H}^k(T) = \binom{n}{k}$. We can check the theorem of Hodge in two cases. For $n = 2$ this number is $b_k(T)$ by @prop:drc-torus. For $k = 1$ it is $n$, and $b_1(T) = \dim \operatorname{Hom}(\mathbb{Z}^n, \mathbb{R}) = n$ by @prop:coh-h1-hom and @thm:drc-de-rham.
:::

::: example ex:boch-spheres (Spheres)
Let $0 < k < n$. By @thm:drc-spheres each closed $k$-form on $S^n$ is exact. So a harmonic one is in the class of $0$, and by @prop:boch-shortest it is $0$. This holds for every metric on $S^n$. For $k = 0$ and $k = n$ the harmonic forms are the constants and their products with the volume form.
:::

::: example ex:boch-groups (Compact groups)
Let $G$ be a compact Lie group with a [[bi-invariant-metric|bi-invariant metric]], and let $\omega$ be a left-invariant $1$-form. For left-invariant fields $\nabla_X Y = \frac12 [X, Y]$ (@prop:lcc-biinvariant). So $(\nabla_X \omega)(Y) = -\frac12 \omega([X, Y])$, and
$$ \delta\omega = \tfrac12 \sum_i \omega([e_i, e_i]) = 0 , \qquad d\omega(X, Y) = -\omega([X, Y]) . $$ {#eq:boch-left-invariant}
Hence $\omega$ is harmonic exactly if it is $0$ on all brackets. On the unit sphere $S^3 = SU(2)$ take a left-invariant orthonormal frame with $[e_1, e_2] = 2e_3$ and its cyclic changes. Each vector is a bracket. So no left-invariant $1$-form on $S^3$ is closed, except $0$. For example $de^3 = -2 \, e^1 \wedge e^2$, and $\delta(e^1 \wedge e^2) = -2 \, e^3$, so $\Delta_H e^3 = 4 \, e^3$. These forms are eigenforms with the eigenvalue $4$ (@exr:boch-einstein-three).
:::

::: check chk:boch-harmonic
1. Find the harmonic $1$-form on $\mathbb{R}/\mathbb{Z}$ with the metric $a(x)^2 dx^2$, $a > 0$, in the class of $dx$.
2. Let $\varphi$ be an isometry of a compact connected $M$ and $\omega$ a harmonic form. Is $\varphi^*\omega$ harmonic? When is $\varphi^*\omega = \omega$ if $\varphi$ can be joined to the identity by a smooth family of isometries?
3. Where does the proof of @thm:boch-hodge use the uniqueness?
:::
