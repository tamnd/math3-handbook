---
title: "Link: long-time integration"
---

C1 studies one-step methods by their order. This section puts the order beside the canonical property, and states why the energy error of a symplectic method stays small for a long time. The later chapters do not depend on it.

## Order and structure {#sec:cano-link-c1-drift link=C1}

The methods of @sec:cano-integrators are one-step methods (@def:osm-one-step). In the sense of @def:osm-order explicit Euler and symplectic Euler have order $1$, Störmer-Verlet has order $2$ and the classical Runge-Kutta method has order $4$ (@thm:osm-rk4-order).

@thm:osm-convergence bounds the error at a fixed time $T$ by a multiple of $h^r$ for a method of order $r$. The bound contains the factor $e^{\Lambda T}$. For $T = 10^4$ this factor is so large that the bound says nothing about the pendulum. It gives no reason why one method of low order should do better than another.

For a method of order $r$ the energy changes by at most $Ch^{r + 1}$ in one step, as long as the states stay in a compact set. So the error at the time $t$ is at most of the size $th^r$. A growth in proportion to $t$ is what we see for RK4 in @ex:cano-pendulum-energy. For the symplectic methods the changes cancel.

## The modified Hamiltonian

The idea of backward error analysis is to ask which equation the method solves better than the given one. For a symplectic integrator this equation is again Hamiltonian, at least near each point. For the two methods of this chapter the functions $H_j$ are defined wherever $H$ is. There is a formal power series
$$ \tilde{H} = H + hH_1 + h^2H_2 + \cdots $$ {#eq:cano-modified}
whose flow at the time $h$ agrees with the step in every power of $h$ [@hairer2006, Chapter IX]. The series does not converge in general. But if we cut it, we get a function that the method keeps much better than $H$. For symplectic Euler with $T = \frac12p^2$ and $n = 1$,
$$ \tilde{H} = H - \frac{h}{2}\,p\,U'(q) + O(h^2) . $$ {#eq:cano-modified-euler}
For the oscillator the first two terms are $\frac12(p^2 - hqp + q^2)$, and @chk:cano-integrators shows that the method keeps this function exactly. For Störmer-Verlet the odd terms are $0$. In @exr:cano-modified-hamiltonian you find $H_2$ for the pendulum:
$$ \tilde{H}_h = H + h^2\Bigl( \frac1{12}p^2\cos q - \frac1{24}\sin^2q \Bigr) . $$ {#eq:cano-modified-verlet}
One step changes $\tilde{H}_h$ by $O(h^5)$ only, uniformly on compact sets. So over a bounded time the change is $O(h^4)$. @fig:cano-backward-error shows the first case.

::: figure fig:cano-backward-error {fig=c8-cano-backward-error width=0.9}
Symplectic Euler for the pendulum with the large step $h = 0.5$: the first $400$ points from $q = 1$, $p = 0$. The dashed curve is the level of $H$ through the start. The solid curve is the level of $H - \frac{h}{2}p\sin q$. The computed points crowd into short arcs (accent), and these lie close to the solid curve.
:::

For the energy error this means: the points stay near a level of $\tilde{H}$, and there $H$ differs from a constant by $O(h^r)$. For long times one needs a bound for the rest of the series. Such a theorem holds under strong hypotheses. Let $H$ and the step of a symplectic method of order $r$ be analytic. Let the functions $H_1, H_2, \dots$ be defined on the whole domain of $H$, as they are for the two methods of this chapter. Let the computed points stay in a compact set. Then there are $h_0 > 0$ and $C$ such that for all small enough $h$
$$ \lvert H(z_k) - H(z_0) \rvert \le Ch^r \qquad \text{for } kh \le e^{h_0/(2h)} . $$ {#eq:cano-long-time}
We state this without proof. The proof is in [@hairer2006, Chapter IX]. The time is exponentially long, but it is not infinite. The step must be constant, and "small enough" has to be read with care: for a fixed $h$ such as $0.2$ the theorem does not say if the hypotheses hold.

::: check chk:cano-link-c1
1. How does the energy error of RK4 in @ex:cano-pendulum-energy change from $h = 0.2$ to $h = 0.1$ at $t = 10^4$? Which power of $h$ does this suggest?
2. On the level through $(1, 0)$, use @eq:cano-modified-euler to express the energy error of symplectic Euler to first order in $h$ by the coordinates of the point. Where on the orbit is it $0$?
:::
