---
title: Approximation and compactness
---

A sequence with bounded perimeters should have a limit. Smooth functions have this property by the theorem of Rellich and Kondrachov. To use it we replace a BV function by smooth ones that have nearly the same variation.

::: theorem thm:fper-approximation (Approximation by smooth functions)
Let $u \in L^1_{\mathrm{loc}}(U)$ with $|Du|(U) < \infty$. There are functions $u_h \in C^\infty(U)$ with
$$ \int_U |u_h - u| \, dx \to 0 \qquad \text{and} \qquad \int_U |\nabla u_h| \, dx \to |Du|(U) . $$ {#eq:fper-strict}
If $u \in BV(U)$, then $u_h \in W^{1,1}(U)$.
:::

The function $u$ need not be integrable near the boundary of $U$. So we mollify with a radius that gets smaller there. The cut-off functions have large gradients, and the proof shows that these terms cancel.

::: proof
Let $\varepsilon > 0$. Choose open sets $U_1 \Subset U_2 \Subset \dots$ with the union $U$ and $|Du|(U \setminus \overline{U_1}) < \varepsilon$. Let $V_1 = U_2$ and $V_j = U_{j+1} \setminus \overline{U_{j-1}}$ for $j \ge 2$. These sets cover $U$, and each point lies in at most two of them. Let $\zeta_j \in C_c^\infty(V_j)$, $\zeta_j \ge 0$, be a partition of unity with $\sum_j \zeta_j = 1$ on $U$.

Let $\rho_\delta$ be an even mollifier. Choose $\delta_j > 0$ so small that $\rho_{\delta_j} * (u \zeta_j)$ has its support in $V_j$ and
$$ \int_U |\rho_{\delta_j} * (u \zeta_j) - u \zeta_j| \, dx < 2^{-j} \varepsilon , \qquad \int_U |\rho_{\delta_j} * (u \nabla \zeta_j) - u \nabla \zeta_j| \, dx < 2^{-j} \varepsilon . $$ {#eq:fper-small-errors}
Let $v = \sum_j \rho_{\delta_j} * (u \zeta_j)$. Near each point the sum has finitely many terms, so $v \in C^\infty(U)$, and $\int_U |v - u| < \varepsilon$.

*The variation.* Let $X \in C_c^\infty(U; \mathbb{R}^n)$ with $|X| \le 1$, and let $X_j = \rho_{\delta_j} * X$ on a neighborhood of the support of $\zeta_j$. The mollifier is even. So
$$ \begin{aligned} \int_U v \operatorname{div} X \, dx &= \sum_j \int_U u \, \zeta_j \operatorname{div} X_j \, dx \\ &= \sum_j \int_U u \operatorname{div} (\zeta_j X_j) \, dx - \sum_j \int_U X \cdot \big( \rho_{\delta_j} * (u \nabla \zeta_j) \big) \, dx . \end{aligned} $$ {#eq:fper-split-variation}
Only finitely many terms are not $0$, because the support of $X$ is compact. We have $\sum_j \nabla \zeta_j = 0$. So the last sum does not change if we subtract $u \nabla \zeta_j$ in each term, and by @eq:fper-small-errors it is at most $\varepsilon$. In the first sum $|\zeta_1 X_1| \le 1$, and the term with $j = 1$ is at most $|Du|(U)$. The other terms are at most $\sum_{j \ge 2} |Du|(V_j) \le 2 |Du|(U \setminus \overline{U_1}) < 2\varepsilon$. Together $\int_U |\nabla v| \le |Du|(U) + 3\varepsilon$.

For $\varepsilon = \frac1h$ this gives $u_h$ with $\limsup_h \int_U |\nabla u_h| \le |Du|(U)$. The lower limit is at least $|Du|(U)$ by @prop:fper-semicontinuous.
:::

We call the convergence in @eq:fper-strict *strict*. It is weaker than the convergence in a norm. For the function $c$ of Cantor and smooth functions $u_h$ the measure $Dc - Du_h$ has a part on a null set that $Du_h$ cannot cancel. So $|D(c - u_h)|(0, 1) \ge |Dc|(0, 1) = 1$ for every $h$. The smooth functions with $\int |\nabla u| < \infty$ are not dense for the norm $\int_U |u| + |Du|(U)$. A half-space shows the same.

::: theorem thm:fper-compactness (Compactness)

1. Let $u_h \in BV_{\mathrm{loc}}(U)$ with
$$ \sup_h \Big( \int_V |u_h| \, dx + |Du_h|(V) \Big) < \infty \qquad \text{for each } V \Subset U . $$ {#eq:fper-bounded}
Then there are a subsequence and a $u \in BV_{\mathrm{loc}}(U)$ with $u_h \to u$ in $L^1_{\mathrm{loc}}(U)$ and $Du_h \to Du$ weak-star along it.
2. Let $E_h$ have $\sup_h P(E_h; V) < \infty$ for each $V \Subset U$. Then a subsequence converges in $L^1_{\mathrm{loc}}(U)$ to a set $E$ of locally finite perimeter in $U$.
3. Let all $E_h$ lie in one ball $B(0, R)$ and $\sup_h P(E_h) < \infty$. Then there are a subsequence and a set $E \subset B(0, R)$ with $|E_h \Delta E| \to 0$ and $P(E) \le \liminf_h P(E_h)$ along it.
:::

::: proof
*Part 1.* Let $B \Subset U$ be a ball. By @thm:fper-approximation there are $v_h \in C^\infty(B) \cap W^{1,1}(B)$ with $\int_B |v_h - u_h| < \frac1h$ and $\int_B |\nabla v_h| \le |Du_h|(B) + 1$. So $(v_h)$ is bounded in $W^{1,1}(B)$. A ball is a Lipschitz domain, and the embedding of $W^{1,1}(B)$ into $L^1(B)$ is compact by @thm:esm-rellich-kondrachov. Hence a subsequence of $(v_h)$ converges in $L^1(B)$, and so does the same subsequence of $(u_h)$. Countably many balls $B \Subset U$ cover $U$, and each compact set lies in the union of finitely many of them. A diagonal sequence converges in $L^1_{\mathrm{loc}}(U)$ to a function $u$. By @prop:fper-semicontinuous $u \in BV_{\mathrm{loc}}(U)$ and $Du_h \to Du$ weak-star.

*Part 2.* The functions $1_{E_h}$ satisfy @eq:fper-bounded. A further subsequence converges almost everywhere, so the limit has only the values $0$ and $1$ almost everywhere. It is $1_E$ for a set $E$.

*Part 3.* Use part 2 with $U = \mathbb{R}^n$. Here $E_h \Delta E \subset B(0, R)$ up to a null set, so $|E_h \Delta E| \to 0$. The last inequality is @prop:fper-semicontinuous.
:::

::: example ex:fper-escape (Three ways to lose compactness)
*Mass can go to infinity.* The balls $E_h = B(h e_1, 1)$ all have the same perimeter. They tend to $\emptyset$ in $L^1_{\mathrm{loc}}(\mathbb{R}^n)$, but $|E_h \Delta \emptyset| = \omega_n$. So part 3 needs one ball that contains all sets.

*Perimeter can go to the boundary.* Let $U$ be the unit disc in the plane. For large $h$ let $E_h$ consist of $h^3$ disjoint discs of radius $\frac{1}{4h^2}$ in $U$, each at a distance less than $\frac1h$ from $\partial U$. There is room for them, because the ring of width $\frac1h$ has an area of about $\frac{2\pi}{h}$. For $V \Subset U$ we have $P(E_h; V) = 0$ for large $h$, and $E_h \to \emptyset$. But $P(E_h; U) = \frac{\pi h}{2} \to \infty$. A bound for each $V \Subset U$ is weaker than a bound for $U$.

*Sets can oscillate.* The sets $E_h = \{ x \in (0, 1) : \sin(2\pi h x) > 0 \}$ have the perimeter $2h - 1$ in $(0, 1)$. No subsequence converges, since $\int_a^b 1_{E_h} \to \frac{b - a}{2}$ for all $a < b$, and a limit would have the values $\frac12$. The bound on the perimeter excludes this.
:::

::: check chk:fper-compactness
1. Which inequality in the proof of @thm:fper-approximation needs that each point lies in at most two of the sets $V_j$?
2. Let $u_h$ approximate $1_E$ as in @eq:fper-strict, for a half-space $E$ and $U = B(0, 1)$. What is the limit of $\int_U |\nabla u_h|$?
3. Why does part 2 of @thm:fper-compactness need no bound for $\int_V |u_h|$?
:::
