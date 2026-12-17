---
title: Conjugacy
---

Two maps can be the same map seen through different coordinates. Then every statement about the orbits of one is a statement about the orbits of the other. This section makes the idea precise, and it shows that the tent map, the logistic map with $\mu = 4$ and the doubling map are, in this sense, nearly the same map.

## Conjugate maps

::: definition def:orb-conjugacy (Conjugacy)
Let $f \colon X \to X$ and $g \colon Y \to Y$ be continuous maps of metric spaces. A homeomorphism $h \colon X \to Y$ with
$$ h \circ f = g \circ h $$ {#eq:orb-conjugacy}
is a **conjugacy of maps** from $f$ to $g$, and then $f$ and $g$ are conjugate maps. A continuous map $h$ of $X$ onto $Y$ with @eq:orb-conjugacy is a **semiconjugacy** from $f$ to $g$.
:::

The equation @eq:orb-conjugacy says that the square of maps commutes: going from $X$ to $Y$ by $h$ and then one step by $g$ is the same as one step by $f$ and then $h$. So $g = h \circ f \circ h^{-1}$, and $g$ is $f$ written in the coordinate $y = h(x)$. By induction, $h \circ f^n = g^n \circ h$ for all $n \ge 0$, since $h \circ f^{n+1} = h \circ f \circ f^n = g \circ h \circ f^n$. N4 uses the same idea for flows, with a topological conjugacy that sends the orbits of one flow to the orbits of the other. When a semiconjugacy from $f$ to $g$ exists, $g$ is called a factor of $f$. Then $g$ is a simplified copy of $f$, in which some points of $X$ have been merged.

::: theorem thm:orb-conjugacy-keeps (What a conjugacy keeps)
Let $h$ be a conjugacy from $f \colon X \to X$ to $g \colon Y \to Y$, and let $x \in X$. Then:

1. $h$ maps the forward orbit of $x$ onto the forward orbit of $h(x)$;
2. $x$ is a periodic point of prime period $n$ of $f$ if and only if $h(x)$ is one of $g$, and $h$ maps $\operatorname{Per}_n(f)$ one to one onto $\operatorname{Per}_n(g)$;
3. $h(\omega(x)) = \omega(h(x))$;
4. a fixed point $p$ of $f$ is attracting, or repelling, if and only if $h(p)$ is attracting, or repelling, for $g$;
5. the forward orbit of $x$ is dense in $X$ if and only if the forward orbit of $h(x)$ is dense in $Y$.
:::

::: proof
For 1, $h(f^n(x)) = g^n(h(x))$ for all $n$. For 2, since $h$ is one to one, $f^n(x) = x$ holds if and only if $h(f^n(x)) = h(x)$, that is $g^n(h(x)) = h(x)$. So $x$ and $h(x)$ have the same periods, and the same least period. For 5, a homeomorphism maps the closure of a set onto the closure of its image, so it maps dense sets to dense sets, and so does its inverse. Parts 3 and 4 are @exr:orb-conjugacy-keeps.
:::

A conjugacy is only a homeomorphism, and it need not keep derivatives. The maps $x \mapsto 2x$ and $x \mapsto 3x$ of $(0, \infty)$ are conjugate by a power map (@exr:orb-power-conjugacy), although their derivatives differ. If $h$ is a diffeomorphism, the multipliers of the cycles are kept. Indeed, differentiating $h \circ f^n = g^n \circ h$ at a point $x$ of period $n$ gives
$$ h'(x) \, (f^n)'(x) = (g^n)'(h(x)) \, h'(x) , $$
and $h'(x) \ne 0$. So a smooth conjugacy is a stronger relation, and a single number such as a multiplier can prove that two maps are not smoothly conjugate.

A semiconjugacy keeps less. It maps orbits to orbits and periodic points to periodic points, but the prime period can drop, since two points of an orbit can have the same image. It maps a dense orbit onto a dense orbit, since $h(\overline{A}) \subseteq \overline{h(A)}$ and $h$ is onto.

## The tent map and the logistic map

::: proposition prop:orb-tent-logistic (Tent and logistic)
The map $h(x) = \sin^2(\pi x / 2)$ is a conjugacy from the tent map $T$ to the logistic map $L(x) = 4x(1 - x)$ on $[0, 1]$.
:::

::: proof
The function $h$ increases from $h(0) = 0$ to $h(1) = 1$, so it is a homeomorphism of $[0, 1]$. For every $\theta$,
$$ L(\sin^2 \theta) = 4 \sin^2 \theta \cos^2 \theta = \sin^2(2\theta) . $$
With $\theta = \pi x / 2$ this gives $L(h(x)) = \sin^2(\pi x)$. For $x \le \frac12$ we have $h(T(x)) = \sin^2(\pi x)$. For $x \ge \frac12$ we have $h(T(x)) = \sin^2(\pi (1 - x)) = \sin^2(\pi x)$. So $h \circ T = L \circ h$.
:::

@fig:orb-tent-logistic draws the three maps and follows one point around the square. With @thm:orb-conjugacy-keeps everything we know about the tent map moves to $L$. By @sec:orb-periodic, $L$ has exactly $2^n$ periodic points of period $n$, with the same numbers $2, 2, 6, 12, 30, 54, \ldots$ of points of prime period $n$, and they are dense in $[0, 1]$. They are the points $h(x)$ for the periodic points $x$ of $T$. For example the fixed point $\frac23$ of $T$ goes to $h(\frac23) = \sin^2(\pi/3) = \frac34$, which is the fixed point $1 - 1/\mu$ of $L$. The $2$-cycle $\{ \frac25, \frac45 \}$ of $T$ goes to the $2$-cycle $\{ \sin^2(\pi/5), \sin^2(2\pi/5) \} = \{ 0.3455, 0.9045 \}$ of $L$. We never solved the equation $L^2(x) = x$ of degree $4$.

::: figure fig:orb-tent-logistic {fig=n10-orb-tent-logistic panels=3 width=1.0}
The conjugacy of @prop:orb-tent-logistic. (a) The tent map $T$. (b) The homeomorphism $h(x) = \sin^2(\pi x / 2)$. (c) The logistic map $L(x) = 4x(1 - x)$. The point $x = 0.3$ goes to $T(x) = 0.6$, and to $h(x) = 0.2061$; then $L(h(x)) = h(T(x)) = 0.6545$.
:::

The orbits of $L$ also inherit the instability of the tent map. The tent map doubles small distances, and $h$ changes them by a bounded factor away from the ends. So two nearby orbits of $L$ separate fast, as in panel (c) of @fig:orb-opening, where $\mu = 3.9$ is close to $4$.

## The doubling map as a cover

The tent map is a factor of the doubling map of the circle. Let $k(x) = 1 - |2x - 1|$, the formula of $T$, now read as a map from the circle $\mathbb{R}/\mathbb{Z}$ to $[0, 1]$. It is continuous on the circle, since $k(x) \to 0 = k(0)$ as $x \to 1$, and $k(x) = k(1 - x)$, so it is two to one except at $0$ and $\frac12$.

::: example ex:orb-tent-factor
We check that $k \circ D = T \circ k$ on $[0, 1)$. For $x \le \frac12$ both sides are $T(2x)$. For $x > \frac12$ we have $D(x) = 2x - 1$ and $k(x) = 2 - 2x = 1 - (2x - 1)$, and $T(1 - y) = T(y)$. So $k$ is a semiconjugacy from $D$ to $T$, which merges the points $x$ and $1 - x$. Composed with $h$ it gives the semiconjugacy $x \mapsto h(k(x)) = \sin^2(\pi x)$ from $D$ to $L$.
:::

In the plane, the circle is the unit circle and the doubling map is $z \mapsto z^2$, which doubles the angle. The map $\sin^2(\pi x) = \frac12 (1 - \cos 2\pi x)$ projects the point of angle $2\pi x$ onto the horizontal axis and rescales. The identity $\cos 2\phi = 2 \cos^2 \phi - 1$ then says that the projection of $z^2$ depends only on the projection of $z$, and this is the semiconjugacy. The doubling map is easier to study than $L$, since its binary digits shift (@eq:orb-doubling-binary). Chapter 8 makes this precise with symbolic dynamics.

Newton's method for $x^2 + 1$ is also the doubling map in disguise. Its map is $N(x) = \frac12 (x - 1/x)$, and the identity
$$ N(\cot \theta) = \frac{\cot^2 \theta - 1}{2 \cot \theta} = \cot 2\theta $$
says that $x = \cot(\pi \theta)$ turns $N$ into the doubling of $\theta$. Panel (b) of @fig:orb-newton shows an orbit, which wanders over the line without settling. @exr:orb-newton-doubling turns the identity into a conjugacy.

::: check chk:orb-conjugacy
1. Find the fixed points of $L$ from the fixed points $0$ and $\frac23$ of $T$ and from $h$.
2. Is $x \mapsto 2x$ on $\mathbb{R}$ conjugate to $x \mapsto x/2$? (Hint: compare the fixed point $0$ of the two maps.)
3. Two conjugate maps of $[0, 1]$ have the same number of fixed points. Is the same true for two maps that are related by a semiconjugacy?
:::
