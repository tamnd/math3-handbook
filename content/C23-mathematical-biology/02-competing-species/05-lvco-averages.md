---
title: Averages and inner equilibria
---

In the Lotka-Volterra cycles of @thm:phpl-lotka-volterra the averages over one period are the coordinates of the equilibrium. Does this hold for $n$ species, and for solutions that are not periodic? And what happens when there is no equilibrium with all species present? This section answers both questions for one general form of the equations.

## The general system

::: definition def:lvco-general (Lotka-Volterra system of $n$ species) {lean="none: a definition of a model, with no statement to check"}
Let $\mathbf{r} \in \mathbb{R}^n$ and let $A = (a_{ij})$ be a real $n \times n$ matrix. The Lotka-Volterra system with the growth rates $\mathbf{r}$ and the interaction matrix $A$ is
$$ x_i' = x_i \Big( r_i + \sum_{j=1}^{n} a_{ij} x_j \Big) = x_i \big( \mathbf{r} + A \mathbf{x} \big)_i , \qquad i = 1, \dots, n . $$ {#eq:lvco-general}
An **inner equilibrium** is a point $\mathbf{x}^*$ with $x_i^* > 0$ for all $i$ and $\mathbf{r} + A \mathbf{x}^* = \mathbf{0}$. We write $\mathbf{x} > \mathbf{0}$ when $x_i > 0$ for all $i$, and $\mathbb{R}^n_{>0} = \{ \mathbf{x} : \mathbf{x} > \mathbf{0} \}$ for the open orthant.
:::

The [[lotka-volterra-system|Lotka-Volterra system]] of N4 is the case $n = 2$ with $\mathbf{r} = (a, -c)$ and $A = \begin{pmatrix} 0 & -b \\ d & 0 \end{pmatrix}$. Two competitors @eq:lvco-competition are the case $\mathbf{r} = (1, \rho)$ and $A = \begin{pmatrix} -1 & -a \\ -\rho b & -\rho \end{pmatrix}$. The right side is a polynomial, so the field has a flow. Each face $\{ x_i = 0 \}$ is invariant, so a solution that starts in $\mathbb{R}^n_{>0}$ stays in $\mathbb{R}^n_{>0}$: as in Step 2 of the proof of @thm:lvco-exclusion, $x_i(t) = x_i(0) \exp \big( \int_0^t (\mathbf{r} + A \mathbf{x})_i \big)$.

## Time averages

For a solution $\mathbf{x}$ that exists on $[0, T]$, write $\mathbf{z}(T) = \frac1T \int_0^T \mathbf{x}(t) \, dt$ for its vector of time averages.

::: proposition prop:lvco-averages (Time averages) {lean="none: Mathlib has integrals and the logarithm, but no statement about these systems"}
Let $\mathbf{x}$ be a solution of @eq:lvco-general that exists for all $t \ge 0$, and let there be numbers $0 < \delta \le M$ with $\delta \le x_i(t) \le M$ for all $i$ and all $t \ge 0$.

1. Every limit point of $\mathbf{z}(T)$ as $T \to \infty$ is an inner equilibrium, with all coordinates in $[\delta, M]$.
2. If $A$ is invertible, then $\mathbf{z}(T) \to \mathbf{x}^* = -A^{-1} \mathbf{r}$, and $\mathbf{x}^*$ is an inner equilibrium.
:::

::: proof
Divide the equation for $x_i$ by $x_i$, integrate over $[0, T]$ and divide by $T$:
$$ \frac{\ln x_i(T) - \ln x_i(0)}{T} = r_i + \big( A \mathbf{z}(T) \big)_i . $$
The left side lies between $(\ln \delta - \ln M)/T$ and $(\ln M - \ln \delta)/T$, so it tends to $0$. Hence $\mathbf{r} + A \mathbf{z}(T) \to \mathbf{0}$. Each coordinate of $\mathbf{z}(T)$ is an average of numbers in $[\delta, M]$, so $\mathbf{z}(T) \in [\delta, M]^n$, a compact set. Let $\bar{\mathbf{z}}$ be a limit point, $\mathbf{z}(T_k) \to \bar{\mathbf{z}}$. Then $\bar{\mathbf{z}} \in [\delta, M]^n$ and $\mathbf{r} + A \bar{\mathbf{z}} = \mathbf{0}$, which is part 1. If $A$ is invertible, the only solution of $\mathbf{r} + A \mathbf{z} = \mathbf{0}$ is $-A^{-1} \mathbf{r}$. So the bounded function $\mathbf{z}$ has only one limit point, and it converges to it.
:::

