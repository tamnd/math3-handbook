---
title: Rational rotation numbers
---

A rotation by $p/q$ has only periodic orbits, all of the prime period $q$. A circle homeomorphism with the rotation number $p/q$ has at least one periodic orbit, and all of its periodic orbits have the prime period $q$. They sit on the circle in the order of an orbit of the rotation, and every other orbit tends to one of them.

## Periodic points

We write rational numbers in lowest terms, $p/q$ with $q \ge 1$. The two inequalities in the next lemma are the tools of this section.

::: lemma lem:rotn-compare (Comparing with a rational number)
Let $F$ be a lift of a circle homeomorphism, and let $p$ and $q \ge 1$ be integers.

1. If $F^q(x) \ge x + p$ for some $x$, then $\rho(F) \ge p/q$. If $F^q(x) > x + p$ for all $x$, then $\rho(F) > p/q$.
2. If $F^q(x) \le x + p$ for some $x$, then $\rho(F) \le p/q$. If $F^q(x) < x + p$ for all $x$, then $\rho(F) < p/q$.
:::

::: proof
Let $F^q(x) \ge x + p$. Since $F^q$ increases and commutes with the integer translations, $F^{2q}(x) \ge F^q(x + p) = F^q(x) + p \ge x + 2p$, and by induction $F^{jq}(x) \ge x + jp$. Then $\rho(F) = \lim_j (F^{jq}(x) - x)/(jq) \ge p/q$. If $F^q(x) - x - p > 0$ for all $x$, this continuous function with the period $1$ has a positive minimum $\delta$. The same induction gives $F^{jq}(x) \ge x + j(p + \delta)$, and $\rho(F) \ge (p + \delta)/q$. Part 2 is the same with the inequalities reversed.
:::

::: theorem thm:rotn-rational (Rational rotation numbers)
Let $f$ be a circle homeomorphism and $p/q$ a fraction in lowest terms.

1. If $\rho(f) = p/q$ modulo $1$, then $f$ has a periodic point of prime period $q$, and for the lift $F$ with $\rho(F) = p/q$ the point $x$ is periodic exactly when $F^q(x) = x + p$. Conversely, if $f$ has a periodic point of prime period $q$, then $\rho(f) = k/q$ modulo $1$ for some integer $k$ coprime to $q$.
2. If $\rho(f) = p/q$, every periodic point of $f$ has the prime period $q$.
3. If $\rho(f)$ is irrational, $f$ has no periodic points.
:::

::: proof
Let $F$ be a lift with $\rho(F) = p/q$, and let $G = F^q - p$. It is the lift of $f^q$ with $\rho(G) = q\rho(F) - p = 0$, by @thm:rotn-rotation-number.

The map $G$ has a fixed point. Otherwise $G(x) - x$ has a constant sign, and by @lem:rotn-compare with $q = 1$ and $p = 0$, either $\rho(G) > 0$ or $\rho(G) < 0$. A fixed point of $G$ is a point with $F^q(x) = x + p$, and its image in the circle has $f^q(\pi(x)) = \pi(x)$. So $f$ has a periodic point.

Now let $\pi(x)$ be any periodic point of $f$, with $f^n(\pi(x)) = \pi(x)$ for an $n \ge 1$. Then $F^n(x) = x + k$ for an integer $k$, so $F^{jn}(x) = x + jk$, and $\rho(F) = k/n$. So $k/n = p/q$, and $n = dq$ and $k = dp$ for an integer $d \ge 1$. Then $G^d(x) = F^{dq}(x) - dp = x$. If $G(x) > x$, then $G^2(x) > G(x)$, since $G$ increases, and in the end $G^d(x) > x$. This is false, and so is $G(x) < x$. So $G(x) = x$, that is $F^q(x) = x + p$, and the prime period $r$ of $\pi(x)$ divides $q$. In the same way, $F^r(x) = x + s$ gives $\rho(F) = s/r$, and $r = q$ since $p/q$ is in lowest terms. This proves 2 and the rest of 1.

If $f$ has a periodic point of prime period $q$, the argument above gives $\rho(F) = k/q$ for some integer $k$, and $\rho(f)$ is rational. This proves 3 and the converse in 1, where the numerator is coprime to $q$: if $k/q = p'/q'$ with $q' < q$, the periodic points would have the prime period $q'$ by part 2.
:::

The first part is in Mathlib as `CircleDeg1Lift.translationNumber_eq_rat_iff`: for a continuous lift, the translation number is $m/n$ exactly when $F^n(x) = x + m$ for some $x$. In particular, $\rho(f) = 0$ exactly when $f$ has a fixed point.

## The order of a periodic orbit

The rotation by $p/q$ moves the points of an orbit $p$ places forward among the $q$ points of the orbit, in the cyclic order. A periodic orbit of $f$ is arranged in the same way.

