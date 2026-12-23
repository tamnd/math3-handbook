---
title: "d'Alembert's formula"
---

## Existence, uniqueness and dependence on the data

We look for $F$ and $G$ in @eq:pwv-two-waves that fit the data on an infinite string. At $t = 0$ we need $F + G = g$ and $c(F' - G') = h$. The second condition gives $F - G = \frac1c H$ with an antiderivative $H$ of $h$. Hence $F = \frac12 g + \frac{1}{2c} H$ and $G = \frac12 g - \frac{1}{2c} H$. The sum of the two waves is the formula of the next theorem.

::: theorem thm:pwv-dalembert (d'Alembert's formula)
Let $c > 0$, $g \in C^2(\mathbb{R})$ and $h \in C^1(\mathbb{R})$. Put
$$ u(x, t) = \frac{g(x + ct) + g(x - ct)}{2} + \frac{1}{2c} \int_{x - ct}^{x + ct} h(y) \, dy . $$ {#eq:pwv-dalembert}

1. The function $u$ is of class $C^2$ on $\mathbb{R}^2$, and it solves $u_{tt} = c^2 u_{xx}$ with $u(x, 0) = g(x)$ and $u_t(x, 0) = h(x)$.
2. Let $T > 0$. On $\mathbb{R} \times [0, T]$ there is no other solution of class $C^2$ with these data.
3. Let $\tilde u$ be the solution for the data $\tilde g \in C^2(\mathbb{R})$ and $\tilde h \in C^1(\mathbb{R})$. Then for $0 \le t \le T$ and all $x$
$$ |u(x, t) - \tilde u(x, t)| \le \sup_{\mathbb{R}} |g - \tilde g| + T \sup_{\mathbb{R}} |h - \tilde h| . $$ {#eq:pwv-stability}
:::

::: lean thm:pwv-dalembert
:::

@eq:pwv-dalembert is **d'Alembert's formula**. N8 has the formula for $c = 1$ (@prop:fpde-dalembert). New here are the estimate on $[0, T]$ and, below, data that are only continuous.

::: proof
*Part 1.* The functions $F$ and $G$ above are of class $C^2$, since $H' = h$ is of class $C^1$. So $u = F(x + ct) + G(x - ct)$ is of class $C^2$ and solves the equation. At $t = 0$ we have $u = F + G = g$ and $u_t = c(F' - G') = H' = h$.

*Part 2.* Let $w$ be the difference of two solutions. It is of class $C^2$ on $\mathbb{R} \times [0, T]$ and solves the equation with $w = w_t = 0$ at $t = 0$. The function $v = w_t + cw_x$ is of class $C^1$, and by @eq:pwv-factors $v_t - cv_x = 0$. So the derivative of $s \mapsto v(x + ct - cs, s)$ is $0$ on $[0, t]$, and
$$ v(x, t) = v(x + ct, 0) = w_t(x + ct, 0) + cw_x(x + ct, 0) = 0 . $$
Hence $w_t + cw_x = 0$. Now the derivative of $s \mapsto w(x - ct + cs, s)$ is $0$, and $w(x, t) = w(x - ct, 0) = 0$.

*Part 3.* By linearity $u - \tilde u$ is given by @eq:pwv-dalembert with $g - \tilde g$ and $h - \tilde h$. The mean of two values is at most the supremum. The interval of integration has the length $2ct$, so the second term is at most $\frac{2ct}{2c} \sup|h - \tilde h|$, and $t \le T$.
:::

The proof of uniqueness follows two lines back to $t = 0$. It uses the solution near these lines only, so it needs no condition on the growth of $u$ for large $|x|$. The factor $T$ in part 3 is needed: for $g = 0$ and $h = 1$ the solution is $u = t$.

::: example ex:pwv-initial-speed (The initial speed 1 on an interval)
Let $c = 1$ and $g = 0$, and let $h = 1$ on $[-1, 1]$ and $h = 0$ elsewhere. The formula gives half the length of the part of $[x - t, x + t]$ that lies in $[-1, 1]$. For $t < 1$ this is $u = t$ in the middle part $|x| \le 1 - t$. For $t \ge 1$ we have
$$ u(x, t) = \begin{cases} 1 & \text{if } |x| \le t - 1 , \\ \frac12 (1 + t - |x|) & \text{if } t - 1 \le |x| \le t + 1 , \\ 0 & \text{if } |x| \ge t + 1 . \end{cases} $$
For instance $u(3, 2) = 0$, $u(3, 3) = \frac12$ and $u(3, 4) = 1$. The string at $x = 3$ is at rest up to the time $2$, moves up until the time $4$, and then stays at the height $1$. It does not come back. After the wave has passed, the height is $\frac12 \int_{\mathbb{R}} h$.
:::

## Data that are not smooth

The speed $h$ in this example jumps, and the shape of a plucked string has a corner. The theorem does not cover such data. In which sense does the formula give a solution for them?

::: proposition prop:pwv-generalized (Continuous data) {lean="none: Mathlib has no weak or generalized solutions of the wave equation with continuous data"}
Let $g$ and $h$ be continuous on $\mathbb{R}$, and let $u$ be given by @eq:pwv-dalembert for $t \ge 0$.

1. Let $g_k \in C^2(\mathbb{R})$ and $h_k \in C^1(\mathbb{R})$ with $g_k \to g$ and $h_k \to h$, uniformly on each bounded interval. Then the solutions $u_k$ for these data tend to $u$, uniformly on each bounded subset of $\mathbb{R} \times [0, \infty)$.
2. Such $g_k$ and $h_k$ exist.
:::

::: proof
For a point with $|x| \le R$ and $0 \le t \le T$ the formula uses the data on $I = [-R - cT, R + cT]$ only. As in part 3 of the theorem, $|u_k - u| \le \max_I |g_k - g| + T \max_I |h_k - h|$ there, and this tends to $0$. For part 2 let $g_k(x)$ be the double mean $k^2 \int_0^{1/k} \int_0^{1/k} g(x + y + z) \, dy \, dz$ and $h_k(x) = k \int_0^{1/k} h(x + y) \, dy$. These functions are of class $C^2$ and $C^1$. They converge uniformly on bounded intervals, since $g$ and $h$ are uniformly continuous on compact intervals.
:::

So $u$ is a limit of solutions, and it does not depend on how the data are made smooth. We call $u$ the *generalized solution* for the data $g$ and $h$. It is continuous and equals $g$ at $t = 0$, but it need not have the derivatives in the equation. Even $u_t(x, 0) = h(x)$ can fail at a corner of $g$, since $\frac{1}{2t}\big( g(x + ct) + g(x - ct) - 2g(x) \big)$ need not tend to $0$. If $h$ is bounded with finitely many jumps, the integrals still converge for suitable bounded $h_k$, and we use the same words.

## Domain of dependence and range of influence

::: definition def:pwv-domains (Domain of dependence, range of influence)
Let $t > 0$. The **domain of dependence** of the point $(x, t)$ is the interval $[x - ct, x + ct]$ of the line $t = 0$. The **range of influence** of a set $K \subseteq \mathbb{R}$ of the line $t = 0$ is the set of all $(x, t)$ with $t \ge 0$ and $|x - y| \le ct$ for some $y \in K$.
:::

::: lean def:pwv-domains
:::

@fig:pwv-domains shows both. The value $u(x, t)$ depends only on the data in the domain of dependence. If $g$ and $h$ are $0$ outside $K$, then $u = 0$ outside the range of influence of $K$. So no signal is faster than $c$.

::: figure fig:pwv-domains {fig=n9-pwv-domains width=0.95}
The speed is $c = 1$. (a) The domain of dependence of $(3, 2)$ is $[1, 5]$. (b) The range of influence of $[1, 2]$ lies between the lines $x = 1 - t$ and $x = 2 + t$.
:::

The triangle in part (a) belongs to the point $(3, 2)$ in a stronger sense. For each point in it the domain of dependence lies in $[1, 5]$. So the data on $[1, 5]$ determine $u$ in the whole triangle.

## The parallelogram rule

::: proposition prop:pwv-parallelogram (Parallelogram rule) {lean="none: needs the general solution F(x + ct) + G(x - ct) of the wave equation on an open set, which Mathlib does not have"}
Let $W \subseteq \mathbb{R}^2$ be open and $u \in C^2(W)$. Then $u$ solves $u_{tt} = c^2 u_{xx}$ on $W$ if and only if
$$ u(x, t) + u\big( x + c(\alpha - \beta), \, t + \alpha + \beta \big) = u(x + c\alpha, \, t + \alpha) + u(x - c\beta, \, t + \beta) $$ {#eq:pwv-parallelogram}
for all $\alpha, \beta > 0$ and $(x, t)$ for which the closed parallelogram with these four corners lies in $W$.
:::

The sides of the parallelogram are pieces of the lines $x \pm ct = \text{const}$, as in @fig:pwv-parallelogram. For $u = F(x + ct)$ two pairs of corners have equal values, and the rule holds. The same is true for $G(x - ct)$. @exr:pwv-parallelogram asks for the proof of both directions.

::: figure fig:pwv-parallelogram {fig=n9-pwv-parallelogram width=0.6}
The rule @eq:pwv-parallelogram for $c = 1$, $(x, t) = (2, 0.5)$, $\alpha = 1.5$ and $\beta = 1$. The sum of the values at the two filled points equals the sum at the two open points.
:::

No derivative occurs in the rule, so a function that is only continuous can satisfy it. The generalized solutions do: the rule passes from $u_k$ to the limit. We use the rule again for the leapfrog scheme.

::: check chk:pwv-dalembert
1. Let $c = 2$, $g(x) = x^2$ and $h(x) = x$. Find $u$, and check the equation and the data.
2. The data are $0$ outside $[-1, 1]$, and $c = 1$. At which times can the string move at $x = 10$, if $h = 0$? And if $h \ne 0$?
3. The data $g$ of two problems differ by at most $0.01$, and the data $h$ by at most $0.02$. How far can the solutions be apart at the time $5$?
:::
