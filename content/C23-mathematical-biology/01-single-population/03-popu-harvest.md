---
title: Harvest
---

A fish stock grows by the logistic law with $r = 0.4$ per year and $K = 1000$ tonnes. The fleet wants a fixed catch each year. A catch of 100 tonnes a year seems safe, since the stock can replace it. Is a catch of 105 tonnes also safe? And is it better to fix the catch, or to fix the work of the fleet?

## A fixed quota

A quota takes $H$ tonnes a year, whatever the size of the stock:
$$ x' = r x \Big( 1 - \frac{x}{K} \Big) - H , \qquad H \ge 0 . $$ {#eq:popu-quota}
The growth $rx(1 - x/K)$ of the stock is largest at $x = K/2$, where it is $rK/4$. No quota above $rK/4$ can be replaced by growth.

::: definition def:popu-msy (Maximum sustainable yield) {lean="none: a definition of a model, with no statement to check"}
For a stock with growth $x \, g(x)$, a yield $Y$ is sustainable if some size $x^* > 0$ has $x^* g(x^*) = Y$, so that a catch of $Y$ keeps the size $x^*$ fixed. The **maximum sustainable yield** is the largest of these, $\max_{x > 0} x \, g(x)$. For the logistic law it is $rK/4$, at the size $K/2$.
:::

An equilibrium is semistable if it attracts the solutions on one side of it and repels those on the other side.

::: proposition prop:popu-quota (A quota above the maximum yield empties the stock) {lean="none: the proof integrates the equation by an arctangent; Mathlib has the derivative of arctan, but no ODE comparison of this form"}
Let $r, K > 0$, put $a = r/K$ and $\delta = H - rK/4$, and let $x$ solve @eq:popu-quota with $x(0) = x_0 > 0$.

1. If $\delta < 0$, the equation has the equilibria $x_\pm = K/2 \pm \sqrt{-\delta/a}$. Every solution with $x_0 > x_-$ tends to $x_+$, the solution with $x_0 = x_-$ stays there, and every solution with $x_0 < x_-$ reaches $0$ in finite time.
2. If $\delta = 0$, the equilibrium $K/2$ is semistable. Solutions with $x_0 \ge K/2$ tend to $K/2$, and a solution with $x_0 < K/2$ reaches $0$ at the time $2 x_0 / (r (K/2 - x_0))$.
3. If $\delta > 0$, every solution reaches $0$ before the time $\pi / \sqrt{a \delta}$, whatever $x_0$ is.
:::

::: proof
Put $z = x - K/2$. Completing the square turns @eq:popu-quota into
$$ z' = -a z^2 - \delta . $$ {#eq:popu-quota-square}
The right side $f$ is a polynomial, so solutions exist and are unique while they stay bounded (@thm:exu-blowup).

1. Here $f(z) = a(z_+^2 - z^2)$ with $z_+ = \sqrt{-\delta/a}$, so $f > 0$ on $(-z_+, z_+)$ and $f < 0$ outside. For $x_- < x_0 < x_+$, part 3 of @thm:foe-phase-line gives $x \to x_+$. For $x_0 > x_+$, the last paragraph of the proof of @thm:popu-carrying-capacity gives $x \to x_+$. For $x_0 < x_-$, the function $f$ increases on $(-\infty, 0]$, so $f(z) \le f(z_0) < 0$ for all $z \le z_0$. While $x \le x_0$, it falls at a rate at least $-f(z_0)$, so it reaches $0$ before the time $x_0/(-f(z_0))$.

2. Here $z' = -a z^2$, with the solution $z(t) = z_0/(1 + a z_0 t)$. If $z_0 \ge 0$, then $z(t) \to 0$, so $x \to K/2$. If $z_0 < 0$, then $z$ decreases, and $z(t) = -K/2$ when $1 + a z_0 t = -2 z_0/K$. This gives $t = -(K + 2 z_0)/(a K z_0) = 2 x_0/(r (K/2 - x_0))$.

