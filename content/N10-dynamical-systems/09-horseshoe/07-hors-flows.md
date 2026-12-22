---
title: Horseshoes in flows
---

The horseshoe is a map, but its source was a differential equation. This section puts horseshoes back into flows, by suspension and by Poincaré maps, and states two theorems that find them near special orbits of flows in $\mathbb{R}^3$.

## Suspension

Section 1.7 built the suspension of a homeomorphism $f$ of $X$: the flow that moves points of $X \times [0, 1]$ upward at unit speed and glues $(x, 1)$ to $(f(x), 0)$. Its return map to $X \times \{ 0 \}$ is $f$, with the return time $1$. So a closed orbit of the suspension of period $n$ is the same thing as an orbit of $f$ of prime period $n$.

For the horseshoe on $\Lambda$, the points of prime period $n$ are counted from the $2^n$ points with $f^n(p) = p$ by removing those of smaller periods, as for the doubling map in Section 1.3. Dividing by $n$ gives the number of closed orbits of the suspension:

| period $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|
| points with $f^n(p) = p$ | $2$ | $4$ | $8$ | $16$ | $32$ | $64$ |
| points of prime period $n$ | $2$ | $2$ | $6$ | $12$ | $30$ | $54$ |
| closed orbits of period $n$ | $2$ | $1$ | $2$ | $3$ | $6$ | $9$ |

The horseshoe extends to a diffeomorphism of the plane that keeps the orientation. Its suspension is then a flow on an open solid torus, which sits in $\mathbb{R}^3$, so the horseshoe lives in a flow in three dimensions.

## Why three dimensions

Take an autonomous flow in the plane with finitely many equilibria. A bounded orbit of the flow has a limit set that is an equilibrium, a periodic orbit, or a union of equilibria and orbits that join them (@cor:pbt-general). No such flow has an invariant Cantor set on which it acts like a shift. A periodic force breaks this. The equation $x'' = g(x, x', t)$ with $g$ of period $T$ in $t$ is an autonomous system in three variables $(x, x', t)$, with $t$ taken modulo $T$. Its Poincaré map at the times $0, T, 2T, \ldots$ is a diffeomorphism of the plane, where Section 9.6 found horseshoes. For the Duffing equation they appear as soon as the forcing beats the damping in @eq:stm-duffing-threshold.

An autonomous flow in $\mathbb{R}^3$ needs no force. A section transverse to the flow carries a Poincaré map of a surface, and a transverse homoclinic point of this map gives a horseshoe by @thm:hors-smale-birkhoff. Two results find such points near orbits that return to an equilibrium.

## Shilnikov's theorem

::: proposition prop:hors-shilnikov (Shilnikov's theorem)
Let $p$ be an equilibrium of a $C^2$ flow in $\mathbb{R}^3$ whose linear part has the eigenvalues $\lambda > 0$ and $-\rho \pm i \omega$ with $\omega \ne 0$ and
$$ 0 < \rho < \lambda , $$ {#eq:hors-shilnikov}
and suppose that an orbit $\Gamma$ tends to $p$ as $t \to \infty$ and as $t \to -\infty$. Then every neighbourhood of $\Gamma \cup \{ p \}$ contains infinitely many horseshoes of Poincaré maps on sections across $\Gamma$, and so infinitely many periodic orbits.
:::

This is stated without proof; see [@guckenheimer1983]. The picture behind it is this. An orbit that leaves near $p$ along $\Gamma$ comes back spiralling in to $p$ in the plane of the complex eigenvalues. It leaves again along the direction of $\lambda$ after a time that depends on how close to $W^s(p)$ it came. A thin strip of a section across the incoming spiral therefore returns as a spiral that winds round many times. Condition @eq:hors-shilnikov says that the stretching by $\lambda$ beats the contraction by $\rho$, so each turn of the spiral crosses the strip again as a horseshoe.

## The Lorenz system

For the Lorenz system @eq:dep-lorenz with $\sigma = 10$ and $\beta = \frac83$, the origin is a saddle with a two-dimensional stable manifold for $\rho > 1$. The two branches of its unstable manifold go round the two other equilibria. At $\rho \approx 13.926$ both branches return to the origin, as a pair of homoclinic orbits. For $\rho$ a little larger the orbits that were homoclinic break open, and the flow has an invariant set near them on which a Poincaré map is conjugate to a shift [@guckenheimer1983]. This set is not attracting: orbits that start near it wander irregularly for a while and then settle on one of the two other equilibria.

As $\rho$ grows, this set changes, and near $\rho \approx 24.06$ it becomes an attractor, the Lorenz attractor of @sec:dep-sensitive in N4 [@guckenheimer1983]. Chapter 10 describes the Lorenz attractor through its map of successive maxima, and it states the computer-aided proof that the attractor exists for $\rho = 28$.

::: check chk:hors-flows
1. Find the number of points of prime period $7$ and $8$ of the horseshoe, and the number of closed orbits of the suspension with these periods.
2. Which periodic orbits of the horseshoe give the two closed orbits of period $3$ of the suspension? Give their codes.
3. An equilibrium in $\mathbb{R}^3$ has the eigenvalues $1$ and $-2 \pm i$. Does @prop:hors-shilnikov apply to a homoclinic orbit of it? What about the eigenvalues $2$ and $-1 \pm i$?
:::
