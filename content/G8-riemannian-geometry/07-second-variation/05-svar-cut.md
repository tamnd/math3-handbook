---
title: The cut locus
---

In this section $M$ is complete and connected, and $p \in M$. For a unit vector $\xi \in T_pM$ let $\gamma_\xi(t) = \exp_p(t\xi)$, and let $S_p$ be the unit sphere of $T_pM$. We ask how far $\gamma_\xi$ is a shortest curve among all curves, not only among near ones.

## Cut points

If $\gamma_\xi$ is shortest from $p$ to $\gamma_\xi(t)$, then it is shortest up to each earlier point. By @thm:rgeo-locally-shortest it is shortest for small $t$.

::: definition def:svar-cut-point (Cut point and cut locus)
The *cut distance* in the direction $\xi$ is
$$ c(\xi) = \sup \{t > 0 : d(p, \gamma_\xi(t)) = t\} \in (0, \infty] . $$ {#eq:svar-cut-distance}
If $c(\xi) < \infty$, the point $\gamma_\xi(c(\xi))$ is the **cut point along a geodesic** $\gamma_\xi$. The **cut locus** $\operatorname{Cut}(p)$ of $p$ is the set of all its cut points.
:::

By continuity $d(p, \gamma_\xi(c(\xi))) = c(\xi)$. So the geodesic is still shortest up to its cut point, and not after it.

::: theorem thm:svar-cut-characterization (Cut points)
Let $\xi \in S_p$, $\gamma = \gamma_\xi$ and $0 < t_0 < \infty$.

1. If $t_0 = c(\xi)$, then $\gamma(t_0)$ is conjugate to $p$ along $\gamma$, or there is a second shortest geodesic from $p$ to $\gamma(t_0)$, different from $\gamma$. Both can hold.
2. If $\gamma(t_0)$ is conjugate to $p$ along $\gamma$, or if there is a geodesic from $p$ to $\gamma(t_0)$ of length $t_0$ different from $\gamma$, then $c(\xi) \le t_0$.
:::

::: proof
1. Let $t_k \to t_0$ with $t_k > t_0$, and let $r_k = d(p, \gamma(t_k)) < t_k$. By @thm:hori-hopf-rinow there are $\xi_k \in S_p$ with $\exp_p(r_k \xi_k) = \gamma(t_k)$. Pass to a subsequence with $\xi_k \to \zeta$. Since $r_k \to d(p, \gamma(t_0)) = t_0$, we get $\exp_p(t_0 \zeta) = \gamma(t_0)$. If $\zeta \ne \xi$, then $\gamma_\zeta$ is a second shortest geodesic. If $\zeta = \xi$, then
$$ \exp_p(r_k \xi_k) = \exp_p(t_k \xi) , \qquad r_k \xi_k \ne t_k \xi , $$ {#eq:svar-not-injective}
because the lengths differ, and both vectors go to $t_0 \xi$. So $\exp_p$ is not injective near $t_0 \xi$. By @thm:bder-inverse-function its derivative there is not invertible, and $\gamma(t_0)$ is conjugate to $p$ by @thm:jac-conjugate-critical.

2. If $\gamma(t_0)$ is conjugate, then by @thm:svar-jacobi $\gamma$ is not shortest up to any $t > t_0$. Now let $\sigma \ne \gamma$ be a geodesic of length $t_0$ from $p$ to $\gamma(t_0)$. For $t > t_0$ go along $\sigma$ and then along $\gamma$ to $\gamma(t)$. This curve has the length $t$ and a corner at $\gamma(t_0)$, since two geodesics with a common velocity are equal. By @cor:rgeo-shortest-is-geodesic it is not shortest. So $d(p, \gamma(t)) < t$.
:::

So $c(\xi)$ is the first time at which one of the two events happens. It is at most the distance to the first conjugate point. If $K \le 0$, only the second event can happen (@prop:jac-nonpositive). The relation is symmetric: if $q$ is a cut point of $p$, then $p$ is one of $q$ (@exr:svar-cut-symmetric).

::: example ex:svar-cut-examples (Four cut loci)
*The sphere $S^n$.* All geodesics from $p$ are shortest up to $-p$ and not further, so $c = \pi$ and $\operatorname{Cut}(p) = \{-p\}$. Both events happen there.

*The square torus $\mathbb{R}^2/\mathbb{Z}^2$.* The distance from $0$ is $d(0, [x]) = \min_{m \in \mathbb{Z}^2} |x - m|$. So $\gamma_\xi$ is shortest as long as $t\xi$ is not nearer to another lattice point, which means $t \max(|\xi_1|, |\xi_2|) \le \frac12$. The cut locus is the image of the boundary of the square $[-\frac12, \frac12]^2$, which consists of two circles with one common point (@fig:svar-cut-torus). A point of one circle is the end of two shortest geodesics. The common point $(\frac12, \frac12)$ is the end of four. There are no conjugate points.

*Complex projective space.* In $\mathbb{C}P^n$ the geodesics of @eq:rgeo-cpn have $d([z], \gamma(t)) = \arccos|\cos t|$, which is $t$ exactly for $t \le \frac{\pi}{2}$ (@ex:rgeo-cpn). So $c = \frac{\pi}{2}$ in each direction. The cut locus is the set of all $[w]$ with $\langle z, w \rangle_{\mathbb{C}} = 0$, which is a $\mathbb{C}P^{n-1}$. To each of its points $[w]$ lead the shortest geodesics with the directions $e^{is} w$, a circle of them. Each point is also conjugate (@ex:jac-cpn).

*The paraboloid of @sec:svar-sharp.* The cut locus of its lowest point is empty, since the meridians are shortest for all times.
:::

::: figure fig:svar-cut-torus {fig=g8-svar-cut-torus width=0.95}
(a) The square cell of the torus around $p = 0$. The cut locus is the boundary of the cell, where opposite sides are glued. To the point $a$ lead two shortest geodesics, to the corner $q$ lead four. (b) The cut distance as a function of the direction. It is $\frac12$ along the axes and $\frac{1}{\sqrt2} = 0.707$ along the diagonals.
:::

## The manifold as a ball with the cut locus attached

::: lemma lem:svar-cut-continuous (The cut distance is continuous)
The function $c \colon S_p \to (0, \infty]$ is continuous.
:::

::: proof
Let $\xi_k \to \xi$. It is enough to look at subsequences for which $c(\xi_k)$ has a limit $T \in [0, \infty]$. By @thm:rgeo-locally-shortest $T \ge \operatorname{inj}(p) > 0$.

*$T \le c(\xi)$.* For each finite $t < T$ we have $d(p, \exp_p(t\xi_k)) = t$ for large $k$. In the limit $d(p, \exp_p(t\xi)) = t$. So $c(\xi) \ge t$.

*$T \ge c(\xi)$.* Suppose that $T < c(\xi)$, and let $t_k = c(\xi_k) \to T$. By @thm:svar-cut-characterization we may pass to a subsequence with one of two properties. Either all derivatives of $\exp_p$ at $t_k \xi_k$ are not invertible. Then the one at $T\xi$ is not invertible, and $c(\xi) \le T$ by the theorem. Or there are $\zeta_k \ne \xi_k$ in $S_p$ with $\exp_p(t_k \zeta_k) = \exp_p(t_k \xi_k)$. We may assume that $\zeta_k \to \zeta$. If $\zeta \ne \xi$, then $\gamma_\zeta$ and $\gamma_\xi$ meet after the length $T$, and $c(\xi) \le T$. If $\zeta = \xi$, then $\exp_p$ is not injective near $T\xi$, so its derivative there is not invertible, and again $c(\xi) \le T$. Each case is a contradiction.
:::

::: theorem thm:svar-cut-domain (The cut domain)
Let $M$ be complete and connected, $p \in M$ and
$$ \Omega_p = \{t\xi : \xi \in S_p, \; 0 \le t < c(\xi)\} \subseteq T_pM . $$ {#eq:svar-cut-domain}

1. $\Omega_p$ is open and star-shaped around $0$, and $\exp_p$ is a diffeomorphism from $\Omega_p$ onto $M \setminus \operatorname{Cut}(p)$. So $M \setminus \operatorname{Cut}(p)$ is diffeomorphic to $\mathbb{R}^n$.
2. $\operatorname{Cut}(p)$ is closed and has measure $0$.
3. $M$ is compact if and only if $c(\xi) < \infty$ for all $\xi$. Then the closure $\bar\Omega_p$ is homeomorphic to a closed ball. The map $\exp_p$ sends $\bar\Omega_p$ onto $M$ and its boundary onto $\operatorname{Cut}(p)$.
:::

::: proof
1. By @lem:svar-cut-continuous $\Omega_p$ is open. By definition it is star-shaped.

*Onto.* Let $q \in M$ and $r = d(p, q)$. By @thm:hori-hopf-rinow $q = \exp_p(r\xi)$ for some $\xi \in S_p$, and $r \le c(\xi)$. If $r < c(\xi)$, then $q \in \exp_p(\Omega_p)$. If $r = c(\xi)$, then $q \in \operatorname{Cut}(p)$.

*Injective, and disjoint from the cut locus.* Let $t\xi \in \Omega_p$ and let $\exp_p(t\xi) = \exp_p(s\zeta)$ with $s \le c(\zeta)$. Both geodesics are shortest, so $s = t$. If $t > 0$ and $\zeta \ne \xi$, then $c(\xi) \le t$ by part 2 of @thm:svar-cut-characterization, which is false. So $s\zeta = t\xi$. In particular $s < c(\zeta)$, and the point is not in $\operatorname{Cut}(p)$.

*Local diffeomorphism.* For $0 < t < c(\xi)$ the point $\gamma_\xi(t)$ is not conjugate to $p$, by the same theorem. So $d\exp_p$ is invertible on $\Omega_p$. The last claim is @lem:rgeo-star-shaped.

2. The complement of $\operatorname{Cut}(p)$ is open by 1. In polar coordinates of $T_pM$ the set $\{c(\xi)\xi : c(\xi) < \infty\}$ is the graph of a continuous function on an open subset of $S_p$, so it has measure $0$. The smooth map $\exp_p$ between spaces of the same dimension maps it to a set of measure $0$.

3. If $M$ is compact, then $c \le \operatorname{diam} M$. Conversely let $c$ be finite. It is continuous on the compact $S_p$, so it has a maximum $\rho$. By 1 the compact ball of radius $\rho$ is mapped onto $M$. The map $t\xi \mapsto \frac{t}{c(\xi)} \xi$ is a homeomorphism from $\bar\Omega_p = \{t\xi : t \le c(\xi)\}$ to the closed unit ball. The rest is 1 and the definition of $\operatorname{Cut}(p)$.
:::

So a compact manifold is a closed ball with some points of its boundary sphere glued together. The whole topology of $M$ is in this gluing. For the torus the ball is the square, and its boundary is glued to two circles. Since $\operatorname{Cut}(p)$ has measure $0$, an integral over $M$ is an integral over $\Omega_p$ with the density of @prop:jac-volume-density. The theorem also gives the injectivity radius:
$$ \operatorname{inj}(p) = \min_{\xi \in S_p} c(\xi) = d(p, \operatorname{Cut}(p)) \qquad \text{if } \operatorname{Cut}(p) \ne \emptyset . $$ {#eq:svar-inj}
On a ball $B_\rho(0) \subseteq \Omega_p$ the map $\exp_p$ is a diffeomorphism onto its image. Conversely, if it is one on $B_\rho(0)$, then $c \ge \rho$ by @thm:rgeo-locally-shortest.

## The nearest cut point

::: lemma lem:svar-klingenberg (Klingenberg)
Let $q \in \operatorname{Cut}(p)$ with $d(p, q) = d(p, \operatorname{Cut}(p)) = \ell$, and suppose that $q$ is not conjugate to $p$ along any shortest geodesic from $p$ to $q$. Then there are exactly two shortest geodesics $\gamma_1, \gamma_2 \colon [0, \ell] \to M$ of unit speed from $p$ to $q$, and $\gamma_1'(\ell) = -\gamma_2'(\ell)$.
:::

::: proof
*Plan: if two shortest geodesics do not meet head on, we can move $q$ so that both get shorter. Then there are two geodesics to a point that is too near.*

By @thm:svar-cut-characterization there are at least two. Let $\gamma_i = \gamma_{\xi_i}$ be two different ones, and suppose that $\gamma_1'(\ell) \ne -\gamma_2'(\ell)$. Let $u = -\gamma_1'(\ell) - \gamma_2'(\ell) \in T_qM$. Then
$$ \langle u, \gamma_i'(\ell) \rangle = -1 - \langle \gamma_1'(\ell), \gamma_2'(\ell) \rangle < 0 \qquad (i = 1, 2) . $$ {#eq:svar-head-on}
Since $q$ is not conjugate along $\gamma_i$, the map $\exp_p$ is a diffeomorphism from a neighbourhood $U_i$ of $\ell\xi_i$ onto a neighbourhood of $q$. Take $U_1$ and $U_2$ disjoint. For small $s \ge 0$ let $q(s) = \exp_q(su)$, and let $\sigma_i(s) \in U_i$ be the vector with $\exp_p \sigma_i(s) = q(s)$. By the lemma of Gauss
$$ \frac{d}{ds} |\sigma_i(s)| \Big|_{s=0} = \langle \sigma_i'(0), \xi_i \rangle = \langle u, \gamma_i'(\ell) \rangle < 0 . $$ {#eq:svar-shorter-lifts}
So for small $s > 0$ both vectors $\sigma_1(s) \ne \sigma_2(s)$ are shorter than $\ell$ and have the same image. But $\exp_p$ is injective on $B_\ell(0) \subseteq \Omega_p$. This is a contradiction. So any two shortest geodesics from $p$ to $q$ have opposite velocities at $q$, and there are only two.
:::

Go from $p$ to $q$ along $\gamma_1$ and back along $\gamma_2$. This is a geodesic loop of length $2\ell$ without a corner at $q$. At $p$ it can have a corner. There is none if $\ell = \operatorname{inj}(M)$. In this case $p \in \operatorname{Cut}(q)$ has the distance $\ell = \operatorname{inj}(M) \le \operatorname{inj}(q)$ from $q$, so it is a nearest cut point of $q$, and the lemma applies with $p$ and $q$ exchanged. Hence a compact manifold has $\operatorname{inj}(M)$ equal to the length of a shortest geodesic between two conjugate points, or to half the length of a closed geodesic. Chapter 9 uses this.

::: check chk:svar-cut
1. What are $c(\xi)$ and $\operatorname{Cut}(p)$ in $\mathbb{R}^n$ and in $\mathbb{H}^n$?
2. On the torus $\mathbb{R}^2/\mathbb{Z}^2$ let $q = (\frac12, 0)$. Which two geodesics does @lem:svar-klingenberg give, and which loop do they form?
3. Why does the lemma of Klingenberg not apply to $S^n$ and to $\mathbb{C}P^n$?
:::
