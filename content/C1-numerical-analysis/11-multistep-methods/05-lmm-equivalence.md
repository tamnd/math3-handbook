---
title: Dahlquist's equivalence theorem
---

We now have two conditions on a method: consistency, which makes the local error small, and zero-stability, which keeps the recursion from amplifying errors. This section proves that together they are exactly what convergence needs.

## Convergence of a multistep method

A multistep method needs starting values $y_0, \dots, y_{k - 1}$, and these come from another method. So convergence must allow errors in them that vanish as $h \to 0$. We use the max norm $\lvert \cdot \rvert$ on $\mathbb{R}^{d}$, and we take $h$ so small that the equation of an implicit method has one solution, $h \lvert \beta_k \rvert L < 1$.

::: definition def:lmm-convergent (Convergent multistep method)
The method @eq:lmm-method is [[convergent-method|convergent]] if, for every initial value problem @eq:osm-ivp on $[t_0, T]$ whose $f$ is continuous and satisfies a Lipschitz condition in $y$, and for all starting values with
$$ \max_{0 \le j < k} \lvert y(t_j) - y_j \rvert \to 0 \qquad (h \to 0) , $$
the computed values satisfy $\max_{t_n \le T} \lvert y(t_n) - y_n \rvert \to 0$ as $h \to 0$.
:::

::: lean def:lmm-convergent
:::

The next theorem is **Dahlquist's equivalence theorem** [@dahlquist1956]. @fig:lmm-equivalence shows the plan of its proof.

