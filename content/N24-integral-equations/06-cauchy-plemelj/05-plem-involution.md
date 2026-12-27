---
title: The square of the singular operator
---

## Functions that are holomorphic on one side

Which functions on $\Gamma$ are the boundary values of a holomorphic function? The jump formulas give a complete answer. For the proof we need to know that two holomorphic functions that fit together continuously along $\Gamma$ are one holomorphic function.

::: lemma lem:plem-glue (Gluing along a curve) {lean="none: Mathlib has no theorem that a curve of class C1 is removable for continuous functions"}
Let $U \subseteq \mathbb{C}$ be open, and let $L \subseteq U$ be a set that is closed in $U$. Suppose that each point of $L$ has a neighborhood in which $L$ is contained, after a rotation, in the graph of a continuously differentiable real function. If $f$ is continuous on $U$ and holomorphic on $U \setminus L$, then $f$ is holomorphic on $U$.
:::

::: proof
Let $p \in L$. After a rotation there is a closed disc $B \subseteq U$ with the center $p$ in which $L$ is contained in the graph $y = g(x)$, where $|g'| \le G$. Let $\omega(r)$ be the largest value of $|f(z) - f(w)|$ for $z, w \in B$ with $|z - w| \le r$. Since $f$ is uniformly continuous on $B$, we have $\omega(r) \to 0$ as $r \to 0$.

Let $T \subseteq B$ be a closed triangle. Cut it by vertical lines into $n$ strips of the same width $\delta$. In a strip with the left end $x_j$ the graph lies between the heights $g(x_j) - G\delta$ and $g(x_j) + G\delta$. Cut the part of $T$ in the strip along the horizontal lines at the heights $g(x_j) \pm (G + 1)\delta$. The upper and the lower piece are convex polygons that do not meet $L$. So $f$ is holomorphic on a convex open set around each of them, and by @thm:cint-cauchy-disc the integral of $f$ along its boundary is 0.

The middle piece $Q$ is a polygon with at most 7 sides in a rectangle with the sides $\delta$ and $2(G + 1)\delta$. So its perimeter is at most $B_1 \delta$ with a number $B_1$ that depends only on $G$. For a point $q \in Q$ we have $\oint_{\partial Q} f(z) \, dz = \oint_{\partial Q} (f(z) - f(q)) \, dz$, and this has a modulus of at most $B_1 \delta \, \omega(B_1 \delta)$.

The integral of $f$ along the boundary of $T$ is the sum of the integrals along the boundaries of all pieces, because each inner side appears twice with opposite directions. So its modulus is at most $n B_1 \delta \, \omega(B_1 \delta)$. Here $n\delta$ is the width of $T$ and does not depend on $n$. For $n \to \infty$ we get $\oint_{\partial T} f(z) \, dz = 0$. By @thm:cif-morera $f$ is holomorphic in the interior of $B$.
:::

The curve $\Gamma$ satisfies the condition on $L$. If we turn the plane so that $\gamma'(s) > 0$, then by @lem:plem-chord-arc the points of $\Gamma$ near $\gamma(s)$ have parameters near $s$, and there $\operatorname{Re} \gamma' > 0$.

::: theorem thm:plem-boundary-values (Boundary values of holomorphic functions) {lean="none: new; Mathlib has no boundary values of Cauchy integrals"}
Let $0 < \alpha < 1$ and $\varphi \in C^\alpha(\Gamma)$.

1. $S\varphi = \varphi$ holds if and only if $\varphi$ is the restriction to $\Gamma$ of a function that is continuous on $D \cup \Gamma$ and holomorphic in $D$. This function is $C\varphi$ in $D$, and then $C\varphi = 0$ in the outside.
2. $S\varphi = -\varphi$ holds if and only if $\varphi$ is the restriction to $\Gamma$ of a function that is continuous on the outside together with $\Gamma$, holomorphic in the outside, and has the limit 0 at $\infty$. This function is $-C\varphi$ in the outside, and then $C\varphi = 0$ in $D$.
3. $S^2 = I$ on $C^\alpha(\Gamma)$.
4. There is exactly one pair of functions $\Phi^+$, $\Phi^-$ as in parts 1 and 2 with $\varphi = \Phi^+ - \Phi^-$ on $\Gamma$. They are the values of $C\varphi$ on both sides.
:::

