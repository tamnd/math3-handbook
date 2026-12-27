---
title: Maps near the identity
---

The graph of the map in @fig:lagr-four was Lagrangian. We now use this for all symplectomorphisms. Let $(M, \omega)$ be a symplectic manifold, and let $\Omega = \operatorname{pr}_1^*\omega - \operatorname{pr}_2^*\omega$ on $M \times M$. We write $\Omega = \omega \oplus (-\omega)$. It is a symplectic form.

::: proposition prop:lagr-symplectic-graph (Graphs of maps) {lean="none: Mathlib has no symplectic manifolds"}
A diffeomorphism $\psi$ of $M$ is a symplectomorphism exactly if its graph is a Lagrangian submanifold of $(M \times M, \Omega)$.
:::

::: proof
Let $g(x) = (x, \psi(x))$. This is an embedding of $M$ onto the graph, whose dimension is half of the dimension of $M \times M$. We have $g^*\Omega = \omega - \psi^*\omega$. So $\Omega$ is zero on the graph exactly if $\psi^*\omega = \omega$.
:::

The graph of the identity is the diagonal $\Delta$. Let $M$ be closed. By @thm:lagr-weinstein a neighborhood of $\Delta$ is a neighborhood of the zero section in $T^*M$. We fix such a map and use its inverse
$$ \Theta \colon U \to V , \quad \Delta \subset U \subseteq M \times M , \quad V \subseteq T^*M , \qquad \Theta^*(-d\lambda) = \Omega , \quad \Theta(x, x) = (x, 0) . $$ {#eq:lagr-theta}
If $\psi$ is near the identity, its graph is near $\Delta$, and $\Theta$ takes it to a Lagrangian submanifold near the zero section. We expect the graph of a closed $1$-form.

::: example ex:lagr-shear (A shear)
In the plane take $\psi(q, p) = (q + \varepsilon p, p)$. For a point $(q, p, Q, P)$ of $\mathbb{R}^2 \times \mathbb{R}^2$ let
$$ X = \tfrac12(q + Q) , \quad Y = \tfrac12(p + P) , \quad \xi = p - P , \quad \eta = Q - q . $$ {#eq:lagr-midpoint}
Multiplying out gives $dX \wedge d\xi + dY \wedge d\eta = dq \wedge dp - dQ \wedge dP$. So $\Theta(q, p, Q, P) = (X, Y; \xi, \eta)$ is a symplectomorphism from $\mathbb{R}^2 \times \mathbb{R}^2$ to $T^*\mathbb{R}^2$. It takes $(x, x)$ to $(x, 0)$. On the graph of $\psi$ we have $P = p = Y$ and $Q - q = \varepsilon Y$. So the graph becomes the graph of the form
$$ \alpha = \varepsilon Y\,dY = d\bigl( \tfrac{\varepsilon}{2}Y^2 \bigr) . $$
The zeros of $\alpha$ are the points with $Y = 0$. These are the fixed points of $\psi$.
:::

## What "near" means

::: definition def:lagr-c1-close (Close with the first derivatives) {lean="none: Mathlib has no convergence with first derivatives for smooth maps between manifolds"}
Let $M$ be a compact manifold and $P$ a manifold. A sequence of smooth maps $f_k \colon M \to P$ *converges to $f$ in the $C^1$ sense* if $df_k(u_k) \to df(u)$ in $TP$ for each convergent sequence $u_k \to u$ in $TM$. A set $\mathcal{N}$ of smooth maps is a *$C^1$-neighborhood* of $f$ if each sequence that converges to $f$ in the $C^1$ sense lies in $\mathcal{N}$ from some index on. For $1$-forms on $M$ we use the maps $s_\alpha \colon M \to T^*M$.
:::

In charts this says that the values and the first derivatives converge uniformly. The definition needs no metric. If $f_k \to f$ and $g_k \to g$ in this sense, then $g_k \circ f_k \to g \circ f$.

::: lemma lem:lagr-near-diffeo (Maps near the identity are invertible) {lean="none: Mathlib has no such convergence for maps of manifolds"}
Let $M$ be compact, and let $h_k \colon M \to M$ be smooth maps that converge to $\mathrm{id}$ in the $C^1$ sense. Then $h_k$ is a diffeomorphism for all large $k$, and $h_k^{-1} \to \mathrm{id}$ in the $C^1$ sense.
:::

::: proof
Fix a Riemannian metric on $M$. *The derivatives are invertible for large $k$.* Otherwise there are unit vectors $u_k$ with $dh_k(u_k) = 0$ for infinitely many $k$. A subsequence converges to a unit vector $u$. Then $dh_k(u_k) \to u \ne 0$, a contradiction.

*The maps are one to one for large $k$.* Otherwise there are points $x_k \ne y_k$ with $h_k(x_k) = h_k(y_k)$ for infinitely many $k$. For a subsequence $x_k \to x$ and $y_k \to y$. The common images tend to $x$ and to $y$, so $x = y$. In a chart around $x$ let $e_k$ be the unit vector from $x_k$ to $y_k$. The derivatives of $h_k$ in the direction $e_k$ at the points of the segment differ from $e_k$ by vectors that tend uniformly to $0$. For large $k$ their scalar products with $e_k$ are at least $\frac12$. So $|h_k(y_k) - h_k(x_k)| \ge \frac12|y_k - x_k| > 0$, a contradiction.

*They are onto.* The image of a component $C$ of $M$ under a local diffeomorphism is open, and it is compact. So it is a component. It is $C$ if $h_k$ is near enough to the identity.

*The inverses.* Let $v_k \to v$ in $TM$ and $u_k = dh_k^{-1}(v_k)$. If $|u_k|$ were not bounded, then a subsequence of $u_k/|u_k|$ would converge to a unit vector $e$, and $dh_k(u_k/|u_k|) = v_k/|u_k| \to 0$ would give $e = 0$. So each subsequence of $u_k$ has a convergent subsequence. If $u$ is its limit, then $v_k = dh_k(u_k) \to u$, and $u = v$. Hence $u_k \to v$.
:::

## The correspondence

::: theorem thm:lagr-near-identity (Symplectomorphisms near the identity) {lean="none: Mathlib has no symplectic manifolds"}
Let $(M, \omega)$ be a closed symplectic manifold, and let $\Theta$ be as in @eq:lagr-theta. There are a $C^1$-neighborhood $\mathcal{N}$ of $\mathrm{id}$ in the group $\operatorname{Symp}(M, \omega)$ and a $C^1$-neighborhood $\mathcal{A}$ of $0$ in the space of the closed $1$-forms on $M$ such that the equation
$$ \Theta(\text{graph of } \psi) = \Gamma_\alpha $$ {#eq:lagr-correspondence}
defines a bijection $\psi \leftrightarrow \alpha_\psi$ between $\mathcal{N}$ and $\mathcal{A}$. A point $x$ is fixed by $\psi$ exactly if $\alpha_\psi$ is zero at $x$.
:::

::: proof
Let $\mathcal{N}$ be the set of all symplectomorphisms $\psi$ whose graph lies in $U$ and whose image $\Theta(\text{graph})$ is the graph of a $1$-form. This form is closed by @prop:lagr-symplectic-graph and @prop:lagr-graph, since $\Theta$ is a symplectomorphism. Let $\mathcal{A}$ be the set of all closed forms $\alpha$ for which $\Gamma_\alpha$ lies in $V$ and $\Theta^{-1}(\Gamma_\alpha)$ is the graph of a diffeomorphism of $M$. This diffeomorphism is symplectic by the same two propositions. So @eq:lagr-correspondence is a bijection between $\mathcal{N}$ and $\mathcal{A}$. We must show that both sets are $C^1$-neighborhoods.

*Maps.* Let $\psi_k \to \mathrm{id}$ be symplectomorphisms. The maps $g_k(x) = (x, \psi_k(x))$ converge to $x \mapsto (x, x)$. Since $M$ is compact, the image of $g_k$ lies in $U$ for large $k$. Then $F_k = \Theta \circ g_k$ converges to the zero section $s_0$, and $h_k = \pi \circ F_k$ converges to $\mathrm{id}$. By @lem:lagr-near-diffeo, $h_k$ is a diffeomorphism for large $k$. The image of $F_k$ is the image of $F_k \circ h_k^{-1}$. This map has the property $\pi \circ (F_k \circ h_k^{-1}) = \mathrm{id}$, so it is $s_\alpha$ for a $1$-form $\alpha$. Hence $\psi_k \in \mathcal{N}$, and the forms converge to $0$.

*Forms.* Let $\alpha_k \to 0$ be closed forms. For large $k$ the map $G_k = \Theta^{-1} \circ s_{\alpha_k}$ is defined, and it converges to $x \mapsto (x, x)$. So $a_k = \operatorname{pr}_1 \circ G_k$ and $b_k = \operatorname{pr}_2 \circ G_k$ converge to $\mathrm{id}$, and both are diffeomorphisms for large $k$. The image of $G_k$ is the graph of $b_k \circ a_k^{-1}$. Hence $\alpha_k \in \mathcal{A}$.

*Fixed points.* We have $\psi(x) = x$ exactly if $(x, x)$ is on the graph of $\psi$, that is, if $\Theta(x, x) = (x, 0)$ is on $\Gamma_\alpha$. This means that $\alpha$ is zero at $x$.
:::

So near the identity the group of the symplectomorphisms looks like a vector space, the space of the closed $1$-forms. If $\alpha$ is small, the forms $t\alpha$ with $0 \le t \le 1$ are small too. So each symplectomorphism that is $C^1$-close to the identity is the end of an isotopy through symplectomorphisms. @fig:lagr-graph shows the correspondence.

::: figure fig:lagr-graph {fig=g16-lagr-graph width=0.95}
A symplectomorphism as a closed form. The manifold $M$ is drawn as a line. (a) The square is $M \times M$. The graph of $\psi$ runs near the diagonal $\Delta$ and meets it at the fixed points. (b) The map $\Theta$ makes the diagonal straight. The graph becomes the graph of a closed $1$-form $\alpha$ on $M$, and the fixed points become the zeros of $\alpha$. The heights are five times as large as in (a).
:::

## Hamiltonian maps

::: theorem thm:lagr-small-fixed-points (Fixed points of small Hamiltonian maps) {lean="none: Mathlib has no symplectic manifolds"}
Let $(M, \omega)$ be a closed symplectic manifold of positive dimension, and let $\varphi_H^t$ be a Hamiltonian flow for which $\varphi_H^t \in \mathcal{N}$ for all $0 \le t \le 1$. Then the form $\alpha$ of $\varphi_H$ is exact. If $\alpha = df$, then the fixed points of $\varphi_H$ are the critical points of $f$. There are at least two of them in each component of $M$.
:::

::: proof
Write $\varphi_t = \varphi_H^t$ and $F(t, x) = F_t(x) = \Theta(x, \varphi_t(x))$. This is a smooth map $[0, 1] \times M \to V$. Split the pullback of $\lambda$ into $F^*\lambda = \lambda_t + a_t\,dt$ with $\lambda_t = F_t^*\lambda$ and functions $a_t$ on $M$. Let $d$ be the derivative on $M$. On $[0, 1] \times M$ the derivative of $F^*\lambda$ is
$$ d\lambda_t + dt \wedge \Bigl( \frac{\partial}{\partial t}\lambda_t - da_t \Bigr) . $$ {#eq:lagr-split}
On the other side, $-d(F^*\lambda) = F^*(-d\lambda)$ is the pullback of $\Omega$ by $(t, x) \mapsto (x, \varphi_t(x))$. That is $\omega$ minus the pullback of $\omega$ by $(t, x) \mapsto \varphi_t(x)$. Since $\varphi_t^*\omega = \omega$ and $i_{X_{H_t}}\omega = dH_t$, the last form is $\omega + dt \wedge d(H_t \circ \varphi_t)$. Hence $-d(F^*\lambda) = -dt \wedge d(H_t \circ \varphi_t)$. We compare this with @eq:lagr-split and get
$$ \frac{\partial}{\partial t}\lambda_t = d\bigl( H_t \circ \varphi_t + a_t \bigr) . $$ {#eq:lagr-exact-path}
At the time $0$ the map $F_0$ is the zero section, so $\lambda_0 = 0$. The integral of @eq:lagr-exact-path from $0$ to $1$ says that $\lambda_1 = dk$ for a function $k$ on $M$. By the proof of @thm:lagr-near-identity, $s_\alpha = F_1 \circ h^{-1}$ with the diffeomorphism $h = \pi \circ F_1$. So @prop:lagr-tautological gives
$$ \alpha = s_\alpha^*\lambda = (h^{-1})^*\lambda_1 = d(k \circ h^{-1}) . $$

Let $\alpha = df$. The zeros of $\alpha$ are the critical points of $f$, and by @thm:lagr-near-identity they are the fixed points of $\varphi_H$. On a component $M'$ of $M$, which is compact, $f$ has a maximum and a minimum. If the two values are different, they are taken at two different critical points. If they are equal, then $f$ is constant on $M'$ and each point of $M'$ is critical.
:::

For each $H$ the theorem applies to $\varepsilon H$ if $\varepsilon > 0$ is small. For a general isotopy through symplectomorphisms the same computation has a closed form in the place of $dH_t$, and the class of $\alpha$ is the flux of the isotopy. The translation $(x, y) \mapsto (x + c, y)$ of $T^2$ has the form $\alpha = c\,dy$ in the coordinates of @eq:lagr-midpoint. For small $c \ne 0$ it has no zero.

On $T^2$ we can also start with the function. Let $f$ be a small function with period $1$ in $X$ and in $Y$. By @eq:lagr-midpoint the map $(q, p) \mapsto (Q, P)$ with
$$ Q = q + \frac{\partial f}{\partial Y}(X, Y) , \quad P = p - \frac{\partial f}{\partial X}(X, Y) , \qquad (X, Y) = \text{midpoint} , $$ {#eq:lagr-midpoint-map}
is a symplectomorphism of $T^2$, and its fixed points are the critical points of $f$. @fig:lagr-fixed-points shows an example with six of them.

::: figure fig:lagr-fixed-points {fig=g16-lagr-fixed-points width=0.95}
A small Hamiltonian map of $T^2$, drawn on the square with opposite sides glued. (a) Level lines of $f = \varepsilon\bigl(\cos 2\pi X + \cos 2\pi Y + \cos 2\pi(X + Y)\bigr)$. The critical points are a maximum (filled dot), two minima (circles) and three saddles (squares). (b) The map of @eq:lagr-midpoint-map for $\varepsilon = 0.008$. Each arrow goes from a point to its image. The same six points are fixed.
:::

A function on $T^2$ always has a third critical point, as Chapter 12 shows. If $\varphi_H$ is not near the identity, then our proof fails. The graph leaves the neighborhood $U$, or it is no longer a graph over the diagonal. *Arnold's conjecture* says that $\varphi_H$ still has as many fixed points as a function on $M$ must have critical points. Chapter 12 treats the conjecture, and it proves for the torus $T^{2n}$ that there are at least $2n + 1$ fixed points.

::: check chk:lagr-near-identity
1. Where does the correspondence use that $M$ is compact?
2. Compute $\alpha$ for the rotation of the plane by the small angle $\delta$ in the coordinates of @eq:lagr-midpoint.
3. Let $\psi \in \mathcal{N}$ have no fixed point. What can you say about $H^1(M)$?
4. Let $\psi$ be near enough to the identity, and let $\alpha_\psi$ be exact. Is $\psi$ the end of a Hamiltonian flow?
:::
