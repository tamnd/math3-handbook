---
title: Recurrence
---

Averages ask how often an orbit visits a region. A cruder question asks whether it comes back at all. @fig:erg-recurrence follows the rotation $(x, y) \mapsto (x + \sqrt2 - 1, \ y + \sqrt3 - 1)$ of the torus $\mathbb{S}^2$ from $(0, 0)$. The distance to the start sets a new record at $n = 1, 3, 7, 19, 22, 34, 41, 1183, 1463, 2646, 4109$ for $n \le 5000$. The record falls from $0.0223$ at $n = 41$ to $0.0048$ at $n = 4109$.

::: figure fig:erg-recurrence {fig=n10-erg-recurrence panels=2 width=1.0}
The orbit of $(0, 0)$ under $(x, y) \mapsto (x + \sqrt2 - 1, \ y + \sqrt3 - 1)$ on the torus, drawn as the square $(-\frac12, \frac12]^2$ centred at the start. (a)~The first $50$ points, with the closest returns so far marked. (b)~The square of side $0.06$ about the start, with the $16$ points of the orbit for $n \le 5000$ that lie in it; the records $41, 1183, 1463, 2646, 4109$ are labelled.
:::

::: definition def:erg-recurrent (Recurrent point)
A point $x$ is a **recurrent point** of $f$ when $x \in \omega(x)$, that is, when $f^{n_i}(x) \to x$ for some $n_i \to \infty$.
:::

Periodic points are recurrent, and so is every point of an irrational rotation. For the map $S$ of @fig:erg-two-integrals only the three fixed points are recurrent: every other orbit leaves its start and tends to $0$ or $1$. For the doubling map the points with a dense orbit are recurrent (compare @prop:symb-dense-orbit). The recurrent points come from sets that cannot be made smaller.

::: definition def:erg-minimal-set (Minimal set)
A set $M \subseteq X$ is a **minimal set** of $f$ when it is nonempty, closed and invariant, $f(M) \subseteq M$, and no proper subset of $M$ has all three properties.
:::

::: proposition prop:erg-minimal-exists (Minimal sets exist)
Every nonempty closed invariant subset $Y$ of $X$ contains a minimal set. If $M$ is a minimal set, then $\omega(x) = M$ for every $x \in M$, so the orbit of each point of $M$ is dense in $M$.
:::

::: proof
Let $\mathcal{F}$ be the family of nonempty closed invariant subsets of $Y$, ordered by reverse inclusion. A chain $\mathcal{C}$ in $\mathcal{F}$ has the finite intersection property, since any finitely many of its sets are nested. As $X$ is compact, the intersection of $\mathcal{C}$ is nonempty. It is closed and invariant, so it is a bound for $\mathcal{C}$ in $\mathcal{F}$. By Zorn's lemma (@thm:fld-zorn), $\mathcal{F}$ has a maximal element for this order, which is a minimal set.

Let $x \in M$. The orbit of $x$ stays in the closed set $M$, so $\omega(x) \subseteq M$. By the remark at @eq:orb-omega-intersection, $\omega(x)$ is nonempty, closed and invariant. So $\omega(x) = M$.
:::

::: theorem thm:erg-birkhoff-recurrence (Birkhoff's recurrence theorem)
A continuous map of a compact metric space has a recurrent point. Every point of a minimal set is recurrent.
:::

::: proof
By @prop:erg-minimal-exists with $Y = X$ there is a minimal set $M$, and each $x \in M$ satisfies $x \in M = \omega(x)$.
:::

The theorem says nothing about how long a return takes. In @fig:erg-recurrence the records come at irregular times, and the next record after $41$ needs more than a thousand steps.

::: proposition prop:erg-minimal-rotation (Minimal sets of rotations and of the shift)
1. For irrational $\alpha$ the whole circle is the only minimal set of $R_\alpha$.
2. For $\alpha = p/q$ the minimal sets of $R_\alpha$ are its periodic orbits.
3. Every periodic orbit of the shift $\sigma$ on $\{0, 1\}^{\mathbb{N}}$ is a minimal set, and the whole space is not.
:::

::: proof
1. A nonempty closed invariant set contains the orbit of one of its points, which is dense by @thm:orb-irrational-rotation, so it is the circle.
2. and 3. A periodic orbit is finite, so closed, and invariant. Any invariant subset that contains one of its points contains all of them. So it is minimal. For $R_{p/q}$ every point is periodic, and a minimal set contains an orbit, so it is that orbit. The full shift contains the fixed point $000\ldots$, a smaller closed invariant set.
:::

The shift also has infinite minimal sets, such as the orbit closure of the sequence $c_n = \lfloor (n + 1)\alpha \rfloor - \lfloor n\alpha \rfloor$ for irrational $\alpha$. A point with a dense orbit is recurrent, but its orbit closure, the whole space, is not minimal.

@fig:erg-minimal shows a circle homeomorphism with the rotation number $\frac13$. Its lift $F(x) = x + \frac13 + 0.03 \sin 6\pi x$ has $F' \ge 1 - 0.18\pi = 0.4345$. The orbit $\{0, \frac13, \frac23\}$ has the multiplier $(1 + 0.18\pi)^3 = 3.837$ and repels, and $\{\frac16, \frac12, \frac56\}$ has $(1 - 0.18\pi)^3 = 0.0820$ and attracts. The graph of $F^3 - 1$ meets the diagonal only at these six points. Every other orbit tends to the attracting cycle (@prop:rotn-rational-limit), and the orbit of $0.02$ is within $10^{-6}$ of it after $30$ steps. So the minimal sets are the two cycles, and the recurrent points are their six points.

::: figure fig:erg-minimal {fig=n10-erg-minimal panels=2 width=1.0}
The circle homeomorphism $f(x) = x + \frac13 + 0.03 \sin 6\pi x \bmod 1$. (a)~$F^3(x) - 1$ against $x$ with the diagonal; they meet at the six points of the two cycles. (b)~The circle with the repelling cycle $\{0, \frac13, \frac23\}$, the attracting cycle $\{\frac16, \frac12, \frac56\}$ and the orbit of $0.02$.
:::

Random walks return too, and there the mean time of return has a formula. Let $P$ be a regular chain (@def:regular-chain) with the steady state $\mathbf{q}$ (@def:steady-state). Kac's lemma says that a chain started at the state $i$ returns to $i$ after a random time whose mean is $1/q_i$. For the two-state chain of @ex:mk-two-state, with $\mathbf{q} = (b, a)/(a + b)$, the mean return time to the first state is $1 + a/b$ (@exr:erg-kac-two-state). Rare states take long to return to, in exact proportion.

::: check chk:erg-recurrence
1. Find the minimal sets and the recurrent points of the map $x \mapsto x^2$ of $[0, 1]$.
2. Is the set $\{0\} \cup \{1/n : n \ge 1\}$ a minimal set of any continuous map of itself?
3. A minimal set of a homeomorphism of a connected space need not be connected. Give an example from this section.
:::
