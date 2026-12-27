---
title: "A solution that is not a function of the noise"
---

Tanaka's equation in dimension one is
$$ dX_t = \operatorname{sgn}(X_t) \, dB_t , \qquad X_0 = 0 . $$ {#eq:wsol-tanaka}
Its drift is $0$, and its diffusion coefficient has a jump at $0$, so the theorems of Chapter 5 do not apply. Yet much is known about a solution before we find one. If $X$ solves @eq:wsol-tanaka, then $X$ is a continuous local martingale with $X_0 = 0$ and $\langle X \rangle_t = \int_0^t \operatorname{sgn}(X_s)^2 \, ds = t$ (@prop:itoi-stopping). By Lévy's characterization (@thm:bdg-levy) every solution is a Brownian motion. So the law of a solution is fixed, before we know that a solution exists.

The same idea gives a solution if we read the equation backwards. Start with a Brownian motion $X$ and define
$$ B_t = \int_0^t \operatorname{sgn}(X_s) \, dX_s . $$
This $B$ is a Brownian motion by @ex:bdg-sgn-bm, and by the associativity of the integral (@eq:itoi-associativity), $\int_0^t \operatorname{sgn}(X_s) \, dB_s = \int_0^t \operatorname{sgn}(X_s)^2 \, dX_s = X_t$. So the pair $(X, B)$ satisfies @eq:wsol-tanaka. The Brownian motion that drives the equation is built from the solution, and not the other way round.

::: example ex:wsol-tanaka-path (Tanaka's equation along a path)
Take a path of $X$ on $[0, 1]$ with $2000$ steps, from the generator of `examples/P6/weaksolutions` with the seed $2027$, and form the left sums $B_{t_{k+1}} = B_{t_k} + \operatorname{sgn}(X_{t_k}) (X_{t_{k+1}} - X_{t_k})$. The path ends at $X_1 = 0.4349$, and $B$ ends at $B_1 = -0.3821$, with the minimum $-0.7990$ and the maximum $0.2856$. The sum of the squared steps of $B$ is $0.9780$, close to $\langle B \rangle_1 = 1$. Each step of $B$ is a step of $X$ with a sign, so the left sums of $\operatorname{sgn}(X) \, dB$ give back $X_1$ exactly (@fig:wsol-tanaka).
:::

::: figure fig:wsol-tanaka {fig=p6-wsol-tanaka width=0.95 panels=2}
(a) The path $X$ of @ex:wsol-tanaka-path on $[0, 1]$, with $2000$ steps. (b) The path $B$ built from it by the left sums of $\operatorname{sgn}(X) \, dX$. It moves with $X$ while $X > 0$ and against $X$ while $X \le 0$, and it ends at $-0.3821$.
:::

::: algorithm alg:wsol-tanaka (The Brownian motion of Tanaka's equation)
The function `TanakaB` reads a path $X$ on a grid and returns the running left sums of $\operatorname{sgn}(X) \, dX$.

```go file=examples/P6/weaksolutions/weaksolutions.go region=tanaka
for k := 0; k+1 < len(x); k++ {
    b[k+1] = b[k] + Sgn(x[k])*(x[k+1]-x[k])
}
```
:::

This solution is unusual. The path $B$ in @fig:wsol-tanaka is a function of $X$, but Section 6.8 shows that $-X$ solves the equation with the same $B$, so $X$ cannot be recovered from $B$ by this construction. Section 9.7 proves more: no solution of @eq:wsol-tanaka is a function of $B$, on any space. What is a solution, if it is not a function of the noise? Section 6.2 answers: a solution is a space, a Brownian motion and a process together, and two solutions are compared by their laws.

::: check chk:wsol-opening
1. Why is every solution of $dX_t = \operatorname{sgn}(X_t) \, dB_t$ from $x = 3$ a Brownian motion from $3$?
2. In @alg:wsol-tanaka, what are the first steps of $B$ for the path $-X$ in place of $X$, if $X_0 = 0$?
:::
