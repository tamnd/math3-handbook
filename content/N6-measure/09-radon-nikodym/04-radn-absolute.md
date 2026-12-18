---
title: Absolute continuity
---

A measure with a density, $\nu = g \cdot \mu$, gives the value $0$ to each set $A$ with $\mu(A) = 0$ (@prop:mct-density-measure). This is the property that the next section turns into a test for a density.

::: definition def:radn-absolutely-continuous (Absolute continuity)
Let $\mu$ be a measure on $\mathcal{A}$, and let $\nu$ be a measure or a signed measure on $\mathcal{A}$. Then $\nu$ is **absolutely continuous** with respect to $\mu$ if $\nu(A) = 0$ for every $A \in \mathcal{A}$ with $\mu(A) = 0$. We write $\nu \ll \mu$.
:::

If $\mu(A) = 0$, then every measurable subset of $A$ is also $\mu$-null. So for a signed measure, $\nu \ll \mu$ means that the $\mu$-null sets are null for $\nu$, and this holds exactly when $|\nu| \ll \mu$, and exactly when $\nu^+ \ll \mu$ and $\nu^- \ll \mu$.

Absolute continuity and mutual singularity are opposites. If $\nu \ll \mu$ and $\nu \perp \mu$, take $E$ with $\mu(E) = 0$ and $\nu(X \setminus E) = 0$. Then $\nu(E) = 0$ too, so $\nu = 0$. @fig:radn-singular shows three measures on $[0, 1]$, each singular to the other two.

::: figure fig:radn-singular {fig=n6-radn-singular width=0.95}
The distribution functions $x \mapsto \lambda([0, x])$ of three measures on $[0, 1]$. Left: Lebesgue measure $m$, the line $y = x$. Middle: the point mass $\delta_{1/2}$, a single jump. Right: the Cantor measure $\mu_c$, the Cantor function $c$. Below each graph, a thick line or a dot marks a set that carries the whole measure: $[0, 1]$ for $m$, then $\{\frac12\}$, then the Cantor set $C$. The set $C$ is drawn at level 4 of its construction, as 16 intervals. Since $m(C \cup \{\frac12\}) = 0$, the set $[0, 1] \setminus (C \cup \{\frac12\})$ also carries $m$.
:::

::: example ex:radn-lebesgue-dirac-cantor (Three singular measures)
1. $\delta_{1/2}$ is not absolutely continuous with respect to $m$: $m(\{\frac12\}) = 0$ but $\delta_{1/2}(\{\frac12\}) = 1$. Its distribution function jumps.
2. The Cantor measure $\mu_c$ of @prop:omeas-cantor-measure has $\mu_c([0, 1] \setminus C) = 0$ and $m(C) = 0$, so $\mu_c \perp m$. Its distribution function $c$ is continuous, so $\mu_c$ has no point masses. Continuity of the distribution function does not give absolute continuity.
3. The point $\frac12$ lies in the middle third, so it is not in $C$. Hence $\delta_{1/2} \perp \mu_c$ too.
:::

The name comes from an $\varepsilon$-$\delta$ condition, as for the absolute continuity of the integral (@thm:lint-absolute-continuity).

::: theorem thm:radn-epsilon-delta (The ε-δ form of absolute continuity)
Let $\mu$ be a measure, and let $\nu$ be a signed measure with $\nu \ll \mu$. For each $\varepsilon > 0$ there is a $\delta > 0$ such that $|\nu|(A) < \varepsilon$ for every $A \in \mathcal{A}$ with $\mu(A) < \delta$.
:::

@exr:radn-epsilon-delta-proof gives the proof. If the claim fails, there are sets $A_n$ with $\mu(A_n) < 2^{-n}$ and $|\nu|(A_n) \ge \varepsilon$. The first lemma of Borel and Cantelli makes $\limsup_n A_n$ a $\mu$-null set, while continuity from above gives it $|\nu|$-measure at least $\varepsilon$. This step needs $|\nu|$ to be finite. For the infinite measure $\nu(A) = \int_A \frac{dx}{x}$ on $(0, 1)$, which is absolutely continuous with respect to $m$, the theorem fails: the intervals $(0, \delta)$ have small length and infinite $\nu$-measure.

::: check chk:radn-absolute
1. Is $m$ absolutely continuous with respect to $\delta_0$ on $\mathcal{B}(\mathbb{R})$? Is the counting measure on $\mathcal{B}(\mathbb{R})$ absolutely continuous with respect to $m$?
2. Let $\nu = f \cdot m$ with $f \ge 0$ integrable. Show that $\nu \ll m$ and that $\nu \perp \mu_c$.
3. Give a set that carries $\mu_c$ and has Lebesgue measure $0$, and a set that carries $m$ and has $\mu_c$-measure $0$.
:::
