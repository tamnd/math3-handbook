---
title: How close to a ball
---

@thm:isym-isoperimetric says that $\delta(K) = 0$ only for balls. Bonnesen's inequality says more in the plane: a small deficit forces $R - r$ to be small. This section states a result of this kind in all dimensions and for sets that need not be convex. We give no proof. The proof uses tools of geometric measure theory that this volume does not develop.

## Asymmetry

For a Borel set $E \subseteq \mathbb{R}^n$ with $0 < |E| < \infty$ let $B_E$ be the open ball about $0$ with $|B_E| = |E|$, where $|\cdot|$ is the volume. The **Fraenkel asymmetry** of $E$ is
$$ \alpha(E) = \inf_{x \in \mathbb{R}^n} \frac{|E \,\Delta\, (x + B_E)|}{|B_E|} , $$
where $\Delta$ is the symmetric difference. It is $0$ for a ball, and always $\alpha(E) \le 2$. It measures how far $E$ is from its best ball, in volume.

For such sets the surface area is replaced by the perimeter $P(E)$ of Caccioppoli and De Giorgi. Cicalese and Leonardi describe it as a generalization of the area of a smooth or Lipschitz boundary [@cicaleseleonardi2012, Section 2]. The deficit is defined as in @def:isym-deficit:
$$ \delta_P(E) = \frac{P(E) - P(B_E)}{P(B_E)} . $$

::: theorem thm:isym-stability (Fusco, Maggi and Pratelli) {lean="none: Mathlib has no perimeter of sets"}
Let $n \ge 2$. There is a constant $C(n) > 0$ such that each Borel set $E \subseteq \mathbb{R}^n$ with $0 < |E| < \infty$ satisfies
$$ \delta_P(E) \ge C(n) \, \alpha(E)^2 . $$ {#eq:isym-stability}
:::

The statement is inequality (1) of [@cicaleseleonardi2012], who write that Fusco, Maggi and Pratelli gave its complete proof. The paper [@fuscomaggipratelli2008] of Fusco, Maggi and Pratelli calls it a quantitative sharp form of the isoperimetric inequality, and it answers a conjecture of Hall. Cicalese and Leonardi give a new proof. If $P(E) = \infty$, the inequality holds with $\infty$ on the left.

The boundary of a convex body with interior points is a Lipschitz boundary. By the remark of Cicalese and Leonardi above, $P(K)$ is then the area of $\partial K$, so $\delta_P(K) = \delta(K)$ by part 3 of @prop:isym-surface-area. We state this fact and do not prove it here. With it, @eq:isym-stability bounds the asymmetry of a convex body by its deficit: $\alpha(K) \le \sqrt{\delta(K)/C(n)}$.

::: example ex:isym-square-asymmetry (The unit square)
For the unit square $Q$ with centre $0$, $\delta(Q) = \frac{4}{2\sqrt\pi} - 1 = 0.1284$. The disc about $0$ with the area $1$ has the radius $\frac{1}{\sqrt\pi} = 0.5642$, so it reaches outside the square near the midpoints of the edges. A computation of the four caps gives $|Q \,\Delta\, B_Q| = 0.1811$, so $\alpha(Q) \le 0.1811$. Thus $0.1284 \ge C(2) \alpha(Q)^2$ holds for each $C(2) \le 0.1284 / 0.1811^2 = 3.91$.
:::

Chapter 5 states a result of the same kind for the Brunn-Minkowski inequality, @thm:brmk-stability of Figalli, Maggi and Pratelli.

::: check chk:isym-stability

1. Find $\delta$ for the rectangle with sides $2$ and $1$.
2. Why is $\alpha(E) \le 2$?
3. Let $K$ be a plane convex body of area $\pi$. Use @eq:isym-bonnesen to show that $R - r \le \frac1\pi \sqrt{4\pi^2 (2\delta + \delta^2)}$, where $\delta = \delta(K)$.
:::
