---
title: Outbreaks and the cusp
---

Ludwig, Jones and Holling wrote a qualitative analysis of the outbreaks of an insect, the spruce budworm, in a forest [@ludwigjonesholling1978]. In an outbreak the insects stay few for years. Then, in a few seasons, they become many. Can a smooth model produce such a jump, when its constants change only a little?

## The model

We study the following scaled model. The number of larvae $x$ grows by the logistic law, and birds eat them at the rate $x^2/(1 + x^2)$:
$$ x' = r x \Big( 1 - \frac{x}{q} \Big) - \frac{x^2}{1 + x^2} , \qquad r > 0 , \ q > 0 . $$ {#eq:popu-budworm}
The birds take few larvae when larvae are rare, since they hunt other food then, and they never take more than one unit of larvae per unit of time. The constant $q$ is the carrying capacity and $r$ is the growth rate of the larvae, both in scaled units. The unscaled law is $N' = \rho N(1 - N/\kappa) - B N^2/(A^2 + N^2)$, where $A$ is the number of larvae at which the birds eat half of their maximum $B$. With $x = N/A$ and the unit of time $A/B$ it becomes @eq:popu-budworm with $q = \kappa/A$ and $r = \rho A/B$. If $\kappa$ and $A$ both grow in proportion to the foliage, then $q$ stays fixed and $r$ rises with the forest. All numbers in this section are invented, to show the shape of the model; they are not data.

