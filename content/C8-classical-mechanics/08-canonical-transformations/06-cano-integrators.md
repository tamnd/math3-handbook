---
title: Symplectic integrators
---

The flow of a Hamiltonian system is a family of canonical maps. A computer method replaces the flow over a short time $h$ by a simpler map. We now make methods whose step is a canonical map.

## Two methods

We treat separable functions $H(q, p) = T(p) + U(q)$. Then Hamilton's equations are $q' = \nabla T(p)$ and $p' = -\nabla U(q)$. The two parts are the drift and the kick of @ex:cano-shears, and the flow of each part has a simple formula.

::: definition def:cano-symplectic-euler (Symplectic Euler method)
The step of the **symplectic Euler method** with $h > 0$ is $(q, p) \mapsto (q_+, p_+)$ with
$$ p_+ = p - h\nabla U(q) , \qquad q_+ = q + h\nabla T(p_+) . $$ {#eq:cano-symplectic-euler}
:::

::: lean def:cano-symplectic-euler
:::

The only difference from Euler's method (@alg:euler-method) is that the second formula uses the new momentum. There is a second version, which first changes $q$ and then uses the new position in the kick. In this chapter the numbers belong to @eq:cano-symplectic-euler.

::: definition def:cano-stormer-verlet (Störmer-Verlet method)
The step of the **Störmer-Verlet method** with $h > 0$ is
$$ p_{1/2} = p - \frac{h}{2}\nabla U(q) , \qquad q_+ = q + h\nabla T(p_{1/2}) , \qquad p_+ = p_{1/2} - \frac{h}{2}\nabla U(q_+) . $$ {#eq:cano-verlet}
:::

::: lean def:cano-stormer-verlet
:::

The method is also called the leapfrog method. A one-step method is a **symplectic integrator** if each step for a Hamiltonian system is a canonical map, on the open set where the step is defined.

::: algorithm alg:cano-symplectic-euler (One step of the symplectic Euler method)
1. input: $\nabla T$, $\nabla U$, a state $(q, p)$ and a step $h > 0$
2. replace $p$ by $p - h\nabla U(q)$
3. replace $q$ by $q + h\nabla T(p)$
4. return $(q, p)$
:::

```go file=examples/C8/symplectic/symplectic.go region=euler
n := len(z) / 2
w := append([]float64(nil), z...)
q, p := w[:n], w[n:]
for i, g := range gradU(q) {
    p[i] -= h * g
}
for i, v := range gradT(p) {
    q[i] += h * v
}
return w
```

::: algorithm alg:cano-stormer-verlet (One step of the Störmer-Verlet method)
1. input: $\nabla T$, $\nabla U$, a state $(q, p)$ and a step $h > 0$
2. replace $p$ by $p - \frac{h}{2}\nabla U(q)$
3. replace $q$ by $q + h\nabla T(p)$
4. replace $p$ by $p - \frac{h}{2}\nabla U(q)$
5. return $(q, p)$
:::

```go file=examples/C8/symplectic/symplectic.go region=verlet
n := len(z) / 2
w := append([]float64(nil), z...)
q, p := w[:n], w[n:]
for i, g := range gradU(q) {
    p[i] -= h / 2 * g
}
for i, v := range gradT(p) {
    q[i] += h * v
}
for i, g := range gradU(q) {
    p[i] -= h / 2 * g
}
return w
```

Two gradients of $U$ appear in the last algorithm, but the second one is the first one of the next step. So a long run needs one new gradient for each step.

::: proposition prop:cano-euler-canonical (Symplectic Euler is canonical)
Let $U$ be smooth on an open set $W \subseteq \mathbb{R}^n$ and $T$ smooth on $\mathbb{R}^n$. For each $h$ the map @eq:cano-symplectic-euler is a canonical diffeomorphism from $W \times \mathbb{R}^n$ onto an open subset of $\mathbb{R}^{2n}$.
:::

::: lean prop:cano-euler-canonical
:::

You prove this in @exr:cano-euler-canonical.

::: proposition prop:cano-verlet-canonical (Störmer-Verlet is canonical)
With $U$ and $T$ as before, let $S_h$ be the step @eq:cano-verlet on the open set of all $(q, p) \in W \times \mathbb{R}^n$ with $q_+ \in W$. Then $S_h$ is a canonical diffeomorphism onto its image, and its inverse is $S_{-h}$, the same formula with $-h$ in place of $h$.
:::

::: lean prop:cano-verlet-canonical
:::

You prove this in @exr:cano-verlet-composition. Compare the explicit Euler step for $n = 1$, $(q + hT'(p), p - hU'(q))$. Its derivative has the determinant $1 + h^2T''(p)U''(q)$. For the pendulum this is $1 + h^2\cos q$, which is not $1$. Near the stable rest point each step makes areas larger.

## The pendulum for a long time

::: example ex:cano-pendulum-energy (Four methods on the pendulum)
Let $H = \frac12p^2 - \cos q$, with the start $q(0) = 1$, $p(0) = 0$. The table gives the largest value of $\lvert H(q_k, p_k) - H(q_0, p_0) \rvert$ over the steps up to the time $t$. RK4 is the classical Runge-Kutta method of @alg:foe-rk4.

| Method | $h$ | up to $t = 10$ | up to $t = 10^4$ |
| --- | --- | --- | --- |
| explicit Euler | $0.1$ | $0.540$ | more than $100$ |
| explicit Euler | $0.2$ | $1.32$ | more than $100$ |
| symplectic Euler | $0.1$ | $0.0226$ | $0.0226$ |
| symplectic Euler | $0.2$ | $0.0473$ | $0.0473$ |
| Störmer-Verlet | $0.1$ | $0.00106$ | $0.00106$ |
| Störmer-Verlet | $0.2$ | $0.00424$ | $0.00425$ |
| RK4 | $0.1$ | $5.27 \cdot 10^{-7}$ | $4.58 \cdot 10^{-4}$ |
| RK4 | $0.2$ | $1.54 \cdot 10^{-5}$ | $1.44 \cdot 10^{-2}$ |
:::

@fig:cano-energy-error shows the growth of the errors, and it has three lessons.

- Explicit Euler gains energy. With $h = 0.2$ the computed energy is more than $1$ after $t = 14.6$. From then on the computed pendulum goes over the top, which the real one never does.
- RK4 is the most accurate method at first. But its energy error grows in proportion to $t$. With $h = 0.2$ it is larger than that of Störmer-Verlet at the end.
- For the two symplectic methods the error at $t = 10^4$ is the same as after the first few swings. With half the step, it is about one half for symplectic Euler and about one quarter for Störmer-Verlet.

::: figure fig:cano-energy-error {fig=c8-cano-energy-error width=1.0}
The largest energy error up to the time $t$ for the pendulum with $q(0) = 1$, $p(0) = 0$ and $h = 0.2$, on logarithmic scales. The error of RK4 grows along a line of slope $1$. The errors of the two symplectic methods stay level up to $t = 10^4$.
:::

That the error stays level up to $t = 10^4$ is an observation. The canonical property by itself does not prove it. @sec:cano-link-c1 says what is known. The computed energy is not constant either: it goes up and down during each swing. "Symplectic" means that $\omega$ is kept, not that $H$ is kept.

@fig:cano-verlet-phase compares whole orbits. The points of Störmer-Verlet stay near closed curves. The points of explicit Euler move outward and cross the separatrix.

::: figure fig:cano-verlet-phase {fig=c8-cano-verlet-phase width=1.0}
The pendulum with $h = 0.2$. The dashed curve is the separatrix. (a) Störmer-Verlet, 200 steps from $q = 0.5, 1, 1.5, 2, 2.5$ with $p = 0$. The points stay close to closed curves. (b) Explicit Euler, 100 steps from $q = 1$, $p = 0$. The points spiral outward, and the computed pendulum goes over the top.
:::

## A planet for a thousand periods

::: example ex:cano-kepler-verlet (The running Kepler orbit)
We take the orbit of @ex:nwtn-running-elements with $m = k = 1$, $\mathbf{q}(0) = (1, 0)$ and $\mathbf{p}(0) = (0, 1.2)$. It has $E = -0.28$, the eccentricity $0.44$ and the period $14.9933$. We compute $1000$ periods by Störmer-Verlet.

| Steps in a period | largest energy error | turn of the axis | distance after $10$ periods | after $1000$ periods |
| --- | --- | --- | --- | --- |
| $200$ | $4.45 \cdot 10^{-4}$ | $-3.09$ | $0.443$ | $1.59$ |
| $400$ | $1.11 \cdot 10^{-4}$ | $-0.774$ | $0.111$ | $3.20$ |

The energy error reaches its largest value in the first period and does not grow after that. The angular momentum is constant up to rounding. The reason is simple: a kick changes $\mathbf{p}$ by a multiple of $\mathbf{q}$, and a drift changes $\mathbf{q}$ by a multiple of $\mathbf{p}$. Neither changes $\mathbf{q} \times \mathbf{p}$.
:::

But the computed planet is not where the real planet is. The axis of the ellipse turns, clockwise in this example, by the angle in the table (in radians). The Runge-Lenz vector is not kept. The place on the orbit is also wrong: the last two columns give the Euclidean distance between the computed point and the exact one. After $1000$ periods this distance has the size of the orbit for both steps. So a symplectic method keeps the shape of the motion for a long time, but it does not give the right position. @fig:cano-kepler-verlet shows both facts.

::: figure fig:cano-kepler-verlet {fig=c8-cano-kepler-verlet width=1.0}
The running Kepler orbit by Störmer-Verlet with $200$ steps in a period. (a) The exact ellipse (dashed) and the computed periods $1$, $250$ and $500$. The axis turns clockwise. (b) The largest energy error in each period, for $1000$ periods. It stays below $4.5 \cdot 10^{-4}$.
:::

::: pitfall pit:cano-variable-step (Changing the step)
It is tempting to use a small step near the center and a large one far away. If $h$ depends on the state, the step is $z \mapsto S_{h(z)}(z)$. This map is in general not canonical, and the good behavior for long times can get lost. @alg:cano-stormer-verlet has a fixed $h$ for this reason.
:::

::: check chk:cano-integrators
1. Write one step of the symplectic Euler method for $H = \frac12(q^2 + p^2)$ as a matrix, and check its determinant.
2. Show that this step keeps the function $p^2 - hqp + q^2$ exactly.
3. For which $h > 0$ are the level curves of this function ellipses? What can happen to the points for larger $h$?
:::
