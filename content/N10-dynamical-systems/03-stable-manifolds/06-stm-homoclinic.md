---
title: Homoclinic points
---

The stable and unstable manifolds of a saddle are invariant, and they can meet. For a flow in the plane they can only meet along whole orbits, so either they coincide along a loop or they do not meet. For a map they can cross at a single point, and then they must cross at infinitely many. Poincaré found this in 1889, while correcting his memoir on the three-body problem [@poincare1890]; the figure it forces is the homoclinic tangle.

## Homoclinic and heteroclinic points

::: definition def:stm-homoclinic-point (Homoclinic and heteroclinic points)
Let $p$ and $q$ be hyperbolic fixed points of a diffeomorphism $f$. A point $x \ne p$ of $W^u(p) \cap W^s(p)$ is a **homoclinic point** of $p$. A point of $W^u(p) \cap W^s(q)$ with $p \ne q$ is a **heteroclinic point** from $p$ to $q$. The same words are used for periodic points, with $f^k$ in place of $f$, and for equilibria and periodic orbits of flows.
:::

The orbit of a homoclinic point tends to $p$ in both directions of time, and the orbit of a heteroclinic point leaves $p$ and arrives at $q$. Both kinds of orbits are invariant, so if $x$ is a homoclinic point, so is every $f^k(x)$.

::: definition def:stm-transverse (Transverse intersection)
Two $C^1$ submanifolds $M$ and $N$ of $\mathbb{R}^n$ meet transversally at $x \in M \cap N$ if their tangent spaces span $\mathbb{R}^n$: $T_x M + T_x N = \mathbb{R}^n$. A homoclinic point $x$ is *transverse* if $W^u(p)$ and $W^s(p)$ meet transversally at $x$. Such a point is a **transverse intersection** of the two manifolds.
:::

In the plane, with two curves, transversality means that the tangent lines at $x$ are different, so the curves cross at an angle. A transverse intersection survives small perturbations: by the implicit function theorem, curves that are $C^1$ close to $M$ and $N$ still meet near $x$. A tangency can disappear.

For the pendulum $\theta'' + \sin\theta = 0$ the separatrix from the saddle $(-\pi, 0)$ to the saddle $(\pi, 0)$, which are the same point of the cylinder, is a homoclinic orbit of the flow. Along it $W^u$ and $W^s$ coincide, so the points of the separatrix are homoclinic points of the time-$2\pi$ map, but they are not transverse. A small periodic force can split the separatrix, and then the two manifolds of the Poincaré map cross.

::: proposition prop:stm-homoclinic-accumulates (Homoclinic points accumulate)
Let $x$ be a transverse homoclinic point of a saddle $p$ of a $C^1$ diffeomorphism $f$ of the plane. Then every $f^k(x)$, $k \in \mathbb{Z}$, is a transverse homoclinic point, these points are pairwise different, and $f^k(x) \to p$ as $k \to \infty$ and as $k \to -\infty$. In particular every neighbourhood of $p$ contains infinitely many transverse homoclinic points.
:::

::: proof
The sets $W^s(p)$ and $W^u(p)$ are invariant, so $f^k(x)$ lies in both. Near $f^k(x)$ the map $f^k$ carries the two curves through $x$ onto the two curves through $f^k(x)$, and their tangent lines by the invertible matrix $Df^k(x)$, which maps two different lines to two different lines. So $f^k(x)$ is transverse. If $f^j(x) = f^k(x)$ with $j < k$, then $x$ is periodic, and its orbit is a finite set whose points tend to $p$, so $x = p$, which a homoclinic point is not. The two limits hold because $x \in W^s(p)$ and $x \in W^u(p)$.
:::

The proposition has a consequence for the shape of the manifolds. Let $J$ be a short arc of $W^u(p)$ through $x$. The images $f^k(J)$ are arcs of $W^u(p)$ through the points $f^k(x)$, which approach $p$ along $W^s_{\mathrm{loc}}(p)$. Each $f^k(J)$ crosses $W^s_{\mathrm{loc}}(p)$ at an angle, and is stretched along the unstable direction. The *lambda lemma* makes this precise: the arcs $f^k(J)$ contain arcs that converge in the $C^1$ sense to the local unstable manifold [@palis1982]. So $W^u(p)$ comes back to accumulate on itself. Between two consecutive crossings it makes longer and longer excursions, folded back and forth across $W^s(p)$, and $W^s(p)$ does the same across $W^u(p)$. The picture of the two curves together is the **homoclinic tangle** (@fig:stm-homoclinic, @fig:stm-tangle). Chapter 9 shows that near a transverse homoclinic point some power of $f$ has a horseshoe, and so orbits that behave as randomly as coin tosses.