::: example ex:lvco-cycle-averages (Averages along a cycle)
Take $x' = x(1 - y)$, $y' = y(x - 1)$, the system of @def:phpl-lotka-volterra with $a = b = c = d = 1$. Here $\mathbf{r} = (1, -1)$ and $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, so $\mathbf{x}^* = (1, 1)$. The orbit from $(2, 1)$ is a closed curve in $\mathbb{R}^n_{>0}$ by @thm:phpl-lotka-volterra, so it has bounds $\delta$ and $M$. The program finds the period $6.6085$. Over one period the averages are $1.000003$ and $1.000000$; the exact values are $1$ and $1$ by @eq:phpl-lv-averages. Over $[0, 10]$ they are $0.963655$ and $1.149097$, and over $[0, 100]$ they are $1.006526$ and $1.004266$. The proof shows why the error falls like $1/T$: $\mathbf{z}(T) - \mathbf{x}^*$ is $A^{-1}$ times the vector of the left sides, and each left side is at most $(\ln M - \ln \delta)/T$ in size.
:::

::: pitfall pit:lvco-average-lower-bound (A species that dies)
The lower bound $\delta$ is needed. Take two competitors with $a = 0.5$, $b = 1.5$ and $\rho = 1$. The matrix $A = \begin{pmatrix} -1 & -0.5 \\ -1.5 & -1 \end{pmatrix}$ has the determinant $0.25 \ne 0$, and $-A^{-1}\mathbf{r} = (2, -2)$, which is not in $\mathbb{R}^n_{>0}$. Every solution from $\mathbb{R}^n_{>0}$ is bounded and positive, and by @thm:lvco-two-competitors it tends to $(1, 0)$, so its averages tend to $(1, 0)$, not to $(2, -2)$. Only the lower bound fails, since $y(t) \to 0$.
:::

## No inner equilibrium

The proof of part 1 of @prop:lvco-averages shows more. If a solution stays between two positive bounds, then an inner equilibrium exists. So if no inner equilibrium exists, the solution cannot keep away from the faces. The next lemma and theorem make this precise.

::: lemma lem:lvco-separation (A falling sum of logarithms) {lean="none: Mathlib has the separation of convex sets, but no statement about these systems"}
Suppose that $\mathbf{r} + A \mathbf{x} \ne \mathbf{0}$ for all $\mathbf{x} \in \mathbb{R}^n_{>0}$. Then there is a $\mathbf{c} \in \mathbb{R}^n$ with
$$ \mathbf{c}^{\mathsf T} ( \mathbf{r} + A \mathbf{x} ) < 0 \qquad \text{for all } \mathbf{x} \in \mathbb{R}^n_{>0} . $$
:::

::: proof
Case 1: $\mathbf{r}$ is not in the image of $A$. Let $\mathbf{u}$ be the orthogonal projection of $\mathbf{r}$ onto the image of $A$, and put $\mathbf{c} = \mathbf{u} - \mathbf{r} \ne \mathbf{0}$. Then $\mathbf{c}$ is orthogonal to the image, so $\mathbf{c}^{\mathsf T} A = \mathbf{0}$. Also $\mathbf{c}^{\mathsf T} \mathbf{r} = \mathbf{c}^{\mathsf T} (\mathbf{u} - \mathbf{c}) = -\lvert \mathbf{c} \rvert^2$, since $\mathbf{c}^{\mathsf T} \mathbf{u} = 0$. So $\mathbf{c}^{\mathsf T}(\mathbf{r} + A\mathbf{x}) = -\lvert \mathbf{c} \rvert^2 < 0$ for all $\mathbf{x}$.