3. Put $w = \arctan \big( z \sqrt{a/\delta} \big)$. By the chain rule and @eq:popu-quota-square,
$$ w' = \frac{\sqrt{a/\delta} \, z'}{1 + a z^2/\delta} = \frac{-\sqrt{a/\delta} \, (a z^2 + \delta)}{(\delta + a z^2)/\delta} = -\sqrt{a \delta} . $$
So $w$ falls at the constant rate $\sqrt{a \delta}$, and $x$ falls with it. The stock is empty when $z = -K/2$, which happens at the time
$$ T = \frac{\arctan \big( z_0 \sqrt{a/\delta} \big) + \arctan \big( \tfrac{K}{2} \sqrt{a/\delta} \big)}{\sqrt{a \delta}} . $$ {#eq:popu-collapse-time}
Each arctangent is less than $\pi/2$, so $T < \pi/\sqrt{a \delta}$. The solution stays bounded on $[0, T]$, since $w$ stays in $(-\pi/2, \pi/2)$ there.
:::

::: example ex:popu-fishery (Quotas of 100 and 105 tonnes)
For the stock of the opening, $rK/4 = 100$ and $a = 0.0004$. With $H = 100$ and $x_0 = 1000$ we get $z = 500/(1 + 0.2 t)$, so after 10 years the stock is $500 + 500/3 = 666.67$ tonnes, and it tends to 500. After a bad year that leaves 400 tonnes, part 2 gives the end of the stock at $t = 800/40 = 20$ years.

With $H = 105$ we have $\delta = 5$ and $\sqrt{a\delta} = 0.04472$. From $x_0 = 1000$, @eq:popu-collapse-time gives $T = 2 \arctan(4.472)/0.04472 = 60.41$ years, and the bound of part 3 is $70.25$ years. A catch 5 percent above the maximum yield empties a full stock in sixty years. The function `CollapseTime` of the examples computes $T$, and a Runge-Kutta solution of @eq:popu-quota agrees with it to $0.01$ year.
:::

::: pitfall pit:popu-msy-quota (The maximum yield is not a safe quota)
At $H = rK/4$ the stock has an equilibrium, so the quota looks sustainable. But the hypothesis of part 1, $\delta < 0$, fails, and the equilibrium $K/2$ is only semistable. One bad year that takes the stock below $K/2$ leads to collapse in finite time, as the start at 400 tonnes shows. A quota must stay below the maximum yield, by a margin that covers the bad years.
:::

## A fixed effort

A fleet that works with a fixed effort $E$ catches a fixed fraction of the stock, $E x$ tonnes a year:
$$ x' = r x \Big( 1 - \frac{x}{K} \Big) - E x . $$ {#eq:popu-effort}
The *return time* of an equilibrium $x^*$ of $x' = f(x)$ with $f'(x^*) < 0$ is $-1/f'(x^*)$. Near $x^*$ the distance to $x^*$ falls by the factor $e$ in about one return time.

::: proposition prop:popu-effort (Fixed effort) {lean="none: it follows from the carrying capacity theorem, which is not in Mathlib"}
Let $0 < E < r$. Every solution of @eq:popu-effort with $x_0 > 0$ tends to $x_E = K(1 - E/r)$, with the yield $Y(E) = E x_E$ and the return time $1/(r - E)$. The yield is largest at $E = r/2$, where $x_E = K/2$, $Y = rK/4$ and the return time is $2/r$. If $E \ge r$, every solution tends to $0$.
:::

::: proof
The equation is @eq:popu-growth-law with $g(x) = r - E - rx/K$. For $E < r$ this law is strictly decreasing with the zero $x_E > 0$, so @thm:popu-carrying-capacity gives $x \to x_E$. With $f(x) = x g(x)$, we get $f'(x_E) = g(x_E) + x_E g'(x_E) = -r x_E/K = -(r - E)$. The yield $Y(E) = EK(1 - E/r)$ is a parabola in $E$ with its top at $E = r/2$. If $E \ge r$, then $f < 0$ on $(0, \infty)$, so $x$ decreases; its limit is a zero of $f$ in $[0, x_0]$ by the argument of the proof of @thm:popu-carrying-capacity, and the only zero there is $0$.
:::

With $E = 0.2$ the fleet catches 100 tonnes a year at the size 500, as the quota does (@fig:popu-harvest). The difference shows after a bad year. Under the effort, a stock of 400 tonnes returns towards 500, and the distance shrinks by the factor $e$ in about $2/r = 5$ years. Under the quota of 100 tonnes, the same stock is gone in 20 years.

::: figure fig:popu-harvest {fig=c23-popu-harvest width=0.8}
The growth $rx(1 - x/K)$ of a fish stock with $r = 0.4$ and $K = 1000$, against two quotas and one effort. The line $H = 100$ touches the parabola at its top $x = 500$. The line $H = 105$ misses it, so the stock falls at every size. The line $Ex$ with $E = 0.2$ meets the parabola at $x = 500$, where the catch is $100$ again.
:::

::: check chk:popu-harvest
1. For $r = 0.4$, $K = 1000$ and $H = 64$, find the two equilibria of @eq:popu-quota and say which one attracts.
2. With $E = 0.1$, find the size, the yield and the return time of the stock of the opening.
3. Show that the time in part 2 of @prop:popu-quota tends to $\infty$ as $x_0 \to K/2$ from below.
:::
