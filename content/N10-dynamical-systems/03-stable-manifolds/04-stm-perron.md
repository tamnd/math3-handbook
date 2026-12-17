---
title: The method of Perron
---

Hadamard's method moves whole graphs. Perron's method moves single orbits [@perron1929]. A point lies on the stable manifold when its forward orbit stays bounded, and the bounded orbits are the solutions of an equation in which the unstable part is summed from the future. N4 used this idea for a saddle of a planar flow (@prop:lzn-planar-saddle). Here it gives the stable manifold of a map in any dimension, and then completes the proof of the stable manifold theorem for flows.

## Orbits as fixed points

Let $f = A + F$ satisfy @eq:stm-small. A sequence $(x_k)_{k \ge 0}$ is an orbit when $x_{k+1} = A x_k + F(x_k)$ for all $k$. In the stable part this is a recursion that runs forward, and adding up its steps gives $x_{k,s} = A_s^k x_{0,s} + \sum_{i < k} A_s^{k-1-i} F_s(x_i)$. In the unstable part we solve for $x_{k,u} = A_u^{-1}(x_{k+1,u} - F_u(x_k))$ and run the recursion backward from the future. After $m$ steps,
$$ x_{k,u} = A_u^{-m} x_{k+m,u} - \sum_{j=0}^{m-1} A_u^{-(j+1)} F_u(x_{k+j}) . $$
If the orbit is bounded, the first term tends to $0$ as $m \to \infty$, since $\lVert A_u^{-m} \rVert \le \lambda^m$. So a bounded orbit with $x_{0,s} = \xi$ satisfies
$$ x_k = A_s^k \xi + \sum_{i=0}^{k-1} A_s^{k-1-i} F_s(x_i) - \sum_{j \ge 0} A_u^{-(j+1)} F_u(x_{k+j}) \qquad (k \ge 0) , $$ {#eq:stm-sum}
the first two terms in $E^s$ and the last in $E^u$. Conversely, a bounded solution of @eq:stm-sum is an orbit, as one checks by computing $x_{k+1} - A x_k$.

::: proposition prop:stm-perron (Perron's sum equation)
Assume @eq:stm-small, and for $\xi \in E^s$ let $T_\xi$ send a bounded sequence $(x_k)$ to the right side of @eq:stm-sum. Then $T_\xi$ is a contraction of the space $\ell^\infty$ of bounded sequences in $\mathbb{R}^n$, with the constant $\delta / (1 - \lambda) < \frac12$. Its fixed point $x(\xi)$ is the only bounded orbit with stable part $\xi$ at $k = 0$, and the set of the points with a bounded forward orbit is the graph of
$$ \psi(\xi) = -\sum_{j \ge 0} A_u^{-(j+1)} F_u\big( x(\xi)_j \big) , $$ {#eq:stm-perron-psi}
a map from $E^s$ to $E^u$ with $\psi(0) = 0$ and the Lipschitz constant $1$. For every $\theta$ with $\lambda + \delta < \theta < 1$ there is a $C$ with $\lVert x(\xi)_k \rVert \le C \theta^k \lVert \xi \rVert$.
:::

::: proof
For bounded sequences $x$ and $y$, the stable parts of $T_\xi x - T_\xi y$ have norm at most $\sum_{i < k} \lambda^{k-1-i} \delta \lVert x - y \rVert_\infty \le \frac{\delta}{1 - \lambda} \lVert x - y \rVert_\infty$, and the unstable parts at most $\sum_{j \ge 0} \lambda^{j+1} \delta \lVert x - y \rVert_\infty \le \frac{\lambda\delta}{1 - \lambda} \lVert x - y \rVert_\infty$. With the maximum norm this gives the constant $\delta / (1 - \lambda)$, which is less than $\frac12$ by @eq:stm-small. By @thm:cmap-banach, $T_\xi$ has exactly one fixed point, which by the discussion above is the only bounded orbit with stable part $\xi$. Its starting point is $\xi + \psi(\xi)$.

The operators $T_\xi$ and $T_\eta$ differ by the term $A_s^k(\xi - \eta)$, of norm at most $\lVert \xi - \eta \rVert$, so $\lVert x(\xi) - x(\eta) \rVert_\infty \le \lVert \xi - \eta \rVert + \frac12 \lVert x(\xi) - x(\eta) \rVert_\infty$, and $\lVert x(\xi) - x(\eta) \rVert_\infty \le 2 \lVert \xi - \eta \rVert$. Then @eq:stm-perron-psi gives $\lVert \psi(\xi) - \psi(\eta) \rVert \le \frac{\lambda\delta}{1 - \lambda} \cdot 2 \lVert \xi - \eta \rVert \le \lVert \xi - \eta \rVert$. Since $T_0$ fixes the zero sequence, $\psi(0) = 0$.

For the decay, use the norm $\lVert x \rVert_\theta = \sup_k \theta^{-k} \lVert x_k \rVert$. The same sums, with the weights, bound the constant of $T_\xi$ for this norm by $\delta / (\theta - \lambda) < 1$, and $\theta^{-k} \lVert A_s^k \xi \rVert \le \lVert \xi \rVert$. So $T_\xi$ has a fixed point with $\lVert x \rVert_\theta < \infty$, which is $x(\xi)$, and $\lVert x(\xi) \rVert_\theta \le \lVert \xi \rVert / \big( 1 - \delta / (\theta - \lambda) \big)$.
:::

For the map of @prop:stm-parabola, $F = (0, -\frac74 x^2)$ has no stable part, so $x_k = \xi / 2^k$ and the sum gives the whole orbit at once:
$$ y_k = \sum_{j \ge 0} 2^{-(j+1)} \cdot \frac74 \cdot \frac{\xi^2}{4^{k+j}} = \frac{7 \xi^2}{8 \cdot 4^k} \sum_{j \ge 0} 8^{-j} = \frac{\xi^2}{4^k} = x_k^2 . $$
When $F_u$ depends on the unstable coordinate too, the fixed point has to be found by iteration. @fig:stm-perron shows the first iterates $T_\xi^m(0)$ for such a map.

::: figure fig:stm-perron {fig=n10-stm-perron panels=2 width=1.0}
Perron's method for $f(x, y) = (x/2, \, 2y - x^2 + y^2)$. (a) The stable manifold of $0$, computed from @eq:stm-perron-psi (accent), and the orbit of $x(\xi)$ for $\xi = 0.8$. (b) The scaled unstable parts $4^k y_k$ of the sequences $T_\xi^m(0)$ for $m = 1, 2, 3, 4$ (light to dark) and of the fixed point (accent), for $k = 0, \dots, 7$. They tend to $\frac47 \xi^2$, so $y_k$ decays like $4^{-k}$, and they converge as $m$ grows.
:::

## Flows

::: theorem thm:stm-stable-manifold-flows (Stable manifold theorem for flows)
@thm:lzn-stable-manifold holds. Let $p$ be a hyperbolic equilibrium of $x' = f(x)$ with $f$ of class $C^k$, $k \ge 1$. The local stable set in a small ball about $p$ is the graph of a $C^k$ map $\psi$ from a neighbourhood of $0$ in $E^s$ to $E^u$, with $\psi(0) = 0$ and $D\psi(0) = 0$. The solutions on it tend to $p$ exponentially fast.
:::

::: proof
Move $p$ to $0$ and write $z' = Bz + G(z)$. By @lem:lzn-adapted, applied to the restrictions of $B$ and $-B$ to $E^s$ and $E^u$, there are norms on $E^s$ and $E^u$ and an $\alpha > 0$ with $\lVert e^{tB} v \rVert \le e^{-\alpha t} \lVert v \rVert$ for $v \in E^s$ and $\lVert e^{-tB} v \rVert \le e^{-\alpha t} \lVert v \rVert$ for $v \in E^u$, for all $t \ge 0$. Cut $G$ off as in @prop:hgr-cutoff, so that it has the Lipschitz constant $\delta \le \alpha / 4$ on all of $\mathbb{R}^n$.

*Existence.* Variation of constants turns the bounded solutions with stable part $\xi$ at $t = 0$ into the fixed points of
$$ T_\xi(z)(t) = e^{tB} \xi + \int_0^t e^{(t - \tau) B} G_s(z(\tau)) \, d\tau - \int_t^\infty e^{(t - \tau) B} G_u(z(\tau)) \, d\tau $$ {#eq:stm-perron-flow}
on the bounded continuous maps from $[0, \infty)$ to $\mathbb{R}^n$, the integral analogue of @eq:stm-sum. The proof of @prop:lzn-planar-saddle goes through with $\alpha$ in place of both rates and the norms above in place of absolute values. $T_\xi$ is a contraction with the constant $\delta / \alpha \le \frac14$, its fixed point $z_\xi$ is the only bounded solution, the bounded solutions start on the graph of $\psi(\xi) = -\int_0^\infty e^{-\tau B} G_u(z_\xi(\tau)) \, d\tau$, and $\lVert z_\xi(t) \rVert \le 2 e^{-\alpha t / 2} \lVert \xi \rVert$.

*Smoothness.* The time-one map $\varphi_1$ of the cut-off system is a $C^k$ diffeomorphism by @thm:dep-differentiable, with the hyperbolic fixed point $0$ and $D\varphi_1(0) = e^B$ (@prop:hgr-time-one), whose stable and unstable subspaces are $E^s$ and $E^u$. By @thm:stm-smooth its local stable set in a small ball $B_r$ is the graph of a $C^k$ map over $E^s$, tangent to $E^s$. A point of that set has a bounded orbit under $\varphi_1$, and by Grönwall's inequality (@thm:dep-gronwall) its solution is bounded on each interval $[m, m + 1]$ by a fixed multiple of its value at $m$. So the solution is bounded and the point lies on the graph of $\psi$. Conversely, a point $\xi + \psi(\xi)$ with $\lVert \xi \rVert < r/2$ has $\lVert z_\xi(t) \rVert < r$ for all $t \ge 0$, so it lies in the local stable set of $\varphi_1$. Both sets are graphs over $E^s$, so near $0$ the map $\psi$ agrees with a $C^k$ map tangent to $E^s$.
:::

The proof for flows used the theorem for maps, through the time-one map, to get smoothness. One could also get it from @eq:stm-perron-flow directly, since the fixed point of a contraction that depends smoothly on a parameter depends smoothly on it. That route needs differentiability of $z \mapsto G \circ z$ on a space of functions, which is the subject of @prop:bder-superposition of N3.

::: check chk:stm-perron
1. Derive the unstable part of @eq:stm-sum for $m = 2$ from $x_{k+1} = A x_k + F(x_k)$.
2. For $f(x, y) = (x/2, \, 2y + x^2)$, solve @eq:stm-sum and find the stable set.
3. Why does the method fail for an orbit that is unbounded? Which step of the derivation breaks?
:::
