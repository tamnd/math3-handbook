---
title: Maps of the circle
---

A map of the circle is a map of an interval whose ends are glued. It is easier to work with a map of the line that covers it, its lift. The lift gives each circle map an integer, its degree, and it makes the rotations of the circle easy to study.

## The circle and its lifts

We write the circle as $\mathbb{S} = \mathbb{R}/\mathbb{Z}$, the set of real numbers modulo $1$, with the projection $\pi \colon \mathbb{R} \to \mathbb{S}$ and the distance
$$ d(\pi(x), \pi(y)) = \min_{k \in \mathbb{Z}} |x - y - k| . $$
So the circle has the length $1$, and $d$ is the length of the shorter arc. The map $\pi(x) \mapsto (\cos 2\pi x, \sin 2\pi x)$ is a homeomorphism onto the unit circle $S^1$ of the plane. A continuous function on $\mathbb{S}$ is a continuous function on $\mathbb{R}$ with the period $1$.

::: definition def:orb-lift (Lift)
Let $f \colon \mathbb{S} \to \mathbb{S}$ be continuous. A **lift of a circle map** $f$ is a continuous map $F \colon \mathbb{R} \to \mathbb{R}$ with $\pi \circ F = f \circ \pi$.
:::

So $F$ follows the values of $f$ as real numbers, without reducing them modulo $1$. The rotation $R_\alpha$ has the lift $F(x) = x + \alpha$, and the doubling map has the lift $F(x) = 2x$. The lift of $R_\alpha$ is not unique: $x + \alpha + 3$ is another one.

