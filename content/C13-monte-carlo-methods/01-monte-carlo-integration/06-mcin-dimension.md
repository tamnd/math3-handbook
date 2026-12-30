---
title: Grids against random points
---

In @sec:mcin-opening the midpoint rule lost to Monte Carlo in ten dimensions. Was the midpoint rule a poor choice, or does every grid lose? This section proves that every deterministic rule loses on a natural class of functions. C1 ends its chapter on quadrature with the same observation (@sec:qdr-adaptive); here we prove it.

::: definition def:mcin-worst-case-error (Worst-case error of a rule) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
A *quadrature rule* with $n$ nodes on $[0, 1]^d$ is a map $Q(f) = \sum_{i=1}^{n} w_i f(x_i)$, with nodes $x_i \in [0, 1]^d$ and real weights $w_i$. For a class $F$ of integrable functions on $[0, 1]^d$, the **worst-case error** of $Q$ on $F$ is

$$ e(Q, F) = \sup_{f \in F} \Big\lvert \int_{[0,1]^d} f(x) \, dx - Q(f) \Big\rvert . $$
:::

Let $\lVert y \rVert_\infty = \max_j \lvert y_j \rvert$, and let $F_d$ be the class of $f \colon [0, 1]^d \to \mathbb{R}$ with $\lvert f(x) - f(y) \rvert \le \lVert x - y \rVert_\infty$ for all $x, y$. These are the functions with the Lipschitz constant 1 for the sup norm.

## Bakhvalov's lower bound

::: theorem thm:mcin-bakhvalov-lower (Lower bound for deterministic rules) {lean="none: not in Mathlib"}
Let $d, n \ge 1$, and let $c_d = 2^{-3 - 1/d}/(d + 1)$. Every quadrature rule $Q$ with $n$ nodes on $[0, 1]^d$ has

$$ e(Q, F_d) \ge c_d \, n^{-1/d} . $$
:::

::: proof
*Plan.* We build $f \in F_d$ with $f = 0$ at every node and with a large integral. Then $Q(f) = 0$, and the error at $f$ is the integral of $f$. The function $f$ is a sum of tents on small cubes that contain no node.

*The grid.* Let $k$ be the least integer with $k^d \ge 2n$, and cut $[0, 1]^d$ into $k^d$ closed cubes of side $1/k$. Their interiors are disjoint, so each node lies in the interior of at most one cube. Let $J$ be the set of cubes with no node in their interior. Then $\lvert J \rvert \ge k^d - n \ge k^d/2$.

*One tent.* Let $h = 1/(2k)$. For a cube with the centre $c$ put $b_c(x) = \max(0, h - \lVert x - c \rVert_\infty)$. By the triangle inequality, $x \mapsto \lVert x - c \rVert_\infty$ has the Lipschitz constant 1, and so has $t \mapsto \max(0, h - t)$. So $b_c \in F_d$. Also $b_c > 0$ exactly on the interior of its cube. Write $b_c(x) = \int_0^h 1\{t < h - \lVert x - c \rVert_\infty\} \, dt$. The set of $x$ with $\lVert x - c \rVert_\infty < h - t$ is a cube of side $2(h - t)$. By Tonelli's theorem (@thm:fub-tonelli),

$$ \int b_c = \int_0^h \big( 2(h - t) \big)^d \, dt = \frac{2^d h^{d+1}}{d + 1} = \frac{1}{2(d + 1) k^{d+1}} . $$

*The sum of the tents.* Let $f = \sum_{c \in J} b_c$. At each $x$ at most one tent is positive, because the interiors are disjoint. So $f = \max_{c \in J} b_c$. A maximum of functions with the Lipschitz constant 1 has the Lipschitz constant 1, because $\lvert \max_c g_c(x) - \max_c g_c(y) \rvert \le \max_c \lvert g_c(x) - g_c(y) \rvert$. So $f \in F_d$.

*The rule sees nothing.* A tent $b_c$ with $c \in J$ vanishes outside the interior of its cube, and this interior holds no node. So $f(x_i) = 0$ for every node, and $Q(f) = 0$. The error at $f$ is

$$ \int f = \frac{\lvert J \rvert}{2(d + 1) k^{d+1}} \ge \frac{k^d}{4 (d + 1) k^{d+1}} = \frac{1}{4 (d + 1) k} . $$

*Bound $k$ by $n$.* By the choice of $k$, $(k - 1)^d < 2n$, so $k < (2n)^{1/d} + 1 \le 2 (2n)^{1/d}$, since $(2n)^{1/d} \ge 1$. Hence

$$ e(Q, F_d) \ge \int f > \frac{1}{8 (d + 1) (2n)^{1/d}} = \frac{2^{-3 - 1/d}}{d + 1} \, n^{-1/d} = c_d \, n^{-1/d} . $$
:::