Case 2: $\mathbf{r} = -A \mathbf{b}_0$ for some $\mathbf{b}_0 \in \mathbb{R}^n$. Then the set of solutions of $\mathbf{r} + A\mathbf{x} = \mathbf{0}$ is $E = \mathbf{b}_0 + \ker A$. It is convex and not empty, $\mathbb{R}^n_{>0}$ is open, convex and not empty, and $E \cap \mathbb{R}^n_{>0}$ is empty by the hypothesis. By @thm:hahn-separation-open in the normed space $\mathbb{R}^n$, there are a linear functional $f$ and a number $\gamma$ with
$$ f(\mathbf{x}) < \gamma \le f(\mathbf{e}) \qquad \text{for all } \mathbf{x} \in \mathbb{R}^n_{>0} , \ \mathbf{e} \in E . $$
Let $\mathbf{k} \in \ker A$. Then $f(\mathbf{b}_0 + s \mathbf{k}) = f(\mathbf{b}_0) + s f(\mathbf{k}) \ge \gamma$ for all real $s$, so $f(\mathbf{k}) = 0$. Write $f(\mathbf{x}) = \mathbf{w}^{\mathsf T} \mathbf{x}$. Then $\mathbf{w}$ is orthogonal to $\ker A$, and the orthogonal complement of $\ker A$ is the image of $A^{\mathsf T}$. So $\mathbf{w} = A^{\mathsf T} \mathbf{c}$ for some $\mathbf{c}$, and $f(\mathbf{x}) = \mathbf{c}^{\mathsf T} A \mathbf{x}$. Hence, for $\mathbf{x} \in \mathbb{R}^n_{>0}$,
$$ \mathbf{c}^{\mathsf T} ( \mathbf{r} + A \mathbf{x} ) = \mathbf{c}^{\mathsf T} A \mathbf{x} - \mathbf{c}^{\mathsf T} A \mathbf{b}_0 = f(\mathbf{x}) - f(\mathbf{b}_0) \le f(\mathbf{x}) - \gamma < 0 . $$
:::

The separation takes place in the space of the $\mathbf{x}$, not in the space of the values $\mathbf{r} + A\mathbf{x}$. The set $\{ \mathbf{r} + A \mathbf{x} : \mathbf{x} \in \mathbb{R}^n_{>0} \}$ does not contain $\mathbf{0}$, but it is open only when $A$ is invertible. For a singular $A$ it lies in a proper affine subspace, and a separation there needs a separate argument.

::: theorem thm:lvco-no-inner-equilibrium (No inner equilibrium) {lean="none: Mathlib has limit sets and the separation of convex sets, but no statement about these systems"}
Suppose that @eq:lvco-general has no inner equilibrium. Let $\mathbf{x}(0) \in \mathbb{R}^n_{>0}$, and let its solution exist for all $t \ge 0$. Then $\omega(\mathbf{x}(0))$ contains no point of $\mathbb{R}^n_{>0}$. If the solution is also bounded, then $\min_i x_i(t) \to 0$ as $t \to \infty$.
:::