::: proposition prop:orb-lift-exists (Lifts exist)
Every continuous map $f \colon \mathbb{S} \to \mathbb{S}$ has a lift. Two lifts differ by an integer constant. For every lift $F$ there is an integer $d$ with
$$ F(x + 1) = F(x) + d \qquad (x \in \mathbb{R}) , $$ {#eq:orb-degree}
and $d$ is the same for all lifts of $f$.
:::

::: proof
Let $e(x) = (\cos 2\pi x, \sin 2\pi x)$ and $u(s) = e(\tilde f(s))$ for $s \in [0, 1]$, where $\tilde f(s)$ is any real number in the class $f(\pi(s))$. Then $u \colon [0, 1] \to S^1$ is continuous. By @lem:phpl-lift of N4 there is a continuous $\theta \colon [0, 1] \to \mathbb{R}$ with $u(s) = (\cos \theta(s), \sin \theta(s))$. Set $F_0(s) = \theta(s)/2\pi$. Then $\pi(F_0(s)) = f(\pi(s))$ for $s \in [0, 1]$. Since $\pi(0) = \pi(1)$, the number $d = F_0(1) - F_0(0)$ is an integer. Define $F(x) = F_0(x - j) + jd$ for $j \le x \le j + 1$; the two formulas agree at the integers, so $F$ is continuous, and $\pi \circ F = f \circ \pi$.

If $F$ and $G$ are lifts, then $\pi(F(x)) = \pi(G(x))$, so $F(x) - G(x)$ is an integer for each $x$. A continuous function with integer values on $\mathbb{R}$ is constant. In the same way, $F(x + 1) - F(x)$ is a continuous function with integer values, since $\pi(F(x + 1)) = f(\pi(x + 1)) = f(\pi(x)) = \pi(F(x))$. So it is a constant $d$, and adding a constant to $F$ does not change it.
:::

::: definition def:orb-degree (Degree)
The integer $d$ of @eq:orb-degree is the **degree of a circle map** $f$, written $\deg f$.
:::

The degree counts how many times $f(x)$ goes around the circle while $x$ goes around once. The rotations have degree $1$, the doubling map has degree $2$ and a constant map has degree $0$. A lift of $f \circ g$ is $F \circ G$, and $F(G(x + 1)) = F(G(x) + \deg g) = F(G(x)) + \deg f \deg g$, so
$$ \deg(f \circ g) = \deg f \, \deg g , \qquad \deg f^n = (\deg f)^n . $$
A homeomorphism $f$ has an inverse $g$ with $\deg f \deg g = \deg \mathrm{id} = 1$, so its degree is $1$ or $-1$. The reflection $x \mapsto -x$ has degree $-1$.

@fig:orb-lift shows a circle map of degree $2$ whose lift is not linear. Its graph on $[0, 1)$ has two branches, each of which runs once around the circle. Since $F'(x) \ge 2 - 0.24\pi > 1$, the map stretches every short arc, as the doubling map does. Chapter 4 shows that such an expanding map of degree $2$ is conjugate to the doubling map.

::: figure fig:orb-lift {fig=n10-orb-lift panels=2 width=1.0}
A circle map of degree $2$. (a) Its lift $F(x) = 2x + 0.12 \sin 2\pi x$ on $[0, 2]$, with $F(x + 1) = F(x) + 2$ and $F' > 0$. (b) The map $f(x) = F(x) \bmod 1$ on $[0, 1)$: its graph has two increasing branches, which break at $x = \frac12$, where $F$ crosses $1$.
:::

A circle map of degree $d \ne 1$ has at least $|d - 1|$ fixed points. A fixed point of $f$ is a point $x$ with $F(x) - x \in \mathbb{Z}$, and the function $F(x) - x$ increases by $d - 1$ over $[0, 1]$, so it takes at least $|d - 1|$ integer values on $[0, 1)$, each at a different point. For the doubling map this gives the one fixed point $0$, and for $D^n$, which has degree $2^n$, it gives the bound $2^n - 1$ of @prop:orb-doubling-periodic.

## Rotations

A rotation $R_\alpha$ with a rational $\alpha$ comes back to its start, and one with an irrational $\alpha$ never does.

::: theorem thm:orb-irrational-rotation (Rotations of the circle)
Let $R_\alpha$ be the rotation of the circle by $\alpha$.

1. If $\alpha = p/q$ with $q \ge 1$ and $p, q$ coprime, every point is periodic with prime period $q$.
2. If $\alpha$ is irrational, no point is periodic, and every orbit is dense in the circle.
:::

::: proof
We have $R_\alpha^n(x) = x$ if and only if $n\alpha$ is an integer. For $\alpha = p/q$ in lowest terms this holds exactly when $q$ divides $n$, which proves 1 and the first claim of 2.

Let $\alpha$ be irrational, let $x \in \mathbb{S}$ and let $N \ge 1$. Cut the circle into the $N$ arcs $[j/N, (j + 1)/N)$. Of the $N + 1$ points $R_\alpha^n(x)$, $0 \le n \le N$, two lie in the same arc, by the pigeonhole principle. If these are $R_\alpha^m(x)$ and $R_\alpha^n(x)$ with $m < n$, then $k = n - m \ge 1$ has $d(R_\alpha^k(x), x) < 1/N$. Since $R_\alpha^k = R_{k\alpha}$ is a rotation, it moves every point by the same distance $\beta = d(R_\alpha^k(x), x)$, always in the same direction. We have $\beta > 0$, since $k\alpha$ is not an integer. The points $x, R_\alpha^k(x), R_\alpha^{2k}(x), \ldots$ go around the circle in steps of length $\beta < 1/N$, so they meet every arc of length $1/N$. They lie in the orbit of $x$. Since $N$ is arbitrary, the orbit meets every open arc, and it is dense.
:::

@fig:orb-rotation shows the orbit of $0$ under the rotation by the golden ratio $\alpha = (\sqrt5 - 1)/2$. The points fill the circle evenly. At each stage they cut the circle into arcs of at most three different lengths, which is the content of the three gap theorem. For $300$ points the lengths are $0.0019$, $0.0031$ and $0.0050$, and the longest is the sum of the other two. The largest gap among the first $N$ points is less than $2/N$ for $N = 30$, $100$ and $300$. Chapter 11 shows that the orbit spends in each arc a share of time equal to its length.

::: figure fig:orb-rotation {fig=n10-orb-rotation panels=3 width=1.0}
The first $30$, $100$ and $300$ points of the orbit of $0$ under the rotation of the circle by the golden ratio $\alpha = (\sqrt5 - 1)/2$, drawn as ticks at the angles $2\pi n\alpha$. At each stage the gaps between neighbouring points take at most three lengths, and the largest gap is below $\frac1{10}$ for $30$ points and below $\frac1{100}$ for $300$ points.
:::

Orbits of the doubling map can also be dense. Write the binary blocks of length $1$, then those of length $2$, and so on, one after the other, and let $x$ be the number with these digits: $x = 0.0\,1\,00\,01\,10\,11\,000\ldots$. Every block of digits appears in $x$, so by @eq:orb-doubling-binary some iterate $D^n(x)$ begins with any prescribed block. These iterates come within $2^{-m}$ of any point, for every $m$. So the doubling map has a dense orbit and a dense set of periodic points. Chapter 10 shows that these two properties, with the separation of nearby orbits, make up chaos.

::: check chk:orb-circle
1. Find a lift of $f(x) = 3x \bmod 1$ and the degree of $f$. How many fixed points does $f$ have?
2. Which points of the circle are periodic under the rotation by $\frac{3}{8}$, and with what prime period?
3. For $\alpha = \sqrt2$, find an $n$ with $d(R_\alpha^n(0), 0) < \frac1{10}$.
:::
