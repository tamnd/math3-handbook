---
title: Too many solutions
---

Take Burgers' equation with the data $0$ for $x < 0$ and $1$ for $x > 0$. The jump with the speed $\frac12$ is an integral solution. There is a better one. The lines $x = \xi + tg(\xi)$ from the points $\xi < 0$ are vertical, and those from $\xi > 0$ have the speed $1$. They leave a wedge $0 < x < t$ empty. We fill it with the lines $x = ct$ with $0 < c < 1$ from the origin, and on such a line we put the value with the speed $c$, that is $u = c = \frac xt$. This is a solution in the wedge, since $-\frac{x}{t^2} + \frac xt \cdot \frac1t = 0$.

We do this for every *strictly convex* flux. Here this means that $f \in C^1(\mathbb{R})$ and $f'$ is strictly increasing. Then each speed belongs to at most one value.

::: proposition prop:pcs-fan (A fan)
Let $f$ be strictly convex and $u_- < u_+$. Let $\varphi(\xi)$ be $u_-$ for $\xi \le f'(u_-)$, $u_+$ for $\xi \ge f'(u_+)$, and the number $p$ with $f'(p) = \xi$ in between. Then $u(x, t) = \varphi\big( \frac xt \big)$ is continuous for $t > 0$, and it is an integral solution of @eq:pcs-law with the data $u_-$ for $x < 0$ and $u_+$ for $x > 0$.
:::

::: proof
The inverse of the increasing continuous function $f'$ on $[u_-, u_+]$ is continuous and increasing, so $\varphi$ is continuous and nondecreasing.

Let $m(\xi) = \xi\varphi(\xi) - f(\varphi(\xi))$. We show that $m$ is differentiable with $m' = \varphi$. For $\xi \ne \eta$ let $p = \varphi(\xi)$ and $r = \varphi(\eta)$. If $p \ne r$, then $f(r) - f(p) = c(r - p)$ with $c = f'(w)$ for some $w$ between $p$ and $r$, and
$$ m(\eta) - m(\xi) = \eta r - \xi p - c(r - p) = (\eta - \xi)p + (\eta - c)(r - p) . $$
For $f'(u_-) \le \xi, \eta \le f'(u_+)$ the number $c$ lies between $\xi$ and $\eta$. So the last term is at most $|\eta - \xi||r - p|$, and $\frac{m(\eta) - m(\xi)}{\eta - \xi} \to p$ as $\eta \to \xi$. For $\xi \le f'(u_-)$ the function is $m = \xi u_- - f(u_-)$, with the derivative $u_-$, and in the same way for $\xi \ge f'(u_+)$. The one-sided derivatives agree at the two edges.

Let $U(x, t) = t \, m\big( \frac xt \big)$ for $t > 0$. This function is of class $C^1$ with
$$ U_x = \varphi\Big( \frac xt \Big) = u , \qquad U_t = m\Big( \frac xt \Big) - \frac xt \varphi\Big( \frac xt \Big) = -f(u) . $$
For a test function $\psi \in C^2$ we integrate by parts twice:
$$ \iint \big( u\psi_t + f(u)\psi_x \big) = \iint \big( U_x\psi_t - U_t\psi_x \big) = \iint U(-\psi_{tx} + \psi_{xt}) = 0 . $$
A test function $\psi \in C^1$ is a limit of mollified functions $\psi * \zeta_\varepsilon$, whose derivatives converge uniformly, so the equation holds for it too. The data are taken as in @eq:pcs-data, because $u = g$ for $|x| \ge Ct$ with a constant $C$. So @lem:pcs-start applies.
:::

This function is called a **rarefaction wave**, or a fan. The name comes from gas dynamics, where the gas becomes thinner in such a wave. @fig:pcs-fan compares it with the jump.

::: figure fig:pcs-fan {fig=n9-pcs-fan width=0.95}
Two integral solutions of $u_t + uu_x = 0$ with the data $0$ for $x < 0$ and $1$ for $x > 0$, in the $(x, t)$ plane with thin characteristic lines. (a) The fan: $u = \frac xt$ in the shaded wedge $0 < x < t$. (b) The jump along $x = \frac t2$ (thick). The lines begin at the jump. Below each panel is the graph of $u$ at the time $t = 2$.
:::

There are many more. For each $0 < c < 1$ one can take the fan from $0$ to $c$, then a jump from $c$ to $1$ with the speed $\frac{1 + c}{2}$, which is larger than $c$. Even the data $g = 0$ have infinitely many integral solutions (@exr:pcs-four-pieces). One of them is the slope $v_x$ of the function $v = \min(0, |x| - \frac t2)$ in @ex:phj-two-solutions.

## Which jumps are allowed

Look at the characteristics. Through a point $(x, t)$ beside the jump of @ex:pcs-speeds, which goes down from $1$ to $0$, goes a line that we can follow back to $t = 0$. So the value at $(x, t)$ comes from the data. Beside the jump up, the line leads back to the jump itself at a time $t > 0$. The value there comes from nowhere. In @fig:pcs-entropy both cases are drawn.

::: figure fig:pcs-entropy {fig=n9-pcs-entropy width=0.95}
Characteristics of Burgers' equation at a jump with the speed $\frac12$ (thick). (a) From $u_- = 1$ down to $u_+ = 0$: the characteristics run into the jump from both sides. (b) From $u_- = 0$ up to $u_+ = 1$: they leave the jump on both sides.
:::

So we require that the characteristics run into the jump from both sides: the values on the left are faster than the jump, and those on the right are slower,
$$ f'(u_-) \ge s \ge f'(u_+) . $$ {#eq:pcs-lax-condition}
For strictly convex $f$ and $u_- \ne u_+$, the first and the last term say $u_- > u_+$. Conversely, let $u_- > u_+$. Then $s = f'(w)$ with $u_- > w > u_+$, so @eq:pcs-lax-condition holds. We have the **entropy condition** for strictly convex $f$:
$$ u_- > u_+ \qquad \text{at each jump: a jump must go down.} $$ {#eq:pcs-down}
If $f$ is strictly concave, that is, if $-f$ is strictly convex, then the same argument gives $u_- < u_+$. In traffic a jump must go up: a driver may meet a sudden queue, but a queue does not dissolve at once. At a green light the jump from $1$ to $0$ becomes a fan (@exr:pcs-green-light).

A jump that satisfies the Rankine-Hugoniot condition and the entropy condition is a **shock**.

The name of the condition comes from gas dynamics too. A gas that passes through a shock gets a larger entropy, by the second law of thermodynamics, and the shocks that we exclude would make it smaller. The condition gives time a direction. If $u(x, t)$ solves Burgers' equation, so does $u(-x, T - t)$, but this reflection in $x$ and $t$ turns a jump down into a jump up. After a shock the past cannot be recovered. All data that lead to the same shock at the time $1$ have the same solution from then on, and @ex:pcs-merge shows two such cases.

::: check chk:pcs-nonunique
1. Write down the fan for $f(u) = e^u$ with $u_- = 0$ and $u_+ = 1$.
2. Which jumps does @eq:pcs-lax-condition allow for a linear flux $f(u) = bu$?
3. Check that the fan from $0$ to $c$ with a jump from $c$ to $1$ is an integral solution of Burgers' equation.
:::
