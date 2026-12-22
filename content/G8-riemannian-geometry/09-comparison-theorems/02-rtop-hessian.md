---
title: Sturm's comparison and the Hessian
---

## Two equations of second order

::: lemma lem:rtop-sturm (Sturm comparison)
Let $K \ge \kappa$ be continuous functions on $[0, b)$, where $0 < b \le \infty$. Let $f$ and $g$ be continuous on $[0, b)$ with the same initial data: as $t \to 0$, either $f, g \to 0$ and $f', g' \to 1$, or $f, g \to 1$ and $f', g' \to 0$. Suppose that on $(0, b)$

1. $f$ is positive and $C^2$ with $f'' + Kf \le 0$;
2. $g$ is $C^2$ with $g'' + \kappa g \ge 0$ near each $t$ with $g(t) > 0$.

Then on $(0, b)$
$$ g \ge f > 0 , \qquad \frac{f}{g} \text{ is decreasing} , \qquad \frac{f'}{f} \le \frac{g'}{g} . $$ {#eq:rtop-sturm}
The last inequality is strict at $t$ if $K > \kappa$ at some point of $(0, t)$.
:::

A decreasing function may be constant on an interval.

::: proof
*Plan: the function $f'g - fg'$ cannot increase.*

By the initial data $g > 0$ on some interval $(0, b_1)$. Take the largest $b_1 \le b$. On $(0, b_1)$ let $W = f'g - fg'$. Then
$$ W' = f''g - fg'' \le -Kfg + \kappa fg \le 0 , $$ {#eq:rtop-wronskian}
and $W(t) \to 0$ as $t \to 0$, for both kinds of initial data. So $W \le 0$. This is the last inequality of @eq:rtop-sturm, and it gives $(\frac{f}{g})' = \frac{W}{g^2} \le 0$. As $t \to 0$ the quotient $\frac{f}{g}$ goes to $1$, so $f \le g$ on $(0, b_1)$. If $b_1 < b$, then $g(b_1) \ge f(b_1) > 0$ by continuity, and $b_1$ was not the largest. So $b_1 = b$. If $K > \kappa$ at one point, then $W' < 0$ there, and $W < 0$ from there on.
:::

So the solution with the larger $K$ is smaller, and it is the first to reach $0$ (@fig:rtop-sturm). If $f'' + Kf = 0$ and $g'' + \kappa g = 0$ with $f(0) = g(0) = 0$, then $g$ has no zero before the first zero of $f$. This is the classical theorem of Sturm. We use the lemma for lengths of Jacobi fields and similar functions along a geodesic, and call this **Sturm comparison along a geodesic**.

::: figure fig:rtop-sturm {fig=g8-rtop-sturm width=1.0}
(a) The solution of $f'' + Kf = 0$ with $f(0) = 0$, $f'(0) = 1$ for $K(t) = \frac34 + \frac14 \sin 3t$ (thick). Since $\frac12 \le K \le 1$, it lies between $\sin t$ (below) and $\sqrt2 \sin\frac{t}{\sqrt2}$ (above). Its first zero $3.6446$ is between $\pi$ and $\sqrt2 \, \pi$. (b) The quotients $\frac{f'}{f}$ of the three functions are in the same order.
:::

## The Hessian of the distance

