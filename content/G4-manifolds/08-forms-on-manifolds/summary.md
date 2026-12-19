---
title: Summary
---

- An alternating $k$-tensor on a vector space changes sign when two arguments are swapped (@def:dfm-alternating-tensor). The wedge product of covectors is the determinant of their values @eq:dfm-wedge-det. The wedges $dx^{i_1} \wedge \dots \wedge dx^{i_k}$ with $i_1 < \dots < i_k$ form a basis of $\Lambda^k(V^*)$, of dimension $\binom{n}{k}$ (@prop:dfm-wedge-basis). The interior product $i_v$ puts $v$ in the first slot (@def:dfm-interior-product), and it is an antiderivation (@eq:dfm-interior-antiderivation).
- A $k$-form on a manifold $M$ is a smooth section of $\Lambda^kT^*M$ (@def:dfm-k-form). In a chart it is $\sum_I \omega_I \, dx^I$, and its components change by @eq:dfm-basis-change. The area form of $S^2$ is $\omega_p(v, w) = \det(p, v, w)$, which is $\sin\varphi \, d\varphi \wedge d\theta$ in spherical coordinates. Forms live also on $T^2$, $\mathbb{R}P^2$ and $SO(3)$.
- A smooth map $F$ pulls forms back (@def:dfm-pullback). The pullback is linear and commutes with the wedge product. For a map of $n$-manifolds, it multiplies a top form by the Jacobian determinant (@prop:dfm-top-pullback). The Hopf map pulls the area form of $S^2$ back to $-4(dx_1 \wedge dy_1 + dx_2 \wedge dy_2)$ on $S^3$ (@ex:dfm-hopf-pullback).
- There is one exterior derivative $d \colon \Omega^k(M) \to \Omega^{k+1}(M)$ that extends $f \mapsto df$, follows the product rule with the sign $(-1)^k$, and has $d(df) = 0$ (@thm:dfm-exterior-derivative). It has $d \circ d = 0$ (@thm:dfm-dd-zero) and commutes with pullbacks (@thm:dfm-pullback-d). On $\mathbb{R}^3$ it is grad, curl and div (@prop:dfm-grad-curl-div), and on $1$-forms it has the invariant formula @eq:dfm-invariant-formula.
- The Lie derivative of forms obeys Cartan's formula $\mathcal{L}_X = d \, i_X + i_X \, d$ (@thm:dfm-cartan), and it commutes with $d$. The rotations of $S^2$ keep the area form, while the gradient flow of the height has $\mathcal{L}_Y \omega = -2z \, \omega$. On $\mathbb{R}^n$, $\mathcal{L}_X \mathrm{vol} = (\operatorname{div} X) \, \mathrm{vol}$ (@prop:dfm-divergence-free).
- A form is closed if $d\omega = 0$ and exact if $\omega = d\eta$ (@def:dfm-closed, @def:dfm-exact). Exact forms are closed. Every $1$-form on $S^1$ is $c \, d\theta + df$, and $d\theta$ is not exact (@prop:dfm-angle-form). The area form of $S^2$ is closed, and the Hopf map makes it exact on $S^3$ (@prop:dfm-area-form-closed). On a star-shaped open set of $\mathbb{R}^n$ each closed form is exact.
- The electric and magnetic fields form one $2$-form $F$ on $\mathbb{R}^4$. Maxwell's equations are $dF = 0$ (@prop:dfm-maxwell) and $d{\star}F = j$, and $dj = 0$ is the conservation of charge. On $\mathbb{R}^4$, $F = dA$ for a potential $A$, unique up to $A \mapsto A + df$.
- The tautological one-form $\lambda = \sum_i p_i \, dq^i$ on $T^*M$ needs no choice (@def:dfm-tautological-form). The form $-d\lambda = \sum_i dq^i \wedge dp_i$ is symplectic, closed and nondegenerate (@def:dfm-symplectic-form, @thm:dfm-symplectic-canonical).
- The Hamiltonian vector field $X_H$ has $i_{X_H} \omega = dH$ (@def:dfm-hamiltonian-field). Its flow keeps $H$, $\omega$ and the volume $\omega^n$ (@thm:dfm-hamiltonian-flow). The pendulum on $T^*S^1$ and the rotations of $S^2$ are examples.
- By computer, forms with polynomial coefficients are maps from index sets to polynomials, with the wedge product and the pullback (@alg:dfm-exterior-algebra), and with $d$, $i_X$ and $\mathcal{L}_X$ (@alg:dfm-d).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Lambda^k(V^*)$ | the vector space of the alternating $k$-tensors on a vector space $V$ | @sec:dfm-alternating |
| $\alpha \wedge \beta$ | the wedge product of two alternating tensors or two forms | @sec:dfm-alternating |
| $i_v$ | the interior product with a tangent vector $v$ or a vector field | @sec:dfm-alternating |
| $\Lambda^kT^*M$ | the bundle of the alternating $k$-tensors on the tangent spaces of $M$ | @sec:dfm-forms |
| $\Omega^k(M)$ | the vector space of the smooth $k$-forms on a manifold $M$ | @sec:dfm-forms |
| $F^*\omega$ | the pullback of a form $\omega$ by a smooth map $F$ | @sec:dfm-pullback |
| $d\omega$ | the exterior derivative of a form $\omega$ | @sec:dfm-exterior-derivative |
| $\mathcal{L}_X$ | the Lie derivative along a vector field $X$ | @sec:dfm-cartan |
| $\star F$ | the Hodge star of the Minkowski metric, applied to a $2$-form $F$ on $\mathbb{R}^4$ | @sec:dfm-maxwell |
| $\lambda$ | the tautological one-form on a cotangent bundle | @sec:dfm-symplectic |
| $X_H$ | the Hamiltonian vector field of a function $H$ | @sec:dfm-symplectic |
