---
title: From flows to maps
---

Poincaré turned questions about periodic orbits of differential equations into questions about maps. N4 built his return map for a cycle in the plane (@def:pbt-poincare-map). This section builds it in any dimension, shows that every homeomorphism arises in this way, and explains why the rest of the book works mostly with maps.

## The Poincaré map in $\mathbb{R}^n$

Let $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ be an autonomous system with $\mathbf{f}$ of class $C^1$ on an open set $W \subseteq \mathbb{R}^n$, and let $\varphi_t$ be its flow. Let $\Gamma$ be a periodic orbit of period $T > 0$, through the point $\mathbf{p}$. A *section* through $\mathbf{p}$ is a piece of the hyperplane
$$ \Sigma = \{ \mathbf{x} : \mathbf{n} \cdot (\mathbf{x} - \mathbf{p}) = 0 \} $$
with a normal $\mathbf{n}$ such that $\mathbf{n} \cdot \mathbf{f}(\mathbf{p}) \ne 0$, so that the orbit crosses $\Sigma$ at $\mathbf{p}$ and does not slide along it. In the plane, $\Sigma$ is the transversal of N4.

::: theorem thm:orb-poincare-map (Poincaré map)
In this setting there are an open neighbourhood $U$ of $\mathbf{p}$ in $\Sigma$ and a $C^1$ function $\tau \colon U \to \mathbb{R}$ with $\tau(\mathbf{p}) = T$ and $\varphi_{\tau(\mathbf{x})}(\mathbf{x}) \in \Sigma$ for all $\mathbf{x} \in U$. The map
$$ P(\mathbf{x}) = \varphi_{\tau(\mathbf{x})}(\mathbf{x}) $$ {#eq:orb-poincare-map}
from $U$ to $\Sigma$ is of class $C^1$, and $P(\mathbf{p}) = \mathbf{p}$. If $U$ is small enough, $\tau(\mathbf{x})$ is the first time $t > 0$ at which the solution of $\mathbf{x}$ meets $\Sigma$ near $\mathbf{p}$.
:::

::: proof
The flow is of class $C^1$ on an open set that contains $(T, \mathbf{p})$, by @thm:dep-differentiable of N4. Let
$$ G(t, \mathbf{x}) = \mathbf{n} \cdot (\varphi_t(\mathbf{x}) - \mathbf{p}) . $$
Then $G$ is of class $C^1$, $G(T, \mathbf{p}) = \mathbf{n} \cdot (\mathbf{p} - \mathbf{p}) = 0$, and
$$ \partial_t G(T, \mathbf{p}) = \mathbf{n} \cdot \mathbf{f}(\varphi_T(\mathbf{p})) = \mathbf{n} \cdot \mathbf{f}(\mathbf{p}) \ne 0 . $$
By the implicit function theorem (@thm:bder-implicit-function, with the variable $\mathbf{x} \in \mathbb{R}^n$ and the unknown $t \in \mathbb{R}$) there is a $C^1$ function $\tau$ on a neighbourhood of $\mathbf{p}$ in $\mathbb{R}^n$ with $\tau(\mathbf{p}) = T$ and $G(\tau(\mathbf{x}), \mathbf{x}) = 0$. So $\varphi_{\tau(\mathbf{x})}(\mathbf{x}) \in \Sigma$. Restricting to $\Sigma$ gives $U$, and $P$ is a composite of $C^1$ maps.

For the last claim, $\varphi_t(\mathbf{p})$ stays at a positive distance from $\mathbf{p}$ for $\varepsilon \le t \le T - \varepsilon$, since $T$ is the least period. By continuity of the flow, $\varphi_t(\mathbf{x})$ stays away from a neighbourhood of $\mathbf{p}$ for these $t$ when $\mathbf{x}$ is close to $\mathbf{p}$. For $0 < t < \varepsilon$ and for $t$ near $T$ the function $t \mapsto G(t, \mathbf{x})$ is strictly monotone, since $\partial_t G$ is close to $\mathbf{n} \cdot \mathbf{f}(\mathbf{p})$. So the solution meets $\Sigma$ near $\mathbf{p}$ only at $t = 0$ and at $t = \tau(\mathbf{x})$ in the time interval $[0, \tau(\mathbf{x})]$.
:::

The map $P$ of @eq:orb-poincare-map is the Poincaré map of N4, in its version for $\mathbb{R}^n$. It is a map of a piece of a hyperplane, of dimension $n - 1$, into the hyperplane. The fixed point $\mathbf{p}$ is the periodic orbit, and a periodic point of period $k$ of $P$ is a periodic orbit that crosses $\Sigma$ near $\mathbf{p}$ $k$ times before it closes. An orbit of $P$ records the successive crossings of a solution, and it forgets what the solution does in between.

::: example ex:orb-poincare-cylinder
In cylindrical coordinates $(r, \theta, z)$ consider
$$ r' = a r (1 - r) , \qquad \theta' = 1 , \qquad z' = -b z , $$
with $a = 0.12$ and $b = 0.1$. The circle $r = 1$, $z = 0$ is a periodic orbit of period $2\pi$. Take the section $\theta = 0$, the half plane through the positive $x$ axis. Every solution returns to it after the time $2\pi$, and solving the logistic equation for $r$ gives the Poincaré map
$$ P(r, z) = \Big( \frac{r E}{1 - r + r E} , \, z e^{-2\pi b} \Big) , \qquad E = e^{2\pi a} . $$
Its derivative at the fixed point $(1, 0)$ is the diagonal matrix with the entries $e^{-2\pi a} = 0.47$ and $e^{-2\pi b} = 0.53$. So the fixed point attracts, and so does the cycle (@fig:orb-poincare-section).
:::

::: figure fig:orb-poincare-section {fig=n10-orb-poincare-section width=1.0}
The flow of @ex:orb-poincare-cylinder in $\mathbb{R}^3$, with the periodic orbit $r = 1$, $z = 0$ (accent) and the section $\theta = 0$ (grey). The solution from $(r, z) = (0.35, 0.7)$ winds three times around the $z$ axis. Its crossings of the section are the first points of an orbit of the Poincaré map, which tends to the fixed point $(1, 0)$.
:::

Chapter 2 shows that the eigenvalues of $DP(\mathbf{p})$ are the Floquet multipliers of $\Gamma$ (@def:lvar-floquet-multiplier) other than the trivial multiplier $1$, the generalization of @thm:pbt-cycle-stability. The cycle is called hyperbolic when none of them lies on the unit circle. In @ex:orb-poincare-cylinder the multipliers are $1$, $e^{-2\pi a}$ and $e^{-2\pi b}$.

## Every homeomorphism is a return map

Conversely, every homeomorphism is the Poincaré map of a flow. Let $f \colon X \to X$ be a homeomorphism. On $X \times [0, 1]$ glue each point $(x, 1)$ to the point $(f(x), 0)$, and let $Y$ be the resulting space. The flow $\psi_t(x, s) = (x, s + t)$ moves points upward at unit speed, and a point that reaches the top at $(x, 1)$ continues from $(f(x), 0)$. The flow $\psi$ is the *suspension* of $f$. Its return map to the section $X \times \{ 0 \}$ is $f$, and the return time is $1$ everywhere. For the rotation $R_\alpha$ the space $Y$ is the torus, and the suspension is the linear flow on the torus with the slope $\alpha$, met in @sec:pbt-next of N4. By @thm:orb-irrational-rotation its orbits are dense when $\alpha$ is irrational and closed when $\alpha$ is rational.

So a flow in dimension $n$ gives a map in dimension $n - 1$, and a map in dimension $n - 1$ gives a flow in dimension $n$. In particular, maps of the plane correspond to flows in space. This explains a pattern of the book. A homeomorphism of the line is increasing or decreasing, and its orbits are monotone or alternate, as flows on the plane are tame by the theorem of Poincaré and Bendixson. Maps of the plane, like flows in $\mathbb{R}^3$, can be chaotic. Maps of the interval that are not one to one, such as the logistic map, do not come from flows at all, and they are chaotic already in dimension one.

## The plan of the book

From Chapter 2 on, the book works mostly with maps. A map is easier to compute: an orbit of a map is a sequence, and an orbit of a flow needs a numerical solver. The theorems for maps give the theorems for flows through the time-one map and the Poincaré map, as Chapter 2 does for the theorem of Hartman and Grobman.

Part I studies a map near a fixed point. Chapter 2 shows that near a hyperbolic fixed point a map looks like its linear part. Chapter 3 shows that the points whose orbits tend to the fixed point form a smooth curve or surface, the stable manifold. Part II asks what survives a small change of the map, and what happens when the change crosses a bifurcation. Part III goes back to one dimension, to circle homeomorphisms and to the logistic family. Part IV reaches the milestone of the book. Smale's horseshoe stretches a square into a long strip and folds the strip back over the square. Chapter 9 proves that the points that stay in the square forever form a Cantor set, on which the horseshoe is conjugate to the shift on sequences of two symbols. So the horseshoe has periodic points of every period and a dense orbit. Part V turns to averages along orbits, to maps that keep area and to the polynomials $z^2 + c$.

::: check chk:orb-flows-maps
1. For the planar system $r' = r(1 - r^2)$, $\theta' = 2$, find the period of the cycle $r = 1$ and the return time to the half line $\theta = 0$.
2. In @ex:orb-poincare-cylinder, compute $P(0.5, 0.5)$ to three digits.
3. What is the suspension of the identity map of a point? Of the map $x \mapsto -x$ of $\{ -1, 1 \}$?
:::