::: figure fig:stm-homoclinic {fig=n10-stm-homoclinic width=1.0}
The Poincaré map of the forced pendulum $\theta'' + \sin\theta = 0.2 \cos t$, from $t = 0$ to $t = 2\pi$, near the upper separatrix. The saddle sits at $\theta_s \approx 3.04$, close to the inverted position $\theta = \pi$, and appears again at $\theta_s - 2\pi$, the same point of the cylinder. A branch of its unstable manifold (accent) leaves it at the left and a branch of its stable manifold (grey) arrives at the right. They cross transversally at two homoclinic points, $x$ (open circle) and a second one (small dot). The multipliers of the saddle are about $531$ and $1/531$, so $f(x)$ and $f^{-1}(x)$ already lie within $0.06$ of the saddle. The later points $f^k(x)$ run into it along the stable manifold, and the earlier ones along the unstable manifold.
:::

## Melnikov's method

Whether the manifolds cross can be decided to first order in the size of the perturbation. Let
$$ x' = f(x) + \varepsilon \, g(x, t) $$ {#eq:stm-forced}
be a system in the plane, with $f$ Hamiltonian, $f = (\partial_y H, -\partial_x H)$, and $g$ of period $T$ in $t$. Suppose that for $\varepsilon = 0$ the system has a hyperbolic saddle $p_0$ and a homoclinic orbit $q_0(t)$ that tends to $p_0$ as $t \to \pm\infty$. For small $\varepsilon$ the time-$T$ map $P_\varepsilon$ from $t = 0$ to $t = T$ has a saddle $p_\varepsilon$ near $p_0$, by the implicit function theorem. Write $a \wedge b = a_1 b_2 - a_2 b_1$.

