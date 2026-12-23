---
title: Variations
---

A function on $\mathbb{R}^n$ has derivatives in directions. A functional has a curve as its argument, and a direction is then a vector field along the curve. This section computes the derivative [@arnold1989, §12], [@gelfandfomin1963, Chapter 1].

## Functionals

::: definition def:varp-functional (Functional of a Lagrangian)
Let $W \subseteq \mathbb{R}^n \times \mathbb{R}^n \times \mathbb{R}$ be open. Let $L(q, v, t)$ be a continuous function on $W$ with continuous partial derivatives $L_{q^i}$ and $L_{v^i}$. For a $C^1$ curve $q \colon [a, b] \to \mathbb{R}^n$ with $(q(t), q'(t), t) \in W$ for all $t$, let
$$ S(q) = \int_a^b L(q(t), q'(t), t) \, dt . $$ {#eq:varp-functional}
We call $S$ the [functional]{.idx} of the Lagrangian $L$, and we call these curves admissible.
:::

::: lean def:varp-functional
:::

We write $L_q = (L_{q^1}, \dots, L_{q^n})$ and $L_v = (L_{v^1}, \dots, L_{v^n})$, and $L_q \cdot h = \sum_i L_{q^i} h^i$. As in Chapter 2, $q$ and $v$ are independent variables of $L$. We take the partial derivatives first and put $v = q'(t)$ after that.

The set $W$ matters. For the length of a curve in the plane, $L = \lvert v \rvert$. This function is not differentiable at $v = 0$, so $W$ is the set $v \ne 0$, and the admissible curves are the regular ones. For the time of descent $W$ also needs $y > 0$, so the start of the bead is outside of it. We must treat that point separately.

::: definition def:varp-variation (Variation with fixed ends)
Let $q \colon [a, b] \to \mathbb{R}^n$ be a $C^1$ curve. A variation of $q$ is a family of curves $q_s$, for $\lvert s \rvert < \varepsilon$, with $q_0 = q$, for which $Q(s, t) = q_s(t)$ has continuous partial derivatives $\partial_s Q$, $\partial_t Q$ and $\partial_s\partial_t Q$. Its variation field is $h(t) = \partial_s Q(0, t)$. It is a **variation with fixed ends** if $q_s(a) = q(a)$ and $q_s(b) = q(b)$ for all $s$. Then $h(a) = h(b) = 0$.
:::

::: lean def:varp-variation
:::

In @fig:varp-variation the curves of a variation share both ends.

::: figure fig:varp-variation {fig=c8-varp-variation width=0.75}
A curve $q$ (thick) and a variation $q_s$ with fixed ends. The arrows are the variation field $h$, which vanishes at the ends.
:::

For each $C^1$ field $h$ with $h(a) = h(b) = 0$ the family $q_s = q + sh$ is one, with the variation field $h$. For a general family, @lem:li-differentiate-under gives
$$ \partial_s Q(s, t) = \partial_s Q(s, a) + \int_a^t \partial_s\partial_\tau Q(s, \tau) \, d\tau , $$ {#eq:varp-mixed}
so $h$ is $C^1$ and $h'(t) = \partial_s\partial_t Q(0, t)$.

## The first variation

::: theorem thm:varp-first-variation (First variation)
Let $q_s$ be a variation of an admissible curve $q$ with the variation field $h$, not necessarily with fixed ends. For small $\lvert s \rvert$ the curves $q_s$ are admissible, $S(q_s)$ is differentiable at $s = 0$, and its derivative there is
$$ \delta S(q)[h] = \int_a^b \big( L_q \cdot h + L_v \cdot h' \big) \, dt , $$ {#eq:varp-first-variation}
with $L_q$ and $L_v$ taken at $(q(t), q'(t), t)$. If $t \mapsto L_v(q(t), q'(t), t)$ is $C^1$, then
$$ \delta S(q)[h] = \int_a^b \Big( L_q - \frac{d}{dt} L_v \Big) \cdot h \, dt + \big[ L_v \cdot h \big]_a^b . $$ {#eq:varp-first-variation-parts}
:::

::: proof
The set of the points $(q(t), q'(t), t)$, $a \le t \le b$, is compact in the open set $W$. Since $Q$ and $\partial_t Q$ are continuous, and uniformly so on $[-\varepsilon/2, \varepsilon/2] \times [a, b]$, there is an $\varepsilon_1 > 0$ with $(q_s(t), q_s'(t), t) \in W$ for $\lvert s \rvert < \varepsilon_1$. There the function $\varphi(s, t) = L(q_s(t), q_s'(t), t)$ is continuous. By the chain rule it has the continuous partial derivative
$$ \partial_s \varphi = L_q \cdot \partial_s Q + L_v \cdot \partial_s\partial_t Q . $$
Put $t = a + (b - a)\tau$ and use @lem:li-differentiate-under on $0 \le \tau \le 1$. So $S(q_s)$ is differentiable, with the derivative $\int_a^b \partial_s\varphi \, dt$. At $s = 0$ we have $\partial_s Q = h$ and $\partial_s\partial_t Q = h'$, which is @eq:varp-first-variation. When $L_v$ is $C^1$ along $q$, integrate $L_v \cdot h'$ by parts (@thm:integration-by-parts).
:::

::: lean thm:varp-first-variation
:::

The derivative depends on the family only through $h$. It is linear in $h$, and we call it the first variation of $S$ at $q$.

::: definition def:varp-stationary (Stationary curve)
An admissible curve $q$ is a **stationary curve** of $S$ if $\delta S(q)[h] = 0$ for each $C^1$ field $h$ with $h(a) = h(b) = 0$. Equivalently, the derivative of $S(q_s)$ at $s = 0$ is $0$ for each variation with fixed ends.
:::

::: lean def:varp-stationary
:::

An older name is extremal. If $S(q)$ is the least value of $S$ among the admissible curves with the ends of $q$, then $S(q_s)$ has a minimum at $s = 0$, and $q$ is stationary. The converse is false, as @sec:varp-hamilton shows.

::: example ex:varp-not-stationary (A straight path that is not stationary)
Let $S(q) = \frac12\int_0^1 (q'^2 - q^2) \, dt$, let $q(t) = t$, and let $h(t) = t(1 - t)$. By @eq:varp-first-variation, $\delta S(q)[h] = \int_0^1 (h' - th) \, dt = -\frac1{12}$. So $q$ is not stationary. In full,
$$ S(q + sh) = \tfrac13 - \tfrac1{12} s + \tfrac{3}{20} s^2 , $$
with the least value $\frac13 - \frac{5}{432} = 0.321759$ at $s = \frac{5}{18}$. The stationary curve with the same ends is $\sin t/\sin 1$ (@sec:varp-hamilton), with the value $\frac12\cot 1 = 0.321046$.
:::

::: pitfall pit:varp-regular (Length at a point where the velocity is zero)
Let $q$ be a constant curve in the plane, and let $q_s = q + sh$ with $h \ne 0$ and $h(a) = h(b) = 0$. The length of $q_s$ is $\lvert s \rvert \int_a^b \lvert h' \rvert \, dt$. It has no derivative at $s = 0$, although $q$ has the least length. The formula @eq:varp-first-variation needs $v \ne 0$ along the whole curve.
:::

## The fundamental lemma

A stationary curve gives $\int (L_q - \frac{d}{dt}L_v) \cdot h \, dt = 0$ for many fields $h$. The next lemma removes the integral.

::: lemma lem:varp-fundamental (Fundamental lemma)
Let $f \colon [a, b] \to \mathbb{R}^n$ be continuous, with $\int_a^b f \cdot h \, dt = 0$ for each smooth $h \colon [a, b] \to \mathbb{R}^n$ that vanishes near $a$ and near $b$. Then $f = 0$.
:::

::: lean lem:varp-fundamental
:::

The idea is to choose $h$ as a bump near one point, as in @fig:varp-bump.

::: figure fig:varp-bump {fig=c8-varp-bump width=0.7}
The proof of the fundamental lemma. Near a point $t_0$ with $f(t_0) > 0$ the function $f$ stays above $\frac12 f(t_0)$. A smooth bump $\beta$ that lives there makes $\int f\beta \, dt$ positive.
:::

The proof with this bump is @exr:varp-fundamental. The lemma needs only smooth $h$. So a curve is already stationary when $\delta S(q)[h] = 0$ for the smooth fields that vanish near the ends, if $L_v$ is $C^1$ along $q$.

::: check chk:varp-first-variation
1. Find $\delta S(q)[h]$ for $S(q) = \int_0^1 q'^2 \, dt$ at $q(t) = t$, and show that $q$ is stationary.
2. Show that $S(q) = \int_0^1 q \, dt$ has no stationary curve.
3. Show that every $C^1$ curve is stationary for $S(q) = \int_a^b q\,q' \, dt$, in two ways.
:::
