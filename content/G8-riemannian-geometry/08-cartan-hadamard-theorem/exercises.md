---
title: Exercises
---

::: exercise exr:chad-which {level=1}
Which of the manifolds $S^3$, $T^3$ and $\mathbb{R}P^3$ have a metric with $K \le 0$? Which have a metric with $K < 0$?
:::

::: exercise exr:chad-hinge {level=1}
Two sides of length $2$ in $\mathbb{H}^2$ form a right angle. Find the third side to four digits, and compare it with the plane.
:::

::: exercise exr:chad-mobius {level=1}
The matrix with the rows $(2, 1)$ and $(1, 1)$ acts on the upper half plane by $\varphi(z) = \frac{2z + 1}{z + 1}$. Find its axis and its least displacement. Check the displacement of the point $i$.
:::

::: exercise exr:chad-plane-rays {level=1}
1. Show that the rays $t \mapsto x + tu$ and $t \mapsto x' + tu'$ of $\mathbb{R}^n$ are asymptotic exactly if $u = u'$.
2. In the upper half plane let $c_0(t) = ie^t$ and $c_1(t) = 1 + ie^t$. Compute $d(c_0(t), c_1(t))$. Is it bounded for $t \ge 0$, and for $t \le 0$?
:::

::: exercise exr:chad-sphere-square {level=2}
Let $p \in S^2$, $r = d(p, \cdot)$ and $f = \frac{1}{2} r^2$. Find the eigenvalues of $\operatorname{Hess} f$ for $0 < r < \pi$. On which balls around $p$ is $\operatorname{Hess} f \ge 0$? For which $r$ is it at least the metric?
:::

::: exercise exr:chad-product {level=2}
Show that the product of two Hadamard manifolds is a Hadamard manifold. Show that a product metric with factors of positive dimension never has $K < 0$.
:::

::: exercise exr:chad-ideal {level=2}
Let $\alpha(a)$ be the angle of the triangle in $\mathbb{H}^2$ with three sides $a$. Show that $\tan^2 \frac{\alpha(a)}{2} = \frac{1}{1 + 2\cosh a}$. Find the limits of the angle sum for $a \to 0$ and $a \to \infty$, and the limit of the area for $a \to \infty$.
:::

::: exercise exr:chad-no-closed {level=2}
1. Show that a Hadamard manifold has no closed geodesic.
2. Let $f \colon \mathbb{R} \to (0, \infty)$ be smooth. Show that $dr^2 + f(r)^2 d\theta^2$ on $\mathbb{R} \times S^1$ has no closed geodesic if $f' > 0$. Show that for $f = \cosh$ the circle $r = 0$ is the only one, up to the parameter.
:::

::: exercise exr:chad-finite-motions {level=2}
1. Show that a finite group of isometries of $\mathbb{R}^n$ has a fixed point. Give one proof with the centre of an orbit and one with its mean.
2. Find the centre and the mean of the set $\{0, \frac{1}{4}, 1\}$ in $\mathbb{R}$.
:::

::: exercise exr:chad-projection {level=3}
Let $C \subseteq H$ be closed, convex and not empty. Show that $d(\pi_C(x), \pi_C(y)) \le d(x, y)$ for all $x, y \in H$.
:::

::: exercise exr:chad-quadrilateral {level=3}
Let $x_1, x_2, x_3, x_4 \in H$, no three of them on one geodesic. The angle at $x_i$ is the angle between the geodesics to its two neighbours in the cyclic order. Show that the sum of the four angles is at most $2\pi$. Show that in the case of equality there are a convex quadrilateral $Q$ in the plane and a map $\Phi \colon Q \to H$ with $d(\Phi(u), \Phi(v)) = |u - v|$ that takes the corners to the points $x_i$.
:::

::: exercise exr:chad-centre-trivial {level=3}
Let $M$ be compact and connected of dimension $n \ge 2$ with $K < 0$. Show that only the identity commutes with all elements of $\pi_1(M)$.
:::

::: exercise exr:chad-normal {level=3}
Let $M$ be as in @exr:chad-centre-trivial. Show that each normal abelian subgroup of $\pi_1(M)$ is trivial.
:::

::: exercise exr:chad-join {level=3}
Let $H$ be a Hadamard manifold with $K \le -1$.

1. Show that $\cosh c \ge \cosh a \cosh b - \sinh a \sinh b \cos \gamma$ for a triangle as in @thm:chad-cosine.
2. Let $\sigma$ and $\rho$ be rays from $p$ with the angle $\theta > 0$. Show that for each $s > 0$ the distance $h$ from $p$ to the geodesic between $\sigma(s)$ and $\rho(s)$ satisfies $\tanh h \le \cos \frac{\theta}{2}$.
3. Let $\xi, \eta \in H(\infty)$ be different. Show that there is a geodesic $c \colon \mathbb{R} \to H$ of unit speed with $c(t) \to \xi$ for $t \to \infty$ and $c(t) \to \eta$ for $t \to -\infty$. This means that its two halves are rays in these classes. Show that $c$ is unique up to a shift of the parameter.
:::

::: exercise exr:chad-byers {level=4 source=byers1970}
Let $M$ be compact and connected with $K < 0$. Show that each solvable subgroup of $\pi_1(M)$ with more than one element is infinite cyclic.
:::

::: exercise exr:chad-milnor {level=4 source=milnor1968}
Let $M$ be compact and connected of dimension $n \ge 2$ with $K < 0$. Let $p$ be a point of the universal cover $H$, and let $N(r)$ be the number of deck transformations $\gamma$ with $d(p, \gamma p) \le r$.

1. Show that there are $C, \lambda > 0$ with $N(r) \ge Ce^{\lambda r}$ for all $r \ge 0$.
2. Let $S$ be a finite set of generators of $\pi_1(M)$. Show that the number of elements that are products of at most $k$ factors from $S \cup S^{-1}$ grows at least exponentially in $k$.
:::

::: exercise exr:chad-hundred-centres {level=2 compute=true}
Take $100$ sets of ten random points of $\mathbb{H}^2$ at distances at most $2$ from a fixed point. Compute the centre of each set with the function `Ball` of the package.

1. How many of the balls are fixed by two points? How many rounds does `Ball` need?
2. How many steps does @alg:chad-centre need until the distance to the centre stays at most $0.01$? Compare with the number of steps that @prop:chad-rate asks for.
:::

::: exercise exr:chad-lean {level=2 lean=true}
Let $m$ be the middle of $x$ and $y$ in an inner product space. Prove in Lean the equality case of @eq:chad-cat0 for $t = \frac{1}{2}$.

```lean
example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] (x y z : V) :
    ‖z - (1 / 2 : ℝ) • (x + y)‖ ^ 2 =
      1 / 2 * ‖z - x‖ ^ 2 + 1 / 2 * ‖z - y‖ ^ 2 - 1 / 4 * ‖x - y‖ ^ 2 := by
  sorry
```
:::