::: proof
Take $\mathbf{c}$ from @lem:lvco-separation, and put $V(\mathbf{x}) = \sum_i c_i \ln x_i$ on $\mathbb{R}^n_{>0}$. The solution stays in $\mathbb{R}^n_{>0}$, and
$$ \frac{d}{dt} V(\mathbf{x}(t)) = \sum_i c_i \frac{x_i'}{x_i} = \mathbf{c}^{\mathsf T} \big( \mathbf{r} + A \mathbf{x}(t) \big) < 0 . $$
So $V$ strictly decreases along every solution in $\mathbb{R}^n_{>0}$. Write $\varphi$ for the flow.

Suppose that $\mathbf{p} \in \omega(\mathbf{x}(0)) \cap \mathbb{R}^n_{>0}$, with $\varphi_{t_k}(\mathbf{x}(0)) \to \mathbf{p}$ and $t_k \to \infty$. Since $V$ is continuous on $\mathbb{R}^n_{>0}$, $V(\varphi_{t_k}(\mathbf{x}(0))) \to V(\mathbf{p})$. A decreasing function with these values on the times $t_k$ decreases to $V(\mathbf{p})$, so $V(\mathbf{x}(t)) > V(\mathbf{p})$ for all $t \ge 0$. Choose $\eta > 0$ such that the solution from $\mathbf{p}$ exists on $[0, \eta]$ in $\mathbb{R}^n_{>0}$. Then $V(\varphi_\eta(\mathbf{p})) < V(\mathbf{p})$. The flow is continuous (@prop:dep-flow-continuous), so
$$ V \big( \varphi_{t_k + \eta}(\mathbf{x}(0)) \big) = V \big( \varphi_\eta ( \varphi_{t_k}(\mathbf{x}(0)) ) \big) \to V(\varphi_\eta(\mathbf{p})) < V(\mathbf{p}) . $$
But the left side is greater than $V(\mathbf{p})$ for every $k$, which is false. So $\omega(\mathbf{x}(0))$ and $\mathbb{R}^n_{>0}$ are disjoint.

Now let the solution be bounded. It stays in a compact box $[0, M]^n$, so by @lem:lyap-limit-set the set $\omega(\mathbf{x}(0))$ is not empty and the distance from $\mathbf{x}(t)$ to it tends to $0$. Each point $\mathbf{q}$ of it lies in the box and not in $\mathbb{R}^n_{>0}$, so $q_j = 0$ for some $j$, and then $\min_i x_i(t) \le x_j(t) \le \lvert \mathbf{x}(t) - \mathbf{q} \rvert$. Take the infimum over $\mathbf{q}$. Then $\min_i x_i(t)$ is at most the distance from $\mathbf{x}(t)$ to $\omega(\mathbf{x}(0))$, which tends to $0$.
:::

::: example ex:lvco-no-inner (Two species with no inner equilibrium)
Take $x' = x(1 - x - y)$ and $y' = y(0.5 - x - y)$. Both species are harmed equally by every individual, and the first one grows faster. Here $A = \begin{pmatrix} -1 & -1 \\ -1 & -1 \end{pmatrix}$ is singular, its image is the line spanned by $(1, 1)$, and $\mathbf{r} = (1, 0.5)$ is not on it. So there is no inner equilibrium, and Case 1 of the proof of @lem:lvco-separation applies. The projection of $\mathbf{r}$ is $\mathbf{u} = (0.75, 0.75)$, so $\mathbf{c} = (-0.25, 0.25)$ and $\mathbf{c}^{\mathsf T}(\mathbf{r} + A\mathbf{x}) = -0.125$. Multiply by $4$:
$$ \frac{d}{dt} \ln \frac{y}{x} = -0.5 , \qquad \frac{y(t)}{x(t)} = \frac{y(0)}{x(0)} e^{-t/2} . $$
The sum $s = x + y$ has $s' \le s(1 - s)$, so the solution is bounded, and $y \to 0$.
:::

::: pitfall pit:lvco-unbounded (Growth without limit)
The second claim of @thm:lvco-no-inner-equilibrium needs a bounded solution. Take $n = 1$, $r = 1$ and $A = 0$, so that $x' = x$. There is no inner equilibrium, since $1 + 0 \cdot x \ne 0$. The solution $x(t) = x(0) e^t$ has an empty $\omega$-limit set, so the first claim holds, but $x(t) \to \infty$ and no species dies. Only the boundedness fails here.
:::

::: check chk:lvco-averages
1. A solution of @eq:lvco-general with $n = 3$ stays in $[0.1, 5]^3$, and $A$ is invertible with $-A^{-1}\mathbf{r} = (1, 2, -1)$. What is wrong?
2. In @ex:lvco-no-inner, change $\mathbf{r}$ to $(1, 1)$. Is there an inner equilibrium now, and is $A$ invertible?
3. Why does the proof of @thm:lvco-no-inner-equilibrium need the flow to be continuous, and not only $V$?
:::