::: proof
*Uniqueness.* Let $F$ be continuous on $D \cup \Gamma$ and holomorphic in $D$, and let $G$ be continuous on the outside together with $\Gamma$, holomorphic in the outside, with the limit 0 at $\infty$. If $F = G$ on $\Gamma$, then $F = 0$ and $G = 0$. Indeed, together they form a continuous function on the plane that is holomorphic off $\Gamma$. By @lem:plem-glue it is holomorphic everywhere. It is bounded, so it is constant by @thm:cif-liouville, and the constant is the limit 0 at $\infty$.

This proves the uniqueness in part 4, since the difference of two pairs is a pair with the same values on $\Gamma$. The existence is @thm:plem-sokhotski-plemelj. Let $\Phi = C\varphi$ from now on.

*Part 1.* Let $F$ be a function with the properties in part 1, and $F = \varphi$ on $\Gamma$. Then $F$ and 0 form a pair with the difference $\varphi$. So do $\Phi^+$ and $\Phi^-$. By uniqueness $\Phi = F$ in $D$, and $\Phi = 0$ in the outside. Hence $\Phi^- = 0$, and this means $S\varphi = \varphi$ by @eq:plem-jump. Conversely, if $S\varphi = \varphi$, then $\Phi^- = 0$ and $\Phi^+ = \varphi$. So $C\varphi$ in $D$ is the function that we look for, and the first half of the proof gives $C\varphi = 0$ in the outside.

*Part 2.* In the same way, the pair 0 and $-F$ has the difference $\varphi$ if $F = \varphi$ on $\Gamma$. So $\Phi = 0$ in $D$, that is, $S\varphi = -\varphi$, and $F = -\Phi$ in the outside. Conversely, $S\varphi = -\varphi$ gives $\Phi^+ = 0$ and $-\Phi^- = \varphi$.

*Part 3.* By @thm:plem-privalov $\Phi^+$ and $\Phi^-$ are in $C^\alpha(\Gamma)$. They are boundary values as in parts 1 and 2, so $S\Phi^+ = \Phi^+$ and $S\Phi^- = -\Phi^-$. Apply $S$ to $S\varphi = \Phi^+ + \Phi^-$:
$$ S^2 \varphi = S\Phi^+ + S\Phi^- = \Phi^+ - \Phi^- = \varphi . $$
:::

