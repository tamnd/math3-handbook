---
title: The KKT theorem
---

Now the feasible set is given by functions, as in @eq:kkt-problem, and the condition of @thm:kkt-variational is to be written in terms of their gradients. The tool is Farkas's lemma of Chapter 1. Throughout this section $f$, $g_i$ and $h_j$ are of class $C^1$ on $\mathbb{R}^n$, and $S$ is the feasible set.

## Active constraints and the linearized cone

::: definition def:kkt-active (Active constraints)
Let $x \in S$. The constraint $g_i(x) \le 0$ is an **active constraint** at $x$ if $g_i(x) = 0$, and the **active set** is $\mathcal{A}(x) = \{ i : g_i(x) = 0 \}$. The *linearized cone* at $x$ is
$$ \mathcal{F}(x) = \{ d : \langle \nabla g_i(x), d \rangle \le 0 \text{ for } i \in \mathcal{A}(x) , \ \langle \nabla h_j(x), d \rangle = 0 \text{ for all } j \} . $$
:::

::: lean def:kkt-active
:::

An inactive constraint has $g_i(x) < 0$, and by continuity it still holds near $x$, so it has no effect on the local shape of $S$. The linearized cone replaces each active constraint by its tangent half-space. It is a polyhedral cone, and unlike $T_S(x)$ it is computed from the gradients only. At the corner $(2, 1)$ of the opening problem both constraints are active, and $\mathcal{F}(2, 1) = \{ d : 4d_1 + 2d_2 \le 0 , \ d_2 \le 0 \}$, the cone of @fig:kkt-tangent-cone.

::: proposition prop:kkt-tangent-linearized (Tangent directions are linearized directions) {lean="none: the equality under LICQ needs the implicit function theorem in a form that Mathlib does not give directly"}
Let $x \in S$. Then $T_S(x) \subseteq \mathcal{F}(x)$. If the gradients $\nabla g_i(x)$ for $i \in \mathcal{A}(x)$ and $\nabla h_j(x)$ for all $j$ are linearly independent, then $T_S(x) = \mathcal{F}(x)$.
:::

::: proof
Let $d \in T_S(x)$, with $x_k = x + t_k d_k \in S$ and $d_k \to d$. For $i \in \mathcal{A}(x)$,
$$ 0 \ge g_i(x_k) = g_i(x) + t_k \langle \nabla g_i(x), d_k \rangle + o(t_k) = t_k \langle \nabla g_i(x), d_k \rangle + o(t_k) . $$
Divide by $t_k$ and let $k \to \infty$ to get $\langle \nabla g_i(x), d \rangle \le 0$. The same argument with $h_j(x_k) = 0$ gives $\langle \nabla h_j(x), d \rangle = 0$. So $d \in \mathcal{F}(x)$. The second claim is @exr:kkt-licq-proof. Given $d \in \mathcal{F}(x)$, it builds curves in $S$ with the velocities $d + \varepsilon u$ by @lem:lag-tangent-curves, and it lets $\varepsilon \to 0$.
:::

The inclusion can be strict. Take the constraints $-y \le 0$ and $y - x^3 \le 0$, so that $S$ is the region $0 \le y \le x^3$ of @fig:kkt-cusp, and the point $(0, 0)$. Both constraints are active, with the gradients $(0, -1)$ and $(0, 1)$. So $\mathcal{F}(0, 0)$ is the whole $x$-axis. But $S$ lies in the half-plane $x \ge 0$, and $T_S(0, 0)$ is only the ray $\{ (s, 0) : s \ge 0 \}$. The linearization has lost the cusp.

::: figure fig:kkt-cusp {fig=c4-kkt-cusp width=0.7}
The feasible set $0 \le y \le x^3$, tinted, with its cusp at the origin. The gradients $(0, -1)$ and $(0, 1)$ of the two active constraints point down and up, so all their combinations lie on the $y$-axis. The vector $-\nabla f = (-1, 0)$ of the objective $f(x, y) = x$ points to the left, outside their span.
:::

## Constraint qualifications

A **constraint qualification** is a condition on the constraints at a point that makes the linearization faithful enough for the multipliers to exist. It does not involve $f$. The two most used ones follow.