The proof never used the weights or a rule for choosing them. It also works for an *adaptive* rule, which picks each node after it sees the earlier values, and returns any function of the values. Run the rule on the function 0 and record its $n$ nodes. Build $f$ from these nodes. On $f$ and on $-f$ the rule sees only zeros, so it makes the same nodes and returns the same number $q$. One of $\lvert \int f - q \rvert$ and $\lvert -\int f - q \rvert$ is at least $\int f$.

## The constants

For $d = 1$, $2$ and $10$ the constants are $c_1 = 1/32 = 0.031250$, $c_2 = 0.029463$ and $c_{10} = 0.010603$. In $d = 1$, $k = 2n$ exactly, and the tents give $\int f \ge n/(4 k^2) = 1/(16 n)$. The true worst-case error of the best rule with $n$ nodes is $1/(4n)$, as @exr:mcin-one-dimension shows with the function "distance to the nearest node". So the tents lose a factor 4 in $d = 1$, but they give the right order in every $d$.

The program computes the bound $\lvert J \rvert / (2(d + 1) k^{d+1})$ of the proof with $\lvert J \rvert = k^d - n$. Compare the root mean square error of Monte Carlo on $F_d$. Each $f \in F_d$ takes its values in an interval of length at most 1, because $\lVert x - y \rVert_\infty \le 1$ on the cube. So $f$ stays within $1/2$ of the middle of this interval, and $\operatorname{Var} f \le 1/4$. By @prop:mcin-consistency, the crude estimator has the root mean square error at most $1/(2\sqrt{n})$ for every $f \in F_d$.

| | $n = 10^2$ | $n = 10^4$ | $n = 10^6$ |
| --- | --- | --- | --- |
| tent bound, $d = 1$ | $6.25 \cdot 10^{-4}$ | $6.25 \cdot 10^{-6}$ | $6.25 \cdot 10^{-8}$ |
| tent bound, $d = 2$ | $6.17 \cdot 10^{-3}$ | $5.92 \cdot 10^{-4}$ | $5.90 \cdot 10^{-5}$ |
| tent bound, $d = 10$ | $2.05 \cdot 10^{-2}$ | $1.26 \cdot 10^{-2}$ | $8.16 \cdot 10^{-3}$ |
| Monte Carlo, $1/(2\sqrt{n})$ | $5 \cdot 10^{-2}$ | $5 \cdot 10^{-3}$ | $5 \cdot 10^{-4}$ |

In $d = 10$ with a million nodes, every deterministic rule has an error of at least $8.16 \cdot 10^{-3}$ at some $f \in F_{10}$. Monte Carlo has the root mean square error at most $5 \cdot 10^{-4}$ at every $f \in F_{10}$. The two numbers measure different things, a worst case over $f$ and a mean over the random points. @sec:mcin-randomized puts the random rules on the same footing. @fig:mcin-bumps shows the tents for $d = 2$.

::: figure fig:mcin-bumps {fig=c13-mcin-bumps width=0.55}
The proof of @thm:mcin-bakhvalov-lower for $d = 2$ and $n = 8$ random nodes, drawn with a fixed seed. Here $k = 4$, so the square is cut into 16 cells. The 8 nodes are the black dots. Each of the cells with no node inside carries a tent, drawn as nested squares at the heights $h/3$ and $2h/3$. The rule sees $f = 0$ at every node, but $f$ has a positive integral.
:::

## Grids that reach the bound

The bound has the right order. The product midpoint rule with $k^d \le n$ nodes has the error at most $1/(2k)$ on $F_d$ (@exr:mcin-midpoint-lipschitz). With $k = \lfloor n^{1/d} \rfloor$, this is of order $n^{-1/d}$. For smooth $f$ the midpoint rule does better. On $[0, 1]$ with $k$ cells, the error is $f''(\xi)/(24 k^2)$ for some $\xi$, by @exr:qdr-midpoint-kernel of C1 applied on each cell. In $d$ variables, change one coordinate at a time; with bounded second derivatives this gives the order $k^{-2} = n^{-2/d}$. Bakhvalov proved that this order is the best possible on the functions with bounded derivatives of order 2 [@bakhvalov2015; @novak2016, Theorem 1].

So with $n$ values, a rule of order $r$ in one variable reaches only $n^{-r/d}$ in $d$ variables, and no deterministic rule escapes this on the whole class. For the error $\varepsilon$ on $F_d$ you need $n \ge (c_d/\varepsilon)^d$ nodes, a number that grows exponentially in $d$. This is the curse of dimensionality: the work for a fixed accuracy grows exponentially with the dimension. Monte Carlo pays with the slow rate $n^{-1/2}$, but the rate does not depend on $d$.

::: check chk:mcin-dimension

1. In the proof, why is $\lvert J \rvert \ge k^d/2$?
2. For $d = 3$ and $n = 100$, find $k$ and the bound $\lvert J \rvert/(2(d + 1)k^{d+1})$.
3. Does @thm:mcin-bakhvalov-lower hold for rules with negative weights?
:::
