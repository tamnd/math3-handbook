---
title: Summary
---

- The equation $u_t + b \cdot \nabla u = 0$ with constant $b$ says that a directional derivative is $0$. Its only $C^1$ solution with $u(x, 0) = g(x)$ is $g(x - bt)$ (@prop:pfo-constant). A source and a damping give an integral along the path (@prop:pfo-source).
- For a field $b$ of class $C^1$ whose flow exists for all time, the solution is $u(x, t) = g(\varphi_{-t}(x))$ (@thm:pfo-transport). The solution is constant along each path of the flow.
- For $\sum a_i(x, u)u_{x_i} = c(x, u)$ the graph of a solution consists of characteristic curves. If the data surface is noncharacteristic at a point, then there is exactly one solution near that point (@thm:pfo-local).
- The equation $u_t + a(u)u_x = 0$ carries each value with the speed $F = a \circ g$. A $C^1$ solution exists up to $T = -1/\inf F'$, and for all time if $F' \ge 0$ (@thm:pfo-breaking). If $g$ is bounded and $0 < T < \infty$, then $u$ stays bounded but $u_x$ is unbounded as $t \to T$. For $u_t + uu_x = 0$ with $g = \frac{1}{1 + x^2}$ we have $T = \frac{8}{3\sqrt3} = 1.5396$.
- The density of a substance that moves with $b$ is $\rho_0(\varphi_{-t}(x)) \det D\varphi_{-t}(x)$, and the mass of a moving set is constant (@prop:pfo-continuity).
- In a population with ages, the life lines are characteristics and the births are boundary data. The growth rate is the only real root of $\int e^{-ra} \beta(a) S(a) \, da = 1$ (@prop:pfo-population).
- For $g$ locally integrable, $g(x - bt)$ is the only solution of the integrated equation, up to a set of measure $0$ (@prop:pfo-integrated). A jump moves with the speed $b$ and is not smoothed.
- The upwind scheme takes means of old values when the Courant number $\lambda = \frac{b\tau}{h}$ is at most $1$. Then it obeys a maximum principle, and its error is at most $\frac12 (1 - \lambda) btMh$ for data with $|g''| \le M$ (@thm:pfo-upwind). The centered explicit scheme grows for every $\lambda > 0$ (@prop:pfo-centered).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varphi_t$ | the flow of the field $b$, so that $\varphi_t(\xi)$ is the place at the time $t$ of the particle that starts at $\xi$ | @sec:pfo-flow |
| $T$ | the breaking time, the largest $T$ such that a $C^1$ solution exists for $0 \le t < T$ | @sec:pfo-breaking |
| $J_t$ | the Jacobian determinant $\det D \varphi_t$ of the flow | @sec:pfo-continuity |
| $S(a)$ | the part of the newborn that reaches the age $a$ | @sec:pfo-population |
| $R_0$ | the mean number of births to one newborn over its life | @sec:pfo-population |
| $\lambda$ | the Courant number $b \tau/h$ | @sec:pfo-upwind |
| $U_j^k$ | the value that the scheme computes at $x = jh$ and $t = k \tau$ | @sec:pfo-upwind |
