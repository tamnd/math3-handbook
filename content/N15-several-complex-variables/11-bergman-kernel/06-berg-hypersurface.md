---
title: Real hypersurfaces
---

The sphere $\lvert z \rvert^2 + \lvert w \rvert^2 = 1$ in $\mathbb{C}^2$ has real dimension 3. A holomorphic function near it satisfies $\partial f / \partial \bar z = \partial f / \partial \bar w = 0$. The combination
$$ L f = w \, \frac{\partial f}{\partial \bar z} - z \, \frac{\partial f}{\partial \bar w} $$ {#eq:berg-sphere-field}
uses only derivatives along the sphere, because $L(\lvert z \rvert^2 + \lvert w \rvert^2) = w z - z w = 0$. So $L f = 0$ is an equation for functions that are given only on the sphere. In this section $n \ge 2$, and $\rho_j = \partial \rho / \partial z_j$, $\rho_{\bar j} = \partial \rho / \partial \bar z_j$, $\rho_{j \bar k} = \partial^2 \rho / \partial z_j \partial \bar z_k$.

::: definition def:berg-hypersurface (Real hypersurface, complex tangent space) {lean="none: not in Mathlib"}
A real hypersurface of class $C^k$ in $\mathbb{C}^n$ is a set $M$ that near each of its points is $\{ \rho = 0 \}$ for a real function $\rho$ of class $C^k$ with $d\rho \ne 0$. Its complex tangent space at $p \in M$ is
$$ H_p = \Bigl\{ v \in \mathbb{C}^n : \sum_{j=1}^n \rho_j(p) \, v_j = 0 \Bigr\} . $$ {#eq:berg-complex-tangent}
We call $M$, together with all the spaces $H_p$, a **real hypersurface with its CR structure**.
:::

The real tangent space at $p$ is $\{ v : \operatorname{Re} \sum_j \rho_j(p) v_j = 0 \}$. So $H_p$ is the set of all $v$ such that $v$ and $iv$ are tangent. It has complex dimension $n - 1$ and does not depend on $\rho$.

::: definition def:berg-cr (Tangential equations, CR function) {lean="none: not in Mathlib"}
Let $M$ be a real hypersurface of class $C^2$. A tangential Cauchy-Riemann field on an open part of $M$ is an operator
$$ L = \sum_{j=1}^n a_j \, \frac{\partial}{\partial \bar z_j} \qquad \text{with } a_j \text{ of class } C^1 \text{ and } \sum_{j=1}^n a_j \, \rho_{\bar j} = 0 \text{ on } M . $$ {#eq:berg-field}
For $f \in C^1(M)$ let $L f = \sum_j a_j \, \partial \tilde f / \partial \bar z_j$ on $M$, with a local $C^1$ extension $\tilde f$ of $f$. The equations $L f = 0$ for all such $L$ are the **tangential Cauchy-Riemann equations**. A **CR function** on $M$ is a function $f \in C^1(M)$ that satisfies them.
:::

The value $L f$ does not depend on the extension. If $\tilde f = 0$ on $M$, then $d\tilde f = c \, d\rho$ at each point of $M$ with a number $c$, so $\sum_j a_j \, \partial \tilde f / \partial \bar z_j = c \sum_j a_j \rho_{\bar j} = 0$. Condition @eq:berg-field says that the vector $\bar a$ lies in $H_p$. Each vector $a$ at $p$ with this property is the value of a field: near $p$ subtract from the constant vector $a$ a multiple of $(\rho_1, \ldots, \rho_n)$.

The restriction of a holomorphic function to $M$ is a CR function. Sums and products of CR functions are CR functions.

::: proposition prop:berg-cr (CR functions and extensions) {lean="none: not in Mathlib"}
Let $M$ be a real hypersurface of class $C^2$ and $f \in C^1(M)$, with a $C^1$ extension $\tilde f$ to a neighborhood of $M$. Then $f$ is a CR function if and only if $\bar\partial \tilde f \wedge \bar\partial\rho = 0$ at the points of $M$.

Let $M$ and $f$ be of class $C^\infty$. Then $f$ is a CR function if and only if it has a $C^\infty$ extension $f_1$ to a neighborhood of $M$ with $\bar\partial f_1 = 0$ at all points of $M$.
:::

::: proof
The equation $\bar\partial\tilde f \wedge \bar\partial\rho = 0$ at a point says that the vector $(\partial\tilde f / \partial\bar z_j)_j$ is a multiple of $(\rho_{\bar j})_j$. This holds exactly if each $a$ with $\sum_j a_j \rho_{\bar j} = 0$ satisfies $\sum_j a_j \, \partial\tilde f / \partial\bar z_j = 0$.

For the second part let first $\tilde f$ be a local $C^\infty$ extension of a CR function $f$. Then $\bar\partial\tilde f = h \, \bar\partial\rho$ on $M$ with
$$ h = \Bigl( \sum_j \rho_j \frac{\partial \tilde f}{\partial \bar z_j} \Bigr) \Bigm/ \sum_j \lvert \rho_j \rvert^2 . $$ {#eq:berg-h}
This formula defines a $C^\infty$ function near the point. Put $f_1 = \tilde f - h \rho$. On $M$ we have $\bar\partial f_1 = \bar\partial\tilde f - h \, \bar\partial\rho = 0$. Now let $(\chi_i)$ be a partition of unity near $M$ for a cover by sets with such extensions $f_{1,i}$. Then $\sum_i \chi_i f_{1,i}$ is an extension, and on $M$ its $\bar\partial$ is $f \, \bar\partial \sum_i \chi_i = 0$. The other direction follows from the first part.
:::

The function $h$ contains first derivatives of $\tilde f$. So this step loses one derivative. For $f$ and $\rho$ of class $C^k$ the new extension is only of class $C^{k-1}$.

## The commutator and the Levi form

For a field $L$ as in @eq:berg-field let $\bar L = \sum_j \bar a_j \, \partial / \partial z_j$. Both $L$ and $\bar L$ act on functions on $M$, so their commutator $[L, \bar L] = L \bar L - \bar L L$ does too. It is a field too, but it can leave the complex tangent directions.

::: proposition prop:berg-commutator (The Levi form as a commutator) {lean="none: not in Mathlib"}
Let $L$ be a tangential Cauchy-Riemann field on $M$ with coefficients $a_j$, and $X_k = L(\bar a_k)$. Then
$$ [L, \bar L] = \sum_{k=1}^n X_k \frac{\partial}{\partial z_k} - \sum_{k=1}^n \overline{X_k} \frac{\partial}{\partial \bar z_k} , \qquad \sum_{k=1}^n \rho_k(p) \, X_k(p) = - L_\rho(p; \bar a(p)) . $$ {#eq:berg-commutator}
So the vector $X(p)$ lies in $H_p$ if and only if the Levi form is 0 on $\bar a(p)$.
:::

::: proof
In $L \bar L - \bar L L$ the terms with second derivatives cancel, and the terms $L(\bar a_k) \, \partial / \partial z_k$ and $-\bar L(a_k) \, \partial / \partial \bar z_k$ remain. Here $\bar L(a_k) = \overline{L(\bar a_k)}$. On $M$ we have $\sum_k \rho_k \bar a_k = 0$, the conjugate of @eq:berg-field. Since $L$ uses only derivatives along $M$, we may apply it to this equation:
$$ \sum_{k} \rho_k \, L(\bar a_k) + \sum_{k, j} \rho_{k \bar j} \, a_j \bar a_k = 0 . $$
The second sum is $L_\rho(p; \bar a)$.
:::

::: example ex:berg-heisenberg (The hypersurface $\operatorname{Im} w = \lvert z \rvert^2$)
Let $M = \{ (z, w) \in \mathbb{C}^2 : \operatorname{Im} w = \lvert z \rvert^2 \}$ and $\rho = \lvert z \rvert^2 - \operatorname{Im} w$. Then $\rho_{\bar z} = z$ and $\rho_{\bar w} = -\frac i2$. So up to a factor the only field is
$$ L = \frac{\partial}{\partial \bar z} - 2 i z \frac{\partial}{\partial \bar w} , \qquad \text{that is} \qquad L = \frac{\partial}{\partial \bar z} - i z \frac{\partial}{\partial u} $$ {#eq:berg-heisenberg}
in the coordinates $(z, u)$ on $M$ with $u = \operatorname{Re} w$. We compute $[L, \bar L] = 2i \, \partial / \partial u$. In @eq:berg-commutator this is $X = (0, 2i)$ and $\rho_w X_w = \frac i2 \cdot 2i = -1$, and the Levi form of $\rho$ on $\bar a = (1, 2i \bar z)$ is $1$.

The functions $z$ and $w = u + i \lvert z \rvert^2$ are CR functions on $M$, but $L \bar z = 1$. For $a \in \mathbb{C}$ and $\beta \in \mathbb{R}$ the map
$$ (z, w) \mapsto (z + a, \; w + \beta + 2 i z \bar a + i \lvert a \rvert^2) $$ {#eq:berg-translations}
is biholomorphic on $\mathbb{C}^2$ and maps $M$ onto $M$, since $\lvert z + a \rvert^2 = \lvert z \rvert^2 + 2 \operatorname{Re}(z \bar a) + \lvert a \rvert^2$. These maps are a group, and it moves each point of $M$ to each other point. For $a, b$ with $\operatorname{Im}(a \bar b) \ne 0$ two of these maps do not commute.
:::

@fig:berg-tangent shows how the spaces $H_p$ turn along $M$. No real surface in $M$ has them as tangent planes, since $L$, $\bar L$ and then also $[L, \bar L]$ would be tangent to it.

::: figure fig:berg-tangent {fig=n15-berg-tangent width=0.65}
The hypersurface $\operatorname{Im} w = \lvert z \rvert^2$ in the coordinates $z = x + iy$ and $u = \operatorname{Re} w$. At five points of the $x$-axis a piece of the plane $H_p$ is drawn. In the direction of $y$ it has the slope $-2x$.
:::

::: example ex:berg-sphere (The sphere)
The map
$$ z = \frac{\zeta_1}{1 - \zeta_2} , \qquad w = i \, \frac{1 + \zeta_2}{1 - \zeta_2} , \qquad \operatorname{Im} w = \frac{1 - \lvert \zeta_2 \rvert^2}{\lvert 1 - \zeta_2 \rvert^2} , $$ {#eq:berg-cayley}
is biholomorphic near each point with $\zeta_2 \ne 1$. On the unit sphere $\operatorname{Im} w = \lvert z \rvert^2$. So the sphere without $(0, 1)$ is a copy of the hypersurface of @ex:berg-heisenberg.

The function $f(\zeta) = \sum_{k \ge 0} e^{-\sqrt k} \, \zeta_1^k$ is of class $C^\infty$ on the sphere, since the series of all derivatives converge uniformly for $\lvert \zeta_1 \rvert \le 1$. It is a CR function. But the power series has the radius of convergence 1, so $f$ is not the restriction of a holomorphic function on a neighborhood of the closed ball.
:::

The Levi form is not the only invariant of a hypersurface under local biholomorphic maps. Chern and Moser [@chernmoser1974] found all local invariants of a real analytic hypersurface whose Levi form is nondegenerate.

::: check chk:berg-hypersurface
1. Find the tangential Cauchy-Riemann field of the hypersurface $\operatorname{Im} w = 0$ in $\mathbb{C}^2$, and its commutator with its conjugate.
2. Which of the functions $\bar z$, $w^2$, $\lvert z \rvert^2$ are CR functions on $\operatorname{Im} w = \lvert z \rvert^2$?
:::
