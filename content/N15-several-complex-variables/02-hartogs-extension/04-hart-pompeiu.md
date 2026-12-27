---
title: The $\bar\partial$-equation in the plane
---

Now we change the tool. Let $\frac{\partial u}{\partial \bar z} = f$ be the $\bar\partial$-equation in the plane, where $f$ is a given function and not 0. For $n = 1$ there is no condition on $f$. The solution comes from a version of Cauchy's formula for functions that need not be holomorphic.

## The formula of Cauchy and Pompeiu

::: theorem thm:hart-pompeiu (Cauchy-Pompeiu formula) {lean="none: Mathlib has only versions for rectangles and discs, such as Complex.integral_boundary_rect_of_hasFDerivAt_real_off_countable"}
Let $D \subset \mathbb{C}$ be a bounded region whose boundary consists of finitely many piecewise $C^1$ simple closed curves that do not meet, oriented as in @thm:green-general. Let $f$ be of class $C^1$ on an open set that contains $\overline D$. Then the **Cauchy-Pompeiu formula** holds: for each $z \in D$
$$ f(z) = \frac{1}{2\pi i} \int_{\partial D} \frac{f(\zeta)}{\zeta - z} \, d\zeta - \frac1\pi \int_D \frac{\partial f}{\partial \bar\zeta}(\zeta) \, \frac{1}{\zeta - z} \, d\lambda(\zeta) . $$ {#eq:hart-pompeiu}
:::

::: proof
The function $\frac{1}{\lvert \zeta - z \rvert}$ is integrable on bounded sets by @prop:cvar-power-integrable, since the plane has dimension $2 > 1$. The function $\partial f / \partial \bar\zeta$ is bounded on $\overline D$, so the integral over $D$ exists.

Let $\varepsilon > 0$ be so small that $\overline D(z, \varepsilon) \subset D$, and let $D_\varepsilon = D \setminus \overline D(z, \varepsilon)$. On an open set that contains $\overline{D_\varepsilon}$ the function $\zeta \mapsto f(\zeta) / (\zeta - z)$ is of class $C^1$. Since $\frac{1}{\zeta - z}$ is holomorphic there, its $\bar\partial$-derivative is $\frac{\partial f}{\partial \bar\zeta} \frac{1}{\zeta - z}$. The new boundary curve runs clockwise, so @prop:cint-green gives
$$ \int_{\partial D} \frac{f(\zeta)}{\zeta - z} \, d\zeta - \int_{\lvert \zeta - z \rvert = \varepsilon} \frac{f(\zeta)}{\zeta - z} \, d\zeta = 2i \int_{D_\varepsilon} \frac{\partial f}{\partial \bar\zeta}(\zeta) \, \frac{1}{\zeta - z} \, d\lambda(\zeta) . $$
Let $\varepsilon \to 0$. The integral over the small circle is $i \int_0^{2\pi} f(z + \varepsilon e^{i\theta}) \, d\theta$. It tends to $2\pi i f(z)$, because $f$ is continuous at $z$. The right side tends to the integral over $D$ by @thm:mct-dominated. Divide by $2\pi i$ and solve for $f(z)$.
:::

We use the formula only for discs. In the proof Green's theorem is then needed only for a disc without a smaller disc.

If $f$ is holomorphic, the second integral is 0 and Cauchy's formula is left. If $f$ has compact support, take a disc $D$ that contains the support and the point $z$. Then the first integral is 0, and
$$ f(z) = \frac1\pi \int_{\mathbb{C}} \frac{\partial f}{\partial \bar\zeta}(\zeta) \, \frac{1}{z - \zeta} \, d\lambda(\zeta) \qquad \text{for } z \in \mathbb{C} , \ f \in C^1_c(\mathbb{C}) . $$ {#eq:hart-pompeiu-compact}
So $f$ can be recovered from its $\bar\partial$-derivative. The same integral with a given function in place of $\partial f / \partial \bar\zeta$ solves the equation.

## The transform

Let $f$ be a bounded measurable function on $\mathbb{C}$ with compact support. Its **Cauchy transform** is the function
$$ u(z) = \frac1\pi \int_{\mathbb{C}} \frac{f(\zeta)}{z - \zeta} \, d\lambda(\zeta) , \qquad z \in \mathbb{C} . $$ {#eq:hart-transform}

::: example ex:hart-disc (The transform of a disc)
Let $f = 1$ on the unit disc and $f = 0$ outside. Take @eq:hart-pompeiu for the function $\bar\zeta$ and $D = \Delta$. On the unit circle $\bar\zeta = \frac1\zeta$, so for $z \in \Delta$
$$ \bar z = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = 1} \frac{d\zeta}{\zeta (\zeta - z)} + u(z) . $$
The integral does not change on circles $\lvert \zeta \rvert = \rho \ge 1$, and it tends to 0 for $\rho \to \infty$. So it is 0, and $u(z) = \bar z$ on $\Delta$.

For $\lvert z \rvert > 1$ the function $\zeta \mapsto \frac{1}{z - \zeta}$ is holomorphic near the closed disc. The mean over each circle with center 0 is its value $\frac1z$ at 0, by @prop:cif-mean-value. So $u(z) = \frac1\pi \cdot \pi \cdot \frac1z = \frac1z$.

On the unit circle we use that $u$ is continuous on $\mathbb{C}$. Let $z_k \to z$ and $\lvert z_k \rvert \le S$ for all $k$. The substitution $\zeta \to z_k - \zeta$ in @eq:hart-transform gives
$$ u(z_k) = \frac1\pi \int_{\mathbb{C}} \frac{f(z_k - \zeta)}{\zeta} \, d\lambda(\zeta) . $$
The integrand has at most the size $\frac{1}{\lvert \zeta \rvert}$, and it is 0 for $\lvert \zeta \rvert > S + 1$. For $k \to \infty$ the values $f(z_k - \zeta)$ tend to $f(z - \zeta)$, except perhaps on the circle $\lvert z - \zeta \rvert = 1$, which has measure 0. So $u(z_k) \to u(z)$ by @thm:mct-dominated. Both formulas agree on the unit circle, and there they give $u$. @fig:hart-transform shows $\lvert u \rvert$.
:::

::: figure fig:hart-transform {fig=n15-hart-transform width=0.65}
The absolute value of the transform of the unit disc, as a function of $\lvert z \rvert$. It grows like $\lvert z \rvert$ up to the edge of the disc and falls like $\frac{1}{\lvert z \rvert}$ after that. The function $f$ is 0 for $\lvert z \rvert > 1$, but $u$ is not.
:::

We need the transform also for functions that depend on parameters. The parameters $t$ are real numbers here. A complex parameter counts as two of them.

::: proposition prop:hart-transform (Properties of the transform) {lean="none: not in Mathlib"}
Let $1 \le k \le \infty$, let $T \subseteq \mathbb{R}^m$ be open, and let $f(\zeta, t)$ be of class $C^k$ on $\mathbb{C} \times T$. Suppose that there is a number $R$ with $f(\zeta, t) = 0$ for $\lvert \zeta \rvert > R$ and all $t \in T$. Put
$$ u(z, t) = \frac1\pi \int_{\mathbb{C}} \frac{f(\zeta, t)}{z - \zeta} \, d\lambda(\zeta) . $$

1. $u$ is of class $C^k$ on $\mathbb{C} \times T$, and $\frac{\partial u}{\partial \bar z} = f$.
2. For each coordinate $t_j$ the function $\frac{\partial u}{\partial t_j}$ is the transform of $\frac{\partial f}{\partial t_j}$. If $s = t_i + i t_j$ is a complex parameter and $\frac{\partial f}{\partial \bar s} = 0$, then $\frac{\partial u}{\partial \bar s} = 0$.
3. For $\lvert z \rvert > R$ we have
$$ u(z, t) = \frac1\pi \sum_{j=0}^\infty \frac{m_j(t)}{z^{j+1}} , \qquad m_j(t) = \int_{\mathbb{C}} \zeta^j f(\zeta, t) \, d\lambda(\zeta) . $$ {#eq:hart-moments}

For $m = 0$ there is no parameter, and this is the transform @eq:hart-transform.
:::

::: proof
*Part 1 and part 2.* The substitution $\zeta \to z - \zeta$ gives
$$ u(z, t) = \frac1\pi \int_{\mathbb{C}} \frac{f(z - \zeta, t)}{\zeta} \, d\lambda(\zeta) . $$ {#eq:hart-shifted}
Let $\lvert z \rvert < S$, and let $t$ stay in a compact box $Q \subset T$. The integrand is 0 for $\lvert \zeta \rvert > R + S$. For $\lvert \zeta \rvert \le R + S$ the integrand and its first derivatives in the real coordinates of $z$ and $t$ are bounded by $\frac{C}{\lvert \zeta \rvert}$ with one constant $C$. This bound is integrable. By @thm:mct-parameter-derivative, one real coordinate after the other, $u$ has these partial derivatives, and we may differentiate under the integral. They are continuous by @thm:mct-parameter-continuity. So $u$ is of class $C^1$. The derivatives are integrals @eq:hart-shifted with a first derivative of $f$ in place of $f$. If $k > 1$, repeat the argument with them. This gives class $C^k$ and the first claim of part 2. The second claim follows by adding.

For the equation substitute back:
$$ \frac{\partial u}{\partial \bar z}(z, t) = \frac1\pi \int_{\mathbb{C}} \frac{\partial f}{\partial \bar\zeta}(\zeta, t) \, \frac{1}{z - \zeta} \, d\lambda(\zeta) = f(z, t) $$
by @eq:hart-pompeiu-compact.

*Part 3.* For $\lvert \zeta \rvert \le R < \lvert z \rvert$ we have $\frac{1}{z - \zeta} = \sum_{j \ge 0} \zeta^j z^{-j-1}$, uniformly in $\zeta$. Integrate term by term.
:::

The derivative must go to $f$ and not to the kernel: the derivative of $\frac{1}{z - \zeta}$ has the size $\lvert z - \zeta \rvert^{-2}$, and this is not integrable in the plane.

The numbers $m_j$ are the *moments* of $f$. The first term of @eq:hart-moments says that $u(z)$ is close to $\frac{1}{\pi z} \int f \, d\lambda$ for large $\lvert z \rvert$. In @ex:hart-disc this term is all of $u$ for $\lvert z \rvert > 1$.

::: corollary cor:hart-moments (Solutions with compact support) {lean="none: not in Mathlib"}
Let $f \in C^1_c(\mathbb{C})$. The equation $\frac{\partial v}{\partial \bar z} = f$ has a solution $v \in C^1_c(\mathbb{C})$ exactly if all moments $\int \zeta^j f \, d\lambda$ with $j \ge 0$ are 0. Then $v$ is the transform $u$ of $f$, and $v = 0$ on the unbounded component of $\mathbb{C} \setminus \operatorname{supp} f$.
:::

::: proof
Let $v$ be a solution with compact support. By @eq:hart-pompeiu-compact it is the transform of $f$. By @eq:hart-moments $\sum_j m_j z^{-j-1} = 0$ for large $\lvert z \rvert$. A Laurent series is unique (@prop:laur-uniqueness), so all $m_j$ are 0.

Conversely, let all $m_j$ be 0. Then $u(z) = 0$ for large $\lvert z \rvert$, so $u$ is a solution with compact support. The function $u$ is holomorphic outside $\operatorname{supp} f$. By @thm:cif-identity it is 0 on the unbounded component of the complement.
:::

So a smooth function $f \ge 0$ with compact support, not 0 everywhere, has no solution with compact support: its moment $m_0$ is positive. There are infinitely many conditions, one for each $j$.

::: check chk:hart-pompeiu
1. Write down @eq:hart-pompeiu for $f(\zeta) = \lvert \zeta \rvert^2$, $D = \Delta$ and $z = 0$, and check it.
2. Let $u$ be the transform of $f \in C^1_c(\mathbb{C})$. Which functions $v \in C^1(\mathbb{C})$ solve $\frac{\partial v}{\partial \bar z} = f$?
3. Let $\varphi \in C^\infty_c(\mathbb{C})$ and $f = \frac{\partial \varphi}{\partial \bar\zeta}$. Why are all moments of $f$ equal to 0?
:::
