---
title: Closed orbits on many levels
---

A capacity bounds the maxima of functions without fast orbits. We now turn this around. If a family of levels of a function lies in a set of finite capacity, then many of these levels carry closed orbits. This proves Weinstein's conjecture for hypersurfaces of contact type in $\mathbb{R}^{2n}$, as Chapter 8 promised.

## A dense set of levels

A *closed orbit* of a field $X$ is a solution $x$ of $x' = X(x)$ that is not constant and has $x(T) = x(0)$ for some $T > 0$. On a regular level of $F$ the orbits of $X_F$ are the characteristics (@prop:hflw-characteristics). So a closed orbit of $X_F$ on the level traces a closed characteristic.

::: theorem thm:hofr-dense-orbits (Closed orbits on a dense set of levels) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Let $(M, \omega)$ be a symplectic manifold, let $F \colon M \to \mathbb{R}$ be smooth, and let $e > 0$. Suppose that $F^{-1}([-e, e])$ is compact and contains no critical point of $F$, that $F^{-1}(0)$ is not empty, and that $c_{HZ}(F^{-1}((-e, e))) < \infty$. Then the numbers $t \in (-e, e)$ for which $F^{-1}(t)$ carries a closed orbit of $X_F$ form a dense subset of $(-e, e)$.
:::

::: proof
Let $U = F^{-1}((-e, e))$.

*Every level is nonempty.* On $U$ the map $F$ has no critical point, so $F(U)$ is open by the inverse function theorem. For $[a, b] \subset (-e, e)$ the set $F(U) \cap [a, b] = F(F^{-1}([a, b]))$ is compact, because $F^{-1}([a, b])$ is a closed subset of a compact set. So $F(U)$ is also closed in $(-e, e)$. It contains $0$, and $(-e, e)$ is connected. Hence $F(U) = (-e, e)$.

*A function on a band of levels.* Let $-e < \alpha < \beta < e$, and suppose that no level $F^{-1}(t)$ with $\alpha < t < \beta$ carries a closed orbit. Choose $m > c_{HZ}(U)$. By @lem:pou-step there is a smooth function $f \colon \mathbb{R} \to [0, m]$ whose support is a compact subset of $(\alpha, \beta)$, with $f = m$ on an open interval. Put $H = f \circ F$.

The support of $H$ lies in $F^{-1}(\operatorname{supp} f)$, a closed subset of $F^{-1}([-e, e])$. So it is compact, and it lies in $U$. We have $0 \le H \le m$. Since every level in $(-e, e)$ is nonempty, $H = m$ on a nonempty open set, and $H = 0$ on the nonempty open set $F^{-1}((-e, \alpha))$.

