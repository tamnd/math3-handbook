---
title: Long-time behaviour
---

@thm:osm-convergence bounds the error on a fixed interval $[t_0, T]$, and the bound grows like $e^{\Lambda T}$. Orbits of planets, molecules in a simulation and the pendulum of @fig:osm-pendulum must be followed over thousands of periods. Over such times the order of a method is not the only question. It also matters whether the method keeps the quantities that the equation keeps.

## The energy of the oscillator

Take the harmonic oscillator $y_1' = y_2$, $y_2' = -y_1$, with the energy $E = \frac{1}{2} (y_1^{2} + y_2^{2})$. Its solutions are circles, and $E$ is constant. Write $y = y_1 + i y_2$ as a complex number, so the equation is $y' = -i y$. Every method of this chapter becomes $y_{n + 1} = R(-ih) \, y_n$ with the function $R$ of the test equation $y' = \lambda y$, and the energy changes by the factor $\lvert R(-ih) \rvert^{2}$ in each step.

- *Euler's method:* $R(z) = 1 + z$, and $\lvert 1 - ih \rvert^{2} = 1 + h^{2}$. The energy grows by the factor $1 + h^{2}$ in each step.
- *The classical Runge-Kutta method:* $R(z) = 1 + z + \frac{1}{2} z^{2} + \frac{1}{6} z^{3} + \frac{1}{24} z^{4}$. A computation gives $\lvert R(-ih) \rvert^{2} = 1 - \frac{1}{72} h^{6} + \frac{1}{576} h^{8}$. The energy falls slowly.
- *The trapezoidal method:* $R(z) = (1 + \frac{1}{2} z) / (1 - \frac{1}{2} z)$, and $\lvert R(-ih) \rvert = 1$, because numerator and denominator are complex conjugates. The energy stays exactly constant (@exr:osm-trapezoid-energy).

@fig:osm-energy shows the relative energy error over 1,000 periods with 100 steps per period, $h = 2\pi/100$. Euler's energy grows by $48$ percent in the first period and by a factor 50 in ten periods, since $(1 + h^{2})^{1000} = e^{3.95}$. The RK4 error grows by $8.5 \cdot 10^{-8}$ per period, in proportion to time, to $8.5 \cdot 10^{-5}$ after 1,000 periods. The trapezoidal error stays at the rounding level. The fourth method, symplectic Euler, has a large error of $3$ percent that does not grow at all.

::: figure fig:osm-energy {fig=c1-osm-energy width=0.8}
The largest relative energy error $\lvert E_n / E_0 - 1 \rvert$ in each period for the harmonic oscillator, with 100 steps per period over 1,000 periods, on logarithmic scales. Euler's method leaves the plot after 10 periods, and the error of the classical Runge-Kutta method grows in proportion to time. The symplectic Euler method stays near $0.03$, and the trapezoidal method at the rounding level.
:::

The difference between RK4 and the trapezoidal method is a matter of structure, not of order: the trapezoidal method has order 2, and its energy is exact.

## The symplectic Euler method

Write a mechanical system as $q' = p$, $p' = F(q)$, with the position $q$ and the momentum $p$; for the oscillator $F(q) = -q$. The [symplectic Euler method]{.idx} updates the two parts one after the other, each with the newest values:
$$ p_{n + 1} = p_n + h F(q_n) , \qquad q_{n + 1} = q_n + h p_{n + 1} . $$ {#eq:osm-symplectic-euler}
It is explicit, it costs one evaluation of $F$ per step, and it has order 1, like Euler's method.

```go file=examples/C1/ode/ode.go region=symplectic-euler
p1 := axpy(p, h, force(q)) // p_{n+1} = p_n + h F(q_n)
q1 := axpy(q, h, p1)       // q_{n+1} = q_n + h p_{n+1}
return q1, p1
```

For the oscillator it keeps a nearby energy exactly. Let $\tilde E = \frac{1}{2} (p^{2} + q^{2} - h p q)$. From $p_n = p_{n + 1} + h q_n$ and $q_{n + 1} = q_n + h p_{n + 1}$,
$$ p_n^{2} + q_n^{2} - h p_n q_n = p_{n + 1}^{2} + h p_{n + 1} q_n + q_n^{2} = p_{n + 1}^{2} + q_{n + 1}^{2} - h p_{n + 1} q_{n + 1} , $$
where the last step uses $q_{n + 1} (q_{n + 1} - h p_{n + 1}) = q_{n + 1} q_n = q_n^{2} + h p_{n + 1} q_n$. So $\tilde E$ is constant along the computed points. Since $\lvert pq \rvert \le E$, the true energy satisfies $\lvert E_n - \tilde E \rvert \le \frac{1}{2} h E_n$. Here $E_0 = \tilde E$, since $p_0 = 0$, so $E_n (1 - \frac{1}{2} h) \le E_0$, and the relative energy error stays below $h / (2 - h) = 0.032$ for all time, as @fig:osm-energy shows. The computed points lie on an ellipse close to the circle, and they never leave it.

This is not special to the oscillator. A method is [symplectic]{.idx} if each step preserves areas in the phase plane, and more generally the symplectic form of a Hamiltonian system. For such methods with a fixed step, the theory of backward error analysis shows that the computed points are close to the exact solution of a modified Hamiltonian system. The energy error then stays of size $h^{p}$ over times that grow exponentially in $1/h$ [@hairer2006]. The study of methods that keep such structures is called [geometric integration]{.idx}. The symplectic Euler method, the Störmer-Verlet method of order 2 and certain implicit Runge-Kutta methods are symplectic; explicit Runge-Kutta methods such as RK4 are not.

::: pitfall pit:osm-adaptive-structure
Step size control as in @sec:osm-step-control destroys the long-time behaviour of a symplectic method: with steps that change according to the solution, the energy error drifts again. For long simulations of mechanical systems, programs use a symplectic method with a fixed step, or special variable step techniques [@hairer2006].
:::

::: check chk:osm-long-time
1. By which factor does Euler's method with $h = 0.01$ change the energy of the oscillator in 1,000 steps?
2. Compute $\lvert R(-ih) \rvert$ for the implicit Euler method. Does its energy grow or decay?
3. For the symplectic Euler method on the oscillator, show that $p_{n + 1}^{2} + q_{n + 1}^{2} \ne p_n^{2} + q_n^{2}$ in general, starting from $(q_0, p_0) = (1, 0)$.
:::
