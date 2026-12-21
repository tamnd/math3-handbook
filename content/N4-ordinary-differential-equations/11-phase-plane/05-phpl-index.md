---
title: The index of a closed curve
---

Walk once around a closed curve and watch the arrow of the field. When you come back to the start the arrow points the same way as before, so it has turned by an integer number of full turns. Poincaré called this number the index of the curve. It does not change when the curve moves, as long as it does not pass an equilibrium. So it detects equilibria inside a curve, and @sec:phpl-equilibrium-index shows that it detects the equilibria inside a closed orbit.

In this section and the next we identify $\mathbb{R}^2$ with $\mathbb{C}$ when it helps, and we write $S^1$ for the unit circle. A closed curve is a continuous map $\gamma \colon [0, 1] \to \mathbb{R}^2$ with $\gamma(0) = \gamma(1)$.

## A continuous angle

The angle of a point of $S^1$ is defined only up to a multiple of $2\pi$. Along a path the choice can be made continuous, and then it is unique up to the start. For piecewise smooth curves the proof of @thm:winding-integer in N2 builds this angle as a line integral of the angle field. We need it for continuous curves, and the proof is shorter.

::: lemma lem:phpl-lift (A continuous angle)
Let $u \colon [0, 1] \to S^1$ be continuous and let $\theta_0$ be a number with $u(0) = (\cos\theta_0, \sin\theta_0)$. There is exactly one continuous $\theta \colon [0, 1] \to \mathbb{R}$ with $\theta(0) = \theta_0$ and $u(s) = (\cos\theta(s), \sin\theta(s))$ for all $s$.
:::