::: definition def:kkt-licq (LICQ)
The **linear independence constraint qualification**, or **LICQ**, holds at $x \in S$ if the gradients $\nabla g_i(x)$ for $i \in \mathcal{A}(x)$ and $\nabla h_j(x)$ for $j = 1, \dots, p$ are linearly independent.
:::

::: lean def:kkt-licq
:::

::: definition def:kkt-mfcq (MFCQ)
The **Mangasarian-Fromovitz constraint qualification**, or **MFCQ**, holds at $x \in S$ if the gradients $\nabla h_j(x)$ are linearly independent and there is a $d$ with
$$ \langle \nabla g_i(x), d \rangle < 0 \text{ for } i \in \mathcal{A}(x) , \qquad \langle \nabla h_j(x), d \rangle = 0 \text{ for all } j . $$
:::

::: lean def:kkt-mfcq
:::

The direction $d$ of MFCQ points strictly into each active inequality and along the equations. For inequalities only, MFCQ asks that the active gradients have no combination $\sum \lambda_i \nabla g_i(x) = 0$ with $\lambda \ge 0$ and $\lambda \ne 0$, by Gordan's theorem (@cor:cvxs-gordan). At the cusp, $(0, -1) + (0, 1) = 0$, so both conditions fail. At the corner $(2, 1)$ of the opening problem the gradients $(4, 2)$ and $(0, 1)$ are independent, so LICQ holds.

## The theorem

