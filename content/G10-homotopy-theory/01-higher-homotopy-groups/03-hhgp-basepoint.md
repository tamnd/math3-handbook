---
title: The base point
---

Take a map $f$ of $S^2$ into a space $X$, based at $x_1$, and a path $\gamma$ from $x_0$ to $x_1$. Shrink the sphere a little, and fill the gap with a thin neck that runs along $\gamma$ back to $x_0$. The result is a map based at $x_0$. This section shows that the neck gives an isomorphism of homotopy groups, and that loops at $x_0$ act on $\pi_n(X, x_0)$ in this way.

## Dragging a map along a path

Let $n \ge 1$, let $c = (\frac12, \ldots, \frac12)$ be the center of $I^n$, and let $m(s) = 2 \| s - c \|_\infty$. So $m(s) \in [0, 1]$, and $m(s) = 1$ exactly on $\partial I^n$. Let $\gamma$ be a path from $x_0$ to $x_1$, and let $f \colon (I^n, \partial I^n) \to (X, x_1)$. Put
$$ (\gamma f)(s) = \begin{cases} f(c + 2 (s - c)) & \text{if } m(s) \le \frac12 , \\ \gamma(2 - 2 m(s)) & \text{if } m(s) \ge \frac12 . \end{cases} $$ {#eq:hhgp-drag}
At $m(s) = \frac12$ the point $c + 2(s - c)$ lies in $\partial I^n$, so both lines give $x_1 = \gamma(1)$. On $\partial I^n$ the value is $\gamma(0) = x_0$. So $\gamma f$ is a map $(I^n, \partial I^n) \to (X, x_0)$, as @fig:hhgp-basepoint shows.

::: figure fig:hhgp-basepoint {fig=g10-hhgp-basepoint width=0.7}
The map $\gamma f$ for $n = 2$. (a) The inner square carries $f$, shrunk to half its size. On each square ring between the inner square and the boundary the map is constant. (b) The path $\gamma$. The dot of each colour is the value on the ring of that colour, and the values run from $x_1$ on the inner square to $x_0$ on the boundary.
:::

The next lemma says that each homotopy whose boundary runs back along $\gamma$ does the same as @eq:hhgp-drag.

::: lemma lem:hhgp-track (Homotopies along a path) {lean="none: math3-lean has no tie to this label yet"}
Let $F \colon I^n \times I \to X$ be a map with $F(s, t) = \gamma(1 - t)$ for all $s \in \partial I^n$ and all $t$. Then $[F_1] = [\gamma F_0]$ in $\pi_n(X, x_0)$.
:::

::: proof
Let $H(s, u) = F(c + 2(s - c), u)$ where $m(s) \le \frac12$, and $H(s, u) = \gamma((1 - u)(2 - 2 m(s)))$ where $m(s) \ge \frac12$. At $m(s) = \frac12$ both give $\gamma(1 - u)$, and on $\partial I^n$ the value is $x_0$. So $H$ is a homotopy of maps of cubes from $H_0 = \gamma F_0$ to $H_1$, where $H_1$ is $F_1(c + 2(s - c))$ inside and $x_0$ outside. Now let $\mu = \frac{1 + v}{2}$ and let $K(s, v) = F_1(c + (s - c)/\mu)$ where $m(s) \le \mu$, and $K(s, v) = x_0$ where $m(s) \ge \mu$. At $m(s) = \mu$ the point $c + (s - c)/\mu$ lies in $\partial I^n$, so $K$ is continuous. It is a homotopy of maps of cubes from $K_0 = H_1$ to $K_1 = F_1$.
:::

For each path $\lambda$ that ends at a point $x$ and each $f \colon (I^n, \partial I^n) \to (X, x)$ there is such a homotopy from $f$ to $\lambda f$. With $\mu = 1 - \frac{t}{2}$ let
$$ \Phi^{\lambda, f}(s, t) = \begin{cases} f(c + (s - c)/\mu) & \text{if } m(s) \le \mu , \\ \lambda(3 - 2 m(s) - t) & \text{if } m(s) \ge \mu . \end{cases} $$ {#eq:hhgp-standard-drag}
Both lines give $x = \lambda(1)$ at $m(s) = \mu$. On $\partial I^n$ the value is $\lambda(1 - t)$. At $t = 0$ the map is $f$, and at $t = 1$ it is $\lambda f$.

::: definition def:hhgp-change-basepoint (Change of base point) {lean="none: math3-lean has no tie to this label yet"}
For a path $\gamma$ from $x_0$ to $x_1$ and $n \ge 1$, let $\beta_\gamma \colon \pi_n(X, x_1) \to \pi_n(X, x_0)$ be $\beta_\gamma [f] = [\gamma f]$.
:::

The map $\beta_\gamma$ goes from the end of $\gamma$ to its start. This is the opposite direction to the map $\beta_h$ of @thm:fgrp-basepoint, which is our $\beta_{\bar{h}}$ for $n = 1$.

::: proposition prop:hhgp-change-basepoint (Change of base point) {lean="none: math3-lean has no tie to this label yet"}
Let $n \ge 1$, let $\gamma$ be a path from $x_0$ to $x_1$, and let $\delta$ be a path from $x_1$ to $x_2$.

1. $\beta_\gamma$ is well defined, and it depends only on the path class of $\gamma$.
2. $\beta_\gamma$ is a homomorphism.
3. $\beta_{\gamma \cdot \delta} = \beta_\gamma \circ \beta_\delta$, and $\beta_c = \mathrm{id}$ for the constant path $c$.
4. $\beta_\gamma$ is an isomorphism, with the inverse $\beta_{\bar{\gamma}}$.
5. For $n = 1$, $\beta_\gamma [f] = [\gamma \cdot f \cdot \bar{\gamma}]$.

So $\gamma \cdot a = \beta_\gamma a$ is an action of $\pi_1(X, x_0)$ on $\pi_n(X, x_0)$, and for $n = 1$ it is the action by conjugation.
:::

::: proof
1. A homotopy $G$ from $f$ to $f'$ gives the homotopy $\gamma G_t$ from $\gamma f$ to $\gamma f'$. A homotopy $\Gamma$ rel the ends from $\gamma$ to $\gamma'$ gives the homotopy $\Gamma_u f$ from $\gamma f$ to $\gamma' f$, and its boundary stays at $\Gamma_u(0) = x_0$.
2. Let $F$ be $\Phi^{\gamma, f} + \Phi^{\gamma, g}$, the sum @eq:hhgp-sum in the variable $s$ for each $t$. The two parts agree on the line $s_1 = \frac12$, where both give $\gamma(1 - t)$, and $F(s, t) = \gamma(1 - t)$ on $\partial I^n$. Also $F_0 = f + g$ and $F_1 = \gamma f + \gamma g$. By @lem:hhgp-track, $[\gamma f + \gamma g] = [\gamma (f + g)]$.
3. Let $f$ be based at $x_2$. Let $F(s, t) = \Phi^{\delta, f}(s, 2t)$ for $t \le \frac12$ and $F(s, t) = \Phi^{\gamma, \delta f}(s, 2t - 1)$ for $t \ge \frac12$. Both give $\delta f$ at $t = \frac12$. On $\partial I^n$ the value is $\delta(1 - 2t)$ for $t \le \frac12$ and $\gamma(2 - 2t)$ for $t \ge \frac12$, and this is $(\gamma \cdot \delta)(1 - t)$. By @lem:hhgp-track, $[\gamma(\delta f)] = [(\gamma \cdot \delta) f]$. For $\beta_c$, apply @lem:hhgp-track to $F(s, t) = f(s)$.
4. By @prop:fgrp-path-laws, $\gamma \cdot \bar{\gamma} \simeq_p c$ and $\bar{\gamma} \cdot \gamma \simeq_p c$. By parts 1 and 3, $\beta_\gamma \beta_{\bar{\gamma}} = \mathrm{id}$ and $\beta_{\bar{\gamma}} \beta_\gamma = \mathrm{id}$.
5. For $n = 1$, @eq:hhgp-drag is $\gamma(4s)$ on $[0, \frac14]$, $f(2s - \frac12)$ on $[\frac14, \frac34]$ and $\bar{\gamma}(4s - 3)$ on $[\frac34, 1]$. The loop $\gamma \cdot (f \cdot \bar{\gamma})$ runs through the same three paths on $[0, \frac12]$, $[\frac12, \frac34]$ and $[\frac34, 1]$. So $\gamma f$ is this loop composed with an increasing map $\rho$ of $I$ that fixes $0$ and $1$, and the two are homotopic by @eq:hhgp-reparam.

By parts 3 and 4, a loop class acts by an automorphism, and $(\gamma \cdot \delta) \cdot a = \gamma \cdot (\delta \cdot a)$. For $n = 1$ part 5 gives $\gamma \cdot [f] = [\gamma] [f] [\gamma]^{-1}$.
:::

So for a path-connected space the group $\pi_n(X, x_0)$ does not depend on $x_0$ up to isomorphism, and we often write $\pi_n(X)$. The isomorphism depends on the path, unless $\pi_1$ acts as the identity.

## Homotopy invariance

A homotopy of maps moves the base point, and the change of base point corrects for it.

::: proposition prop:hhgp-homotopy-invariance (Homotopy invariance) {lean="none: math3-lean has no tie to this label yet"}
Let $n \ge 1$.

1. Let $H \colon X \times I \to Y$ be a homotopy from $\varphi$ to $\psi$, and let $\gamma(t) = H(x_0, t)$. Then $\varphi_* = \beta_\gamma \circ \psi_*$ as maps $\pi_n(X, x_0) \to \pi_n(Y, \varphi(x_0))$.
2. A homotopy equivalence $\varphi \colon X \to Y$ induces an isomorphism $\varphi_* \colon \pi_n(X, x_0) \to \pi_n(Y, \varphi(x_0))$ for each $x_0 \in X$, and a bijection $\pi_0(X) \to \pi_0(Y)$.
:::

::: proof
1. For $f \colon (I^n, \partial I^n) \to (X, x_0)$ let $F(s, t) = H(f(s), 1 - t)$. On $\partial I^n$ it is $H(x_0, 1 - t) = \gamma(1 - t)$, and $F_0 = \psi \circ f$, $F_1 = \varphi \circ f$. By @lem:hhgp-track, $[\varphi \circ f] = \beta_\gamma [\psi \circ f]$.
2. Let $\psi$ be a homotopy inverse. By part 1 applied to a homotopy from $\psi \varphi$ to $\mathrm{id}_X$, the map $\psi_* \varphi_* = (\psi \varphi)_*$ from $\pi_n(X, x_0)$ to $\pi_n(X, \psi \varphi(x_0))$ is $\beta_\gamma$ for a path $\gamma$, so it is an isomorphism. So $\psi_*$ from $\pi_n(Y, \varphi(x_0))$ is onto. In the same way $\varphi_* \psi_*$ from $\pi_n(Y, \varphi(x_0))$ is an isomorphism, so this $\psi_*$ is injective. So $\psi_*$ is an isomorphism, and then so is $\varphi_* = \psi_*^{-1} (\psi \varphi)_*$. For $\pi_0$, a homotopy from $\psi \varphi$ to $\mathrm{id}$ joins each $x$ to $\psi \varphi(x)$ by a path, so $\psi_* \varphi_* = \mathrm{id}$ on $\pi_0(X)$. In the same way $\varphi_* \psi_* = \mathrm{id}$ on $\pi_0(Y)$.
:::

A contractible space $X$ has $\pi_n(X, x_0) = 0$ for all $n$ and all $x_0$, since it is homotopy equivalent to a point.

::: definition def:hhgp-abelian-space (Abelian space) {lean="none: math3-lean has no tie to this label yet"}
A path-connected space $X$ is an **abelian space** if $\pi_1(X, x_0)$ acts as the identity on $\pi_n(X, x_0)$ for each $n \ge 1$.
:::

For $n = 1$ this asks that $\pi_1$ is abelian. By part 3 of @prop:hhgp-change-basepoint the condition holds at one point exactly if it holds at every point. A simply connected space is abelian. Section 1.4 shows that $\mathbb{R}P^2$ is not.

## Free and based classes

A free homotopy of based maps lets the base point run around a loop. The orbits of the action of $\pi_1$ record this. Let $[Z, X]$ be the set of free homotopy classes of maps $Z \to X$.

::: proposition prop:hhgp-free-classes (Free and based classes) {lean="none: the proof uses the homotopy extension property of CW pairs, which Mathlib does not have"}
Let $Z$ be a CW complex with a $0$-cell $z_0$ as base point, and let $X$ be a path-connected space with a point $x_0$.

1. For a based map $f$ and a loop $\gamma$ at $x_0$ there is a homotopy $F \colon Z \times I \to X$ with $F_0 = f$ and $F(z_0, t) = \gamma(1 - t)$. The rule $\gamma \cdot [f] = [F_1]$ is a well defined action of $\pi_1(X, x_0)$ on $[Z, X]_*$.
2. The map $[Z, X]_* \to [Z, X]$ that forgets the base point induces a bijection from the set of orbits onto $[Z, X]$.
3. For $Z = S^n$ this action is the action of @prop:hhgp-change-basepoint. So if $X$ is simply connected, then $[S^n, X] = \pi_n(X, x_0)$.
:::

::: proof
The proof uses the homotopy extension property of two CW pairs. The pair $(Z, z_0)$ is one, by @thm:cw-hep. For the other, $Z \times I$ is a CW complex with the product cells [@hatcher2002, Theorem A.6], and $Z \times \partial I \cup z_0 \times I$ is a subcomplex.

*A track lemma.* Let $L \colon Z \times I \to X$ be a homotopy between based maps $g_0$ and $g_1$, with the track $\tau(t) = L(z_0, t)$. Let $\Gamma \colon I \times I \to X$ be a homotopy rel the ends from $\tau$ to the constant loop, with $\Gamma(t, 0) = \tau(t)$ and $\Gamma(t, 1) = x_0$. We claim $g_0 \simeq g_1$ rel $z_0$. Give the pair $(Z \times I, Z \times \partial I \cup z_0 \times I)$ the map $L$ at time $0$ and the homotopy $(z, 0, u) \mapsto g_0(z)$, $(z, 1, u) \mapsto g_1(z)$, $(z_0, t, u) \mapsto \Gamma(t, u)$. These agree where they meet. By @thm:cw-hep they extend to $K \colon Z \times I \times I \to X$. Then $(z, t) \mapsto K(z, t, 1)$ is a homotopy from $g_0$ to $g_1$ with the track $\Gamma(t, 1) = x_0$.

1. The homotopy extension property of $(Z, z_0)$, applied to $f$ and the path $t \mapsto \gamma(1 - t)$, gives $F$. Let $F'$ be another choice for $f'$ and $\gamma'$, with $f \simeq f'$ rel $z_0$ by $G$ and $\gamma \simeq_p \gamma'$. Run $F$ backwards, then $G$, then $F'$. This is a homotopy from $F_1$ to $F'_1$ with the track $\gamma \cdot c \cdot \bar{\gamma}'$, which is homotopic rel the ends to the constant loop by @prop:fgrp-path-laws. By the track lemma, $[F_1] = [F'_1]$. The constant homotopy shows $c \cdot [f] = [f]$. If $F$ has the track $\delta(1 - t)$ and $F'$ starts at $F_1$ with the track $\gamma(1 - t)$, then $F$ followed by $F'$ has the track $(\gamma \cdot \delta)(1 - t)$. So $(\gamma \cdot \delta) \cdot [f] = \gamma \cdot (\delta \cdot [f])$.
2. The homotopy $F$ is a free homotopy from $f$ to $F_1$, so a whole orbit goes to one free class. The map is onto: for a map $g \colon Z \to X$ choose a path $\lambda$ from $g(z_0)$ to $x_0$, and extend $g$ and $\lambda$ to a homotopy by @thm:cw-hep. It ends at a based map that is freely homotopic to $g$. It is injective on orbits: let $H$ be a free homotopy between based maps $f_0$ and $f_1$, with the track $\tau$, a loop at $x_0$. Then $H$ is a homotopy as in part 1 for the loop $\bar{\tau}$, so $[f_1] = \bar{\tau} \cdot [f_0]$.
3. Give $S^n$ the cells $s_0$ and $e^n$. A homotopy $F$ of part 1, composed with $\varphi_n \times \mathrm{id}$, satisfies @lem:hhgp-track, so $\gamma \cdot [f] = \beta_\gamma [f]$. If $\pi_1(X, x_0) = 1$, each orbit is one point, and part 2 gives $[S^n, X] = [S^n, X]_* = \pi_n(X, x_0)$.
:::

For example, $[S^2, S^2] = \pi_2(S^2)$, since $S^2$ is simply connected. The free classes of maps $S^n \to X$ are the conjugacy classes of $\pi_1(X)$ for $n = 1$, and the orbits of $\pi_1$ on $\pi_n$ in general.

::: check chk:hhgp-basepoint
1. Let $\gamma$ be the constant path at $x_0$. Use @lem:hhgp-track to show $[\gamma f] = [f]$.
2. Let $X$ be path-connected with $\pi_1(X) \cong \mathbb{Z}$, and suppose that the generator acts on $\pi_2(X) \cong \mathbb{Z}$ by $-1$. Which subsets of $\pi_2(X)$ are the orbits, and how many free classes of maps $S^2 \to X$ are there?
3. Why does part 2 of @prop:hhgp-homotopy-invariance not need the homotopy inverse to send $\varphi(x_0)$ to $x_0$?
:::
