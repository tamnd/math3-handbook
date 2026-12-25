---
title: Similarity and the virial theorem
---

A planet four times as far from the sun needs eight times as long for its orbit. To see this, it is enough to know how the potential energy behaves when all lengths grow by a factor [@landau1976, §10; @arnold1989, §11].

## Similar motions

A function $U$ on an open set $Q \subseteq (\mathbb{R}^3)^N$ with $cQ = Q$ for all $c > 0$ is homogeneous of degree $k$ if
$$ U(c\mathbf{x}) = c^kU(\mathbf{x}) , \qquad c > 0 , \ \mathbf{x} \in Q . $$ {#eq:symn-homogeneous}
Gravity has $k = -1$, springs have $k = 2$, and the weight $U = mgz$ has $k = 1$.

::: proposition prop:symn-similarity (Similar motions)
Let $U$ be smooth on $Q$ and homogeneous of degree $k$. Let $\mathbf{x}(t)$, $t \in (a, b)$, be a solution of $m_i\mathbf{x}_i'' = -\partial U/\partial\mathbf{x}_i$. For $c > 0$ let $\lambda = c^{1 - k/2}$. Then
$$ \mathbf{y}(t) = c\,\mathbf{x}(t/\lambda) , \qquad t \in (\lambda a, \lambda b) , $$ {#eq:symn-similar}
is a solution too. Its velocities are $c^{k/2}$ times the old ones, its energy is $c^k$ times and its angular momentum $c^{1 + k/2}$ times the old one.
:::

::: proof
Differentiate @eq:symn-homogeneous in $\mathbf{x}_i$. This gives $c\,\partial_iU(c\mathbf{x}) = c^k\,\partial_iU(\mathbf{x})$, so $\partial_iU(\mathbf{y}(t)) = c^{k-1}\,\partial_iU(\mathbf{x}(t/\lambda))$. On the other side, $\mathbf{y}_i'' = c\lambda^{-2}\mathbf{x}_i''(t/\lambda)$, and $c\lambda^{-2} = c^{k-1}$. So $m_i\mathbf{y}_i'' = -\partial_iU(\mathbf{y})$. The velocity has the factor $c/\lambda = c^{k/2}$. The other factors follow.
:::

::: lean prop:symn-similarity
:::

This is **mechanical similarity**. If one motion is periodic with the period $T$, the similar one has the period $c^{1 - k/2}T$.

| $k$ | Example | Time factor $c^{1 - k/2}$ |
| --- | --- | --- |
| $-1$ | gravity | $c^{3/2}$ |
| $1$ | free fall | $c^{1/2}$ |
| $2$ | springs, small oscillations | $1$ |

For $k = -1$ this is Kepler's third law for similar orbits. @prop:nwtn-third-law says more, since it also compares ellipses of different shape. For $k = 2$ the period does not depend on the amplitude (@exr:symn-oscillator).

::: example ex:symn-kepler-scaling (Two similar Kepler orbits)
Take the running orbit of @ex:nwtn-running-elements and the factor $c = 2.25$. The time factor is $2.25^{3/2} = 3.375$. The new orbit starts at $r = 2.25$ with the speed $1.2/\sqrt{2.25} = 0.8$. Its period is $3.375 \cdot 14.993321 = 50.60246$, its energy is $-0.28/2.25$ and its angular momentum is $1.5 \cdot 1.2 = 1.8$. A computation of both periods with the Runge-Kutta method gives the ratio $3.375$ to $10^{-9}$. @fig:symn-similarity shows both orbits.
:::

::: figure fig:symn-similarity {fig=c8-symn-similarity width=0.9}
The running Kepler orbit and the similar orbit with $c = 2.25$, with the sun at the common focus. The dots divide each period into $12$ equal times. Dots of the same phase lie on one ray from the sun.
:::

The maps of @prop:symn-similarity take motions to motions, but they are not symmetries of $L$. Along the new motion, $L$ has $c^k$ times its old value. The action gets the factor $c^{1 + k/2}$. So for $k \ne -2$ Noether's theorem does not apply, and we get a scaling law and no integral. For $k = -2$ the maps of positions and times keep $\hat{L}$ of @eq:symn-extended, and $\sum_i m_i\mathbf{x}_i \cdot \mathbf{x}_i' - 2Et$ is constant.

## The virial theorem

For a function $f$ of the time write $\langle f\rangle_\tau = \frac1\tau\int_0^\tau f\,dt$ for its average up to the time $\tau$, and $\langle f\rangle$ for the limit as $\tau \to \infty$, if it exists.

::: proposition prop:symn-virial (Virial theorem)
Let $U$ be smooth on $Q$ and homogeneous of degree $k$. Let $\mathbf{x}(t)$ be a motion that exists for all $t \ge 0$, and let all $\lvert\mathbf{x}_i(t)\rvert$ and $\lvert\mathbf{x}_i'(t)\rvert$ be bounded. Then
$$ 2\langle T\rangle_\tau - k\langle U\rangle_\tau \to 0 \qquad (\tau \to \infty) , $$ {#eq:symn-virial}
and the difference is at most $C/\tau$ for a constant $C$. If $k \ne -2$, both averages have limits, and
$$ 2\langle T\rangle = k\langle U\rangle , \qquad \langle T\rangle = \frac{k}{k + 2}E , \qquad \langle U\rangle = \frac{2}{k + 2}E . $$ {#eq:symn-virial-energy}
:::

::: lean prop:symn-virial
:::

This is the **virial theorem**. The proof is @exr:symn-virial. It looks at $G = \sum_i m_i\mathbf{x}_i \cdot \mathbf{x}_i'$, whose derivative is $2T - kU$. The average of a derivative is small when the function is bounded.

For $k = 2$ the average kinetic and potential energies are equal. For gravity, $k = -1$, we get $2\langle T\rangle = -\langle U\rangle$ and $\langle T\rangle = -E$.

::: example ex:symn-virial-orbit (The averages on the running orbit)
On the running orbit $E = -0.28$, so $\langle 2T\rangle = \langle -U\rangle = 0.56$. Over one full period both averages are exact, since $G$ returns to its value. Between two such times they differ by $\lvert G(\tau) - G(0)\rvert/\tau$. Here $G = rr'$ is $0$ at the start, and $\lvert G\rvert \le e\sqrt{a} = 0.588$ by the formula $rr' = e\sqrt{a}\sin u$ with the eccentric anomaly $u$ of @sec:nwtn-kepler-equation. After twenty periods, $\tau > 299.8$, the averages differ by less than $0.002$. @fig:symn-virial shows them.
:::

::: figure fig:symn-virial {fig=c8-symn-virial width=0.9}
The running averages of $2T$ and $-U$ on the running Kepler orbit, against the number of periods. Both tend to $-2E = 0.56$ (dashed), and at each full period they are equal to it.
:::

::: pitfall pit:symn-virial-bounded (Check that the motion is bounded)
On a hyperbola in a Kepler field, $T \to E > 0$ and $U \to 0$, so the averages tend to $E$ and $0$, and $2\langle T\rangle = -\langle U\rangle$ is false. Bounded positions are not enough either. In a fall into the center the velocity is not bounded, and the motion ends after a finite time.
:::

::: check chk:symn-similarity
1. The potential energy of a particle is $U = \lvert\mathbf{x}\rvert^4$. An orbit grows by the factor $4$ to a similar orbit. How does the period change?
2. For $U = \lvert\mathbf{x}\rvert^4$ find $\langle T\rangle/E$ on a bounded motion.
3. Two similar Kepler orbits have the periods $1$ and $27$. Find the ratio of their sizes and the ratio of their energies.
:::