::: theorem thm:kkt-licq (Theorem of Karush, Kuhn and Tucker) {lean="none: Mathlib has Lagrange multipliers only for equality constraints, with no sign result for inequality constraints"}
Let $x^*$ be a local minimizer of @eq:kkt-problem at which LICQ holds. Then there are unique $\lambda \in \mathbb{R}^m$ and $\nu \in \mathbb{R}^p$ with
$$ \begin{aligned} & \nabla f(x^*) + \textstyle\sum_{i=1}^m \lambda_i \nabla g_i(x^*) + \sum_{j=1}^p \nu_j \nabla h_j(x^*) = 0 , \\ & g_i(x^*) \le 0 , \quad h_j(x^*) = 0 , \quad \lambda_i \ge 0 , \quad \lambda_i \, g_i(x^*) = 0 \quad \text{for all } i, j . \end{aligned} $$ {#eq:kkt-conditions}
:::

::: proof
The proof has four steps.

1. *No tangent direction goes downhill.* By part 1 of @thm:kkt-variational, $\langle \nabla f(x^*), d \rangle \ge 0$ for all $d \in T_S(x^*)$.
2. *The tangent directions are the linearized ones.* By LICQ and @prop:kkt-tangent-linearized, $T_S(x^*) = \mathcal{F}(x^*)$. So no $d$ satisfies $\langle \nabla g_i(x^*), d \rangle \le 0$ for $i \in \mathcal{A}(x^*)$, $\langle \nabla h_j(x^*), d \rangle = 0$ for all $j$, and $\langle \nabla f(x^*), d \rangle < 0$.
3. *Farkas's lemma.* Let $A$ be the matrix with the columns $-\nabla g_i(x^*)$ for $i \in \mathcal{A}(x^*)$, $-\nabla h_j(x^*)$ and $\nabla h_j(x^*)$ for all $j$, and let $b = \nabla f(x^*)$. The system $A^{\mathsf T} d \ge 0$, $b^{\mathsf T} d < 0$ is the system of step 2, which has no solution. By @thm:cvxs-farkas the other system has one: there are numbers $\lambda_i \ge 0$ for $i \in \mathcal{A}(x^*)$ and $\alpha_j, \beta_j \ge 0$ with
$$ \nabla f(x^*) = - \textstyle\sum_{i \in \mathcal{A}(x^*)} \lambda_i \nabla g_i(x^*) - \sum_j (\alpha_j - \beta_j) \nabla h_j(x^*) . $$
4. *The inactive constraints.* Put $\nu_j = \alpha_j - \beta_j$ and $\lambda_i = 0$ for $i \notin \mathcal{A}(x^*)$. Then the first line of @eq:kkt-conditions holds. Feasibility holds since $x^* \in S$, and $\lambda_i g_i(x^*) = 0$ since $g_i(x^*) = 0$ or $\lambda_i = 0$. If two choices of $(\lambda, \nu)$ work, their difference gives a combination of the gradients of LICQ that is zero, so it is zero.
:::

::: definition def:kkt-point (KKT point)
The conditions @eq:kkt-conditions are the [[karush-kuhn-tucker-conditions|KKT conditions]], and a point $x^*$ for which some $(\lambda, \nu)$ satisfies them is a **KKT point**. The numbers $\lambda_i$ and $\nu_j$ are its multipliers. The last condition, $\lambda_i g_i(x^*) = 0$, is **complementary slackness**: for each $i$ either the constraint is active or its multiplier is zero.
:::

::: lean def:kkt-point
:::

With the Lagrange function
$$ \mathcal{L}(x, \lambda, \nu) = f(x) + \sum_{i=1}^m \lambda_i g_i(x) + \sum_{j=1}^p \nu_j h_j(x) , $$ {#eq:kkt-lagrange-function}
the first line of @eq:kkt-conditions says $\nabla_x \mathcal{L}(x^*, \lambda, \nu) = 0$. For equality constraints only, this is the theorem of Lagrange of N2 (@thm:lagrange-several-constraints), with the sign of the multipliers changed. The new parts are the sign $\lambda_i \ge 0$ and complementary slackness. The theorem keeps the promise of N2, Section 9.5 (@rem:lag-kkt), and it needs only LICQ at $x^*$.

The sign has a picture. With inequalities only, the condition says $-\nabla f(x^*) = \sum_{i \in \mathcal{A}} \lambda_i \nabla g_i(x^*)$ with $\lambda_i \ge 0$. So $-\nabla f(x^*)$ lies in the cone spanned by the outer normals of the active constraints, as in @fig:kkt-gradient-cone. This cone is the normal cone of the linearized set. If $-\nabla f(x^*)$ were outside it, Farkas's lemma would give a direction in $\mathcal{F}(x^*)$ that goes downhill. Under a constraint qualification, such a direction is tangent to $S$.

::: figure fig:kkt-gradient-cone {fig=c4-kkt-gradient-cone width=0.7}
The corner $(2, 1)$ of the opening region. The gradients $(4, 2)$ and $(0, 1)$ of the two active constraints span the tinted cone, and $-\nabla f = (1, 2)$ lies inside it, as $\frac14 (4, 2) + \frac32 (0, 1)$.
:::

The multipliers also measure prices. Relax the constraint $g_i(x) \le 0$ to $g_i(x) \le \varepsilon$. If the minimizer moves differentiably with $\varepsilon$ and the active set does not change, the argument of @prop:lag-multiplier-rate of N2 shows that the optimal value changes at the rate $-\lambda_i$. In the opening problem $\lambda = (\frac14, \frac32)$. Relaxing the cut to $y \le 1 + \varepsilon$ is worth six times as much as relaxing the disc to $x^2 + y^2 \le 5 + \varepsilon$, and @exr:kkt-price checks the first rate exactly. An inactive constraint has the price $0$, which is complementary slackness again.

## Without a qualification

At the cusp, minimize $f(x, y) = x$. The minimizer is $(0, 0)$, and @eq:kkt-conditions would need $(1, 0) + \lambda_1 (0, -1) + \lambda_2 (0, 1) = 0$, which is impossible. Something remains true, with a multiplier for $f$ that may vanish.

::: theorem thm:kkt-fritz-john (Fritz John conditions) {lean="none: Mathlib has Lagrange multipliers only for equality constraints, with no sign result for inequality constraints"}
Let $x^*$ be a local minimizer of @eq:kkt-problem. Then there are $\lambda_0 \ge 0$, $\lambda \in \mathbb{R}^m$ and $\nu \in \mathbb{R}^p$, not all zero, with $\lambda \ge 0$, $\lambda_i g_i(x^*) = 0$ for all $i$, and
$$ \lambda_0 \nabla f(x^*) + \textstyle\sum_{i=1}^m \lambda_i \nabla g_i(x^*) + \sum_{j=1}^p \nu_j \nabla h_j(x^*) = 0 . $$
:::

::: proof
If the $\nabla h_j(x^*)$ are linearly dependent, a nonzero $\nu$ with $\sum_j \nu_j \nabla h_j(x^*) = 0$ and $\lambda_0 = 0$, $\lambda = 0$ work. Suppose that they are independent. First, no $d$ satisfies
$$ \langle \nabla f(x^*), d \rangle < 0 , \qquad \langle \nabla g_i(x^*), d \rangle < 0 \text{ for } i \in \mathcal{A}(x^*) , \qquad \langle \nabla h_j(x^*), d \rangle = 0 \text{ for all } j . $$
Indeed, for such a $d \ne 0$ we have $p < n$, and @lem:lag-tangent-curves gives a $C^1$ curve $\gamma$ in $\{ h = 0 \}$ with $\gamma(0) = x^*$ and $\gamma'(0) = d$. For $p = 0$, take $\gamma(t) = x^* + t d$. For small $t > 0$ the active $g_i(\gamma(t)) = t \langle \nabla g_i(x^*), d \rangle + o(t)$ are negative, the inactive ones stay negative, and $f(\gamma(t)) < f(x^*)$. This contradicts the minimality of $x^*$.

Let $V = \{ d : \langle \nabla h_j(x^*), d \rangle = 0 \text{ for all } j \}$, and let $P$ be the orthogonal projection onto $V$. It is symmetric, so $\langle a, P d \rangle = \langle P a, d \rangle$, and $P d \in V$ for every $d$. So no $d \in \mathbb{R}^n$ has $\langle P a, d \rangle < 0$ for all the vectors $a = \nabla f(x^*)$ and $a = \nabla g_i(x^*)$ with $i \in \mathcal{A}(x^*)$. By Gordan's theorem (@cor:cvxs-gordan) there are $\lambda_0 \ge 0$ and $\lambda_i \ge 0$ for $i \in \mathcal{A}(x^*)$, not all zero, with $P w = 0$ for $w = \lambda_0 \nabla f(x^*) + \sum_{i \in \mathcal{A}} \lambda_i \nabla g_i(x^*)$. Then $w$ is orthogonal to $V$, so it is a combination $-\sum_j \nu_j \nabla h_j(x^*)$. Put $\lambda_i = 0$ for the inactive $i$.
:::

The conditions of @thm:kkt-fritz-john are the **Fritz John conditions**. If $\lambda_0 > 0$, divide by it to get the KKT conditions. If $\lambda_0 = 0$, the conditions say nothing about $f$. At the cusp, $\lambda_0 = 0$ and $\lambda_1 = \lambda_2 = 1$ is the only choice up to a factor. A qualification is exactly what rules out $\lambda_0 = 0$.

::: proposition prop:kkt-mfcq (MFCQ gives multipliers) {lean="none: the main part needs the KKT theorem under a constraint qualification, which Mathlib does not have"}
1. LICQ at $x \in S$ implies MFCQ at $x$.
2. If MFCQ holds at a local minimizer $x^*$, then $x^*$ is a KKT point.
:::

::: proof
1. By LICQ the matrix with the rows $\nabla g_i(x)$ for $i \in \mathcal{A}(x)$ and $\nabla h_j(x)$ has full row rank. So the system that asks for $\langle \nabla g_i(x), d \rangle = -1$ and $\langle \nabla h_j(x), d \rangle = 0$ has a solution $d$, and this $d$ works for MFCQ.
2. Take the multipliers of @thm:kkt-fritz-john, and suppose that $\lambda_0 = 0$. Take the inner product of the equation with the $d$ of MFCQ. The terms of $\nu$ vanish, and the inactive $\lambda_i$ are zero, so $\sum_{i \in \mathcal{A}} \lambda_i \langle \nabla g_i(x^*), d \rangle = 0$. Each term is $\le 0$, so each $\lambda_i = 0$. Then $\sum_j \nu_j \nabla h_j(x^*) = 0$, and $\nu = 0$ by independence. All multipliers are zero, a contradiction. So $\lambda_0 > 0$.
:::

Under MFCQ the multipliers need not be unique. For the constraints $-x \le 0$, $-y \le 0$ and $-x - y \le 0$ at the origin, the three gradients are dependent, so LICQ fails, but $d = (1, 1)$ works for MFCQ (@exr:kkt-mfcq-not-licq).

::: check chk:kkt-theorem
Solve "minimize $x^2 + y^2$ subject to $x + y \ge 2$" by the KKT conditions. First write the constraint as $g(x, y) \le 0$. Then try the case $\lambda = 0$ and the case of an active constraint.
:::
