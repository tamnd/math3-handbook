---
title: Distribution functions
---

A distribution is a function on all Borel sets, and most Borel sets are hard to describe. A function of one real variable is much easier to handle: we can draw its graph, compute with it and store it in a table. Can one such function hold the whole distribution? Take the half-lines $(-\infty, x]$. Their probabilities $\mathbb{P}(X \le x)$ form one function of $x$, and this section shows that it holds all the information.

## The definition and three examples

::: definition def:distribution-function (Distribution function)
The **distribution function** of a random variable $X$ is the function $F_X : \mathbb{R} \to [0, 1]$ with
$$ F_X(x) = \mathbb{P}(X \le x) = \mu_X\big((-\infty, x]\big) . $$
Many books call it the cumulative distribution function, or the cdf. We write $F$ for $F_X$ when only one random variable is in play.
:::

::: lean def:distribution-function
:::

Let $X$ be the number of heads in three tosses of a fair coin. For $x < 0$ the event $\{X \le x\}$ is empty, so $F(x) = 0$. For $0 \le x < 1$ it is $\{X = 0\}$, so $F(x) = \frac18$. For $1 \le x < 2$ it is $\{X \le 1\}$, with the probability $\frac18 + \frac38 = \frac48$. Then $F(x) = \frac78$ on $[2, 3)$, and $F(x) = 1$ for $x \ge 3$. @fig:rv-cdf-discrete shows the graph, a staircase that jumps at the values of $X$. The size of each jump is the probability of the value.

::: figure fig:rv-cdf-discrete {fig=p1-cdf-discrete width=0.8}
The distribution function of the number of heads in three tosses. It jumps at 0, 1, 2 and 3 by $\frac18$, $\frac38$, $\frac38$ and $\frac18$. At each jump the value of $F$ is the upper one (full dot), not the lower one (hollow dot).
:::

For a point $\omega$ uniform in $[0, 1]$ and $X(\omega) = \omega$, we get $F(x) = \mathbb{P}([0, x]) = x$ for $0 \le x \le 1$, with $F = 0$ to the left and $F = 1$ to the right. For a waiting time, take the same $\omega$ in $[0, 1)$ and let $T(\omega) = -\ln(1 - \omega)$. For $t \ge 0$, the event $\{T \le t\}$ is $\{1 - \omega \ge e^{-t}\} = [0, 1 - e^{-t}]$, so
$$ F_T(t) = 1 - e^{-t} \quad (t \ge 0), \qquad F_T(t) = 0 \quad (t < 0) . $$
@fig:rv-cdf-continuous shows the two graphs. They have no jumps, because no single value has a positive probability. We call $T$ a waiting time with the rate 1. Chapter 6 explains why it models a waiting time without memory, such as the wait for a click of a Geiger counter.

::: figure fig:rv-cdf-continuous {fig=p1-cdf-continuous width=1.0}
Two distribution functions without jumps. (a) A point uniform in $[0, 1]$: $F(x) = x$ on $[0, 1]$. (b) The waiting time $T$ with $F(t) = 1 - e^{-t}$ for $t \ge 0$; it approaches 1 but never reaches it.
:::

The third example mixes the two kinds. A traffic light is green for 1 minute and red for 2 minutes, and you arrive at a time that is uniform in the cycle of 3 minutes. If the light is green, you wait $W = 0$. If it is red, you wait until it turns green, and the wait is uniform in $[0, 2]$. So $\mathbb{P}(W = 0) = \frac13$, and for $0 \le w \le 2$, you wait at most $w$ minutes when the light is green or the red phase has at most $w$ minutes left:
$$ F_W(w) = \frac13 + \frac{w}{3} \qquad (0 \le w \le 2) . $$
@fig:rv-cdf-mixed shows a jump of $\frac13$ at 0, then a ramp up to 1 at $w = 2$.

