---
title: Extension to one side
---

@thm:berg-bochner needs the whole boundary. If the Levi form is not 0, a small piece of a hypersurface is enough. Again we begin with $M = \{ \operatorname{Im} w = \lvert z \rvert^2 \}$. For $w = u + iv$ with $v > 0$ the disc $\{ (z, w) : \lvert z \rvert^2 < v \}$ has its boundary circle in $M$. A holomorphic function on the side $v > \lvert z \rvert^2$ is given on each disc by its values on this circle. For $v \to 0$ the discs shrink to the point $(0, u)$ of $M$ (@fig:berg-discs).

::: figure fig:berg-discs {fig=n15-berg-discs width=0.65}
The hypersurface $\operatorname{Im} w = \lvert z \rvert^2$ in the plane $\operatorname{Im} z = \operatorname{Re} w = 0$. Each horizontal segment is a disc with $w$ fixed. Its two end points belong to the boundary circle, which lies in $M$.
:::

::: theorem thm:berg-lewy-extension (Lewy's extension theorem) {lean="none: not in Mathlib"}
Let $M \subset \mathbb{C}^2$ be a real hypersurface of class $C^\infty$ and $p \in M$. Let $\rho$ be a local $C^\infty$ defining function of $M$ whose Levi form on $H_p \setminus \{0\}$ is positive. Then each neighborhood $U$ of $p$ contains a neighborhood $U'$ of $p$ with the following property. For each CR function $f$ of class $C^\infty$ on $M \cap U$ there is exactly one continuous function $F$ on $\{ z \in U' : \rho(z) \le 0 \}$ that is holomorphic on $\{ z \in U' : \rho(z) < 0 \}$ and equal to $f$ on $M \cap U'$.
:::

If the Levi form is negative, take $-\rho$. So **Lewy's extension theorem** applies if the Levi form is not 0 at $p$, and its sign gives the side.

::: proof
*Coordinates.* Biholomorphic maps take CR functions to CR functions. By @eq:plsh-second-order we may take $p = 0$ and $\rho = \operatorname{Re}(z_2 + Q) + L_\rho(0; \cdot) + o(\lvert \cdot \rvert^2)$ with a homogeneous holomorphic polynomial $Q$ of degree 2, after a unitary map and a multiplication of $\rho$ by a positive number. Let $z = z_1$ and $w = u + iv = -i(z_2 + Q)$. By @thm:hsev-inverse these are coordinates near $0$. Then $\operatorname{Re}(z_2 + Q) = -v$. After a dilation of $z$ the term with $\lvert z \rvert^2$ in the Levi form has the factor 1. We solve $\rho = 0$ for $v$. So near $0$
$$ M = \{ v = g(z, u) \} , \qquad \{ \rho < 0 \} = \{ v > g(z, u) \} , \qquad g = \lvert z \rvert^2 + 2 \operatorname{Re}(b z u) + c u^2 + o(\lvert z \rvert^2 + u^2) $$ {#eq:berg-graph}
with a $C^\infty$ function $g$ and constants $b \in \mathbb{C}$, $c \in \mathbb{R}$.

*The discs.* Take $r_0, \delta_0, \kappa_0 > 0$ such that the box $B = \{ \lvert z \rvert < r_0, \ \lvert u \rvert < \delta_0, \ \lvert v \rvert < \kappa_0 \}$ lies in $U$ and in the domain of these coordinates, $g$ is defined for $\lvert z \rvert < r_0$ and $\lvert u \rvert < \delta_0$, and @eq:berg-graph holds in $B$. At $0$ the second derivative of $g$ in the two real coordinates of $z$ is 2 times the identity. So there are $r < r_0$ and $\delta_1 < \delta_0$ such that for $\lvert z \rvert \le r$ and $\lvert u \rvert \le \delta_1$ this second derivative is at least the identity. Then $g(z, 0) \ge \frac12 r^2$ for $\lvert z \rvert = r$. Put $\delta' = \frac18 r^2$. Since $g(0, 0) = 0$, we can choose $r$ and $\delta_1$ so small that also $\delta' < \kappa_0$, and $\lvert g(z, u) \rvert < \kappa_0$ for $\lvert z \rvert \le r$ and $\lvert u \rvert \le \delta_1$. By continuity there is $\delta \le \delta_1$ such that for $\lvert u \rvert < \delta$
$$ g(z, u) > \delta' \ \text{ if } \lvert z \rvert = r , \qquad g(z, u) > - \tfrac12 \delta' \ \text{ if } \lvert z \rvert \le r . $$ {#eq:berg-discs}
Let $V = \{ w : \lvert u \rvert < \delta, \ \lvert v \rvert < \delta' \}$ and $U' = \{ \lvert z \rvert < r \} \times V$. For $w \in V$ let $D_w = \{ z : \lvert z \rvert < r, \ g(z, u) \le v \}$. This is a compact convex set, and it is empty for $v \le -\frac12 \delta'$. By the choice of the box $U' \subset B \subset U$, and for each $(z, w) \in U'$ the point $(z, u + i g(z, u))$ lies in $M \cap B$.

Now let $f$ be given. Then the function $f(z, u + i g(z, u))$ is defined and of class $C^\infty$ on $U'$. It is an extension of $f$ that does not depend on $v$. If we start with it and with $g - v$ in the place of $\rho$, the proof of @lem:berg-flat gives $f_2$ on all of $U'$. So $U'$ does not depend on $f$.

*One equation with a parameter.* Let $\alpha = \bar\partial f_2$ at the points of $U'$ with $v > g(z, u)$, and $\alpha = 0$ at all other points of $\mathbb{C} \times V$. As in the proof of @thm:berg-bochner, $\alpha = \alpha_1 \, d\bar z + \alpha_2 \, d\bar w$ is of class $C^1$ with $\bar\partial\alpha = 0$. For fixed $w$ it is 0 outside of $D_w$. Put
$$ u_0(z, w) = \frac1\pi \int_{\mathbb{C}} \frac{\alpha_1(\zeta, w)}{z - \zeta} \, d\lambda(\zeta) . $$ {#eq:berg-u0}
By @prop:hart-transform $u_0$ is of class $C^1$ on $\mathbb{C} \times V$ and $\partial u_0 / \partial\bar z = \alpha_1$. The derivative $\partial u_0 / \partial\bar w$ is the transform of $\partial\alpha_1 / \partial\bar w = \partial\alpha_2 / \partial\bar z$, and this is $\alpha_2$ by @eq:hart-pompeiu-compact. So $\bar\partial u_0 = \alpha$.

*The solution is 0 on $M$.* The function $u_0$ is holomorphic on the connected open set $\{ \lvert z \rvert > r \} \times V$, and 0 for $v < -\frac12 \delta'$. So it is 0 on this whole set by @thm:hsev-identity. For each $w \in V$ the function $u_0(\cdot, w)$ is holomorphic on $\mathbb{C} \setminus D_w$. This set is connected, because $D_w$ is compact and convex. So $u_0 = 0$ on it. Let $(z, w) \in M \cap U'$, that is $g(z, u) = v$. A strictly convex function has no local maximum, so $z$ is a limit of points outside of $D_w$. Hence $u_0(z, w) = 0$.

*The end.* Put $F = f_2 - u_0$ for $v \ge g(z, u)$. This function is continuous, $\bar\partial F = \alpha - \alpha = 0$ for $v > g(z, u)$, and $F = f$ on $M \cap U'$. If $F$ and $\tilde F$ are two solutions, then for each $w$ their difference is holomorphic on the interior $\{ g(\cdot, u) < v \}$ of $D_w$ and 0 on the boundary. So it is 0 by the maximum principle.
:::

The same proof works in $\mathbb{C}^n$ if the Levi form is positive on one vector of $H_p$: take $z_1$ in this direction, and all other coordinates as parameters. If the Levi form has a positive and a negative eigenvalue at $p$, then each smooth CR function near $p$ extends to both sides.

We cannot omit the hypothesis on the Levi form. On $M = \{ \operatorname{Im} w = 0 \}$ each smooth function of $\operatorname{Re} w$ is a CR function, and most of them do not extend to any side (@exr:berg-flat-piece).

Without a condition on the Levi form there is still an approximation. Baouendi and Treves [@baouenditreves1981] took continuous functions that satisfy the tangential equations in the sense of distributions. Each point of $M$ has a neighborhood on which all of them are uniform limits of holomorphic polynomials.

::: check chk:berg-lewy-extension
1. Let $M$ be the unit sphere in $\mathbb{C}^2$. To which side of $M$ do all smooth CR functions on a small piece extend? Give a CR function near a point that does not extend to the other side.
2. Where does the proof use that the discs $D_w$ become empty for some $w \in V$?
:::
