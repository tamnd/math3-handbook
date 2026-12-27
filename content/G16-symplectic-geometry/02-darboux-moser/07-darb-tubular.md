---
title: A neighborhood of a submanifold
---

In Darboux's theorem the two forms agree at one point. Now they agree along a compact submanifold, and we want one map that takes one form to the other near all of it. For this we need a homotopy that shrinks a neighborhood to the submanifold, and it comes from the exponential map of a metric.

## The exponential map

Let $M$ be a manifold with a [[riemannian-metric|Riemannian metric]]. On $T^*M$ take the function $H(x, \xi) = \frac12|\xi|_x^2$ and its Hamiltonian flow $\varphi_H^t$ for $\omega = -d\lambda$. In coordinates $x' = \partial H/\partial \xi$ and $\xi' = -\partial H/\partial x$. So $x'$ is the vector that the metric assigns to $\xi$. For $v \in T_xM$ let $v^\flat = \langle v, \cdot \rangle \in T_x^*M$, and define
$$ \exp_x(v) = \text{the foot point of } \varphi_H^1(x, v^\flat) , $$ {#eq:darb-exp}
where the flow exists up to the time $1$. This is the exponential map of the metric. Its curves are the geodesics, but we use only four facts.

1. If $(x(t), \xi(t))$ is a curve of the flow, then so is $(x(st), s\xi(st))$ for each real $s$, because $H$ is quadratic in $\xi$. So $\exp_x(sv) = x(s)$ for the curve that starts at $(x, v^\flat)$.
2. $\exp_x(0) = x$, because $dH = 0$ at the covectors $\xi = 0$. By @thm:vff-fundamental-flows, $\exp$ is defined and smooth on an open set of $TM$ that contains all zero vectors.
3. By fact 1, the derivative of $s \mapsto \exp_x(sv)$ at $s = 0$ is $x'(0) = v$. So the derivative of $\exp_x$ at $0 \in T_xM$ is the identity.
4. An isometry $f$ of $M$ lifts to a symplectomorphism of $T^*M$ (@prop:cano-cotangent-lift) that keeps $H$. So $f(\exp_x(v)) = \exp_{f(x)}(df_x(v))$.

## Tubular neighborhoods

Let $Q \subseteq M$ be an embedded submanifold. A complement of $TQ$ is a family of subspaces $N_x \subseteq T_xM$, $x \in Q$, with $T_xM = T_xQ \oplus N_x$, that has a smooth frame near each point of $Q$. The orthogonal complements for a metric are one choice: apply the Gram-Schmidt process to a frame of $TM$ whose first vectors are tangent to $Q$. The set $N$ of all pairs $(x, v)$ with $v \in N_x$ is a vector bundle over $Q$, and its total space has the dimension of $M$. Let $N(\varepsilon)$ be the set of its vectors of length less than $\varepsilon$. We regard $Q$ as the zero section of $N$.

::: theorem thm:darb-tubular (Tubular neighborhoods) {lean="none: Mathlib has no tubular neighborhood theorem"}
Let $M$ be a manifold with a Riemannian metric, $Q \subseteq M$ a compact embedded submanifold, and $N$ a complement of $TQ$. Then there is an $\varepsilon > 0$ for which
$$ E \colon N(\varepsilon) \to M , \quad E(x, v) = \exp_x(v) , $$
is a diffeomorphism onto an open neighborhood of $Q$. At a point $(x, 0)$ its derivative is the map $T_xQ \oplus N_x \to T_xM$, $(u, v) \mapsto u + v$. If an isometry $f$ of $M$ maps $Q$ to $Q$ and $df$ maps $N$ to $N$, then $E \circ df = f \circ E$ on $N(\varepsilon)$.
:::

::: proof
The tangent space of $N$ at $(x, 0)$ is $T_xQ \oplus N_x$. On the zero section $E(x, 0) = x$, and on a fiber the derivative is the identity by fact 3. This gives the formula for the derivative, which is an isomorphism. By @thm:tgt-inverse-function, each point $(x, 0)$ has a neighborhood on which $E$ is a diffeomorphism onto an open set. The zero section is compact, so $E$ is defined and is a local diffeomorphism on $N(\varepsilon)$ for small $\varepsilon$.

It remains to make $E$ one to one. Suppose that this fails for every $\varepsilon = \frac1k$. Then there are points $(x_k, v_k) \ne (y_k, w_k)$ in $N(\frac1k)$ with the same image. Since $Q$ is compact, we can pass to a subsequence with $x_k \to x$ and $y_k \to y$. The vectors tend to $0$, so the common images tend to $x$ and to $y$, and $x = y$. So both sequences converge to $(x, 0)$. But $E$ is one to one near $(x, 0)$. This is a contradiction. A local diffeomorphism that is one to one is a diffeomorphism onto an open set. The last statement is fact 4, since $df$ keeps lengths.
:::

G4 proved this for submanifolds of $\mathbb{R}^n$ and the normal spaces (@thm:vbd-tubular). In @fig:darb-tubular the curves of $E$ are straight, as in that case.

::: figure fig:darb-tubular {fig=g16-darb-tubular width=0.95}
The map $E$ near a piece of a curve $Q$ in a plane. (a) The bundle $N(\varepsilon)$, drawn as a strip around the zero section. (b) Its image, a neighborhood of $Q$. Short vectors that are normal to $Q$ become short pieces of geodesics. In the flat plane these pieces are straight.
:::

## Forms that agree along a submanifold

::: theorem thm:darb-neighborhood (Two forms that agree along a submanifold) {lean="none: Mathlib has no symplectic manifolds"}
Let $\omega$ and $\omega'$ be symplectic forms on $M$, and let $Q \subseteq M$ be a compact embedded submanifold such that $\omega_x = \omega'_x$ on $T_xM$ for each $x \in Q$. Then there are open neighborhoods $U$ and $U'$ of $Q$ and a diffeomorphism $\varphi \colon U \to U'$ with $\varphi^*\omega' = \omega$. For $x \in Q$ we have $\varphi(x) = x$, and $d\varphi_x$ is the identity of $T_xM$.
:::

::: proof
Choose a metric, and let $V = E(N(\varepsilon))$ be the neighborhood of @thm:darb-tubular for the orthogonal complements. With the smooth step $h$ of @lem:pou-step let
$$ H \colon V \times \mathbb{R} \to V , \quad H(E(x, v), t) = E(x, h(t)v) . $$
This is defined because $0 \le h \le 1$. It satisfies the hypotheses of @lem:darb-relative-poincare. The form $\eta = \omega' - \omega$ is closed and vanishes on $T_xM$ for $x \in Q$. So there is a $\beta$ on $V$ with $d\beta = \eta$, and $\beta$ and its first derivatives vanish on $Q$.

Let $\omega_t = \omega + t\eta$. Along $Q$ this is $\omega$ for all $t$. The set of the $(t, y)$ where $\omega_t$ is nondegenerate is open and contains $[0, 1] \times Q$. Since $Q$ is compact, we can make $\varepsilon$ smaller such that $\omega_t$ is symplectic on $V$ for $t$ in an open interval that contains $[0, 1]$. Solve $i_{X_t}\omega_t = -\beta$. The field $X_t$ is $0$ on $Q$. By fact 4 of @sec:darb-moser its flow $\varphi_t$ exists for $0 \le t \le 1$ on a neighborhood $U$ of $Q$. So $\varphi = \varphi_1$ satisfies $\varphi^*\omega' = \omega$ by @lem:darb-moser-equation, and it fixes each point of $Q$.

In a chart around $x \in Q$, the coefficients of $X_t$ are linear in those of $\beta$. So the first derivatives of $X_t$ also vanish at $x$. The derivative of the flow at $x$ satisfies the equation $\frac{d}{dt}(d\varphi_t)_x = (DX_t)_x \circ (d\varphi_t)_x = 0$, which we get from @eq:darb-flow. So $(d\varphi_t)_x$ is the identity for all $t$.
:::

The theorem needs equal forms on all of $T_xM$, not only on $T_xQ$. If $Q$ is a point, it is again Darboux's theorem.

## The same with a group

Let a compact Lie group $G$ act smoothly on $M$. We write $g$ also for the map $x \mapsto gx$, so $(gh)^* = h^*g^*$. A left-invariant frame of $G$ (@prop:lgp-orientable) gives a volume form $\nu$ with $L_h^*\nu = \nu$ for each left translation $L_h(g) = hg$. We use the orientation of $\nu$ and scale $\nu$ so that $\int_G \nu = 1$. For a finite group the integral is the mean of the values. The group does not have to be connected. For a tensor field $A$ on $M$ that can be pulled back, such as a metric or a form, let
$$ \bar A = \int_G (g^{-1})^*A\;\nu(g) . $$ {#eq:darb-mean}
At each point $x$ this is an integral of a smooth function of $g$ with values in the tensors at $x$. It depends smoothly on $x$.

*The mean is invariant.* For $h \in G$ we have $h^*(g^{-1})^*A = (g^{-1}h)^*A = ((h^{-1}g)^{-1})^*A$. So $h^*\bar A$ is the integral of the same function of $h^{-1}g$ in place of $g$. This is a left translation, and it keeps $\nu$ and the orientation, so $h^*\bar A = \bar A$.

*The mean keeps what is invariant.* If $g^*A = A$ for all $g$, then $\bar A = A$. Moreover the mean of a metric is a metric, because positive definite forms have positive definite means. And $d\bar\beta$ is the mean of $d\beta$, because $d$ commutes with pullbacks and with the integral over $g$.

::: corollary cor:darb-equivariant (Neighborhoods with a symmetry group) {lean="none: Mathlib has no symplectic manifolds"}
In @thm:darb-neighborhood let a compact Lie group $G$ act smoothly on $M$ such that $g^*\omega = \omega$, $g^*\omega' = \omega'$ and $gQ = Q$ for all $g \in G$. Then $U$, $U'$ and $\varphi$ can be chosen such that $gU = U$, $gU' = U'$ and $\varphi \circ g = g \circ \varphi$ for all $g \in G$.
:::

::: proof
Take the mean of a metric over $G$. Now $G$ acts by isometries that map $Q$ to $Q$, so each $dg$ maps orthogonal complements of $TQ$ to such complements. By the last part of @thm:darb-tubular, the tubes $E(N(\delta))$, $\delta \le \varepsilon$, are invariant. Let $\beta$ be the primitive of $\eta$ from the last proof. Then $d\bar\beta = \bar\eta = \eta$, because $\eta$ is invariant. The maps $g$ keep $Q$, so $\bar\beta$ and its first derivatives vanish on $Q$. Use $\bar\beta$ in place of $\beta$. The equation $i_{X_t}\omega_t = -\bar\beta$ has exactly one solution, and $\omega_t$ and $\bar\beta$ are invariant, so $X_t$ is invariant. Then $g \circ \varphi_t$ and $\varphi_t \circ g$ solve the same differential equation with the same start, so they are equal. Finally choose for $U$ a tube $E(N(\delta))$ inside the open set where the flow exists up to the time $1$. Then $U$ and $U' = \varphi(U)$ are invariant.
:::

For a fixed point $Q = \{ x \}$ of the action we get an equivariant Darboux theorem. Near $x$ the action is a linear symplectic action in suitable Darboux coordinates. The reason is that the exponential map of an invariant metric first makes the action linear, and then the corollary compares $\omega$ with its value at $x$. Chapter 7 uses this.

## Symplectic submanifolds

Let $Q$ be a symplectic submanifold of $(M, \omega)$. By @prop:slin-complement, $T_xM = T_xQ \oplus (T_xQ)^\omega$ for $x \in Q$. The projection of $T_xM$ to $(T_xQ)^\omega$ along $T_xQ$ depends smoothly on $x$. So it takes a smooth frame of the orthogonal complements to a smooth frame. Thus the symplectic complements are a complement of $TQ$ in the sense above. We write $N^\omega Q$ for this bundle, the symplectic normal bundle. The form $\omega$ is nondegenerate on its fibers.

::: theorem thm:darb-symplectic-neighborhood (Neighborhoods of symplectic submanifolds) {lean="none: Mathlib has no symplectic manifolds"}
Let $Q \subseteq (M, \omega)$ and $Q' \subseteq (M', \omega')$ be compact symplectic submanifolds, and let $f \colon Q \to Q'$ be a symplectomorphism. Let $F \colon N^\omega Q \to N^{\omega'}Q'$ be an isomorphism of vector bundles over $f$ with $\omega'(Fv, Fw) = \omega(v, w)$ for $v, w$ in one fiber. Then there are neighborhoods $U$ of $Q$ and $U'$ of $Q'$ and a symplectomorphism $\varphi \colon U \to U'$ with $\varphi = f$ on $Q$ and $d\varphi = F$ on $N^\omega Q$.
:::

::: proof
Choose metrics on $M$ and $M'$, and let $E$ and $E'$ be the maps of @thm:darb-tubular for the complements $N^\omega Q$ and $N^{\omega'}Q'$. The map $\chi = E' \circ F \circ E^{-1}$ is defined near $Q$, and it is a diffeomorphism onto a neighborhood of $Q'$. By the formula for the derivatives of $E$ and $E'$, for $x \in Q$ the map $d\chi_x$ is $df_x$ on $T_xQ$ and $F$ on $(T_xQ)^\omega$. We compare $\chi^*\omega'$ with $\omega$ at $x$. They agree on two vectors of $T_xQ$ because $f^*\omega' = \omega$ there. They agree on two vectors of $(T_xQ)^\omega$ by the hypothesis on $F$. On a vector of $T_xQ$ and one of $(T_xQ)^\omega$ both are $0$. So $\chi^*\omega' = \omega$ on $T_xM$ for all $x \in Q$. By @thm:darb-neighborhood there is a map $\varphi'$ near $Q$ with $(\varphi')^*\chi^*\omega' = \omega$ that fixes $Q$ and has the derivative $1$ there. So $\varphi = \chi \circ \varphi'$ is the map that we want.
:::

So near $Q$ the symplectic manifold is known when $(Q, \omega)$ and the bundle $N^\omega Q$ with its forms are known. A complex line in $\mathbb{C}P^2$ has the area $\pi$, and its normal bundle is not trivial (@exr:darb-trivial-normal). A submanifold on which $\omega$ is $0$ is the opposite case. Chapter 4 treats it with @thm:darb-neighborhood, and there no extra data are needed.

::: check chk:darb-tubular
1. Compute $\exp_x(v)$ for $M = \mathbb{R}^m$ with the usual metric.
2. In the proof of @thm:darb-tubular, where does compactness enter? Give an open curve in the plane for which no $\varepsilon$ works.
3. Why is the mean @eq:darb-mean defined with $g^{-1}$ and not with $g$?
:::
