---
title: Recurrence by drift
---

A bounded test function that is smaller far out proves transience. Now we want a function that is larger far out, like a height, and that goes down on average. The mean change in one step gets a name.

::: definition def:drift-drift (Drift of a function)
Let $V : S \to [0, \infty)$ and $x \in S$ with $PV(x) < \infty$. The **drift of a function** $V$ at $x$ is
$$ PV(x) - V(x) = \mathbb{E}_x\big[ V(X_1) - V(X_0) \big] . $$ {#eq:drift-def}
:::

::: lean def:drift-drift
:::

A function $V \ge 0$ is superharmonic on $D$ exactly when its drift is at most $0$ on $D$. The next algorithm computes a drift from the row of $P$ at one state, for a chain on any set $S$.

::: algorithm alg:drift-check (The drift of a test function)
```go file=examples/P4/drift/drift.go region=drift
// Move is a transition of a chain on S: the next state and its probability.
type Move[S any] struct {
    To S
    P  float64
}

// Drift returns the drift PV(x) - V(x), the sum of P(x, y) (V(y) - V(x)) over the moves y from x. The function row
// lists the moves from each state.
func Drift[S any](row func(x S) []Move[S], V func(x S) float64, x S) float64 {
    d, v := 0.0, V(x)
    for _, m := range row(x) {
        d += m.P * (V(m.To) - v)
    }
    return d
}
```
:::

::: lean alg:drift-check
:::

We say that $V$ tends to infinity on $S$ if the set $\{x : V(x) \le M\}$ is finite for each number $M$.

::: proposition prop:drift-recurrence-criterion (Recurrence by drift) {lean="none: the proof rests on the link between recurrence and superharmonic functions, which is not in Lean yet"}
Let $P$ be irreducible. Let $V : S \to [0, \infty)$ tend to infinity on $S$, and let the drift of $V$ be at most $0$ at each state outside a finite set $F$. Then $P$ is recurrent.
:::

::: proof
Plan: a transient chain can avoid $F$, and then $V(X_n)$ tends to infinity and to a finite limit.

We may add states to $F$, so let $F \ne \emptyset$. Suppose that $P$ is transient. Then the chain visits each state only finitely often, almost surely, from each start (@prop:markov-returns-geometric with the strong Markov property). Suppose first that $\mathbb{P}_y(\tau_F < \infty) = 1$ for every $y \in S$. By the Markov property at the times $1, 2, \ldots$ the chain would visit $F$ infinitely often. As $F$ is finite, it would visit some state infinitely often with a positive probability, a contradiction. So there is a $y$ with $\mathbb{P}_y(\tau_F = \infty) > 0$.

By @lem:drift-supermartingale the sequence $V(X_n)$ converges to a finite limit almost surely on $\{\tau_F = \infty\}$. So it is bounded by some $M$, which depends on the path, and the path stays in the finite set $\{V \le M\}$. Then it visits some state infinitely often. This event has the probability $0$, a contradiction.
:::

::: example ex:drift-recurrent-walks (Two walks without drift)
1. For the simple random walk on $\mathbb{Z}$ let $V(x) = |x|$. The drift is $0$ at each $x \ne 0$, so the walk is recurrent.
2. For the queue @eq:drift-queue let $V(x) = x$. The drift is
$$ PV(x) - V(x) = \rho - 1 \ (x \ge 1) , \qquad PV(0) - V(0) = \rho . $$ {#eq:drift-queue-x}
For $\rho \le 1$ it is at most $0$ off $F = \{0\}$, so the queue is recurrent. This settles the question of @fig:drift-opening for $\rho = 1$: the line empties again with the probability $1$.
:::

::: pitfall pit:drift-bounded-v (A bounded function proves nothing)
The condition that $V$ tends to infinity cannot be left out. The reflected walk with $p = 0.6$ is transient, and the drift of $V(x) = (\frac23)^x$ is $0$ at every $x \ge 1$. The constant function $V = 1$ has the drift $0$ for every chain.
:::

## A small push outward

The reflected walk is recurrent for $p = \frac12$ and transient for $p > \frac12$. We look between the two, at a walk on $\mathbb{N}$ whose push outward dies off with the distance. Let it step from $x$ up with the probability
$$ p_x = \frac12 + \frac{c}{x} $$ {#eq:drift-near-half}
and down with $1 - p_x$. The rule makes no sense at $x = 0$, and for small $x$ it can fail in another way. For $c = \frac12$ it gives $p_1 = 1$, so the walk could never return from $1$ to $0$ and would not be irreducible. So we ask for @eq:drift-near-half only from some state $x_0$ on. In the figures and in Go we use $p_x = \min(\frac12 + \frac{c}{x}, \frac34)$ for $x \ge 1$. The next result does not depend on the choice.

::: proposition prop:drift-birth-death (A walk with a push of order 1/x) {lean="none: the proof rests on the drift criteria for recurrence and transience in this chapter, which are not in Lean yet"}
Let $c \in \mathbb{R}$ and $x_0 > 2|c|$. A chain on $\mathbb{N}$ steps from $0$ to $1$, and from $x \ge 1$ up with the probability $p_x \in (0, 1)$ and down with $1 - p_x$, where $p_x = \frac12 + \frac{c}{x}$ for all $x \ge x_0$. The chain is recurrent if $c \le \frac14$ and transient if $c > \frac14$.
:::

::: proof
The chain is irreducible. Let $x \ge x_0$ and $x \ge 2$, and write $t = 1/x$. The drift of a function $V$ at $x$ is
$$ \tfrac12 \big( V(x + 1) + V(x - 1) - 2 V(x) \big) + c \, t \, \big( V(x + 1) - V(x - 1) \big) . $$ {#eq:drift-near-half-drift}

Let $c \le \frac14$. Take $V(x) = \log x$ for $x \ge 1$ and $V(0) = 0$. This function tends to infinity. By @eq:drift-near-half-drift and the power series of the logarithm its drift at $x$ is
$$ \tfrac12 \log(1 - t^2) + ct \log \frac{1 + t}{1 - t} = \sum_{k=1}^{\infty} \Big( \frac{2c}{2k - 1} - \frac{1}{2k} \Big) t^{2k} \le - \sum_{k=1}^{\infty} \frac{k - 1}{2k (2k - 1)} \, t^{2k} \le 0 . $$
The first inequality uses $2c \le \frac12$. So the chain is recurrent by @prop:drift-recurrence-criterion.

Let $c > \frac14$. Take $f(x) = x^{-\alpha}$ for $x \ge 1$ and $f(0) = 1$, with $0 < \alpha < 4c - 1$. By @eq:drift-near-half-drift and the binomial series,
$$ Pf(x) - f(x) = x^{-\alpha} \Big( \frac{\alpha (\alpha + 1)}{2} t^2 - 2 c \alpha \, t^2 + O(t^4) \Big) = \frac{\alpha}{2} \, x^{-\alpha - 2} \big( \alpha + 1 - 4c + O(x^{-2}) \big) . $$
This is negative for all $x \ge R$, for some $R$. With $F = \{0, \ldots, R - 1\}$ the function $f$ is bounded and falls to $0$, so @prop:drift-transience-criterion shows that the chain is transient.
:::

The critical value is $\frac14$. For $c = \frac14$ the chain is recurrent, but @fig:drift-birth-death shows how slowly it returns. After $10^4$ steps about $30\%$ of the walks are still away, although each comes back with the probability $1$.

::: figure fig:drift-birth-death {fig=p4-drift-birth-death width=1.0}
The fraction of $20\,000$ walks that are back at $0$ by the time $n$, with $p_x = \min(\frac12 + \frac{c}{x}, \frac34)$, from numpy seed $12$. For $c = 0.1$ and $c = 0.25$ the walk is recurrent, and the curves rise to $1$ slowly. For $c = 0.5$ it is transient, and the curve levels off at the return probability $\frac25$ (@ex:drift-half-exact).
:::

::: example ex:drift-half-exact (The return probability for c = 1/2)
Let $c = \frac12$ with the rule of @fig:drift-birth-death. Then $p_1 = \frac34$ and $p_x = \frac{x + 1}{2x}$ for $x \ge 2$. The function $w(x) = \frac{2}{5x}$ for $x \ge 1$, with $w(0) = 1$, satisfies the system for $h(x) = \mathbb{P}_x(\tau_0 < \infty)$. At $x \ge 2$ we have $\frac{x + 1}{2x} \cdot \frac{1}{x + 1} + \frac{x - 1}{2x} \cdot \frac{1}{x - 1} = \frac1x$, and at $1$ we have $\frac34 \cdot \frac15 + \frac14 = \frac25$. So $h \le w$, and $h$ tends to $0$. The difference $w - h$ is bounded, harmonic off $0$ and $0$ at $0$. By @prop:mkv-harmonic-hitting, stopped at $\tau_0 \wedge \tau_n$, it is at most $\max(w(n), h(n))$ for each $n$. So $h = w$, and the walk returns to $0$ with the probability $h(1) = \frac25$.
:::

::: check chk:drift-recurrence
1. Find the drift of $V(x) = x^2$ for the walk of @prop:drift-birth-death at $x \ge x_0$.
2. For the queue with $\rho = 1$, find the drift of $x^2$ at $x \ge 1$ and at $0$. Does it help to prove recurrence?
3. In @prop:drift-recurrence-criterion, why must $\{V \le M\}$ be finite and not only $F$?
:::