The positive equilibria solve $r(1 - x/q) = x/(1 + x^2)$: a falling line meets a curve that rises and then falls. Solving for $r$ gives
$$ r = R(x) = \frac{q x}{(q - x)(1 + x^2)} , \qquad 0 < x < q , $$ {#eq:popu-budworm-r}
and no equilibrium lies at or above $q$, since there the line is not positive. For $0 < x < q$ the right side of @eq:popu-budworm equals $x \, (1 - x/q)(r - R(x))$, so its sign is the sign of $r - R(x)$.

::: theorem thm:popu-budworm-cusp (The fold curve and the cusp) {lean="none: a computation with derivatives of rational functions of one variable, which is not formalized here"}
Let $q > 0$ and $r > 0$.

1. If $q \le 3\sqrt3$, then @eq:popu-budworm has exactly one positive equilibrium.
2. If $q > 3\sqrt3$, there are numbers $0 < r_-(q) < r_+(q)$ such that @eq:popu-budworm has three positive equilibria for $r_- < r < r_+$, two for $r = r_\pm$, and one for the other $r$.
3. The fold curve is
$$ q = \frac{2x^3}{x^2 - 1} , \qquad r = \frac{2x^3}{(1 + x^2)^2} , \qquad x > 1 . $$ {#eq:popu-fold}
Its points with $1 < x < \sqrt3$ are the points $(q, r_+(q))$ for $q > 3\sqrt3$, and its points with $x > \sqrt3$ are the points $(q, r_-(q))$. At each of these points the slope is $dr/dq = -(x^2 - 1)^2/(1 + x^2)^3$. The two branches meet at $x = \sqrt3$, in the cusp $(q, r) = (3\sqrt3, 3\sqrt3/8)$, and both slopes tend to $-1/16$ there.
:::

::: proof
The positive equilibria are the solutions of $R(x) = r$ in $(0, q)$. The function $R$ is continuous on $(0, q)$, with $R(x) \to 0$ as $x \to 0$ and $R(x) \to \infty$ as $x \to q$. Its logarithmic derivative is
$$ \frac{R'}{R} = \frac{1}{x} + \frac{1}{q - x} - \frac{2x}{1 + x^2} = \frac{S(x)}{x (q - x)(1 + x^2)} , \qquad S(x) = 2x^3 - q x^2 + q . $$
So $R'$ has the sign of $S$ on $(0, q)$. For $0 < x \le 1$ we have $S(x) \ge 2x^3 > 0$. For $x > 1$ we have $S(x) = (x^2 - 1)(Q(x) - q)$ with $Q(x) = 2x^3/(x^2 - 1)$. Here
$$ Q'(x) = \frac{2x^2 (x^2 - 3)}{(x^2 - 1)^2} , $$
so $Q$ falls on $(1, \sqrt3]$ from $\infty$ to $Q(\sqrt3) = 3\sqrt3$, and it rises on $[\sqrt3, \infty)$ to $\infty$.

If $q < 3\sqrt3$, then $S > 0$ on $(0, q)$. If $q = 3\sqrt3$, then $S > 0$ except at the one point $\sqrt3$. In both cases $R$ is strictly increasing from $0$ to $\infty$, so $R(x) = r$ has exactly one solution. This is part 1.

Let $q > 3\sqrt3$. Then $Q(x) = q$ has two solutions $1 < x_1 < \sqrt3 < x_2$, and $S < 0$ exactly on $(x_1, x_2)$. Both lie below $q$: we have $S(q) = q^3 + q > 0$, so $q \notin [x_1, x_2]$, and $q < x_1$ is impossible since $x_1 < \sqrt3 < q$. Hence $R$ increases on $(0, x_1]$ from $0$ to $r_+ = R(x_1)$, decreases on $[x_1, x_2]$ to $r_- = R(x_2)$, and increases on $[x_2, q)$ from $r_-$ to $\infty$. Also $r_- > 0$, since $R > 0$. Count the solutions of $R(x) = r$ on the three pieces. For $r_- < r < r_+$ there is one on each piece, three in all. For $r = r_+$ the first two pieces share the solution $x_1$, and for $r = r_-$ the last two share $x_2$, so there are two. For $r < r_-$ or $r > r_+$ only one piece reaches the value $r$. This is part 2.

For part 3, put $q = Q(x)$ in $R(x)$. Then $q - x = x(x^2 + 1)/(x^2 - 1)$, and
$$ R(x) = \frac{2x^3}{x^2 - 1} \cdot \frac{x \, (x^2 - 1)}{x (x^2 + 1)(1 + x^2)} = \frac{2x^3}{(1 + x^2)^2} . $$
So $(q, r_+(q)) = (Q(x_1), F(x_1))$ and $(q, r_-(q)) = (Q(x_2), F(x_2))$ with $F(x) = 2x^3/(1 + x^2)^2$. As $q$ runs over $(3\sqrt3, \infty)$, $x_1$ runs over $(1, \sqrt3)$ and $x_2$ over $(\sqrt3, \infty)$. For $x \ne \sqrt3$,
$$ F'(x) = \frac{2x^2 (3 - x^2)}{(1 + x^2)^3} , \qquad \text{so} \qquad \frac{dr}{dq} = \frac{F'(x)}{Q'(x)} = -\frac{(x^2 - 1)^2}{(1 + x^2)^3} . $$
As $x \to \sqrt3$ this tends to $-4/64 = -1/16$, and $F(\sqrt3) = 6\sqrt3/16 = 3\sqrt3/8$. Both branches leave $(3\sqrt3, 3\sqrt3/8)$ towards larger $q$, since $Q$ rises on both sides of $\sqrt3$, and they have the same tangent there. So the curve has a cusp at this point.
:::

::: corollary cor:popu-outbreak (Refuge, outbreak and hysteresis) {lean="none: it follows from the cusp theorem, which is not formalized"}
Let $q > 3\sqrt3$, with $x_1 < x_2$ as in the proof. The equilibrium $0$ repels. For $r < r_+$ there is an attracting equilibrium $a(r) \in (0, x_1)$, the refuge. For $r > r_-$ there is an attracting equilibrium $c(r) \in (x_2, q)$, the outbreak. For $r_- < r < r_+$ both exist, with a repelling equilibrium $b(r) \in (x_1, x_2)$ between them.
:::

::: proof
The right side of @eq:popu-budworm has the sign of $r - R(x)$ on $(0, q)$, and it is negative above $q$. Near $0$ it is positive, since $R(x) \to 0 < r$, so $0$ repels. By the proof of @thm:popu-budworm-cusp, $R$ maps $(0, x_1]$ increasingly onto $(0, r_+]$, $[x_1, x_2]$ decreasingly onto $[r_-, r_+]$, and $[x_2, q)$ increasingly onto $[r_-, \infty)$. So for $r < r_+$ the first piece has one solution $a < x_1$ of $R(a) = r$, and for $r > r_-$ the third piece has one solution $c > x_2$. Since $R$ increases through $a$ and through $c$, the sign of $r - R$ changes from positive to negative there, so both attract by @thm:foe-phase-line. For $r_- < r < r_+$ the middle piece has one solution $b$, and $R$ decreases through it, so the sign changes from negative to positive, and $b$ repels.
:::

The model shows a [[hysteresis|hysteresis]] loop. Let the forest grow, so that $r$ rises slowly past $r_+$ while $q$ stays fixed. The refuge $a$ and the middle equilibrium $b$ meet at $x_1$ and vanish in a [[saddle-node-bifurcation|saddle-node bifurcation]]. The larvae then grow to the outbreak $c > x_2$, a jump of at least $x_2 - x_1$. When the larvae have stripped the trees and $r$ falls back, the outbreak persists until $r$ drops below $r_-$.

::: example ex:popu-budworm (The wedge at q = 10)
For $q = 10$ the equation $Q(x) = q$ is $x^3 - 5x^2 + 5 = 0$, with the roots $x_1 = 1.1378$ and $x_2 = 4.7813$ above $1$. Then $r_+ = F(x_1) = 0.5595$ and $r_- = F(x_2) = 0.3840$ (@fig:popu-cusp). Take $r = 1/2$, inside the wedge. The equilibria solve $r(q - x)(1 + x^2) = qx$, which here is
$$ x^3 - 10 x^2 + 21 x - 10 = (x - 2)(x^2 - 8x + 5) = 0 . $$
So $a = 4 - \sqrt{11} = 0.6834$, $b = 2$ and $c = 4 + \sqrt{11} = 7.3166$. The functions `FoldPoints` and `Equilibria` of the examples compute these numbers.
:::

::: figure fig:popu-cusp {fig=c23-popu-cusp width=0.8}
The fold curve @eq:popu-fold of the budworm model in the plane of $q$ and $r$. The two branches start at the cusp $(3\sqrt3, 3\sqrt3/8) \approx (5.20, 0.65)$. Inside the wedge the model has three positive equilibria. At $q = 10$ the wedge runs from $r_- = 0.384$ to $r_+ = 0.560$.
:::

::: pitfall pit:popu-hysteresis (Undoing the cause does not undo the outbreak)
Take $q = 10$, and let $r$ rise from $0.5$ to $0.57$, past $r_+ = 0.5595$. The larvae leave the refuge near $0.68$ and settle near the outbreak level. Now return $r$ to $0.5$. The state is still above $b = 2$, so by @cor:popu-outbreak it goes to $c = 7.3166$, not to $a = 0.6834$. To end the outbreak, $r$ must fall below $0.384$. The conclusion "the same constants give the same state" holds only where the equilibrium is unique, that is, outside the wedge.
:::

::: check chk:popu-budworm
1. Show that for $q = 5$ the budworm model has exactly one positive equilibrium for every $r > 0$.
2. Check that the point $x = 2$ of the fold curve gives $q = 16/3$ and $r = 16/25$, and that this point lies on the branch $r_-$.
3. For $q = 10$ and $r = 1/2$, decide whether a population of 3 larvae grows or shrinks.
:::
