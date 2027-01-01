---
title: The model and its final size
---

In the town of @sec:sirm-opening the number $R_0 = 2$ and the start gave the final fraction $s_\infty = 0.20315$. Which equation does $s_\infty$ solve, and does it depend on the start and on the rates in another way than through $R_0$?

## The model

The [[sir-model|SIR model]] @eq:lzn-sir of N4 splits a closed population into the susceptible, the infected and the removed people. We write $s$, $i$ and $r$ for their fractions, with $s + i + r = 1$. The model rests on three assumptions. There are no births, no deaths from other causes and no travel during the epidemic. People mix uniformly, so an infected person meets a susceptible one at a rate proportional to $s$, and new infections occur at the rate $\beta s i$. An infected person is infectious at once and leaves the class $i$ at the rate $\gamma$. So the time of the illness has the exponential law with mean $1/\gamma$. Thus
$$ s' = -\beta s i , \qquad i' = \beta s i - \gamma i , \qquad r' = \gamma i , \qquad R_0 = \frac{\beta}{\gamma} . $$ {#eq:sirm-sir}
In a population of susceptible people, one infected person infects others at the rate $\beta$ for a mean time $1/\gamma$. So $R_0$ is the mean number of people that it infects. @ex:lzn-sir found the first integral $s + i - \rho \ln s$ with $\rho = 1/R_0$, and the peak and the final value for one start. The theorem gives these facts for every start.

::: theorem thm:sirm-final-size (Final size of the SIR model) {lean="none: the proof uses the theory of differential equations of N4, which has no Lean form in this handbook"}
Let $\beta, \gamma > 0$, and let $s_0 > 0$ and $i_0 > 0$ with $s_0 + i_0 \le 1$.

