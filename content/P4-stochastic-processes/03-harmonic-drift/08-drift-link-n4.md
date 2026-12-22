---
title: "Link: Lyapunov functions in N4"
---

This section compares the drift conditions with the stability theory of N4. Nothing later depends on it.

## Functions that go down along an orbit {#sec:drift-lyapunov-link link=N4}

N4 studies the solutions of a differential equation $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ near an equilibrium $\mathbf{p}$. A [[lyapunov-function|Lyapunov function]] $V$ is positive except at $\mathbf{p}$, and its derivative along the solutions, $\dot V(\mathbf{x}) = \nabla V(\mathbf{x}) \cdot \mathbf{f}(\mathbf{x})$, is at most $0$ (@def:lyap-function). Then $\mathbf{p}$ is stable (@thm:lyap-stability). If $\dot V < 0$ away from $\mathbf{p}$, the solutions near $\mathbf{p}$ tend to $\mathbf{p}$ (@thm:lyap-asymptotic). The point of the method is that $\dot V$ needs only $\mathbf{f}$, not the solutions. In the same way the drift $PV - V$ needs only the matrix $P$, not the stationary law. The second name of the criterion of Section 3.6 records this.

A deterministic chain shows that the two ideas are one. Let $T : S \to S$ be a map, and let $P(x, T(x)) = 1$. The path from $x$ is the orbit $x, T(x), T(T(x)), \ldots$, and the drift of $V$ at $x$ is $V(T(x)) - V(x)$. This is the change of $V$ in one step, as $\dot V$ is the change per unit of time along a solution. If this change is at most $-\varepsilon$ off $F$, then the orbit is in $F$ after at most $V(x)/\varepsilon$ steps, since $V$ cannot fall below $0$. @thm:drift-foster says the same for the mean time of a random path.

Randomness changes three things.

- For a solution $V$ goes down at each moment. For a chain it goes down only on average, and a single step may go far up. In @fig:drift-opening (a) the line jumps up again and again, although its drift is $-0.2$. So the pathwise argument of N4 does not work, and the convergence of supermartingales takes its place.
- The chain does not settle at a point. A finite set $F$ replaces the equilibrium, and the drift condition says nothing inside $F$ except that $PV$ is finite. In place of a limit point we get a limit law, the stationary law $\pi$.
- The size of the drift matters. For a solution in a compact set, $\dot V < 0$ is enough for convergence. For a chain the drift $0$ still gives recurrence, but a finite mean return time needs a drift below a constant $-\varepsilon$ in some choice of $V$. The queue with $\rho = 1$ separates the two cases.

Both theories also have a converse, and both use the same function: the time that is left. In @prop:drift-foster-converse the function is $V(x) = \mathbb{E}_x[\tau_F]$, which goes down by exactly $1$ on average in each step. For an orbit that reaches $F$, the number of steps that are left goes down by exactly $1$ in each step.

| | Differential equation (N4) | Chain on a countable set |
| --- | --- | --- |
| change of $V$ | $\dot V = \nabla V \cdot \mathbf{f}$ | the drift $PV - V$ |
| target | the equilibrium $\mathbf{p}$ | a finite set $F$ |
| change at most $0$ | $\mathbf{p}$ is stable | recurrent, if $V$ tends to infinity |
| strict decrease | solutions near $\mathbf{p}$ tend to $\mathbf{p}$ | positive recurrent, for a drift at most $-\varepsilon$ |
| rate | from a bound such as $\dot V \le -cV$ | from a bound such as $PV \le \lambda V$ |
