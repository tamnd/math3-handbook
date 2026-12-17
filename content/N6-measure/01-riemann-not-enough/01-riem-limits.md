---
title: Limits that the Riemann integral loses
---

The Riemann integral handles one limit well: if $f_n \to f$ uniformly on $[a, b]$ and each $f_n$ is integrable, then $f$ is integrable and $\int f_n \to \int f$ (@thm:uniform-limit-integral). Most limits are not uniform. This section gives three examples where the Riemann integral cannot follow a limit.

## Spikes at the rationals

List the [[rational-number|rational numbers]] of $[0, 1]$ by their denominators in lowest terms, and for one denominator from left to right:
$$ r_1 = 0, \quad r_2 = 1, \quad r_3 = \tfrac12, \quad r_4 = \tfrac13, \quad r_5 = \tfrac23, \quad r_6 = \tfrac14, \quad r_7 = \tfrac34, \quad r_8 = \tfrac15, \quad \dots $$
Each rational of $[0, 1]$ appears exactly once, since only finitely many fractions have a given denominator. Let $f_n$ be the function on $[0, 1]$ that is $1$ at $r_1, \dots, r_n$ and $0$ elsewhere. @fig:riem-rational-spikes draws $f_3$, $f_7$ and $f_{23}$, and the limit.

::: figure fig:riem-rational-spikes {fig=n6-riem-rational-spikes width=1.0}
The functions $f_3$, $f_7$ and $f_{23}$, which are $1$ at the rationals of $[0, 1]$ with denominator at most $2$, $4$ and $8$, and $0$ elsewhere. Each has Riemann integral $0$. Their pointwise limit $D$ is $1$ at every rational and $0$ at every irrational, drawn as two dotted lines.
:::

The function $f_n$ is $0$ except at $n$ points. Changing a function at one point changes neither its integrability nor its integral (@exr:ri-change-one-point), so after $n$ changes $f_n$ is integrable with $\int_0^1 f_n = \int_0^1 0 = 0$. The sequence increases: $f_n \le f_{n+1}$, since $f_{n+1}$ has one more spike. At a rational point $x = r_m$ we have $f_n(x) = 1$ for all $n \ge m$, and at an irrational point $f_n(x) = 0$ for all $n$. So $f_n$ converges at every point to the Dirichlet function
$$ D(x) = \begin{cases} 1 & \text{if } x \text{ is rational}, \\ 0 & \text{if } x \text{ is irrational}, \end{cases} \qquad x \in [0, 1] . $$
Every piece of every partition of $[0, 1]$ contains rationals and irrationals. So every upper sum of $D$ is $1$ and every lower sum is $0$, and $D$ is not Riemann integrable (@prop:ri-dirichlet).

::: theorem thm:riem-limit-not-integrable (A monotone limit with no Riemann integral)
There are Riemann integrable functions $0 \le f_1 \le f_2 \le \dots \le 1$ on $[0, 1]$, each with $\int_0^1 f_n = 0$, such that $f_n(x)$ converges at every $x$ to a function that is not Riemann integrable.
:::

::: proof
Take the $f_n$ above; their limit is $D$.
:::

Any reasonable integral should give $\int_0^1 D = 0$. The Riemann integral cannot, since the convergence is not uniform: $D - f_n$ is $1$ at $r_{n+1}$.

## Cauchy sequences with no limit

The distance of N3 between integrable functions on $[0, 1]$ is
$$ d_1(f, g) = \int_0^1 |f - g| $$
(@eq:leb-d1). In N3 the stages $S_k$ of the fat Cantor set gave a Cauchy sequence $\varphi_k = \mathbf 1_{S_k}$ for $d_1$ with no Riemann integrable limit (@prop:leb-l1-not-complete). The stage $S_k$ comes from $S_{k-1}$ by removing an open interval of length $4^{-k}$ from the middle of each of its $2^{k-1}$ pieces, and $|S_k| = \frac12 + 2^{-k-1}$ (@eq:leb-fat-length). @fig:riem-volterra shows the first stages.

The trouble does not come from the jumps of $\varphi_k$: the same happens for continuous functions.

::: theorem thm:riem-not-complete (Continuous functions with no Riemann integrable limit)
There are continuous functions $g_k \colon [0, 1] \to [0, 1]$ that form a Cauchy sequence for $d_1$, such that there is no Riemann integrable function $g$ on $[0, 1]$ with $d_1(g_k, g) \to 0$.
:::