1. The system @eq:sirm-sir with $s(0) = s_0$ and $i(0) = i_0$ has exactly one solution on $[0, \infty)$. For all $t$ it has $s(t) > 0$, $i(t) > 0$ and $s(t) + i(t) \le 1$. The function $s$ strictly decreases to a limit $s_\infty > 0$, and $i(t) \to 0$.
2. The function $s + i - R_0^{-1} \ln s$ is constant along the solution.
3. If $R_0 s_0 \le 1$, then $i$ strictly decreases. If $R_0 s_0 > 1$, then $i$ strictly increases until the time when $s = 1/R_0$ and strictly decreases after it, and its largest value is
$$ i_{\max} = s_0 + i_0 - \frac{1 + \ln(R_0 s_0)}{R_0} . $$ {#eq:sirm-peak}
4. The limit $s_\infty$ is the only solution $x \in (0, s_0)$ of
$$ \ln \frac{s_0}{x} = R_0 (s_0 + i_0 - x) , $$ {#eq:sirm-final-relation}
and $R_0 s_\infty < 1$.
:::

::: proof
We prove part 4 before part 3, which uses it.

1\. The right side of @eq:sirm-sir is a polynomial, so @thm:exu-picard-lindelof gives one maximal solution on some $[0, T)$. On it, $s$ solves the linear equation $s' = -(\beta i) s$, and $i$ solves $i' = (\beta s - \gamma) i$. Hence
$$ s(t) = s_0 e^{-\beta \int_0^t i} > 0 , \qquad i(t) = i_0 e^{\int_0^t (\beta s - \gamma)} > 0 . $$
Also $(s + i)' = -\gamma i < 0$, so $s + i \le s_0 + i_0 \le 1$. If $T < \infty$, the points $(t, s(t), i(t))$ stay in the compact set $[0, T] \times \{ s, i \ge 0, s + i \le 1 \}$, against @thm:exu-blowup. So $T = \infty$. Since $s' = -\beta s i < 0$, the function $s$ strictly decreases to a limit $s_\infty \ge 0$. The sum $s + i$ decreases and is $\ge 0$, so it has a limit, and so has $i$. Integration of $(s + i)' = -\gamma i$ gives $\gamma \int_0^t i \le s_0 + i_0 \le 1$ for all $t$. A function with a limit and a finite integral over $[0, \infty)$ has the limit $0$, so $i(t) \to 0$.

2\. The derivative of $s + i - R_0^{-1} \ln s$ is $-\gamma i + R_0^{-1} \beta i = 0$.

4\. By part 2, for all $t$,
$$ s(t) + i(t) - \frac{\ln s(t)}{R_0} = s_0 + i_0 - \frac{\ln s_0}{R_0} . $$
If $s_\infty = 0$, the left side tends to $+\infty$. So $s_\infty > 0$, and the limit $t \to \infty$ gives @eq:sirm-final-relation for $x = s_\infty$. Also $s_\infty < s_0$, since $s$ strictly decreases. Let
$$ f(x) = \ln \frac{s_0}{x} - R_0 (s_0 + i_0 - x) , \qquad 0 < x \le s_0 . $$
Then $f''(x) = x^{-2} > 0$, so $f$ is strictly convex, and $f(s_0) = -R_0 i_0 < 0$. Suppose that $f$ has two roots $x_1 < x_2$ in $(0, s_0)$. Write $x_2 = \lambda x_1 + (1 - \lambda) s_0$ with $\lambda \in (0, 1)$. Convexity gives $0 = f(x_2) \le \lambda f(x_1) + (1 - \lambda) f(s_0) < 0$, a contradiction. So $s_\infty$ is the only root in $(0, s_0)$. Convexity also gives $f(s_0) \ge f(s_\infty) + f'(s_\infty)(s_0 - s_\infty)$, so $f'(s_\infty) < 0$. As $f'(x) = R_0 - 1/x$, this is $R_0 s_\infty < 1$.

3\. We have $i' = \gamma i (R_0 s - 1)$, with $i > 0$. If $R_0 s_0 \le 1$, then $R_0 s(t) < 1$ for $t > 0$, so $i$ strictly decreases. If $R_0 s_0 > 1$, then $s$ falls strictly from $s_0 > 1/R_0$ to $s_\infty < 1/R_0$ by part 4. So $s(t^*) = 1/R_0$ for exactly one $t^*$, $i' > 0$ before $t^*$ and $i' < 0$ after it. Part 2 at $t^*$ gives $i(t^*) = s_0 + i_0 - R_0^{-1} \ln s_0 - R_0^{-1} + R_0^{-1} \ln R_0^{-1}$, which is @eq:sirm-peak.
:::

In the plane of $s$ and $i$, the parts of the theorem can be seen on the orbits of @fig:sirm-plane.

::: figure fig:sirm-plane {fig=c23-sirm-plane width=0.7}
Orbits of @eq:sirm-sir with $R_0 = 2.5$ in the triangle $s, i \ge 0$, $s + i \le 1$, from starts on the line $s + i = 1$. An orbit that starts to the right of the dashed line $s = 1/R_0$ has its top on this line, and the orbit that starts to the left of it only falls. All orbits end on the axis $i = 0$ to the left of the line, as part 4 of @thm:sirm-final-size says.
:::

For the town, $s_0 = 0.9999$, $i_0 = 0.0001$ and $R_0 = 2$. Then @eq:sirm-peak gives $i_{\max} = 1 - (1 + \ln 1.9998)/2 = 0.15348$, the 1 535 people of @sec:sirm-opening. The root of @eq:sirm-final-relation is $s_\infty = 0.20315$.

The program below finds $s_\infty$ by an iteration that cannot go to the wrong root. Let $\varphi(x) = s_0 \exp(-R_0 (s_0 + i_0 - x))$. Then $\varphi$ increases, $\varphi(s_\infty) = s_\infty$, and $\varphi(x) > x$ exactly where $f(x) > 0$, that is on $(0, s_\infty)$. So the iterates of $\varphi$ from $x = 0$ increase, stay below $s_\infty$, and tend to a fixed point. The only fixed point in $[0, s_\infty]$ is $s_\infty$.

```go file=examples/C23/sir/sir.go region=finalsize
// FinalSize returns the limit s_inf of the SIR model with R0 = beta/gamma and the start
// (s0, i0). It is the smallest root of ln(s0/x) = R0 (s0 + i0 - x). The map
// x -> s0 exp(-R0 (s0 + i0 - x)) increases, so the iterates from x = 0 increase to that root.
// For i0 = 0 and R0 s0 > 1 they find the root below 1/R0 and not the root s0.
func FinalSize(r0, s0, i0 float64) float64 {
    x := 0.0
    for range 10000000 {
        nx := s0 * math.Exp(-r0*(s0+i0-x))
        if nx-x < 1e-15 {
            return nx
        }
        x = nx
    }
    return x
}
```

## A small first infection

An epidemic often starts with a few cases in a large population. Then $i_0$ is close to $0$, and @eq:sirm-final-relation has the limit form $\ln(\sigma/x) = R_0(\sigma - x)$. This equation has the root $x = \sigma$ for every $R_0$, the case in which nobody is infected. The next result says which root the epidemic takes.

::: proposition prop:sirm-final-equation (The final size equation) {lean="none: the limit uses the solutions of the differential equation, which have no Lean form in this handbook"}
Let $R_0 > 0$. For $n \ge 1$ let $s_0^n > 0$ and $i_0^n > 0$ with $s_0^n + i_0^n \le 1$, $i_0^n \to 0$ and $s_0^n \to \sigma \in (0, 1]$. Let $s_\infty^n$ be the limit of the solution of @eq:sirm-sir from $(s_0^n, i_0^n)$.

1. If $R_0 \sigma > 1$, then $s_\infty^n \to x^*$, the only root in $(0, \sigma)$ of $\ln(\sigma/x) = R_0(\sigma - x)$, and $x^* < 1/R_0$.
2. If $R_0 \sigma \le 1$, then $s_\infty^n \to \sigma$.

For $\sigma = 1$ the final size $z_n = 1 - s_\infty^n$ tends to the largest root $z \in [0, 1)$ of the **final size equation**
$$ 1 - z = e^{-R_0 z} . $$ {#eq:sirm-final-size}
This equation has a root in $(0, 1)$ if and only if $R_0 > 1$, and then exactly one.
:::

::: proof
Let $f(x) = \ln(\sigma/x) - R_0(\sigma - x)$ on $(0, \sigma]$. It is strictly convex, $f(\sigma) = 0$ and $f'(x) = R_0 - 1/x$. By @eq:sirm-final-relation, $\ln(s_0^n / s_\infty^n) \le R_0 (s_0^n + i_0^n) \le R_0$, so $s_\infty^n \ge s_0^n e^{-R_0}$. Also $s_\infty^n < s_0^n$ and $R_0 s_\infty^n < 1$ by @thm:sirm-final-size. So every limit point $x$ of the sequence lies in $[\sigma e^{-R_0}, \min(\sigma, 1/R_0)]$. Since both sides of @eq:sirm-final-relation are continuous in $s_0$, $i_0$ and $x$ for $x > 0$, every limit point is a root of $f$.

1\. Here $f'(x) < 0$ on $(0, 1/R_0)$ and $f'(x) > 0$ on $(1/R_0, \sigma]$. So $f < f(\sigma) = 0$ on $[1/R_0, \sigma)$. As $f(x) \to +\infty$ for $x \to 0$ and $f$ strictly decreases on $(0, 1/R_0]$, it has exactly one root $x^*$ in $(0, 1/R_0)$, and no other root in $(0, \sigma)$. The limit points lie in $(0, 1/R_0]$, so they all equal $x^*$. A bounded sequence with one limit point converges to it.

2\. Here $f'(x) < 0$ for $x < \sigma$, since $1/x > 1/\sigma \ge R_0$. So $f$ strictly decreases on $(0, \sigma]$, and its only root is $\sigma$. So all limit points equal $\sigma$.

For $\sigma = 1$ put $x = 1 - z$. Then $f(x) = 0$ is @eq:sirm-final-size. By part 1, for $R_0 > 1$ it has exactly one root in $(0, 1)$, and $z_n$ tends to it. By part 2, for $R_0 \le 1$ it has no root in $(0, 1)$, and $z_n \to 0$.
:::

So the epidemic avoids the root $x = \sigma$ when $R_0 \sigma > 1$ for a reason that holds at each $n$: the bound $R_0 s_\infty^n < 1$ keeps $s_\infty^n$ away from $\sigma > 1/R_0$. If $R_0 = 1$ and $\sigma = 1$, the root $z = 0$ is double, and $z_n \to 0$. If $R_0 = 1$ and $\sigma < 1$, part 2 applies too, and $s_\infty^n \to \sigma$.

@eq:sirm-final-size is @eq:brp-final-size of P4. There it was stated without proof for the outbreaks of a random model of a town. Here it comes from a differential equation. @sec:sirm-kermack-mckendrick shows that every law of the infectious time gives it.

## The overshoot

@fig:sirm-final shows the root $z$ of @eq:sirm-final-size against $R_0$. The number of infected people stops growing when $s$ reaches $1/R_0$, so when the fraction $1 - 1/R_0$ was infected. The difference $z - (1 - 1/R_0)$ is the **epidemic overshoot**. It is the fraction infected after the peak, in the limit $i_0 \to 0$.

| $R_0$ | 1.2 | 1.5 | 2 | 2.5 | 3 | 4 |
| --- | --- | --- | --- | --- | --- | --- |
| $z$ | 0.3137 | 0.5828 | 0.7968 | 0.8926 | 0.9405 | 0.9802 |
| $1 - 1/R_0$ | 0.1667 | 0.3333 | 0.5 | 0.6 | 0.6667 | 0.75 |
| overshoot | 0.1470 | 0.2495 | 0.2968 | 0.2926 | 0.2738 | 0.2302 |

::: figure fig:sirm-final {fig=c23-sirm-final width=0.7}
The final size $z$, the root of $1 - z = e^{-R_0 z}$ in $(0, 1)$, against $R_0$. The dashed curve is $1 - 1/R_0$. The gap between the two curves is the overshoot. It is largest near $R_0 = 2.15$.
:::

The overshoot tells something about interventions. Suppose that a measure lowers $\beta$ for some weeks and then ends while many people are still susceptible. After it ends, the model again runs with the old $R_0$, from a new start. If $R_0 s > 1$ at that time, a second wave follows. An intervention reduces the final size most when it makes $s$ end near $1/R_0$ with few people ill. @exr:sirm-lockdown computes this for the town.

::: pitfall pit:sirm-zero-root (The root $z = 0$)
The equation @eq:sirm-final-size always has the root $z = 0$. Likewise, @eq:sirm-final-relation has a second root $x > s_0$. If $R_0 > 1$ and $s_0 + i_0 = 1$, it tends to $1$ as $i_0 \to 0$. A program that solves these equations by a method such as Newton's from a poor start can return the wrong root. The iteration of `FinalSize` starts at $x = 0$, below the right root, and the iteration $z \mapsto 1 - e^{-R_0 z}$ from $z = 1$ also avoids the root $0$.
:::

::: check chk:sirm-final-size
1. Use @eq:sirm-peak to find the peak for $R_0 = 2.5$, $s_0 = 1$ and $i_0 \to 0$.
2. Why does part 1 of the proof of @thm:sirm-final-size need $s + i \le 1$ before it uses @thm:exu-blowup?
3. Let $R_0 = 2$ and $\sigma = 0.4$, that is $60\%$ of the people are immune at the start. Which part of @prop:sirm-final-equation applies, and what is the limit of $s_\infty^n$?
:::
