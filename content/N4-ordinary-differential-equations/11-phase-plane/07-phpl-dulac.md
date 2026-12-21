---
title: Ruling out periodic orbits
---

The index gave a first test: a closed orbit must surround equilibria whose indices add up to $1$. The test says nothing when the indices fit. The damped Duffing system @eq:phpl-duffing has a focus of index $1$ at $(1, 0)$, so the index allows a closed orbit around it, and also one around all three equilibria. Still, the portrait of @fig:phpl-duffing shows none, and friction suggests why: the energy is lost on every turn, so a solution cannot come back to where it started. This section turns that idea into two tests. The first one uses a function that decreases along solutions. The second one uses Green's theorem: along a closed orbit the field is tangent to the orbit, so its flux through the orbit is $0$, and the divergence inside must have both signs.

## Gradient systems

Let $V \colon W \to \mathbb{R}$ be of class $C^2$. The system $\mathbf{x}' = -\nabla V(\mathbf{x})$ is called a gradient system. Its solutions run downhill on the graph of $V$, across the level curves and in the direction where $V$ falls fastest.

::: proposition prop:phpl-gradient-no-cycle (Gradient systems have no closed orbits)
Let $V \colon W \to \mathbb{R}$ be of class $C^2$. Along each solution of $\mathbf{x}' = -\nabla V(\mathbf{x})$ that is not an equilibrium, $V$ decreases strictly. So the system has no closed orbit.
:::

::: proof
Let $\mathbf{x}$ be a solution. By the chain rule
$$ \frac{d}{dt} V(\mathbf{x}(t)) = \nabla V(\mathbf{x}(t)) \cdot \mathbf{x}'(t) = - \lVert \mathbf{x}'(t) \rVert^2 . $$
If $\mathbf{x}'(t_0) = \mathbf{0}$ for some $t_0$, then $\mathbf{x}(t_0)$ is an equilibrium, and by uniqueness $\mathbf{x}$ is constant. So for a solution that is not an equilibrium the derivative is negative at every time, and $V(\mathbf{x}(t))$ decreases strictly. If such a solution had a period $T > 0$, then $V(\mathbf{x}(T)) = V(\mathbf{x}(0))$, which contradicts the strict decrease.
:::

::: lean prop:phpl-gradient-no-cycle
:::

The proof does not use the plane, and the result holds in $\mathbb{R}^n$. To recognize a gradient system, recall from N2 that on a star-shaped open set a field of class $C^1$ is a gradient exactly when its scalar curl is $0$ (@prop:li-conservative-closed, @thm:poincare-lemma). So when $W$ is star-shaped, the system @eq:phpl-system is a gradient system if and only if $\partial f / \partial y = \partial g / \partial x$ on $W$.

::: example ex:phpl-gradient (A gradient system and a conservative one)
The system $x' = -2x - 2xy$, $y' = -x^2 - 2y$ on $\mathbb{R}^2$ has $\partial f / \partial y = -2x = \partial g / \partial x$. Indeed it is $-\nabla V$ for $V(x, y) = x^2 y + x^2 + y^2$, and by @prop:phpl-gradient-no-cycle it has no closed orbit. Its equilibria are the minimum $(0, 0)$ of $V$, a stable node, and the saddles $(\pm \sqrt2, -1)$. The pendulum $x' = y$, $y' = -\sin x$ is not a gradient system: here $\partial f / \partial y = 1$ and $\partial g / \partial x = -\cos x$. Its field is tangent to the level curves of the energy, where a gradient field would cross them at a right angle, and it has many closed orbits.
:::

## The criterion of Bendixson and Dulac