::: figure fig:rv-cdf-mixed {fig=p1-cdf-mixed width=0.8}
The wait $W$ at a traffic light that is green for 1 minute and red for 2 minutes. The distribution function jumps by $\mathbb{P}(W = 0) = \frac13$ at 0, then rises in a straight line to 1 at $w = 2$.
:::

## The properties of a distribution function

All three graphs rise from 0 to 1, and at each jump the value sits on the upper step. These properties hold for every random variable. For a nondecreasing function $F$, the limits from the left and from the right exist at each point (N1, Chapter 5), and we write $F(x-) = \lim_{y \uparrow x} F(y)$.

::: theorem thm:cdf-properties (Properties of a distribution function)
Let $F$ be the distribution function of a random variable $X$. Then:

1. $F$ is nondecreasing: $x \le y$ implies $F(x) \le F(y)$;
2. $F$ is continuous from the right: $\lim_{y \downarrow x} F(y) = F(x)$ for each $x$;
3. $\lim_{x \to -\infty} F(x) = 0$ and $\lim_{x \to +\infty} F(x) = 1$;
4. $F(x-) = \mathbb{P}(X < x)$, so the jump of $F$ at $x$ is $F(x) - F(x-) = \mathbb{P}(X = x)$.
:::

::: proof
1. If $x \le y$, then $\{X \le x\} \subseteq \{X \le y\}$, and monotonicity of probability (@thm:probability-properties) gives $F(x) \le F(y)$.

2. Since $F$ is nondecreasing, the limit from the right exists, and it equals the limit along the sequence $x + \frac1n$. The events $\{X \le x + \frac1n\}$ decrease as $n$ grows, and their intersection is $\{X \le x\}$: a number that is at most $x + \frac1n$ for each $n$ is at most $x$. Continuity from above (@thm:continuity-of-probability) gives $F(x + \frac1n) \to F(x)$.

3. The events $\{X \le -n\}$ decrease to $\varnothing$, since each real number $X(\omega)$ is larger than $-n$ for large $n$. So $F(-n) \to \mathbb{P}(\varnothing) = 0$, and since $F$ is nondecreasing, $F(x) \to 0$ as $x \to -\infty$. In the same way the events $\{X \le n\}$ increase to $\Omega$, and continuity from below gives $F(n) \to 1$.

4. The events $\{X \le x - \frac1n\}$ increase, and their union is $\{X < x\}$. Continuity from below gives $F(x - \frac1n) \to \mathbb{P}(X < x)$, and this limit is $F(x-)$. Then $\mathbb{P}(X = x) = \mathbb{P}(X \le x) - \mathbb{P}(X < x) = F(x) - F(x-)$.
:::

::: lean thm:cdf-properties
:::

Part 4 says that $F$ is continuous at $x$ exactly when $\mathbb{P}(X = x) = 0$. The waiting time $T$ has a continuous $F$, so each single value has the probability 0, as for the uniform point of Chapter 1.

## Probabilities of intervals

The distribution function gives the probability of each interval, by differences and by @thm:cdf-properties. For $a < b$:
$$ \mathbb{P}(a < X \le b) = F(b) - F(a), \qquad \mathbb{P}(X > a) = 1 - F(a), $$
$$ \mathbb{P}(a \le X \le b) = F(b) - F(a-), \qquad \mathbb{P}(a < X < b) = F(b-) - F(a), $$
$$ \mathbb{P}(a \le X < b) = F(b-) - F(a-) . $$
The first one holds because $\{X \le b\}$ is the disjoint union of $\{X \le a\}$ and $\{a < X \le b\}$. The others follow in the same way with part 4. When $F$ is continuous, the four intervals with the ends $a$ and $b$ all have the probability $F(b) - F(a)$.

::: example ex:rv-traffic-light (A worked example: the traffic light)
For the wait $W$ of @fig:rv-cdf-mixed, find the probability that you wait at most one minute, that you wait but at most one minute, and that you wait more than 90 seconds.