::: proposition prop:rotn-order (The orbits are ordered as for the rotation)
Let $F$ be a lift of a circle homeomorphism with $\rho(F) = \rho$, and let $x \in \mathbb{R}$. If $\rho$ is irrational, then for all integers $n_1, m_1, n_2, m_2$
$$ F^{n_1}(x) + m_1 < F^{n_2}(x) + m_2 \iff n_1 \rho + m_1 < n_2 \rho + m_2 . $$ {#eq:rotn-order}
If $\rho = p/q$ and $F^q(x) = x + p$, the same holds with both strict inequalities replaced by $\le$.
:::

::: proof
Let $\rho$ be irrational, and suppose that $F^{n_1}(x) + m_1 < F^{n_2}(x) + m_2$. Put $y = F^{n_2}(x)$, $k = n_1 - n_2$ and $m = m_2 - m_1$. Then $F^k(y) < y + m$. If $k = 0$, then $m > 0$ and the claim is true. If $k > 0$, the continuous function $F^k(z) - z - m$ has no zero, since a zero would be a periodic point and $\rho$ would be rational by @thm:rotn-rational. It is negative at $y$, so it is negative everywhere. By @lem:rotn-compare, $\rho < m/k$, that is $n_1 \rho + m_1 < n_2 \rho + m_2$. If $k < 0$, put $z = F^k(y)$; then $F^{-k}(z) > z - m$ with $-k > 0$, and in the same way $-k\rho > -m$, the same conclusion. The converse follows by exchanging the indices, since neither side can be an equality: $F^{n_1}(x) + m_1 = F^{n_2}(x) + m_2$ with $n_1 \ne n_2$ would make $\pi(x)$ periodic. The rational case is @exr:rotn-order.
:::

So the map $n\rho + m \mapsto F^n(x) + m$ keeps the order. On the circle this means that the points $x_j = f^j(x)$ follow each other in the same cyclic order as the points $j\rho$ of the orbit of $0$ under the rotation. For a periodic orbit with $\rho = p/q$, the next point of the orbit after $x_0$, going around the circle in the positive sense, is $x_j$ with $jp \equiv 1 \pmod q$.

## Where the other orbits go

::: proposition prop:rotn-rational-limit (Every orbit tends to a periodic orbit)
Let $f$ be a circle homeomorphism with $\rho(f) = p/q$. For every point $x$, the $\omega$-limit set $\omega(x)$ is a periodic orbit.
:::

::: proof
Let $F$ be a lift with $\rho(F) = p/q$ and $G = F^q - p$, as in the proof of @thm:rotn-rational. Its set $\Phi$ of fixed points is closed, nonempty and invariant under the translation by $1$. Let $x \notin \Phi$, say $G(x) > x$, and let $z$ be the least point of $\Phi$ above $x$. Since $G$ increases, $x < G(x) < G(z) = z$, and by induction $G^n(x)$ increases and stays below $z$. Its limit $w$ satisfies $G(w) = w$ by continuity, so $w \in \Phi$, and $w = z$. The case $G(x) < x$ is the same. So $f^{qn}(\pi(x))$ tends to the periodic point $\pi(z)$, and $f^{qn + j}(\pi(x))$ tends to $f^j(\pi(z))$ for each $j$. Hence $\omega(x)$ is the orbit of $\pi(z)$.
:::

@fig:rotn-periodic shows this for a member of the Arnold family with the rotation number $\frac25$. It has two periodic orbits, one attracting and one repelling. Every other orbit leaves the repelling orbit and approaches the attracting one. Every orbit, periodic or not, visits the five arcs between the points of the attracting orbit in the order of the rotation by $\frac25$.

::: figure fig:rotn-periodic {fig=n10-rotn-periodic panels=2 width=1.0}
The map $f_{\omega, K}$ of @eq:rotn-arnold with $\omega = 0.405$ and $K = 0.9$, which has $\rho = \frac25$. (a) The graph of $F^5(x) - x - 2$ on $[0, 1]$. Its five zeros with a negative slope form the attracting $5$-cycle, through $0.0322$, and its five zeros with a positive slope form a repelling $5$-cycle. (b) The attracting cycle on the circle, the points numbered in the order of the orbit: each step moves two places forward among the five points, as the rotation by $\frac25$ does.
:::

@thm:rotn-rational is the reason the rotation number can be computed exactly in many cases: once a periodic orbit is found, the rotation number is known. It is also the reason why the rotation number is so often rational for a family of maps, which @sec:rotn-staircase makes precise.

::: check chk:rotn-rational
1. A circle homeomorphism has a point of prime period $6$. What can its rotation number be?
2. Can a circle homeomorphism have a fixed point and a point of prime period $2$?
3. A periodic orbit with $\rho = \frac37$ is $x_0, \ldots, x_6$. Which point follows $x_0$ in the positive sense on the circle?
:::