Let $M$ be complete and connected, $n \ge 2$, $p \in M$ and $r(x) = d(p, x)$. By @thm:svar-cut-domain $r = |\exp_p^{-1}|$ is smooth on $M \setminus (\operatorname{Cut}(p) \cup \{p\})$. By the lemma of Gauss its gradient is the velocity $\partial_r$ of the geodesics of unit speed from $p$. Since $\nabla_{\partial_r} \partial_r = 0$, we have $\operatorname{Hess} r(\partial_r, \cdot) = 0$. For $w \perp \partial_r$ at $\gamma(t)$ @prop:jac-radial gives $\nabla_w \partial_r = U(t) w$, so
$$ \operatorname{Hess} r(w, w) = \langle U(t) w, w \rangle . $$ {#eq:rtop-hess-u}
In $M_k^2$ we have $U = \frac{\mathrm{cs}_k}{\mathrm{sn}_k}$. The next theorem is the **Hessian comparison theorem**. An inequality between symmetric bilinear forms means that it holds for each pair $(w, w)$.

::: theorem thm:rtop-hessian (Hessian comparison)
Let $M$ be complete and connected, $n \ge 2$, $p \in M$, $r = d(p, \cdot)$ and $k \in \mathbb{R}$.

1. If $K \ge k$, then on $M \setminus (\operatorname{Cut}(p) \cup \{p\})$ we have $r < D_k$ and
$$ \operatorname{Hess} r \le \frac{\mathrm{cs}_k(r)}{\mathrm{sn}_k(r)} \, (g - dr^2) . $$ {#eq:rtop-hess-upper}
2. If $K \le k$, then at the points of $M \setminus (\operatorname{Cut}(p) \cup \{p\})$ with $r < D_k$
$$ \operatorname{Hess} r \ge \frac{\mathrm{cs}_k(r)}{\mathrm{sn}_k(r)} \, (g - dr^2) . $$ {#eq:rtop-hess-lower}

At $\gamma(t)$, where $\gamma$ is the geodesic of unit speed from $p$, it is enough that the bound for $K$ holds for the planes that contain $\gamma'(s)$, $0 \le s \le t$. If it is strict for all these planes at one $s \in (0, t)$, then @eq:rtop-hess-upper and @eq:rtop-hess-lower are strict for $w \perp \gamma'(t)$, $w \ne 0$.
:::

::: proof
Both sides are $0$ if one argument is $\partial_r$. So let $\gamma = \gamma_\xi$, $0 < t_0 < c(\xi)$, and let $w \perp \gamma'(t_0)$ be a unit vector. Up to $c(\xi)$ there is no conjugate point (@thm:svar-cut-characterization), so $U$ is defined on $(0, c(\xi))$.

*1.* Let $E$ be the parallel field along $\gamma$ with $E(t_0) = w$, and $u = \langle UE, E \rangle$. By @eq:jac-radial and the inequality of Cauchy and Schwarz
$$ u' = -|UE|^2 - K(E, \gamma') \le -u^2 - K(E, \gamma') . $$ {#eq:rtop-riccati}
By @prop:jac-radial $u = \frac{1}{t} + O(t)$. So $f(t) = t \exp \int_0^t (u(s) - \frac{1}{s}) \, ds$ is defined and positive on $(0, c(\xi))$. It satisfies $f' = uf$, hence $f \to 0$ and $f' \to 1$ as $t \to 0$, and $f'' = (u' + u^2) f \le -K(E, \gamma') f$. Compare $f$ with $g = \mathrm{sn}_k$ and $\kappa = k$ by @lem:rtop-sturm. We get $\mathrm{sn}_k \ge f > 0$ on $(0, c(\xi))$, so $c(\xi) \le D_k$. Further $u = \frac{f'}{f} \le \frac{\mathrm{cs}_k}{\mathrm{sn}_k}$. At $t_0$ this is the claim.

*2.* Let $J$ be the normal Jacobi field with $J(0) = 0$ and $J(t_0) = w$. It has no zero in $(0, c(\xi))$. There $|J|' = \frac{\langle J, J' \rangle}{|J|}$ and
$$ |J|'' = \frac{|J'|^2 |J|^2 - \langle J, J' \rangle^2}{|J|^3} - \frac{\langle R(J, \gamma')\gamma', J \rangle}{|J|} \ge -K(J, \gamma') \, |J| \ge -k|J| . $$ {#eq:rtop-length}
Compare $f = \mathrm{sn}_k$ with $g = \frac{|J|}{|J'(0)|}$ on the part of $(0, c(\xi))$ below $D_k$. Since $J' = UJ$, the lemma gives
$$ \frac{\mathrm{cs}_k}{\mathrm{sn}_k} \le \frac{|J|'}{|J|} = \frac{\langle UJ, J \rangle}{|J|^2} . $$
At $t_0$ this is the claim. In both parts the last sentence of @lem:rtop-sturm gives the strict inequality.
:::

The two proofs are different for a reason. The quotient $\frac{|J|'}{|J|}$ of a Jacobi field satisfies an inequality only in one direction. For the other one we need a parallel field.

The function $\mathrm{md}_k \circ r$ is better than $r$, because it treats all directions in the same way. By @eq:rtop-md its Hessian is $\mathrm{sn}_k(r) \operatorname{Hess} r + \mathrm{cs}_k(r) \, dr^2$. So for $K \ge k$, on $M \setminus \operatorname{Cut}(p)$,
$$ \operatorname{Hess}(\mathrm{md}_k \circ r) \le \mathrm{cs}_k(r) \, g . $$ {#eq:rtop-md-hessian}
At $p$ it holds by continuity, since $r^2$ is smooth there and $\mathrm{md}_k(r)$ is a smooth function of $r^2$. For $K \le k$ and $r < D_k$ the opposite inequality holds. For $k = 0$ and $K \le 0$ it says that $\frac12 r^2$ is at least as convex as in $\mathbb{R}^n$.

::: example ex:rtop-paraboloid-circle (A circle on a paraboloid)
On $z = \frac12 (x^2 + y^2)$ let $p$ be the lowest point. The curve $z = \frac12$ is the circle of radius $1$ around the axis, and its points have the distance $r = \frac12(\sqrt2 + \operatorname{arsinh} 1) = 1.14779$ from $p$ (@ex:svar-paraboloid). In a metric $dr^2 + f(r)^2 d\theta^2$ the Jacobi fields from the centre are $f(r)$ times a parallel field, so $\operatorname{Hess} r = \frac{f'}{f}$ on the tangent of a circle. Here $f$ is the distance from the axis, and $\frac{f'}{f} = \frac{1}{\sqrt2} = 0.70711$. Since $0 < K \le 1$, it must lie between $\cot r = 0.45018$ and $\frac1r = 0.87124$.
:::

::: check chk:rtop-hessian
1. Which part of @thm:rtop-hessian holds on $\mathbb{C}P^n$ with $1 \le K \le 4$, for which $k$, and up to which $r$?
2. Why is $r < D_k$ a hypothesis in part 2 and not in part 1?
3. Let $K \ge 0$. Show that $\frac12 r^2$ has $\operatorname{Hess}(\frac12 r^2) \le g$ away from the cut locus. When is there equality?
:::