::: theorem thm:lmm-equivalence (Dahlquist's equivalence theorem) {lean="none: the proof is long: it needs the bounded powers of the companion matrix and a discrete Gronwall bound"}
A linear multistep method is convergent if and only if it is consistent and zero-stable.
:::

::: figure fig:lmm-equivalence {fig=c1-lmm-equivalence width=0.85}
The structure of the proof of @thm:lmm-equivalence. The solid arrows are the sufficiency part. The method becomes a one-step map on $k$ values, the companion matrix has norm at most 1 in a suitable norm, and the discrete Gronwall lemma adds up the local errors. The dashed arrows are the necessity parts, each proved on one simple equation.
:::

## Proof of necessity

Let the method be convergent. We may take $t_0 = 0$ and $T = 1$.

*Zero-stability.* Suppose that $\rho$ has a root $\zeta$ with $\lvert \zeta \rvert > 1$, or a multiple root with $\lvert \zeta \rvert = 1$. Let $x_n = \zeta^{n}$ in the first case and $x_n = n \zeta^{n}$ in the second. By @thm:lmm-difference-equation, $\sum_j \alpha_j x_{n + j} = 0$. Take the problem $y' = 0$, $y(0) = 0$ in $\mathbb{R}^{2}$, with the solution $y = 0$. Identify $\mathbb{R}^{2}$ with $\mathbb{C}$. The method has real coefficients and $f = 0$, so it acts on complex numbers as on vectors of $\mathbb{R}^{2}$, and $y_n = \sqrt{h} \, x_n$ is the sequence it computes from the starting values $y_j = \sqrt{h} \, x_j$, $j < k$. These tend to 0 as $h \to 0$. Let $h = 1/N$. At $t_N = 1$, $\lvert y_N \rvert = \lvert \zeta \rvert^{N} / \sqrt{N}$ in the first case and $\lvert y_N \rvert = \sqrt{N}$ in the second, and both tend to infinity. This contradicts convergence. So the method is zero-stable.

*Consistency.* Take $y' = 0$, $y(0) = 1$ and the exact starting values $y_j = 1$. Then the method gives $y_k = -\sum_{j < k} \alpha_j = 1 - \rho(1)$ for every $h$. Since $y_k \to 1$ as $h \to 0$, $\rho(1) = 0$. Now take $y' = 1$, $y(0) = 0$, with the solution $y = t$. By the first part 1 is a simple root of $\rho$, so $\rho'(1) \ne 0$. Let $K = \sigma(1)/\rho'(1)$ and $y_n = n h K$. Then
$$ \sum_j \alpha_j (n + j) h K = h K \big( n \rho(1) + \rho'(1) \big) = h \sigma(1) = h \sum_j \beta_j \cdot 1 , $$
so these $y_n$ are the values that the method computes from the starting values $y_j = jhK$, which tend to 0. At $t_N = 1$ the method gives $y_N = K$, and convergence gives $K = 1$, that is $\rho'(1) = \sigma(1)$. $\square$

## Proof of sufficiency

Let the method be consistent and zero-stable, and let $f$ satisfy the Lipschitz condition with the constant $L$. Let $e_n = y(t_n) - y_n$. The solution satisfies the method up to $\tau_{n + k}$, and the computed values satisfy it exactly. The difference is
$$ \sum_{j = 0}^{k} \alpha_j e_{n + j} = h \sum_{j = 0}^{k} \beta_j \delta_{n + j} + \tau_{n + k} , \qquad \delta_m = f(t_m, y(t_m)) - f(t_m, y_m) , $$ {#eq:lmm-error-equation}
with $\lvert \delta_m \rvert \le L \lvert e_m \rvert$. This is a linear difference equation for the errors with a small right side. Stack $k$ errors, $E_n = (e_n, \dots, e_{n + k - 1})$, a vector of $k$ blocks in $\mathbb{C}^{d}$. Since $\alpha_k = 1$, @eq:lmm-error-equation says
$$ E_{n + 1} = \mathcal{A} E_n + (0, \dots, 0, \psi_n) , \qquad \psi_n = h \sum_{j = 0}^{k} \beta_j \delta_{n + j} + \tau_{n + k} , $$
where $\mathcal{A}$ applies the matrix @eq:lmm-companion to the blocks: block $i$ of $\mathcal{A} E$ is $\sum_l A_{il} E_l$. In this form the multistep method is a one-step method on $k$ values, as in Chapter 10.

By @lem:lmm-companion-norm there is an $S$ with $B = S^{-1} A S$ and $\lVert B \rVert_\infty \le 1$. For $E$ with blocks $E_1, \dots, E_k$, let $W_i = \sum_l (S^{-1})_{il} E_l$ and $\lVert E \rVert = \max_i \lvert W_i \rvert$. This is a norm, and the blocks of $\mathcal{A} E$ give $W$ the new blocks $\sum_l B_{il} W_l$. So
$$ \lVert \mathcal{A} E \rVert = \max_i \Big\lvert \sum_l B_{il} W_l \Big\rvert \le \max_i \sum_l \lvert B_{il} \rvert \, \lVert E \rVert \le \lVert E \rVert . $$
The norm is equivalent to $\max_i \lvert E_i \rvert$: there are $c_1, c_2 > 0$, which depend only on $S$, with $c_1 \max_i \lvert E_i \rvert \le \lVert E \rVert \le c_2 \max_i \lvert E_i \rvert$.

Let $a_n = \lVert E_n \rVert$ and $b = \max_j \lvert \beta_j \rvert$. Then $a_{n + 1} \le a_n + c_2 \lvert \psi_n \rvert$. The errors $e_n, \dots, e_{n + k - 1}$ are blocks of $E_n$, and $e_{n + k}$ is a block of $E_{n + 1}$, so
$$ \lvert \psi_n \rvert \le h b L \big( k a_n + a_{n + 1} \big)/c_1 + \lvert \tau_{n + k} \rvert . $$
With $\Lambda_0 = c_2 b L k / c_1$ this gives $(1 - h \Lambda_0) a_{n + 1} \le (1 + h \Lambda_0) a_n + c_2 \lvert \tau_{n + k} \rvert$. For $h \Lambda_0 \le \frac{1}{2}$, $(1 + h \Lambda_0)/(1 - h \Lambda_0) \le 1 + 4 h \Lambda_0$ and $1/(1 - h \Lambda_0) \le 2$, so
$$ a_{n + 1} \le (1 + h \Lambda) a_n + 2 c_2 \max_m \lvert \tau_m \rvert , \qquad \Lambda = 4 \Lambda_0 . $$
The discrete Gronwall lemma @eq:osm-gronwall gives, for $t_n \le T$,
$$ \lvert e_n \rvert \le \frac{a_n}{c_1} \le \frac{c_2}{c_1} e^{\Lambda (T - t_0)} \max_{j < k} \lvert e_j \rvert + \frac{2 c_2}{c_1 \Lambda} \big( e^{\Lambda (T - t_0)} - 1 \big) \max_m \frac{\lvert \tau_m \rvert}{h} . $$ {#eq:lmm-global-bound}
The first term tends to 0 by the assumption on the starting values. By @prop:lmm-consistency, $\lvert \tau_m \rvert / h \le c \, \omega(kh) \to 0$. So the method converges. $\square$

## The order of convergence

The bound @eq:lmm-global-bound gives more than convergence. If the local errors are $O(h^{p + 1})$, their sum over $(T - t_0)/h$ steps is $O(h^{p})$.

::: theorem thm:lmm-order-convergence (Order of convergence) {lean="none: the proof is long: it needs the bounded powers of the companion matrix and a discrete Gronwall bound"}
Let the method @eq:lmm-method be zero-stable and of order $p \ge 1$, let the solution $y$ be in $C^{p + 1}[t_0, T]$, and let the starting values satisfy $\max_{j < k} \lvert y(t_j) - y_j \rvert \le C_0 h^{p}$. Then there are $C$ and $h_0 > 0$ with
$$ \max_{t_n \le T} \lvert y(t_n) - y_n \rvert \le C h^{p} \qquad (0 < h \le h_0) . $$
:::

::: proof
Expand $y(t_n + jh)$ to the order $p$ and $y'(t_n + jh)$ to the order $p - 1$ with the remainder of Taylor's theorem. By $C_0 = \dots = C_p = 0$, all terms before the remainders cancel, and $\lvert \tau_m \rvert \le C' h^{p + 1}$ with $C'$ a multiple of $\max \lvert y^{(p + 1)} \rvert$. Put this and $\max_j \lvert e_j \rvert \le C_0 h^{p}$ into @eq:lmm-global-bound.
:::

So the global error of a zero-stable method of order $p$ is $O(h^{p})$, as for one-step methods (@thm:osm-convergence), and the measured slopes in @fig:lmm-adams-errors are explained. The factor $c_2/c_1$ is the condition number of $S$. It is large when the powers of $A$ are large, as for BDF6 in @fig:lmm-companion-powers, and then the start errors and local errors can be amplified before they settle.

::: pitfall pit:lmm-start-errors
The theorem asks for starting errors $O(h^{p})$. A method of order $p$ started with values of lower accuracy converges, but only with the order of the start. In @fig:lmm-adams-errors the starting values come from the classical Runge-Kutta method with the same step, which is accurate enough for $p \le 4$.
:::

::: check chk:lmm-equivalence
1. Why does the proof of necessity of zero-stability use $\sqrt{h} \, x_n$ and not $x_n$ as the starting values?
2. In the proof of sufficiency, where is zero-stability used, and where is consistency used?
3. A zero-stable method of order 3 has the global error $8 \cdot 10^{-6}$ with $h = 0.02$. Estimate the error with $h = 0.01$.
:::
