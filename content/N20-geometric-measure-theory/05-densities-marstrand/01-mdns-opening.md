---
title: A density that does not settle
---

Let $C$ be the middle thirds Cantor set and $s = \log 2/\log 3 = 0.6309$, so that $3^s = 2$. The *natural measure* $\nu$ of $C$ gives the mass $2^{-k}$ to each of the $2^k$ intervals of length $3^{-k}$ in the step $k$ of the construction. Its distribution function $F(t) = \nu([0, t])$ is the Cantor function. How much mass does a small ball carry? A ball of radius $r$ has the diameter $2r$, so we look at the quotient
$$ q(x, r) = \frac{\nu(\overline{B}(x, r))}{(2r)^s} . $$ {#eq:mdns-quotient}

This is the quotient of the density in another form. By @ex:hcov-cantor-value the measure $\mathcal{H}^s \llcorner C$ is $\omega_s 2^{-s} \nu$. So $q(x, r)$ is the measure $\mathcal{H}^s \llcorner C$ of the ball divided by $\omega_s r^s$, and its limits for $r \to 0$ are the densities of @def:hcov-density.

::: example ex:mdns-extremes (The two extreme values at $0$)
At $x = 0$ the ball contains the part of $C$ in $[0, r]$, so $q(0, r) = 2^{-s} F(r)/r^s$ for $0 < r \le 1$. Since $F(r/3) = \frac12 F(r)$ and $(r/3)^s = \frac12 r^s$, the quotient does not change if we replace $r$ by $r/3$. We claim that
$$ 4^{-s} \le q(0, r) \le 2^{-s} \qquad (0 < r \le 1) , $$ {#eq:mdns-extremes}
and that both values are attained in each period.

*Above.* The inequality $F(r) \le r^s$ is a part of @exr:haus-hausdorff. There is equality at $r = 3^{-j}$.

*Below.* We need $F(t) \ge (t/2)^s$. The quotient $F(t)/(t/2)^s$ is continuous and has the period above, so it attains its minimum $m$ over $(0, 1]$ in $[\frac13, 1]$. Suppose that $m < 1$. On $[\frac13, \frac23]$ we have $F = \frac12$ and $(t/2)^s \le 3^{-s} = \frac12$, so the quotient is at least $1$. On $[\frac23, 1]$ write $t = \frac{2 + u}{3}$ with $0 \le u \le 1$ and $v = \frac u2$. Then $(t/2)^s = \frac12 (1 + v)^s \le \frac12 (1 + v^s)$, and
$$ F(t) = \tfrac12 + \tfrac12 F(u) \ge \tfrac12 + \tfrac m2 v^s > \tfrac m2 (1 + v^s) \ge m \, (t/2)^s . $$
So the quotient is larger than $m$ on the whole interval, which is a contradiction. There is equality in $F(t) \ge (t/2)^s$ at $t = 2 \cdot 3^{-j}$, $j \ge 1$, because $F(2/3) = \frac12 = (1/3)^s$.
:::

In numbers, $2^{-s} = 0.6458$ and $4^{-s} = \frac12 (\frac34)^s = 0.4170$. The quotient runs between them for ever, once in each period, as @fig:mdns-opening shows. The lower density at $0$ is $0.4170$, the upper density is $0.6458$, and there is no density.

Is this the fault of the point $0$? No: @exr:hcov-different-densities shows that the two densities differ at every point of $C$. Is it the fault of the set? We can try to build a better set of the same dimension. We could mix scales, choose the gaps at random, or let the set turn in the plane. The goal is a set $E$ with $0 < \mathcal{H}^s(E) < \infty$ and
$$ \lim_{r \to 0} \frac{\mathcal{H}^s(E \cap \overline{B}(x, r))}{\omega_s r^s} \quad \text{exists for almost every } x \in E . $$

For a segment and $s = 1$ this holds at all points, and for a surface and $s = 2$ too. Marstrand proved in 1954 for sets in the plane, and in 1964 in general, that no such set exists if $s$ is not a whole number. The dimension of a set decides if its small balls can settle. This is the main theorem of the chapter.

The way to it is a change of view. Instead of the numbers $q(x, r)$ we look at the whole measure near $x$, magnified by $\frac1r$. If the numbers converge at almost every point, then the limits of these pictures are measures of great symmetry: all balls around points of the support with the same radius have the same mass. Section 5.4 shows that such measures exist only in whole dimensions.

The second half of the chapter uses the mass of balls in the other direction. A bound $\mu(\overline{B}(x, r)) \le r^s$ for one measure on $A$ shows that $A$ is large, and then almost all of its projections are large too.

::: check chk:mdns-opening
1. What is $q(0, 1)$, and what is $q(0, \frac23)$?
2. Which property of $C$ gives $q(0, r/3) = q(0, r)$?
3. Compute $q(0, r)$ for $r > 1$. Why do these radii not matter for the density?
:::