::: proof
Let $\delta_k = 8^{-k}$. Let $g_k$ be $1$ on $S_k$ and $0$ at the points of $[0, 1]$ at distance at least $\delta_k$ from $S_k$. For each piece $[c, d]$ of $S_k$, let $g_k$ be linear on the ramps $[c - \delta_k, c]$ and $[d, d + \delta_k]$, as far as they lie in $[0, 1]$. The gaps between the pieces have length at least $4^{-k} \ge 2\delta_k$, so the ramps do not overlap and $g_k$ is continuous. It differs from $\varphi_k$ only on at most $2^{k+1}$ ramps of length $\delta_k$, by at most $1$. So
$$ d_1(g_k, \varphi_k) \le 2^{k+1} \, 8^{-k} = 2 \cdot 4^{-k} \le 2^{-k} \qquad (k \ge 1) , $$
and $g_0 = \varphi_0 = 1$. For $l > k$, the triangle inequality and the bound $d_1(\varphi_k, \varphi_l) < 2^{-k-1}$ from the proof of @prop:leb-l1-not-complete give
$$ d_1(g_k, g_l) \le d_1(g_k, \varphi_k) + d_1(\varphi_k, \varphi_l) + d_1(\varphi_l, g_l) \le 2^{-k} + 2^{-k-1} + 2^{-l} < 2^{1-k} . $$
So $(g_k)$ is a Cauchy sequence. If a Riemann integrable $g$ had $d_1(g_k, g) \to 0$, then
$$ d_1(\varphi_k, g) \le d_1(\varphi_k, g_k) + d_1(g_k, g) \le 2^{-k} + d_1(g_k, g) \to 0 , $$
which @prop:leb-l1-not-complete rules out.
:::

So the [[complete-metric-space|completion]] of $C[0, 1]$ for $d_1$ is larger than the set of Riemann integrable functions. The limit that the sequence wants is the indicator of the fat Cantor set $S = \bigcap_k S_k$, with integral $\lim \int \varphi_k = \frac12$, and to give it that integral we must say that $S$, which contains no interval, has length $\frac12$.

## A derivative with no integral

If $F$ is differentiable on $[a, b]$ and $F'$ is Riemann integrable, then $\int_a^b F' = F(b) - F(a)$. The integrability of $F'$ is a real hypothesis, even when $F'$ is bounded.

::: remark rem:riem-volterra (Volterra's function)
Volterra built a function $V$ on $[0, 1]$ that is differentiable at every point, with a bounded derivative, such that $V'$ is not Riemann integrable [@volterra1881]. The construction uses the fat Cantor set $S$ (@rem:leb-volterra, @exr:leb-volterra). On each open interval $(a, b)$ removed from $[0, 1]$ to make $S$, the function $V$ looks near $a$ like $(x - a)^2 \sin \frac{1}{x - a}$, near $b$ like the mirror image, and it is $0$ on $S$. Near each end $a$ the derivative $2(x - a) \sin \frac{1}{x - a} - \cos \frac{1}{x - a}$ swings between values close to $-1$ and $1$ (@fig:riem-volterra). Every point of $S$ is a limit of such ends, so $V'$, which is $0$ on $S$, is discontinuous on $S$, a set of length $\frac12$, and $V'$ is not Riemann integrable by @thm:leb-criterion.
:::

::: figure fig:riem-volterra {fig=n6-riem-volterra width=0.95}
Left: the stages $S_0, \dots, S_5$ of the fat Cantor set, of lengths $\frac12 + 2^{-k-1}$. Right: near the left end $a$ of a removed interval, Volterra's function is $V(x) = (x - a)^2 \sin \frac{1}{x - a}$, drawn as $8V$ in ink, and its derivative $V'$ (accent) swings between values near $-1$ and $1$ however close to $a$ one looks.
:::

So $\int_0^1 V' = V(1) - V(0)$ cannot be written down with the Riemann integral. Chapter 10 proves that with the Lebesgue integral a function with a bounded derivative is always the integral of its derivative.

All three examples have one root: a limit, or a derivative, produces a function whose discontinuities fill a set that is not of [[measure-zero|measure zero]], and the Riemann integral, which sees the domain only through intervals, cannot handle such a set.

::: check chk:riem-limits
1. Find $r_9, \dots, r_{13}$ in the list of the rationals of $[0, 1]$.
2. Let $h_n(x) = x^n$ on $[0, 1]$. Does $h_n$ converge pointwise to a Riemann integrable function? Is the convergence uniform?
3. In the proof of @thm:riem-not-complete, compute $d_1(g_1, \varphi_1)$ exactly.
:::