The operators
$$ P_+ = \tfrac12 (I + S) , \qquad P_- = \tfrac12 (I - S) $$ {#eq:plem-projections}
satisfy $P_+ + P_- = I$, and $S^2 = I$ gives $P_+^2 = P_+$, $P_-^2 = P_-$ and $P_+ P_- = 0$. They are projections. In this notation $\Phi^+ = P_+ \varphi$ and $\Phi^- = -P_- \varphi$ (@fig:plem-split). Note the sign in the second formula.

::: figure fig:plem-split {fig=n24-plem-split width=0.95}
A real density $\varphi$ on the unit circle and its two parts $\Phi^+$ and $-\Phi^-$, over the angle $s$. Left: the real parts. Their sum is $\varphi$. Right: the imaginary parts. Their sum is 0. The function $\Phi^+$ continues to the inside, and $\Phi^-$ continues to the outside.
:::

::: example ex:plem-one-over (Densities with two poles)
Let $a \in D$, let $b$ be in the outside, and $\varphi(\tau) = \frac{1}{(\tau - a)(\tau - b)}$. Partial fractions give
$$ \varphi(\tau) = \frac{1}{a - b} \left( \frac{1}{\tau - a} - \frac{1}{\tau - b} \right) . $$
The first fraction is holomorphic in the outside with the value 0 at $\infty$, the second one in $D$. So $S\varphi(t) = -\frac{1}{a - b} \big( \frac{1}{t - a} + \frac{1}{t - b} \big)$, and no integral is needed.
:::

::: pitfall pit:plem-infinity (The value at infinity)
The constant 1 is the boundary value of a holomorphic function in the outside, but $S1 = 1$ and not $-1$. The condition that the limit at $\infty$ is 0 cannot be left out. Without it the splitting $\varphi = \Phi^+ - \Phi^-$ is unique only up to one constant that is added to both functions.
:::

## The transposed operator

::: proposition prop:plem-pairing (The bilinear pairing) {lean="none: rests on thm:plem-boundary-values"}
For $\varphi, \psi \in C^\alpha(\Gamma)$ with $0 < \alpha < 1$
$$ \int_\Gamma (S\varphi)(t) \, \psi(t) \, dt = -\int_\Gamma \varphi(t) \, (S\psi)(t) \, dt . $$ {#eq:plem-pairing}
:::

::: proof
Let $\Phi = C\varphi$ and $\Psi = C\psi$. By @eq:plem-jump-sum
$$ (S\varphi) \psi + \varphi \, S\psi = (\Phi^+ + \Phi^-)(\Psi^+ - \Psi^-) + (\Phi^+ - \Phi^-)(\Psi^+ + \Psi^-) = 2 \Phi^+ \Psi^+ - 2 \Phi^- \Psi^- . $$ {#eq:plem-products}
We show that both products have the integral 0. The function $\Phi^+ \Psi^+$ is in $C^\alpha(\Gamma)$, and it is the boundary value of $\Phi\Psi$ in $D$. By part 1 of @thm:plem-boundary-values its Cauchy integral is 0 in the outside. So @eq:plem-infinity gives $\int_\Gamma \Phi^+ \Psi^+ \, dt = 0$. The function $\Phi^- \Psi^-$ is the boundary value of $\Phi\Psi$ in the outside, so by part 2 its Cauchy integral there is $-\Phi\Psi$. By @eq:plem-infinity $z \, \Phi(z) \Psi(z) \to 0$ as $z \to \infty$, and the same formula for the density $\Phi^- \Psi^-$ gives $\int_\Gamma \Phi^- \Psi^- \, dt = 0$.
:::

So the transposed operator of $S$ for the pairing $\int_\Gamma \varphi\psi \, dt$ is $-S$. Chapter 7 uses this pairing for the transposed equation. @exr:plem-transpose asks for a proof by an exchange of integrals.

## The exchange of two principal values

Write $S^2 \varphi$ with two integrals:
$$ (S^2 \varphi)(t) = -\frac{1}{\pi^2} \operatorname{PV} \int_\Gamma \frac{d\tau}{\tau - t} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau_1)}{\tau_1 - \tau} \, d\tau_1 . $$
If we could change the order, the inner integral would be $\varphi(\tau_1) \operatorname{PV} \int_\Gamma \frac{d\tau}{(\tau - t)(\tau_1 - \tau)}$. For $\tau_1 \ne t$ we have
$$ \frac{1}{(\tau - t)(\tau_1 - \tau)} = \frac{1}{\tau_1 - t} \left( \frac{1}{\tau - t} - \frac{1}{\tau - \tau_1} \right) , $$ {#eq:plem-fractions}
and both fractions have the principal value $\pi i$. So the inner integral is 0. Then $S^2 \varphi$ would be 0 for each $\varphi$, but it is $\varphi$. The two orders have different results, and Fubini's theorem does not hold for principal values. The next theorem gives the difference for a density that depends on both variables.

::: theorem thm:plem-poincare-bertrand (Poincaré and Bertrand) {lean="none: new; Mathlib has no principal value integrals"}
Let $0 < \alpha < 1$, and let $\varphi \colon \Gamma \times \Gamma \to \mathbb{C}$ satisfy
$$ |\varphi(\tau, \tau_1) - \varphi(\tau', \tau_1')| \le N \big( |\tau - \tau'|^\alpha + |\tau_1 - \tau_1'|^\alpha \big) $$ {#eq:plem-two-variables}
for all points of $\Gamma$, with a number $N$. Then for each $t \in \Gamma$
$$ \operatorname{PV} \int_\Gamma \frac{d\tau}{\tau - t} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau, \tau_1)}{\tau_1 - \tau} \, d\tau_1 = -\pi^2 \varphi(t, t) + \int_\Gamma d\tau_1 \operatorname{PV} \int_\Gamma \frac{\varphi(\tau, \tau_1)}{(\tau - t)(\tau_1 - \tau)} \, d\tau . $$ {#eq:plem-poincare-bertrand}
All principal values exist. The outer integral on the right converges absolutely.
:::

This is the **Poincaré-Bertrand formula**. @fig:plem-triangle shows which gaps the two orders of integration have. The plan of the proof has four steps.

1. Split $\varphi(\tau, \tau_1) = \varphi(\tau_1, \tau_1) + \chi(\tau, \tau_1)$, so that $\chi$ is 0 on the diagonal.
2. For the first part $S^2 = I$ gives $-\pi^2 \varphi(t, t)$ on the left, and by @eq:plem-fractions the right integral is 0.
3. For $\chi$ the kernel $\frac{\chi(\tau, \tau_1)}{\tau_1 - \tau}$ has a weak singularity, so Fubini's theorem holds for $|\tau - t| > \varepsilon$.
4. The inner integrals have a bound that does not depend on $\varepsilon$ and is integrable in $\tau_1$. So $\varepsilon \to 0$ is allowed.

::: figure fig:plem-triangle {fig=n24-plem-triangle width=0.95}
The two orders of integration, near the point $(t, t)$. Left: first over $\tau_1$ on a vertical line, with a gap at $\tau_1 = \tau$. Right: first over $\tau$ on a horizontal line, with gaps at $\tau = t$ and $\tau = \tau_1$. The two gaps meet at the point $(t, t)$.
:::

::: proof
In this proof $B$ depends only on $\Gamma$, $\alpha$ and $N$, and may be another number at each place.

*Step 1.* Put $\omega(\tau_1) = \varphi(\tau_1, \tau_1)$ and $\chi(\tau, \tau_1) = \varphi(\tau, \tau_1) - \omega(\tau_1)$. Then $\omega \in C^\alpha(\Gamma)$, and by @eq:plem-two-variables
$$ |\chi(\tau, \tau_1)| \le N |\tau - \tau_1|^\alpha , \qquad |\chi(\tau, \tau_1) - \chi(\tau', \tau_1)| \le N |\tau - \tau'|^\alpha . $$ {#eq:plem-chi}
Both sides of @eq:plem-poincare-bertrand are linear in $\varphi$, so we treat $\omega$ and $\chi$ one after the other.

*Step 2.* For the density $\omega(\tau_1)$ the inner integral on the left is $\pi i (S\omega)(\tau)$. By @thm:plem-privalov this is a function in $C^\alpha(\Gamma)$, and the outer integral is $(\pi i)^2 (S^2 \omega)(t) = -\pi^2 \omega(t) = -\pi^2 \varphi(t, t)$. On the right the inner integral is $\frac{\omega(\tau_1)}{\tau_1 - t} (\pi i - \pi i) = 0$ for $\tau_1 \ne t$, by @eq:plem-fractions.

*Step 3.* Let $m(\tau, \tau_1) = \frac{\chi(\tau, \tau_1)}{\tau_1 - \tau}$. As in @ex:plem-commutator, @eq:plem-chi gives
$$ |m(\tau, \tau_1)| \le N |\tau - \tau_1|^{\alpha - 1} , \qquad |m(\tau, \tau_1) - m(\tau', \tau_1)| \le B \, \frac{|\tau - \tau'|^\alpha}{|\tau - \tau_1|} \quad \text{if } |\tau - \tau_1| \ge 2 |\tau - \tau'| . $$ {#eq:plem-m-bounds}
By @prop:plem-weak-kernel the function $h(\tau) = \int_\Gamma m(\tau, \tau_1) \, d\tau_1$ is in $C^\mu(\Gamma)$ for each $\mu < \alpha$. So the outer principal value on the left exists. For $\varepsilon > 0$ the function $\frac{m(\tau, \tau_1)}{\tau - t}$ is integrable over the set of all $(\tau, \tau_1)$ with $|\tau - t| > \varepsilon$, and by @thm:fub-fubini
$$ \int_{|\tau - t| > \varepsilon} \frac{h(\tau)}{\tau - t} \, d\tau = \int_\Gamma J_\varepsilon(\tau_1) \, d\tau_1 , \qquad J_\varepsilon(\tau_1) = \int_{|\tau - t| > \varepsilon} \frac{m(\tau, \tau_1)}{\tau - t} \, d\tau . $$ {#eq:plem-j-epsilon}
Let $\tau_1 \ne t$. By @eq:plem-m-bounds $\tau \mapsto m(\tau, \tau_1)$ satisfies a Hölder condition near $t$, and near $\tau_1$ it is integrable. So $J_\varepsilon(\tau_1)$ converges as $\varepsilon \to 0$ to the inner principal value on the right side of @eq:plem-poincare-bertrand for $\chi$.

*Step 4.* We show that $|J_\varepsilon(\tau_1)| \le B |\tau_1 - t|^{\alpha - 1}$ for all $\varepsilon > 0$. Then the same bound holds for the limit, and @thm:mct-dominated for $\varepsilon \to 0$ in @eq:plem-j-epsilon completes the proof. Let $d = |\tau_1 - t| > 0$. We split the integral at $|\tau - t| = \frac d2$ and $|\tau - t| = 2d$.

- For $|\tau - t| \ge 2d$ we have $|\tau - \tau_1| \ge \frac12 |\tau - t|$, so the integrand is at most $B |\tau - t|^{\alpha - 2}$. Its integral is at most $B d^{\alpha - 1}$, since $\alpha < 1$.
- For $\frac d2 \le |\tau - t| < 2d$ we have $\frac{1}{|\tau - t|} \le \frac2d$ and $|\tau - \tau_1| < 3d$. The integral is at most $\frac{B}{d} \int_{|\tau - \tau_1| < 3d} |\tau - \tau_1|^{\alpha - 1} \, |d\tau| \le B d^{\alpha - 1}$.
- For $|\tau - t| < \frac d2$ write $m(\tau, \tau_1) = m(t, \tau_1) + (m(\tau, \tau_1) - m(t, \tau_1))$. By @eq:plem-m-bounds the first number is at most $N d^{\alpha - 1}$, and by part 4 of @prop:plem-principal-value the integrals of $\frac{d\tau}{\tau - t}$ over $\varepsilon < |\tau - t| < \frac d2$ are bounded. The second term gives at most $\frac Bd \int_{|\tau - t| < d/2} |\tau - t|^{\alpha - 1} \, |d\tau| \le B d^{\alpha - 1}$.

The gap $|\tau - t| \le \varepsilon$ makes the three regions smaller, and it does not change these bounds.
:::

::: example ex:plem-check-bertrand (A check with numbers)
The sign and the constant $-\pi^2$ are easy to get wrong, so we test them. Take $\varphi(\tau, \tau_1) = \frac{1}{\tau + 2\tau_1 + 7} + \operatorname{Re} \tau \operatorname{Im} \tau_1$ and $t = \gamma(0)$. A program computes both orders of integration in @eq:plem-poincare-bertrand.

| curve | first $\tau_1$, then $\tau$ | first $\tau$, then $\tau_1$ | difference | $-\pi^2 \varphi(t, t)$ |
| --- | --- | --- | --- | --- |
| unit circle | $-0.98696 + 4.93480 i$ | $4.93480 i$ | $-0.98696$ | $-0.98696$ |
| ellipse with half-axes 2 and 1 | $-0.75920 + 10.96623 i$ | $10.96623 i$ | $-0.75920$ | $-0.75920$ |
:::

::: check chk:plem-involution
1. Let $\Gamma$ be the unit circle. Which of the functions $\tau^3$, $\tau^{-1}$, $1$, $\operatorname{Re} \tau$ satisfy $S\varphi = \varphi$, which satisfy $S\varphi = -\varphi$?
2. Is $P_+$ an orthogonal projection for a scalar product that you know?
3. In @eq:plem-poincare-bertrand let $\varphi(\tau, \tau_1) = \tau_1 - \tau$. Compute all three terms.
:::
