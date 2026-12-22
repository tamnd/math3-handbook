---
title: The weak maximum principle
---

## Nondivergence form

The argument in @sec:emx-opening looks at $u$ at one point. So we want an operator that is defined at each point, and no derivatives of the coefficients. For functions $a_{ij} = a_{ji}$, $b_i$, $c$ on $U$ the operator
$$ Lu = -\sum_{i,j=1}^n a_{ij} \, \partial_{ij} u + b \cdot \nabla u + c u $$ {#eq:emx-operator}
is in **nondivergence form**. It acts on functions of class $C^2$. The symmetry of the matrix $A = (a_{ij})$ costs nothing, because $\partial_{ij} u = \partial_{ji} u$. We assume always that $L$ is uniformly elliptic, that is, @eq:ewk-elliptic holds at each point $x \in U$. The coefficients need not be continuous. If $A$ is of class $C^1$, an operator in [[divergence-form-operator|divergence form]] is also of the form @eq:emx-operator, with the drift $b_j - \sum_i \partial_i a_{ij}$.

A function $u$ of class $C^2$ is a **subsolution** of $Lu = f$ if $Lu \le f$ in $U$, and a **supersolution** if $Lu \ge f$ in $U$. For $L = -\Delta$ and $f = 0$ the subsolutions are the subharmonic functions of N9: they lie below the harmonic function with the same boundary values. The next theorem says this for all operators with $c \ge 0$.

::: theorem thm:emx-weak (Weak maximum principle)
Let $U$ be bounded, let $L$ be uniformly elliptic in nondivergence form with $b$ bounded, and let $u$ be of class $C^2$ on $U$ and continuous on $\bar U$, with $Lu \le 0$ in $U$.

1. If $c = 0$ in $U$, then $\displaystyle \max_{\bar U} u = \max_{\partial U} u$.
2. If $c \ge 0$ in $U$, then $\displaystyle \max_{\bar U} u \le \max_{\partial U} u_+$.
:::

::: proof
*A strict inequality.* Let $c = 0$, and let $w$ be of class $C^2$ on $U$ with $Lw < 0$ in $U$. Then $w$ has no local maximum in $U$. Suppose that there is one at $x_0$. Then $\nabla w(x_0) = 0$, and the matrix $D^2 w(x_0)$ is negative semidefinite. Write $A(x_0) = \sum_k \kappa_k \, e_k e_k^T$ with an orthonormal basis $e_k$ of eigenvectors and the eigenvalues $\kappa_k > 0$. Then
$$ \sum_{i,j} a_{ij} \, \partial_{ij} w = \sum_k \kappa_k \, \big( D^2 w \, e_k \cdot e_k \big) \le 0 \qquad \text{at } x_0 , $$ {#eq:emx-trace}
so $Lw(x_0) \ge 0$. This is a contradiction.

*Part 1.* We make the inequality strict. Let $k > \lVert b \rVert_\infty / a_0$. Since $a_{11} \ge a_0$,
$$ L e^{k x_1} = \big( -a_{11} k^2 + b_1 k \big) e^{k x_1} \le -k \big( a_0 k - \lVert b \rVert_\infty \big) e^{k x_1} < 0 . $$ {#eq:emx-exponential}
For $\varepsilon > 0$ let $w = u + \varepsilon e^{k x_1}$. Then $Lw < 0$ in $U$. The continuous function $w$ has a maximum on the compact set $\bar U$, and by the first step it lies on $\partial U$. So $\max_{\bar U} u \le \max_{\partial U} u + \varepsilon \max_{\bar U} e^{k x_1}$. Let $\varepsilon \to 0$.

*Part 2.* If $u \le 0$ on $U$, there is nothing to prove. Otherwise let $V = \{ x \in U : u(x) > 0 \}$, a bounded open set, and let $L_0 = L - c$ be the operator without the last term. In $V$ we have $L_0 u = Lu - cu \le 0$. By part 1 there is a point $x_0 \in \partial V$ with $u(x_0) = \max_{\bar V} u > 0$. If $x_0$ were in $U$, then $u(x_0) = 0$ by continuity. So $x_0 \in \partial U$, and $u(x_0) \le \max_{\partial U} u_+$.
:::

This is the **maximum principle for elliptic operators** in its weak form. "Weak" means that it does not forbid a second maximum inside. For $Lu \ge 0$ apply the theorem to $-u$. Then $\min_{\bar U} u \ge -\max_{\partial U} u_-$ if $c \ge 0$. For $Lu = 0$ both statements hold, so $\max_{\bar U} |u| = \max_{\partial U} |u|$.

::: pitfall pit:emx-negative-maximum (A negative maximum)
In part 2 we cannot write $\max_{\partial U} u$ in place of $\max_{\partial U} u_+$. The function $u = -\cosh x$ on $(-1, 1)$ satisfies $-u'' + u = 0$. Its maximum is $-1$ and lies in the middle, and at the ends it is $-1.543$. The body loses heat in proportion to $u$. If $u < 0$, this means that it gains heat.
:::

## Comparison

::: corollary cor:emx-comparison (Comparison and uniqueness)
Let $U$ and $L$ be as in @thm:emx-weak with $c \ge 0$. Let $u$ and $v$ be of class $C^2$ on $U$ and continuous on $\bar U$. If $Lu \le Lv$ in $U$ and $u \le v$ on $\partial U$, then $u \le v$ in $U$. In particular the problem $Lu = f$ in $U$, $u = g$ on $\partial U$ has at most one solution in this class.
:::

::: proof
The function $w = u - v$ satisfies $Lw \le 0$ in $U$ and $w_+ = 0$ on $\partial U$. So $w \le 0$ by @thm:emx-weak. For two solutions use this in both directions.
:::

This is the **comparison principle**. It turns every supersolution into a bound. To bound a solution $u$ from above, look for a function $v$ with $Lv \ge f$ that is large enough on $\partial U$. No equation has to be solved, only an inequality. The next proposition does this once for all operators.

::: proposition prop:emx-bound (A bound by the data)
Let $U$ be a bounded open set between two parallel planes at the distance $d$, and let $L$ be as in @thm:emx-weak with $c \ge 0$. Let $u$ be of class $C^2$ on $U$ and continuous on $\bar U$, with $Lu \le f$ in $U$ for a bounded function $f$. Then
$$ \max_{\bar U} u \le \max_{\partial U} u_+ + C \sup_U f_+ , \qquad C = \frac{e^{kd} - 1}{a_0} , \quad k = 1 + \frac{\lVert b \rVert_\infty}{a_0} . $$ {#eq:emx-bound}
If $Lu = f$, then $\max_{\bar U} |u| \le \max_{\partial U} |u| + C \sup_U |f|$.
:::

::: proof
A rotation and a translation of the coordinates change $A$ into $Q A Q^T$ and $b$ into $Qb$ with an orthogonal matrix $Q$. The bounds $a_0$ and $\lVert b \rVert_\infty$ stay. So we can assume $0 < x_1 < d$ in $U$. Let $L_0 = L - c$ and
$$ z(x) = \frac{e^{kd} - e^{k x_1}}{a_0} . $$ {#eq:emx-barrier}
Then $0 \le z \le C$ in $U$. By @eq:emx-exponential $L_0 z \ge k ( k - \lVert b \rVert_\infty / a_0 ) \, e^{k x_1} = k e^{k x_1} \ge 1$.

Let $v = \max_{\partial U} u_+ + z \sup_U f_+$. Since $v \ge 0$ and $c \ge 0$, we get $Lv \ge L_0 v \ge \sup_U f_+ \ge Lu$, and $v \ge u$ on $\partial U$. So $u \le v$ by @cor:emx-comparison. For the last statement use the result for $u$ and for $-u$.
:::

The constant $C$ depends only on $d$, $a_0$ and $\lVert b \rVert_\infty$, and not on $c \ge 0$, on $a_1$ or on the shape of $U$. A better comparison function gives a better constant.

::: example ex:emx-ball (The comparison function of the unit ball)
In $U = B_1$ let $z = \frac{1}{2n} (1 - |x|^2)$. Then $-\Delta z = 1$ and $z = 0$ on $\partial B_1$. So $-\Delta u = f$ with $u = 0$ on $\partial B_1$ gives $|u| \le z \, \sup |f|$, with equality for $f = 1$. This is @prop:plp-bound.

The same function works for other operators. We have $\nabla z = -\frac xn$ and $D^2 z = -\frac1n I$, so
$$ L z \ge \frac1n \big( a_{11} + \dots + a_{nn} \big) - \frac1n \, b \cdot x \ge a_0 - \frac{\lVert b \rVert_\infty}{n} \qquad \text{for } c \ge 0 . $$
If $\lVert b \rVert_\infty < n a_0$, then $|u| \le z \, \sup |f| \, / \, ( a_0 - \lVert b \rVert_\infty / n )$ for the solutions of $Lu = f$ with $u = 0$ on the sphere. The bad drift points away from the center. A stream from the center to the boundary keeps the cold of the boundary out, and then $u$ can grow like an exponential of $\lVert b \rVert_\infty$ (@ex:emx-outward).
:::

::: check chk:emx-weak
1. Where does the proof of @thm:emx-weak use that $U$ is bounded?
2. Let $Lu = 0$ with $c \ge 0$ and $-3 \le u \le 2$ on $\partial U$. Which bounds hold in $U$? Which are better if $c = 0$?
3. On $(-1, 1)$ let $u = 1 - x^4$ and $b(x) = x / |x|$, $a(x) = \frac13 |x|$ for $x \ne 0$, with $b(0) = 0$ and $a(0) = 1$. Show that $-a u'' + b u' = 0$. The maximum of $u$ is inside. Which hypothesis fails?
4. Let $-\Delta u + u^3 = 0$ in $U$. Which linear equation with $c \ge 0$ does $u$ satisfy? What follows for $\max |u|$?
:::