::: theorem thm:stm-melnikov (Melnikov's theorem)
The **Melnikov function**
$$ M(t_0) = \int_{-\infty}^{\infty} f\big( q_0(t) \big) \wedge g\big( q_0(t), t + t_0 \big) \, dt $$ {#eq:stm-melnikov}
has period $T$. If $M$ has a simple zero, that is $M(t_0) = 0 \ne M'(t_0)$, then for all small $\varepsilon \ne 0$ the stable and unstable manifolds of $p_\varepsilon$ for $P_\varepsilon$ cross transversally near the loop $q_0$. If $M$ has no zero, they do not meet near the loop.
:::

We do not prove the theorem; see [@guckenheimer1983, Section 4.5] and Melnikov's paper [@melnikov1963]. The idea is that the distance between the two manifolds near $q_0(-t_0)$, measured along the normal $f^\perp$, is $\varepsilon M(t_0) / \lVert f(q_0(0)) \rVert + O(\varepsilon^2)$. Since $f \wedge g = \nabla H \cdot g$, the integrand is the rate at which the force changes the energy $H$, and the integral is the total change of energy along the unperturbed loop. A simple zero of $M$ is a point where the distance changes sign, so the curves cross.

::: example ex:stm-duffing (The forced Duffing equation)
The equation $x'' = x - x^3 + \varepsilon(\gamma \cos\omega t - \delta x')$ is @eq:stm-forced with $f(x, y) = (y, \, x - x^3)$, $H = \frac12 y^2 - \frac12 x^2 + \frac14 x^4$ and $g = (0, \gamma\cos\omega t - \delta y)$. The saddle is $0$, and $q_0(t) = (\sqrt2 \operatorname{sech} t, \, -\sqrt2 \operatorname{sech} t \tanh t)$ is a homoclinic orbit. Here $f \wedge g = y(\gamma\cos\omega t - \delta y)$, so with $y_0(t) = -\sqrt2 \operatorname{sech} t \tanh t$
$$ M(t_0) = \gamma \int y_0(t) \cos\omega(t + t_0) \, dt - \delta \int y_0(t)^2 \, dt . $$
The second integral is $2 \int \operatorname{sech}^2 t \tanh^2 t \, dt = \frac43$. In the first, $y_0$ is odd, so only the term $-\sin\omega t \sin\omega t_0$ of the cosine survives, and $\int \operatorname{sech} t \tanh t \sin\omega t \, dt = \pi\omega \operatorname{sech}(\pi\omega/2)$ by residues. So
$$ M(t_0) = -\frac43 \delta + \sqrt2 \, \pi \gamma \omega \operatorname{sech}\frac{\pi\omega}{2} \, \sin\omega t_0 . $$ {#eq:stm-duffing-melnikov}
It has simple zeros exactly when
$$ \frac{\gamma}{\delta} > \frac{4 \cosh(\pi\omega/2)}{3\sqrt2 \, \pi\omega} , $$ {#eq:stm-duffing-threshold}
which for $\omega = 1$ is $\gamma/\delta > 0.7530$. Above this threshold the damped, forced Duffing oscillator has a homoclinic tangle (@fig:stm-melnikov).
:::

::: figure fig:stm-melnikov {fig=n10-stm-melnikov width=0.75}
The Melnikov function @eq:stm-duffing-melnikov of the forced Duffing equation with $\omega = 1$ and $\delta = 0.25$, over one period. For $\gamma = 0.3$ (accent), above the threshold $\gamma = 0.188$, it has two simple zeros (dots). For $\gamma = 0.15$ (black), below it, it has none. The open circles are values computed by @alg:stm-melnikov.
:::

The integral can also be computed numerically along the homoclinic orbit, which is the only way when $q_0$ has no formula.

::: algorithm alg:stm-melnikov (The Melnikov integral)
1. input: the field $f$, the force $g$, the homoclinic orbit $q_0$, a phase $t_0$, a cut-off time $T_c$ and a number $n$ of Simpson panels on each side
2. let $w(t) = f(q_0(t)) \wedge g(q_0(t), t + t_0)$ and $h = T_c / n$
3. return Simpson's sum $\frac h3 \big( w(-T_c) + 4 w(-T_c + h) + 2 w(-T_c + 2h) + \cdots + w(T_c) \big)$; the zeros of $M$ are found by bisection between sign changes on a grid of phases
:::

```go file=examples/N10/manifold/manifold.go region=melnikov
wedge := func(t float64) float64 {
    z := q(t)
    a, b := f(z), g(z, t+t0)
    return a[0]*b[1] - a[1]*b[0]
}
h := T / float64(n)
s := wedge(-T) + wedge(T)
for i := 1; i < 2*n; i++ {
    w := 2.0
    if i%2 == 1 {
        w = 4
    }
    s += w * wedge(-T+float64(i)*h)
}
return s * h / 3
```

The integrand decays like $e^{-|t|}$ along the loop, since $q_0(t)$ tends to the saddle at the rate of its eigenvalues, so $T_c = 40$ makes the truncation error negligible. With $n = 4000$ the package matches @eq:stm-duffing-melnikov to $10^{-10}$ and finds the zeros $t_0 = \arcsin s$ and $\pi - \arcsin s$, with $s = 0.6275$ for $\gamma = 0.3$. For the forced pendulum of @fig:stm-homoclinic, @exr:stm-pendulum-melnikov shows that $M$ has simple zeros for every nonzero force, so its separatrix always splits into a tangle (@fig:stm-tangle).

::: figure fig:stm-tangle {fig=n10-stm-tangle width=1.0}
The homoclinic tangle of the forced pendulum of @fig:stm-homoclinic, on one turn $\theta_s - 2\pi \le \theta \le \theta_s$ of the cylinder. Longer pieces of the unstable manifold (accent) and the stable manifold (grey) of the saddle (dots), for both separatrices. Each separatrix shows more than $40$ crossings. Each crossing is a homoclinic point, and the lobes between consecutive crossings stretch and fold as they approach the saddle.
:::

::: check chk:stm-homoclinic
1. Why can the stable and unstable manifolds of a saddle of a planar flow not cross transversally?
2. Show that $\int \operatorname{sech}^2 t \tanh^2 t \, dt = \frac23$ over $\mathbb{R}$, by the substitution $u = \tanh t$.
3. For $\omega = 2$, what ratio $\gamma/\delta$ does @eq:stm-duffing-threshold require?
:::
