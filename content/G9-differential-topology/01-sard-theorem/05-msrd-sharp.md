---
title: The order is needed
---

The theorem asks for two derivatives of a function on the plane. We now construct a function with one continuous derivative whose critical values contain an interval.

## A Cantor set of length zero with slow gaps

We build a set $C \subseteq [0, 1]$ like the middle thirds set $K$, but with other lengths. In step $n = 0, 1, 2, \dots$ we have $2^n$ disjoint closed intervals of the same length
$$ \ell_n = \frac{2^{-n}}{n + 1} . $$
Step $0$ is the interval $[0, 1]$. From each interval of step $n$ we remove an open interval in the middle, such that two intervals of length $\ell_{n+1}$ remain. The removed intervals are the gaps of step $n$. They have the length
$$ \ell_n - 2\ell_{n+1} = 2^{-n}\Bigl( \frac{1}{n+1} - \frac{1}{n+2} \Bigr) = \frac{2^{-n}}{(n+1)(n+2)} . $$ {#eq:msrd-gap}
Let $C$ be the set of the points that lie in intervals of all steps. It is compact. The intervals of step $n$ have the total length $1/(n + 1)$, which goes to $0$. So $C$ has measure zero. Each point of $C$ is given by its address, the sequence of the choices left or right. The same is true for $K$, where the intervals of step $n$ have length $3^{-n}$ and the gaps have length $3^{-n-1}$. We send each point and each gap of $C$ to the one of $K$ with the same address. The slope over a gap of step $n$ is the quotient of the two lengths:
$$ s_n = \frac{3^{-n-1}}{2^{-n}/\bigl((n+1)(n+2)\bigr)} = \Bigl( \frac{2}{3} \Bigr)^n \frac{(n+1)(n+2)}{3} . $$ {#eq:msrd-slope}
The slopes go to $0$. The factor $1/(n + 1)$ in $\ell_n$ has two effects: $C$ has measure zero, and for large $n$ the gaps of $C$ are much longer than the gaps of $K$.

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $10$ | $20$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $s_n$ | $0.667$ | $1.333$ | $1.778$ | $1.975$ | $1.975$ | $1.844$ | $0.763$ | $0.046$ |

The quotient $s_{n+1}/s_n = \frac{2(n + 3)}{3(n + 1)}$ is more than $1$ for $n < 3$, equal to $1$ for $n = 3$ and less than $1$ for $n > 3$. So the largest slope is $s_3 = s_4 = 160/81$.

::: lemma lem:msrd-cantor-function (A function that climbs on a Cantor set) {lean="none: Mathlib has the Cantor set, and no function of this kind"}
There is an increasing function $g \colon \mathbb{R} \to [0, 1]$ of class $C^1$ with $g(C) = K$ and $g'(x) = 0$ for each $x \in C$.
:::

::: proof
Let $h$ be the smooth step function @eq:pou-step. It increases from $0$ for $t \leq 0$ to $1$ for $t \geq 1$. So $h' \geq 0$, and $h'$ is $0$ at $0$ and at $1$. Let $c$ be the maximum of $h'$. We construct the derivative first. Let
$$ G(x) = s_n \, h'\Bigl( \frac{x - a}{b - a} \Bigr) \quad \text{on each gap } (a, b) \text{ of step } n , $$ {#eq:msrd-gap-function}
and $G = 0$ on $C$ and outside $[0, 1]$. Then $0 \leq G \leq cs_n$ on the gap, and the integral of $G$ over the gap is $s_n(b - a) = 3^{-n-1}$, the length of the gap of $K$ with the same address.

*$G$ is continuous.* We must look at the points of $C$ only. Let $x \in C$ and $\varepsilon > 0$. Only finitely many gaps contain points with $G \geq \varepsilon$, because $cs_n < \varepsilon$ for large $n$. In each gap these points form a compact set, since $G$ goes to $0$ at both ends. So the set $G \geq \varepsilon$ is compact and does not contain $x$. Hence $0 \leq G < \varepsilon$ near $x$.

Let $g(x) = \int_{0}^x G(t) \, dt$. This function is increasing and of class $C^1$, and $g' = G$ is $0$ on $C$.

*The values on $C$.* Let $x \in C$. The integral of $G$ over all intervals of step $n$ is at most $\max G/(n + 1)$, which goes to $0$. So $g(x)$ is the sum of the integrals over the gaps of $C$ to the left of $x$. Let $y \in K$ have the same address as $x$. The set $K$ has length $0$ too, so $y$ is the sum of the lengths of the gaps of $K$ to the left of $y$. The two sums have the same terms. So $g(x) = y$, and $g(C) = K$.
:::

@fig:msrd-cantor shows the first steps. The maximum of $h'$ is $c = 2$, at $t = \frac12$ (@chk:msrd-sharp). Hence $g' \leq 2s_3 = 320/81$.

::: figure fig:msrd-cantor {fig=g9-msrd-cantor width=0.95}
The function $g$ between two Cantor sets. The bars under the horizontal axis are the intervals of the first steps of $C$, and the bars beside the vertical axis are those of $K$. Over each gap of $C$ the graph climbs once through the gap of $K$ with the same address.
:::

## A function on the plane

::: theorem thm:msrd-whitney-example (One derivative is not enough on the plane) {lean="none: Mathlib has no example of this kind"}
The function $f(x, y) = g(x) + g(y)$ on $\mathbb{R}^2$ is of class $C^1$. Each point of $C \times C$ is critical, and $f(C \times C) = [0, 2]$. So the critical values of $f$ do not have measure zero.
:::

::: proof
The partial derivatives of $f$ are $g'(x)$ and $g'(y)$. They are continuous and vanish for $x, y \in C$. We have $f(C \times C) = K + K$. So it is enough to show that $K + K = [0, 2]$. Let $c \in [0, 2]$, and write $c/2$ in base three, $c/2 = \sum_{j \geq 1} a_j 3^{-j}$ with digits $a_j \in \{0, 1, 2\}$. Choose $b_j, b'_j \in \{0, 1\}$ with $a_j = b_j + b'_j$. Then
$$ c = \sum_{j \geq 1} 2b_j 3^{-j} + \sum_{j \geq 1} 2b'_j 3^{-j} . $$
Both sums have only the digits $0$ and $2$, so they lie in $K$ (@prop:cpt-cantor-digits).
:::

@fig:msrd-sum shows a second proof. The set $K \times K$ lies in four squares of side $\frac13$ in the corners of the unit square. On them $x + y$ takes all values in $[0, \frac23]$, $[\frac23, \frac43]$ and $[\frac43, 2]$. So each line $x + y = c$ with $0 \leq c \leq 2$ meets one of the squares, and there the picture repeats. The common point of the nested squares lies on the line and in $K \times K$.

::: figure fig:msrd-sum {fig=g9-msrd-sum width=0.95}
The squares of step $1$ (a) and of step $2$ (b) of $K \times K$, and three lines $x + y = c$. The shadows of the four squares in the direction of the lines cover the whole interval from $0$ to $2$. So each line meets a square of each step.
:::

By @thm:msrd-morse-sard no function of class $C^2$ on the plane has this property.

The order $m - n + 1$ is sharp for all $m > n \geq 1$. Let $q = m - n + 1 \geq 2$. @exr:msrd-sum-of-m, with $q$ in place of $m$, constructs a function of class $C^{q-1}$ on $\mathbb{R}^q$ whose critical values contain an interval. The product of this function with the identity of $\mathbb{R}^{n-1}$ is a map from $\mathbb{R}^m$ to $\mathbb{R}^n$ of class $C^{m-n}$. Its critical values contain a set with interior points. The theorem asks for one derivative more.

## An arc of critical points

Can such a set of critical points be connected? Whitney gave an example in 1935: a function of class $C^1$ on the plane and an arc of critical points on which the function is not constant (@fig:msrd-whitney-arc) [@whitney1935b]. By @exr:msrd-connected such an arc has infinite length.

::: figure fig:msrd-whitney-arc {fig=g9-msrd-whitney-arc width=0.95}
Three steps to Whitney's arc. (a) In the square there are four squares of one third of the side, and short lines join them. (b), (c) In the next steps each small square is replaced by a small copy of the picture (a). The limit of the paths is an arc.
:::

The function has the value $0$ at the start of the arc and $1$ at its end. It climbs by $\frac14$ on each of the four squares and is constant between them. Let $x$ and $y$ be two points of the arc that lie in squares of all steps, and let $n$ be the last step at which they lie in the same square. Then their values differ by at most $4^{-n}$, and their distance is at least a constant times $3^{-n}$. So the difference of the values is at most a constant times $|x - y|^{\log 4/\log 3}$, and the exponent is larger than $1$. A similar estimate holds for the points on the joining lines. An extension theorem of Whitney then gives a function of class $C^1$ on the plane with $df = 0$ on the arc.

## Between one derivative and the next

Let $m > n$. Bates proved that the theorem is still true for maps of class $C^{m-n}$ whose derivatives of order $m - n$ are locally Lipschitz [@bates1993]. Norton showed that a set of critical points must have a large Hausdorff dimension if its image is not a null set [@norton1986]. @exr:msrd-hoelder proves a case of this.

::: check chk:msrd-sharp
1. What are the lengths of the intervals and of the gaps of step $2$ for $C$ and for $K$?
2. Find two points of $K$ with the sum $1$, and two with the sum $\frac54$.
3. Why does the same construction with $\ell_n = 3^{-n}$ not work?
4. Is the critical set of $f(x, y) = g(x) + g(y)$ equal to $C \times C$?
5. Write the step function as $h = 1/(1 + e^w)$ with $w = \frac1t - \frac{1}{1 - t}$. Show that $h' \leq 2$, with equality at $t = \frac12$.
:::