::: proof
For two points $v, w$ of $S^1$ with $w \ne -v$, let $\angle(v, w) \in (-\pi, \pi)$ be the angle from $v$ to $w$. It is $\operatorname{atan2}$ of the cross product $v_1 w_2 - v_2 w_1$ and the dot product $v \cdot w$, and it is continuous where $w \ne -v$. The map $u$ is uniformly continuous, so there is an $n$ with $|u(s) - u(s')| < 2$ when $|s - s'| \le 1/n$. Then $u(s') \ne -u(s)$ for such $s$, $s'$. Let $s_k = k/n$. Define $\theta(s) = \theta(s_k) + \angle(u(s_k), u(s))$ for $s_k \le s \le s_{k+1}$, step by step for $k = 0, 1, \dots, n - 1$. This $\theta$ is continuous, and it is an angle of $u(s)$ since rotating $u(s_k)$ by $\angle(u(s_k), u(s))$ gives $u(s)$.

If $\theta$ and $\tilde\theta$ are two such functions, then $(\theta - \tilde\theta)/(2\pi)$ is continuous with integer values, so it is constant, and it is $0$ at $s = 0$.
:::

::: definition def:phpl-index-curve (Index of a curve)
Let $\gamma$ be a closed curve in $W$ on which the field $\mathbf{f}$ has no zero. Let $\theta$ be a continuous angle of $u = \mathbf{f} \circ \gamma / \lVert \mathbf{f} \circ \gamma \rVert$. The **index of a curve** $\gamma$ with respect to $\mathbf{f}$ is
$$ I_{\mathbf{f}}(\gamma) = \frac{\theta(1) - \theta(0)}{2\pi} . $$ {#eq:phpl-index}
:::

::: lean def:phpl-index-curve
:::

Since $u(1) = u(0)$, the index is an integer. By the uniqueness in @lem:phpl-lift, a change of $\theta_0$ by $2\pi k$ adds $2\pi k$ to all of $\theta$, so the index does not depend on it. The same definition gives the winding number of any closed curve $\alpha$ in $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$ about the origin, with $u = \alpha / \lVert \alpha \rVert$. So $I_{\mathbf{f}}(\gamma)$ is the winding number of the curve $\mathbf{f} \circ \gamma$ about $\mathbf{0}$, and when this curve is piecewise smooth it is the [[winding-number]] $w(\mathbf{f} \circ \gamma, \mathbf{0})$ of @def:winding-number, by the proof of @thm:winding-integer. @fig:phpl-index-curve shows both pictures for the field $\mathbf{f}(z) = z^2$ and the unit circle: as $\gamma$ goes around once, $\mathbf{f} \circ \gamma$ goes around twice, and the index is $2$.

::: figure fig:phpl-index-curve {fig=n4-phpl-index-curve panels=2 width=1.0}
(a) The field $\mathbf{f}(x, y) = (x^2 - y^2, \, 2xy)$, that is $z \mapsto z^2$, at $16$ points of the unit circle, numbered from $(1, 0)$ counterclockwise. (b) The same arrows drawn from the origin, with the same numbers. The tips run twice around the origin while the points run once around the circle, so the index of the circle is $2$.
:::

When $\gamma$ is piecewise $C^1$ and $\mathbf{f}$ is of class $C^1$, the integral @eq:li-winding of N2 for the curve $\mathbf{f} \circ \gamma$ gives a formula. Write $F = f \circ \gamma$ and $G = g \circ \gamma$. Then
$$ I_{\mathbf{f}}(\gamma) = \frac{1}{2\pi} \int_0^1 \frac{F G' - G F'}{F^2 + G^2} \, ds = \frac{1}{2\pi} \oint_\gamma \frac{f \, dg - g \, df}{f^2 + g^2} . $$ {#eq:phpl-index-integral}
In the last form $df$ and $dg$ are the differentials of $f$ and $g$ on $W$, and the integral is the line integral of N2 along $\gamma$.

## Invariance

Two closed curves in $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$ that stay close, compared with their distance from the origin, wind equally often. Think of a person who walks around a tree with a dog on a leash: if the leash is shorter than the distance of the person from the tree, the dog goes around the tree as often as the person.

::: lemma lem:phpl-dog (The dog on a leash)
Let $\alpha$ and $\beta$ be closed curves in $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$ with $\lVert \beta(s) - \alpha(s) \rVert < \lVert \alpha(s) \rVert$ for all $s$. Then $\alpha$ and $\beta$ have the same winding number about $\mathbf{0}$.
:::

::: proof
In complex notation let $w = \beta / \alpha = 1 + (\beta - \alpha)/\alpha$. Then $|w(s) - 1| < 1$, so $w(s)$ lies in the right half plane. Its principal argument $\arg w(s) \in (-\pi/2, \pi/2)$ is continuous in $s$, and $\arg w(1) = \arg w(0)$ since $w(1) = w(0)$. If $\theta$ is a continuous angle of $\alpha$, then $\theta + \arg w$ is a continuous angle of $\beta = \alpha w$. The two angles change by the same amount from $s = 0$ to $s = 1$.
:::

::: theorem thm:phpl-index-homotopy (The index is invariant)
Let $F \colon [0, 1] \times [0, 1] \to \mathbb{R}^2 \setminus \{ \mathbf{0} \}$ be continuous with $F(0, \lambda) = F(1, \lambda)$ for all $\lambda$. Then the winding number of the closed curve $F(\cdot, \lambda)$ about $\mathbf{0}$ does not depend on $\lambda$. In particular:

1. if $H \colon [0, 1] \times [0, 1] \to W$ is continuous, each $H(\cdot, \lambda)$ is a closed curve and $\mathbf{f}$ has no zero on the image of $H$, then $I_{\mathbf{f}}(H(\cdot, 0)) = I_{\mathbf{f}}(H(\cdot, 1))$;
2. if $\mathbf{f}$ and $\mathbf{g}$ are continuous fields with no zero on a closed curve $\gamma$ that never point in opposite directions at a point of $\gamma$, then $I_{\mathbf{f}}(\gamma) = I_{\mathbf{g}}(\gamma)$.
:::

::: proof
The square is compact, so $\lVert F \rVert$ has a minimum $m > 0$ and $F$ is uniformly continuous. Choose $N$ such that $\lVert F(s, \lambda) - F(s, \mu) \rVert < m$ when $|\lambda - \mu| \le 1/N$. By @lem:phpl-dog the curves $F(\cdot, k/N)$ and $F(\cdot, (k + 1)/N)$ have the same winding number for each $k$, and so all of them have the same.

For 1, take $F(s, \lambda) = \mathbf{f}(H(s, \lambda))$. For 2, take $F(s, \lambda) = (1 - \lambda) \mathbf{f}(\gamma(s)) + \lambda \mathbf{g}(\gamma(s))$. It is never $\mathbf{0}$: a zero with $0 < \lambda < 1$ would make $\mathbf{g}(\gamma(s))$ a negative multiple of $\mathbf{f}(\gamma(s))$.
:::

::: corollary cor:phpl-index-disc (A nonzero index needs an equilibrium)
Let the closed disc $D$ of radius $r$ about $\mathbf{c}$ lie in $W$, and let $\gamma(s) = \mathbf{c} + r(\cos 2\pi s, \sin 2\pi s)$ be its boundary. If $I_{\mathbf{f}}(\gamma) \ne 0$, then $\mathbf{f}$ has a zero in $D$.
:::

::: proof
If $\mathbf{f}$ had no zero in $D$, then $H(s, \lambda) = \mathbf{c} + (1 - \lambda) r (\cos 2\pi s, \sin 2\pi s)$ would satisfy part 1 of @thm:phpl-index-homotopy. The curve $H(\cdot, 1)$ is constant, and so is its angle. So $I_{\mathbf{f}}(\gamma) = 0$.
:::

## The index of a closed level curve

The continuous angle also completes the claim of Chapter 3 that @prop:phpl-period proved for conservative systems.

::: proposition prop:phpl-closed-level (A closed level curve is one orbit)
Let $C \subset W$ be compact and invariant, and let $h \colon C \to S^1$ be a homeomorphism. If $C$ contains no equilibrium, then $C$ is one periodic orbit.
:::

::: proof
Let $\mathbf{x}$ be a solution in $C$. It exists for all time by @thm:exu-blowup. By @lem:phpl-lift, applied on each interval $[-n, n]$, the map $h \circ \mathbf{x}$ has a continuous angle $\theta$ on $\mathbb{R}$. If $\mathbf{x}$ is not periodic, it is injective, and so is $\theta$, since equal angles give equal points. A continuous injective function on $\mathbb{R}$ is strictly monotone, say increasing. If $\theta$ is bounded above, then $\theta(t)$ converges as $t \to \infty$, so $\mathbf{x}(t)$ converges to a point of $C$, which is an equilibrium (@sec:phpl-nullclines), a contradiction. If $\theta$ is unbounded, it takes the values $\theta(0)$ and $\theta(0) + 2\pi$, and $\mathbf{x}$ is not injective, again a contradiction. So $\mathbf{x}$ is periodic. Let $T$ be its smallest period. Then $\theta$ is injective and so strictly monotone on $[0, T)$, hence $\theta(T) \ne \theta(0)$, and $\theta(T) - \theta(0)$ is a nonzero multiple of $2\pi$. By the intermediate value theorem $\theta$ takes all values between them, so the orbit is all of $C$.
:::

A component of a level set of a first integral that is a closed curve satisfies the hypothesis, if it is isolated from the rest of the level set as in the proof of @prop:phpl-period.

## The index computed

A program cannot follow a continuous angle, but it can add small turns. Take points $\mathbf{p}_0, \dots, \mathbf{p}_{n-1}$ in order on the curve, with $\mathbf{p}_n = \mathbf{p}_0$, and add the angles from $\mathbf{f}(\mathbf{p}_k)$ to $\mathbf{f}(\mathbf{p}_{k+1})$. If between neighbouring points the field turns by less than $\pi$, each term is the true change of the continuous angle, and the sum is $2\pi$ times the index.

::: algorithm alg:phpl-index (The index of a polygon)
1. input: the field $\mathbf{f}$ and points $\mathbf{p}_0, \dots, \mathbf{p}_{n-1}$ on a closed curve, in order
2. $S \leftarrow 0$
3. for $k = 0, 1, \dots, n - 1$, with $\mathbf{p}_n = \mathbf{p}_0$:
4. $\quad$ $\mathbf{a} \leftarrow \mathbf{f}(\mathbf{p}_k)$, $\mathbf{b} \leftarrow \mathbf{f}(\mathbf{p}_{k+1})$; if $\mathbf{a} = \mathbf{0}$, stop with an error
5. $\quad$ $\delta \leftarrow \operatorname{atan2}(a_1 b_2 - a_2 b_1, \, \mathbf{a} \cdot \mathbf{b})$; if $|\delta| > \pi/2$, stop and ask for more points
6. $\quad$ $S \leftarrow S + \delta$
7. return $S / (2\pi)$
:::

The function `Index` of the package `phase` follows the algorithm.

```go file=examples/N4/phase/phase.go region=index
n := len(pts)
total := 0.0
for k := 0; k < n; k++ {
    a := f(0, pts[k][:])
    b := f(0, pts[(k+1)%n][:])
    if a[0] == 0 && a[1] == 0 {
        return 0, ErrZero
    }
    cross := a[0]*b[1] - a[1]*b[0]
    dot := a[0]*b[0] + a[1]*b[1]
    turn := math.Atan2(cross, dot)
    if math.Abs(turn) > MaxTurn {
        return 0, ErrCoarse
    }
    total += turn
}
return total / (2 * math.Pi), nil
```

The test of step 5 is a safeguard and not a proof. The field could turn once around between two points and back to almost the same direction, and the sum would miss the full turn. With $64$ points on the unit circle the program returns $2$ for $z^2$, $-1$ for the saddle $(x, -y)$ and $1$ for each of the fields $z$, $iz$ and $-z$.

::: pitfall pit:phpl-index-coarse (Too few points)
For the field $z^5$ on the unit circle the field turns by $5 \cdot 2\pi/n$ between neighbouring points. With $n = 8$ points each turn is $5\pi/4$, more than $\pi$, and the sum of the principal angles gives $-3$ in place of $5$. The test of step 5 stops the program here. Use enough points that the field turns by a small angle between them, and check that the result stays the same when $n$ doubles.
:::

::: check chk:phpl-index
1. What is the index of the unit circle with respect to the field $\mathbf{f}(z) = \bar z$, that is $(x, -y)$?
2. The field $\mathbf{f}$ has no zero on the closed disc $D$. What is the index of its boundary circle?
3. Two fields $\mathbf{f}$ and $\mathbf{g}$ satisfy $\mathbf{f} \cdot \mathbf{g} > 0$ on a closed curve $\gamma$. Why is $I_{\mathbf{f}}(\gamma) = I_{\mathbf{g}}(\gamma)$?
:::
