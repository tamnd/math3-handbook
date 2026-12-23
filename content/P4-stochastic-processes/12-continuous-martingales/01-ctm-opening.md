---
title: Ruin in continuous time
---

A small firm has a capital of $2$ units. Its capital moves up and down at random, and it loses half a unit per unit of time on average. The owner sells the firm if the capital reaches $3$, and closes it if the capital reaches $0$. What is the probability of the sale, and how long does the firm last on average?

Let $B$ be a Brownian motion and
$$ X_t = B_t + \mu t , \qquad \tau = \inf\{t \ge 0 : X_t \notin (-b, a)\} . $$ {#eq:ctm-opening}
The change of the capital is $X_t$ with the drift $\mu = -\frac12$. The firm is sold if $X$ reaches $a = 1$ before $-b = -2$. So we ask for $\mathbb{P}(X_\tau = a)$ and $\mathbb{E}[\tau]$.

For $\mu = 0$ the answers are in @prop:brown-exit. The sale has the probability $\frac{b}{a+b} = \frac23$, and the mean time is $ab = 2$. The losses must make the sale less likely. It is harder to guess how much, and in which direction the mean time moves (@fig:ctm-opening).

::: figure fig:ctm-opening {fig=p4-ctm-opening width=1.0}
Six simulated paths of $X_t = B_t - \frac12 t$ up to the exit from $(-2, 1)$, from numpy seed $7$, on a grid of mesh $\frac{1}{500}$. The dashed line is the drift. The marked points are the ends: two paths end at the level $1$ and four at $-2$.
:::

A walk gives a guess. Let $\frac a\delta$ and $\frac b\delta$ be integers, and let a walk make a step of $\pm \delta$ in each time $\delta^2$, up with the probability $\frac12 (1 + \mu \delta)$. Its steps have the mean $\mu \delta^2$, so it has the drift $\mu$ per unit of time, and its variance per unit of time is close to $1$. By @prop:gamblers-ruin with $\rho = \frac{1 - \mu \delta}{1 + \mu \delta}$ it reaches $a$ before $-b$ with the probability
$$ \frac{1 - \rho^{b/\delta}}{1 - \rho^{(a+b)/\delta}} \longrightarrow \frac{1 - e^{-2 \mu b}}{1 - e^{-2 \mu (a + b)}} \qquad (\delta \to 0) , $$ {#eq:ctm-walk-guess}
since $\rho^{1/\delta} \to e^{-2\mu}$. For the firm this is $\frac{1 - e^2}{1 - e^3} = 0.3348$. The losses halve the probability of the sale. The guess is not a proof, since we have not shown that the walk and its exit tend to $X$ and $\tau$.

A program can test the guess. It moves from $x$ to $y$ in a time step $h$. It must not look only at these two values, since the path can leave the interval between them and come back.

::: algorithm alg:ctm-exit (Exit from an interval)
Given the values $x, y < a$ at the ends of a step of the length $h$, the path reaches $a$ on the way with the probability $e^{-2(a - x)(a - y)/h}$. @ex:ctm-bridge proves this. The function `Crosses` uses it.

```go file=examples/P4/ctmart/ctmart.go region=exit
// Exit follows B(t) + mu t in steps of length h until it leaves (-b, a). It
// returns the end of the last step, and whether the path left at a.
func Exit(rng *rand.Rand, mu, a, b, h float64) (t float64, top bool) {
    for x := 0.0; ; {
        y := x + mu*h + math.Sqrt(h)*rng.NormFloat64()
        t += h
        if y >= a || y > -b && Crosses(rng, x, y, a, h) {
            return t, true
        }
        if y <= -b || Crosses(rng, -x, -y, b, h) {
            return t, false
        }
        x = y
    }
}
```
:::

::: lean alg:ctm-exit
:::

With $h = \frac{1}{50}$ and seed $2$, the fraction of the sales in $40000$ runs is $0.3305$, and the mean time is $2.0091$. For $a = b = 1$ and $\mu = 0$, where the exact values are $\frac12$ and $1$, seed $1$ gives $0.5013$ and $1.0057$. The time is too long by less than $h$ in each run. A step that crosses both ends has a negligible probability here.

So the mean time is still close to $2$. @prop:ctm-wald gives both numbers exactly. The proof stops two martingales at $\tau$, and this chapter builds the theory for it. It then asks what the path does after a random time, and it reflects the path at such a time. This gives the law of the maximum, of the passage times and of the last zero.

::: check chk:ctm-opening
1. What does @eq:ctm-walk-guess give for $a = b = 1$ and $\mu = 1$?
2. Suppose that the firm neither closes nor is sold. Which limit of @eq:ctm-walk-guess gives the probability that $X$ reaches the level $1$ at some time?
3. A program looks only at the grid times. Does it find an exit time that is too large or too small on average?
:::