*Orbits of $H$.* We have $dH = f'(F)\,dF$, so $X_H = f'(F)X_F$. Also $dF(X_F) = \omega(X_F, X_F) = 0$, so $F$ is constant on each solution of $x' = X_H(x)$. Let $x$ be such a solution that is not constant, with $F(x(t)) = t_1$. Then $x' = f'(t_1)X_F(x)$ with $f'(t_1) \ne 0$. So $t_1$ lies in $(\alpha, \beta)$, and $y(s) = x(s/f'(t_1))$ solves $y' = X_F(y)$. If $x(T) = x(0)$ with $T > 0$, then $y(|f'(t_1)|T) = y(0)$. So the level of $t_1$ carries a closed orbit, which we excluded. Hence $H$ has no closed orbit at all, and $H$ is admissible for $U$. This gives $m = m(H) \le c_{HZ}(U)$, a contradiction.

So every interval $(\alpha, \beta) \subseteq (-e, e)$ contains a level with a closed orbit.
:::

The levels need not be connected, and they need not bound a domain. The orbit on the level of $t_1$ has the period $|f'(t_1)|T$, and the proof gives no bound for it, because the slope of $f$ is not controlled. @fig:hofr-levels shows the function $f$ and the band of levels on which it lives.

::: figure fig:hofr-levels {fig=g16-hofr-levels width=0.95}
(a) The function $f$ of the proof, with the support in $(\alpha, \beta)$ and the plateau $m$. The dashed line is the level $m$. (b) The levels $F = t$ near the ellipse $S = \{ F = 0 \}$ for $F = \frac14q^2 + p^2 - 1$. The gray band is the support of $H = f \circ F$, and the four curves are levels with $t = -.4, -.2, .2, .4$.
:::

## Levels in a phase space

In $\mathbb{R}^{2n}$ every bounded set has a finite capacity, since it lies in a ball $B^{2n}(R)$ and $c_{HZ}(B^{2n}(R)) = \pi R^2$. So we need only a compact family of levels near a compact level.

::: lemma lem:hofr-tube (A tube of levels) {lean="none: Mathlib has no flows of vector fields on manifolds"}
Let $H \colon \mathbb{R}^{2n} \to \mathbb{R}$ be smooth, and let $S = H^{-1}(c)$ be compact, nonempty and without critical points. Then there are $e > 0$ and an open set $N \supseteq S$ with compact closure and an injective local diffeomorphism $\Psi \colon S \times (-e, e) \to \mathbb{R}^{2n}$ onto $N$ with $\Psi(x, 0) = x$ and $H(\Psi(x, t)) = c + t$.
:::

::: proof
The set $O$ of points where $dH \ne 0$ is open and contains $S$. Choose compact sets $C \subset C' \subset O$ such that $S$ lies in the interior of $C$ and $C$ lies in the interior of $C'$. By @prop:pou-cutoff there is a smooth function $\chi$ with support in $C'$ and $\chi = 1$ on $C$. The field $Y = \chi\nabla H/|\nabla H|^2$, continued by $0$, is smooth with compact support. So its flow $\psi_t$ is defined for all $t$. Let $b$ bound $|Y|$, and let $d > 0$ be the distance from $S$ to the complement of the interior of $C$. Then $|\psi_t(x) - x| \le b|t|$. Put $e = d/(2b)$. For $x \in S$ and $|t| < e$ the curve $\psi_s(x)$, $0 \le s \le t$, stays in $C$, where $dH(Y) = 1$. So $H(\psi_t(x)) = c + t$.

Let $\Psi(x, t) = \psi_t(x)$. It is injective: $H$ determines $t$, and $\psi_t$ is injective. The map $\psi_t$ takes $S$ into the level of $c + t$, so $d\psi_t$ maps $T_xS$ into the tangent space of this level. The vector $Y$ is not tangent to it, because $dH(Y) = 1$. So the derivative of $\Psi$ is injective, and $\Psi$ is a local diffeomorphism. Its image $N$ is open. For $|t| \le e$ we have $|\psi_t(x) - x| \le d/2$, so the closure of $N$ lies in the compact set $\Psi(S \times [-e, e]) \subseteq C$.
:::

::: corollary cor:hofr-levels-rn (Levels near a compact level) {lean="none: Mathlib has no flows of Hamiltonian fields on manifolds"}
Let $H \colon \mathbb{R}^{2n} \to \mathbb{R}$ be smooth, and let $H^{-1}(c)$ be compact, nonempty and without critical points. Then there is $e > 0$ such that the levels $H^{-1}(t)$ for a dense set of $t \in (c - e, c + e)$ carry closed orbits of $X_H$.
:::

::: proof
Take $e$ and $N$ from @lem:hofr-tube, and apply @thm:hofr-dense-orbits on the symplectic manifold $(N, \omega_0)$ to $F = H - c$ and a number $e' < e$. The set $F^{-1}([-e', e']) = \Psi(S \times [-e', e'])$ is compact and has no critical point. The set $F^{-1}((-e', e'))$ lies in a ball $B^{2n}(R)$, so its capacity in $N$ is at most $\pi R^2$ by @prop:hofr-hz-monotone. The field of $F$ on $N$ is $X_H$. So a dense set of $t \in (c - e', c + e')$ has closed orbits of $X_H$ on $H^{-1}(t)$.
:::

This is the statement that Chapter 3 announced. The theorem of Ginzburg and Gürel, quoted there, shows that we cannot say "all levels": they found a proper function of class $C^2$ on $\mathbb{R}^4$ with a regular level that carries no closed orbit [@ginzburggurel2003]. In 1990 Struwe proved more than density. For a smooth function with a compact regular level, almost every nearby level carries a closed orbit, in the sense of Lebesgue measure [@struwe1990].

## Hypersurfaces of contact type

For a hypersurface of contact type all levels near it look the same, and so one closed orbit nearby gives one on the hypersurface.

::: theorem thm:hofr-weinstein-rn (Viterbo) {lean="none: Mathlib has no symplectic manifolds"}
Let $S \subset \mathbb{R}^{2n}$ be a compact nonempty hypersurface of contact type. Then $S$ has a closed characteristic.
:::

::: proof
Let $Z$ be a Liouville vector field near $S$ that is transversal to $S$, and let $\alpha$ be the restriction of $i_Z\omega_0$ to $S$. By @prop:cntc-contact-type there are $\varepsilon > 0$ and a diffeomorphism $\Psi$ from $(-\varepsilon, \varepsilon) \times S$ onto an open set $N \supseteq S$ with $\Psi(0, x) = x$ and $\Psi^*\omega_0 = d(e^s\alpha)$.

*The field of $s$.* On $(-\varepsilon, \varepsilon) \times S$ let $\Omega = d(e^s\alpha) = e^s(ds \wedge \alpha + d\alpha)$, and let $R$ be the Reeb field of $\alpha$, with $\alpha(R) = 1$ and $i_Rd\alpha = 0$. We regard $R$ as a field on the product that has no component in the direction of $s$. Then
$$ i_{e^{-s}R}\Omega = ds(R)\,\alpha - \alpha(R)\,ds + i_Rd\alpha = -ds . $$ {#eq:hofr-reeb-level}
So the field of the function $s$ for $\Omega$ is $-e^{-s}R$. On each level $\{ t \} \times S$ its orbits are the Reeb orbits of $\alpha$, run backward with the constant speed $e^{-t}$. In particular the closed orbits on $\{ t \} \times S$ are the same curves for all $t$.

*Capacity.* Let $0 < e < \varepsilon$, and let $F = s \circ \Psi^{-1}$ on $N$. The set $F^{-1}([-e, e]) = \Psi([-e, e] \times S)$ is compact, $dF \ne 0$ on it, and $F^{-1}(0) = S$. The set $F^{-1}((-e, e))$ is bounded, so its capacity in $(N, \omega_0)$ is finite by @prop:hofr-hz-monotone. By @thm:hofr-dense-orbits some level $F^{-1}(t)$ carries a closed orbit of $X_F$.

*Back to $S$.* The map $\Psi$ takes $\Omega$ to $\omega_0$ and $s$ to $F$, so it takes the orbits of $-e^{-s}R$ to the orbits of $X_F$. So $\alpha$ has a closed Reeb orbit on $S$, and by part 2 of @prop:cntc-contact-type its curve is a closed characteristic of $S$.
:::

The Liouville flow explains the last step without formulas. Its time-$s$ map multiplies $\omega_0$ by $e^s$, so it maps the kernel lines of $\omega_0$ on one level to those on another, and closed characteristics to closed characteristics. Chapter 8 lists what is known on Weinstein's conjecture in general (@sec:cntc-weinstein).

::: check chk:hofr-orbits
1. Let $F = \pi|z|^2 - 1$ on $\mathbb{R}^{2n}$. Which levels carry closed orbits, and what are their periods?
2. Where does the proof of @thm:hofr-dense-orbits use that $F^{-1}(0)$ is not empty?
3. Show that a convex compact hypersurface $S \subset \mathbb{R}^{2n}$ around $0$, whose tangent planes miss $0$, is of contact type with $Z(z) = \frac12z$.
:::
