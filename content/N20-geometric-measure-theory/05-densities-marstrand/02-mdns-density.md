---
title: Sets with a density
---

Let $\mu$ be a Radon measure on $\mathbb{R}^n$ and $s \ge 0$. Recall the upper density $\Theta^{*s}(\mu, x)$ and the lower density $\Theta_*^s(\mu, x)$ of @def:hcov-density. The denominator is $\omega_s r^s$, the volume of a ball if $s = n$. Chapter 1 worked with the upper density. For $E$ with finite measure $\mathcal{H}^s$ it lies between $2^{-s}$ and $1$ at almost every point of $E$ (@cor:hcov-density-bounds). The lower density has no such lower bound. It can be $0$, and it can be smaller than the upper density at every point.

## Regular sets

A Borel set $E$ with $0 < \mathcal{H}^s(E) < \infty$ is called *regular* in the sense of Besicovitch if
$$ \Theta_*^s(\mathcal{H}^s \llcorner E, x) = \Theta^{*s}(\mathcal{H}^s \llcorner E, x) = 1 \qquad \text{for } \mathcal{H}^s\text{-almost every } x \in E . $$ {#eq:mdns-regular}
The upper density is at most $1$ at almost every point. So $E$ is regular if and only if the lower density is at least $1$ almost everywhere.

For whole numbers $m$ there are many regular sets. By @thm:rcfb-tangent every $m$-rectifiable Borel set $E$ with $0 < \mathcal{H}^m(E) < \infty$ is regular. A finite union of smooth curves is regular for $s = 1$, and a compact smooth surface is regular for $s = 2$. The exceptional null set can be there. At an end point of a curve the density is $\frac12$, and at a crossing of two curves it is $2$.

The four-corner set of @def:rcfb-four-corner has $s = 1$ and is not regular. We compute its quotient in @sec:mdns-computing and in @exr:mdns-four-corner. So a whole dimension is not enough for a density. Section 5.5 says what is enough.

## The lower density of a self-similar set

Recall that the attractor $F$ of similarities $f_1, \dots, f_q$ of $\mathbb{R}^n$ with ratios $r_i \in (0, 1)$ is the one nonempty compact set with $F = \bigcup_i f_i(F)$ (@thm:cmap-hutchinson). Its similarity dimension $s$ satisfies $\sum_i r_i^s = 1$.

::: proposition prop:mdns-self-similar (Balls in a self-similar set)
Let $F$ be the attractor of similarities of $\mathbb{R}^n$ with ratios $r_1, \dots, r_q$, let $s > 0$ be their similarity dimension, and suppose that $\mathcal{H}^s(F) > 0$. Let $r_{\min}$ be the smallest ratio. Then $F$ has a positive diameter, and for every $x \in F$ and $0 < r < \operatorname{diam} F$
$$ \mathcal{H}^s(F \cap \overline{B}(x, r)) \ge \Big( \frac{r_{\min}}{\operatorname{diam} F} \Big)^s \mathcal{H}^s(F) \, r^s . $$ {#eq:mdns-self-similar}
So the lower density $\Theta_*^s(\mathcal{H}^s \llcorner F, x)$ is positive at every $x \in F$.
:::

::: proof
By @thm:haus-self-similar the measure is finite. A single point has measure $0$ for $s > 0$, so $\operatorname{diam} F > 0$. From $F = \bigcup_i f_i(F)$ we get indices $i_1, i_2, \dots$ such that $x$ lies in each of the sets $F_k = f_{i_1} \circ \dots \circ f_{i_k}(F)$. The set $F_k$ is a copy of $F$ with the ratio $\varrho_k = r_{i_1} \cdots r_{i_k}$.

Let $k$ be the first index with $\varrho_k \operatorname{diam} F \le r$. Since $r < \operatorname{diam} F$, we have $k \ge 1$, and the choice of $k$ gives $\varrho_k \operatorname{diam} F > r_{\min} \, r$. The set $F_k$ contains $x$ and its diameter is at most $r$, so $F_k \subset F \cap \overline{B}(x, r)$. By @prop:haus-scaling
$$ \mathcal{H}^s(F \cap \overline{B}(x, r)) \ge \mathcal{H}^s(F_k) = \varrho_k^s \, \mathcal{H}^s(F) \ge \Big( \frac{r_{\min} \, r}{\operatorname{diam} F} \Big)^s \mathcal{H}^s(F) . $$
:::

The hypothesis $\mathcal{H}^s(F) > 0$ holds under the open set condition, by the second part of @thm:haus-self-similar. For the Cantor set the proposition gives the lower bound $3^{-s} 2^{-s} = 0.3229$ for the lower density at every point. At $x = 0$ the true value $0.4170$ is larger.

So a self-similar set has a positive lower density everywhere, and a finite upper density almost everywhere. Its pictures under the magnifying glass neither fade out nor explode. The question is only if they settle.

## Another point of the Cantor set

The number $\frac14 = 0.020202\ldots$ in base $3$ lies in $C$, and it is not an end point of an interval.

::: example ex:mdns-quarter (The quotient at the point $\frac14$)
The first map of $C$ sends $\frac34$ to $\frac14$, and the reflection $x \mapsto 1 - x$ exchanges the two points. The part of $C$ near $\frac14$ is therefore a copy of $C$ with the ratio $\frac13$, reflected, and the point stays in its place. The gap to the right of $\frac13$ ends at $\frac23 = \frac14 + \frac{5}{12}$. So $q(\frac14, r) = q(\frac14, 3r)$ for $3r < \frac54$, and it is enough to study one period, $\frac{5}{36} \le r \le \frac{5}{12}$.

For $\frac14 \le r \le \frac{5}{12}$ the ball contains the left half of $C$ and no other mass, so $q = \frac12 (2r)^{-s}$. This is largest at $r = \frac14$, with the value $\frac12 \cdot 2^s = 2^{s-1} = 0.7743$.

For $\frac{5}{36} \le r \le \frac14$ put $t = \frac14 - r$, so that $0 \le t \le \frac19$. The ball reaches beyond $\frac13$ on the right, and on the left it misses the mass $F(t)$. So $q = (\frac12 - F(t))(2r)^{-s}$ with $2r = \frac12 (1 - 4t)$.

*Above.* We show $\frac12 - F(t) \le 2^{s-1} (2r)^s = \frac12 (1 - 4t)^s$. By @eq:mdns-extremes we have $F(t) \ge 2^{-s} t^s$. The function $2^{-s} t^s$ is concave and $\frac12 (1 - (1 - 4t)^s)$ is convex on $[0, \frac19]$. They agree at $t = 0$, and at $t = \frac19$ the first is $\frac14 \cdot 2^{-s} = 0.1614$ and the second is $\frac12 (1 - (\frac59)^s) = 0.1549$. So the first is at least the second on the interval.

*Below.* The smallest value is taken at $t = \frac19$, that is, at $r = \frac{5}{36}$. There $F(\frac19) = \frac14$ and $2r = \frac{5}{18}$, so
$$ q = \tfrac14 \big( \tfrac{18}{5} \big)^s = \tfrac12 \big( \tfrac65 \big)^s = 0.5610 . $$
To see that it is the smallest, use $F(t) \le t^s$ and put $\varphi(t) = \frac12 - t^s - \frac12 (\frac35)^s (1 - 4t)^s$. A direct computation shows $\varphi(\frac19) = \frac14 - \frac12 \cdot 3^{-s} = 0$. The function $\varphi$ is convex, and $\varphi'(\frac19) = s(-\frac94 + \frac95) < 0$. So $\varphi \ge 0$ on $[0, \frac19]$, which is $q \ge \frac12 (\frac65)^s$ there. For $r \ge \frac14$ the smallest value is at $r = \frac{5}{12}$, and it is the same number.
:::

@fig:mdns-point shows both curves. At $\frac14$ the quotient lies between $0.5610$ and $0.7743$, and the largest value is attained at the radii $\frac14 \cdot 3^{-j}$. The two points $0$ and $\frac14$ have different limits. At almost every point the upper density is $(\frac34)^s = 0.8340$ by @exr:hcov-cantor-densities, which is neither of the two values. By @exr:mdns-lower-upper the lower density is at most $4^{-s}$ almost everywhere, so the quotient oscillates by a factor of at least $2$ there.

::: figure fig:mdns-point {fig=n20-mdns-point width=0.95}
The quotient $q(x, r)$ of the Cantor measure against $\log_3 r$, at $x = \frac14$ and at $x = 0$. Both curves have the period $1$. The levels are the exact extreme values.
:::

::: check chk:mdns-density
1. What is the density of $\mathcal{H}^1 \llcorner E$ at the corner of a square, if $E$ is the boundary of the square?
2. Where does the proof of @prop:mdns-self-similar use that $x$ is a point of $F$?
3. Can the lower density of @prop:mdns-self-similar be larger than $1$ at a set of positive measure?
:::