Let $\Gamma$ be a closed orbit and let $R$ be $\Gamma$ together with its inside. At each point of $\Gamma$ the field $\mathbf{f}$ is the velocity of a solution, so it is tangent to $\Gamma$ and its component along the outer normal $\mathbf{n}$ is $0$. By Green's theorem in flux form (@prop:green-flux-form)
$$ \iint_R \operatorname{div} \mathbf{f} \, dA = \int_\Gamma \mathbf{f} \cdot \mathbf{n} \, ds = 0 . $$ {#eq:phpl-flux-zero}
So $\operatorname{div} \mathbf{f} = \partial f / \partial x + \partial g / \partial y$ cannot be positive on all of $R$, nor negative on all of it. Bendixson stated this test in 1901. Dulac noticed that the orbits do not change when the field is multiplied by a positive function, while the divergence does. That freedom makes the test much stronger.

::: definition def:phpl-dulac (Dulac function)
Let $D \subseteq W$ be open. A function $B \colon D \to \mathbb{R}$ of class $C^1$ is a **Dulac function** for $\mathbf{f}$ on $D$ if
$$ \operatorname{div} (B \mathbf{f}) = \frac{\partial (B f)}{\partial x} + \frac{\partial (B g)}{\partial y} $$
is $\ge 0$ at every point of $D$ or $\le 0$ at every point of $D$, and is not identically $0$ on any nonempty open subset of $D$.
:::

::: lean def:phpl-dulac
:::

The constant $B = 1$ is a Dulac function on $D$ when $\operatorname{div} \mathbf{f}$ has one sign there. The condition on open subsets allows $\operatorname{div}(B \mathbf{f})$ to vanish on a curve or at a few points.

::: theorem thm:phpl-dulac (The criterion of Bendixson and Dulac)
Let $D \subseteq W$ be an open set such that the inside of every simple closed curve in $D$ lies in $D$, and let $B$ be a Dulac function for $\mathbf{f}$ on $D$. Then no closed orbit of @eq:phpl-system lies in $D$.
:::

::: proof
Suppose that a closed orbit $\Gamma$ lies in $D$, and let $\mathbf{x}$ be a solution on it with the smallest period $T > 0$. On $[0, T]$ the solution is a simple closed curve of class $C^1$, and its tangent $\mathbf{x}'(t) = \mathbf{f}(\mathbf{x}(t))$ is never $\mathbf{0}$. Let $U$ be the inside of $\Gamma$ and $R = \Gamma \cup U$. By the hypothesis on $D$, $R \subseteq D$. The field $\mathbf{F} = B \mathbf{f}$ is of class $C^1$ on the open set $D$, so @prop:green-flux-form applies to it on $R$. At each point of $\Gamma$, $\mathbf{F}$ is a multiple of the tangent, so $\mathbf{F} \cdot \mathbf{n} = 0$, and
$$ \iint_R \operatorname{div} (B \mathbf{f}) \, dA = 0 . $$
Say $\operatorname{div}(B \mathbf{f}) \ge 0$ on $D$; the other case is the same with the signs reversed. The set $U$ is open and not empty, so by the definition there is a point $\mathbf{p} \in U$ with $\delta = \operatorname{div}(B \mathbf{f})(\mathbf{p}) > 0$. The divergence is continuous, so it is larger than $\delta / 2$ on a disc $K \subseteq U$ about $\mathbf{p}$. Then the integral over $R$ is at least $\frac{\delta}{2} \operatorname{area}(K) > 0$, a contradiction.
:::

The hypothesis on $D$ holds for every star-shaped open set, so for discs, half-planes, strips and quadrants. Indeed, let $D$ be star-shaped about $\mathbf{c}$, and let $\mathbf{q} \notin D$. If a point $\mathbf{q} + s(\mathbf{q} - \mathbf{c})$ with $s \ge 0$ lay in $D$, the segment from it to $\mathbf{c}$ would lie in $D$ and pass through $\mathbf{q}$. So the half-line from $\mathbf{q}$ away from $\mathbf{c}$ misses $D$, and with it every curve in $D$. An unbounded connected set that misses a simple closed curve lies in its outside, so $\mathbf{q}$ lies outside every simple closed curve in $D$.

::: example ex:phpl-dulac-duffing (Friction excludes cycles)
For the damped Duffing system @eq:phpl-duffing, $\operatorname{div} \mathbf{f} = \frac{\partial y}{\partial x} + \frac{\partial}{\partial y}\big( x - x^3 - \tfrac14 y \big) = -\tfrac14$. So $B = 1$ is a Dulac function on $\mathbb{R}^2$, and the system has no closed orbit at all. The same holds for $x'' + c x' + U'(x) = 0$ with any $c \ne 0$ and any $U$ of class $C^2$, since the divergence is $-c$.
:::

::: example ex:phpl-dulac-lv (The fragile cycles of Lotka and Volterra)
Let $a, b, c, d, e > 0$, and let the prey compete with itself:
$$ x' = x (a - e x - b y) , \qquad y' = y (-c + d x) . $$ {#eq:phpl-lv-logistic}
Here $\operatorname{div} \mathbf{f} = a - 2 e x - b y - c + d x$ has both signs in $Q$, and $B = 1$ does not help. Take $B(x, y) = 1 / (x y)$ on the open quadrant $Q$. Then $B \mathbf{f} = \big( (a - e x - b y) / y , \, (-c + d x) / x \big)$ and
$$ \operatorname{div} (B \mathbf{f}) = -\frac{e}{y} + 0 < 0 \quad \text{on } Q . $$
The quadrant is convex, so by @thm:phpl-dulac no closed orbit lies in $Q$. This is the claim of @pit:phpl-lv-fragile.
:::

The same function $B = 1 / (x y)$ gives no information for the Lotka-Volterra system @eq:phpl-lotka-volterra itself, which is the case $e = 0$: then $\operatorname{div}(B \mathbf{f}) = 0$ on all of $Q$, and the system has a closed orbit through every point of $Q$ except $\mathbf{p}$. The vanishing divergence is no accident. When $\operatorname{div}(B \mathbf{f}) = 0$ on a star-shaped set, the field $(-B g, B f)$ has scalar curl $0$, so it is the gradient of a function $H$ by @thm:poincare-lemma, and $H$ is a first integral: $\frac{d}{dt} H(\mathbf{x}) = -B g f + B f g = 0$. For $B = 1/(xy)$ this $H$ is, up to the sign, the function @eq:phpl-lv-integral.

For the competing species @eq:phpl-competition, the same $B = 1/(xy)$ gives $\operatorname{div}(B \mathbf{f}) = -1/y - 1/x < 0$ on $Q$, and again no closed orbit lies in $Q$. @ex:phpl-competition-no-cycle found this with the index. Dulac's test does not need to know the equilibria, and it works for $x' = x(a_1 - b_1 x - c_1 y)$, $y' = y(a_2 - b_2 x - c_2 y)$ with any $b_1, c_2 > 0$, also when the equilibrium in $Q$ is a node of index $1$.

No rule finds a Dulac function in general. For population models, where the axes are invariant, try $B = x^p y^q$ and choose the exponents to make the divergence simple. For an equation $x'' + h(x, x') = 0$, try $B = 1$ first and then $B = e^{k x}$ or $B = e^{k y}$.

## Where the test stops

The test of @thm:phpl-dulac holds on the region $D$ only, and many systems have a divergence that changes sign. Then the test still says where a closed orbit cannot lie, and that is often useful. @fig:phpl-dulac shows two cases.

::: example ex:phpl-van-der-pol-strip (The strip of van der Pol)
The van der Pol equation $x'' - \mu (1 - x^2) x' + x = 0$ with $\mu > 0$ is the system
$$ x' = y , \qquad y' = \mu (1 - x^2) y - x . $$ {#eq:phpl-van-der-pol}
Its divergence is $\mu (1 - x^2)$, which is positive on the strip $|x| < 1$. The strip is convex, so no closed orbit lies in it. The only equilibrium is $(0, 0)$, with the trace $\mu > 0$ and the determinant $1$, an unstable node or focus of index $1$. Chapter 12 proves that the system has a closed orbit, and states that it has only one. By this example the orbit must leave the strip, as the accent curve of @fig:phpl-dulac (a) does.
:::

::: figure fig:phpl-dulac {fig=n4-phpl-dulac panels=2 width=1.0}
Where the divergence has one sign. (a) The van der Pol system @eq:phpl-van-der-pol with $\mu = 1$: the divergence is positive on the shaded strip $|x| < 1$, and the closed orbit (accent) leaves the strip. (b) The system @eq:phpl-ring: the divergence $2 - 4 r^2$ is negative on the shaded ring $r > 1/\sqrt2$, and yet the unit circle (accent) is a closed orbit in it, since the ring has a hole.
:::

::: pitfall pit:phpl-dulac-holes (The region must have no holes)
The hypothesis on $D$ cannot be dropped. In polar coordinates the system
$$ x' = x (1 - x^2 - y^2) - y , \qquad y' = y (1 - x^2 - y^2) + x $$ {#eq:phpl-ring}
is $r' = r(1 - r^2)$, $\theta' = 1$, so the unit circle is a closed orbit, run counterclockwise. The divergence is $2 (1 - r^2) - 2 x^2 - 2 y^2 = 2 - 4 r^2$, which is negative on the ring $D = \{ r > 1/\sqrt2 \}$, and the unit circle lies in $D$. The proof breaks down because the inside of the circle contains the disc $r \le 1/\sqrt2$, which is not part of $D$, and there the divergence is positive. On a ring, what Green's theorem does give is at most one closed orbit around the hole (@exr:phpl-dulac-annulus).
:::

So we have three ways to exclude closed orbits: the index of the equilibria inside, a function that decreases along solutions, and Dulac's test. None of them proves that a closed orbit exists. That is the subject of Chapter 12, and the system @eq:phpl-ring, with its circle that attracts every orbit except the equilibrium, is the first example there.

::: check chk:phpl-dulac
1. Does $x' = y + x^3$, $y' = -x + y^3$ have a closed orbit?
2. Is $x' = y$, $y' = x$ a gradient system? Is $x' = y$, $y' = -x$ one?
3. Why does @thm:phpl-dulac with $B = 1/(xy)$ not rule out closed orbits of @eq:phpl-lotka-volterra?
:::