At most one minute: $\mathbb{P}(W \le 1) = F(1) = \frac13 + \frac13 = \frac23$. You wait but at most one minute: $\mathbb{P}(0 < W \le 1) = F(1) - F(0) = \frac23 - \frac13 = \frac13$. More than 90 seconds: $\mathbb{P}(W > 1.5) = 1 - F(1.5) = 1 - \frac{1 + 1.5}{3} = \frac16$. Check the last one directly: you arrive in the first half minute of the red phase, a time window of 0.5 minutes in a cycle of 3 minutes.
:::

## A distribution function determines the distribution

The function $F_X$ gives the probability of each interval. Does it give $\mu_X(B)$ for every Borel set $B$? Yes. We first state the theorem of measure theory that we need.

::: theorem thm:rv-uniqueness (Uniqueness of a probability on the line)
Let $\mu$ and $\nu$ be probability measures on $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$ with $\mu((-\infty, x]) = \nu((-\infty, x])$ for each $x \in \mathbb{R}$. Then $\mu(B) = \nu(B)$ for each Borel set $B$.
:::

::: lean thm:rv-uniqueness
:::

We do not prove this theorem here. It follows from a general result on the uniqueness of measures, because the half-lines are closed under intersections and generate $\mathcal{B}(\mathbb{R})$, and N6 proves it in full. This is the same kind of fact as the uniqueness half of @thm:uniform-interval-exists. Billingsley (1995) gives the proof in the setting of probability [@billingsley1995].

::: theorem thm:cdf-determines-distribution (A distribution function determines the distribution)
Let $X$ and $Y$ be random variables, possibly on different probability spaces. If $F_X(x) = F_Y(x)$ for each $x \in \mathbb{R}$, then $\mu_X = \mu_Y$: that is, $\mathbb{P}(X \in B) = \mathbb{P}(Y \in B)$ for each Borel set $B$.
:::

::: proof
The distributions $\mu_X$ and $\mu_Y$ are probability measures on $(\mathbb{R}, \mathcal{B}(\mathbb{R}))$ by @prop:rv-distribution-is-probability, and $\mu_X((-\infty, x]) = F_X(x) = F_Y(x) = \mu_Y((-\infty, x])$ for each $x$. Now @thm:rv-uniqueness gives $\mu_X = \mu_Y$.
:::

::: lean thm:cdf-determines-distribution
:::

Without the uniqueness theorem we can still go a long way: the formulas for intervals above show by hand that $\mu_X$ and $\mu_Y$ agree on all intervals and on all finite unions of disjoint intervals. @exr:rv-cdf-determines asks you to do this. The theorem adds all the other Borel sets.

There is a converse: each function with the properties 1, 2 and 3 of @thm:cdf-properties is the distribution function of some random variable. We prove it in @sec:rv-quantiles with the quantile function. So a distribution on the line, a random variable up to its distribution, and a nondecreasing right-continuous function from 0 to 1 are three views of one object.

::: pitfall pit:rv-less-or-equal (Less than, or less than or equal?)
With a jump at $x$, the numbers $\mathbb{P}(X \le x)$ and $\mathbb{P}(X < x)$ differ. For the number of heads in three tosses, $\mathbb{P}(X \le 1) = \frac12$ but $\mathbb{P}(X < 1) = \frac18$. So read each formula with care, and check at the jumps. Some books, mostly older ones, define $F(x) = \mathbb{P}(X < x)$. Their $F$ is continuous from the left, and their formulas for intervals change at the ends.
:::

::: check chk:rv-distribution-functions
1. A random variable takes the values 1, 2 and 4 with the probabilities $\frac12$, $\frac13$ and $\frac16$. Draw its distribution function, and find $F(3)$, $F(4)$ and $F(4-)$.
2. For the waiting time with $F(t) = 1 - e^{-t}$, find $\mathbb{P}(1 < T \le 2)$ and the number $t$ with $\mathbb{P}(T > t) = \frac12$.
3. Is $G(x) = \frac12 + \frac1\pi \arctan x$ a distribution function? Is $H(x) = \frac12 (1 + \sin x)$ one?
:::
