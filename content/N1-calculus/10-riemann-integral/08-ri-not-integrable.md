---
title: A function without an integral
---

Monotone functions and continuous functions are integrable, and so are functions built from them by the rules of @sec:ri-properties. This section shows that not every bounded function is integrable, and it states without proof the exact condition, which the volume on measure and integration proves.

Recall Dirichlet's function $D$ from Chapter 5 (@prop:cont-dirichlet): $D(x) = 1$ when $x$ is rational and $D(x) = 0$ when $x$ is irrational. It is bounded, and it is discontinuous at every point.

::: proposition prop:ri-dirichlet (Dirichlet's function is not integrable)
On each interval $[a, b]$ with $a < b$, Dirichlet's function has $L(D, P) = 0$ and $U(D, P) = b - a$ for each partition $P$. So $L(D) = 0 < b - a = U(D)$, and $D$ is not integrable on $[a, b]$.
:::

::: proof
Each piece $[x_{k-1}, x_k]$ of $P$ has positive width. By @thm:reals-rationals-dense it contains a rational number, so $M_k = 1$. It also contains an irrational number: by density there is a rational $r$ with $x_{k-1} < r < x_k - \tfrac{\sqrt2}{n}$ for a large enough $n$, and then $r + \sqrt2/n$ is irrational and lies in the piece. So $m_k = 0$. Hence $L(D, P) = 0$ and $U(D, P) = \sum \Delta x_k = b - a$ for each $P$, and the supremum and the infimum over all $P$ are the same numbers.
:::

::: lean prop:ri-dirichlet
:::

@fig:ri-dirichlet-not-integrable shows the situation. No refinement helps, since each piece, however short, holds points of both kinds. The Riemann sums show the same thing: rational tags give the sum $b - a$, irrational tags give 0, and both kinds of tags exist for each partition.

::: figure fig:ri-dirichlet-not-integrable {fig=n1-dirichlet-not-integrable width=1}
(a) Dirichlet's function on $[0, 1]$, drawn as two dotted lines: the value 1 at the rational points and 0 at the irrational points. (b) For each partition, here one with five pieces, each piece holds points of both kinds. The upper rectangles fill the unit square, and the lower rectangles are flat, so $U(f, P) = 1$ and $L(f, P) = 0$.
:::

A second kind of failure is an unbounded function. Let $f(x) = 1/x$ for $0 < x \le 1$ and $f(0) = 0$. It has no upper sums, since $f$ is unbounded on the first piece of each partition, so it is not Riemann integrable on $[0, 1]$. The Riemann sums show the failure too: on the first piece $[0, x_1]$ the tag $t_1 = x_1/K$ gives the term $f(t_1) x_1 = K$, as large as we like. Yet the function $1/\sqrt x$, which is unbounded near 0 in the same way, encloses a region of finite area, as Chapter 12 shows. Chapter 12 treats such functions with improper integrals, as limits of integrals over $[c, 1]$ as $c \to 0^+$.

## Lebesgue's criterion

Dirichlet's function fails because it is discontinuous everywhere. A monotone function can have infinitely many discontinuities and is integrable. Thomae's function of Chapter 5 is discontinuous at each rational point and is integrable (@exr:ri-thomae). So the question is how large the set of discontinuities can be. The answer needs one more notion.

A set $A \subseteq \mathbb{R}$ has measure zero when, for each $\varepsilon > 0$, there are countably many open intervals that cover $A$ and whose lengths add up to less than $\varepsilon$. A single point has measure zero, and so does a finite set. A countable set $\{a_1, a_2, a_3, \dots\}$ has measure zero: cover $a_n$ by an interval of length $\varepsilon/2^{n+1}$, and the lengths add up to at most $\varepsilon/2$. Countable sets are those of F1, Chapter 10. So the rational numbers have measure zero, although they are dense. An interval $[a, b]$ with $a < b$ does not have measure zero; the proof of this fact needs more tools, and the volume on measure and integration gives it.

::: remark rem:ri-lebesgue (Lebesgue's criterion)
Henri Lebesgue proved in 1902 that a bounded function $f$ on $[a, b]$ is Riemann integrable if and only if the set of points where $f$ is discontinuous has measure zero. The proof belongs to the volume on measure and integration, which is its home; @exr:ri-lebesgue-criterion outlines it. The criterion explains the examples of this chapter at once. A continuous function has no discontinuities. A monotone function has countably many (@prop:monotone-discontinuities-countable). Thomae's function is discontinuous exactly at the rational points, a countable set. Dirichlet's function is discontinuous at all points of $[a, b]$, a set that does not have measure zero.
:::

The Riemann integral has a second weakness, and it led Lebesgue to a new integral. Let $q_1, q_2, q_3, \dots$ be the rational numbers in $[0, 1]$, and let $f_n$ be 1 at $q_1, \dots, q_n$ and 0 elsewhere. Each $f_n$ differs from 0 at finitely many points, so it is integrable with $\int_0^1 f_n = 0$ (@exr:ri-change-one-point). For each $x$ the values $f_n(x)$ increase and tend to $D(x)$. So a limit of integrable functions, each with integral 0, increasing and bounded by 1, has no Riemann integral. Chapter 14 shows that uniform limits of integrable functions are integrable, and Lebesgue's integral removes the problem for limits like this one.

::: check chk:ri-not-integrable
1. Let $f(x) = x$ for rational $x$ and $f(x) = 0$ for irrational $x$, on $[0, 1]$. Compute $U(f, P_n)$ and $L(f, P_n)$ for $n$ equal pieces. Is $f$ integrable?
2. Show that the set $\{1, \tfrac12, \tfrac13, \dots\}$ has measure zero by a direct cover.
3. Use @rem:ri-lebesgue to decide whether the function that is 1 on $\{1, \tfrac12, \tfrac13, \dots\}$ and 0 elsewhere on $[0, 1]$ is integrable.
:::
