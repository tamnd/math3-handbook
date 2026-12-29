---
title: Large numbers and small errors
---

For a linear program with integer data, @sec:lpcx-bits bounds the number of digits of a vertex by a polynomial in the size of the data. For semidefinite systems no such bound holds, and the error of an approximate solution can shrink much more slowly than the residual. This section gives an example of each, and it states what is known about the cost of deciding feasibility.

::: example ex:cdfr-doubly-exponential (Doubly exponential solutions)
For $n \ge 2$ consider the system
$$ x_1 - 2 \ge 0 , \qquad \begin{bmatrix} 1 & x_k \\ x_k & x_{k+1} \end{bmatrix} \succeq 0 \quad (k = 1, \dots, n - 1) . $$
The $2 \times 2$ constraint holds if and only if $x_{k+1} \ge x_k^2$. By induction, $x_k \ge 2^{2^{k-1}}$, since $x_{k+1} \ge x_k^2 \ge \big( 2^{2^{k-1}} \big)^2 = 2^{2^k}$. For $n = 5$ the least solution is $(2, 4, 16, 256, 65536)$. All constraints together form one block diagonal semidefinite constraint with integer entries $0$, $\pm 1$ and $2$, of size $2n - 1$. Yet each solution has $x_n \ge 2^{2^{n-1}}$, so writing $x_n$ in binary takes more than $2^{n-1}$ digits.
:::

Tarasov and Vyalyi recall that a feasible semidefinite program can have only solutions of doubly exponential size, and an infeasible one can have a doubly exponentially small distance to feasibility [@tarasovvyalyi2008, Section 1]. So a method that runs in polynomial time cannot in general write down a solution. This does not exclude a method that decides feasibility in polynomial time.

The second difficulty is the error. For a [[polyhedron-convex|polyhedron]], Hoffman's bound (@thm:lpcx-hoffman) makes the distance to the solution set at most a constant times the residual. For semidefinite systems the singularity degree $d$ of @def:cdfr-singularity-degree enters the exponent.

::: theorem thm:cdfr-sturm (Sturm's error bound, stated) {lean="none: stated without proof"}
Let the system $A X = b$, $X \succeq 0$ in $\mathbb{S}^n$ have a solution, let $\mathcal{S}$ be its solution set, $V = \{ X : A X = b \}$, and let $d$ be its singularity degree. For each compact set $U \subseteq \mathbb{S}^n$ there is $c > 0$ with
$$ \operatorname{dist}(X, \mathcal{S}) \le c \, \big( \operatorname{dist}(X, \mathbb{S}^n_+)^{2^{-d}} + \operatorname{dist}(X, V)^{2^{-d}} \big) \quad \text{for all } X \in U . $$
:::

This is stated from [@drusvyatskiywolkowicz2017, Theorem 4.5.1], who give it after [@sturm2000, Section 4]. It is not proved here. For $d = 0$ the exponent is $1$, as in Hoffman's bound, and each step of facial reduction halves the exponent. The next example shows that the exponent $2^{-d}$ cannot be raised for $d = 2$.

::: example ex:cdfr-sturm-exponent (The exponent for degree two)
Take the system of @ex:cdfr-two-steps, with singularity degree $2$ and solution set $\{ t E_{22} : t \ge 0 \}$. For $0 < \varepsilon < 1$ let
$$ X_\varepsilon = \begin{bmatrix} \varepsilon & \frac12 \varepsilon^{1/2} & 0 \\ \frac12 \varepsilon^{1/2} & 1 & \frac12 \varepsilon^{1/4} \\ 0 & \frac12 \varepsilon^{1/4} & \varepsilon^{1/2} \end{bmatrix} . $$
The leading principal minors are $\varepsilon$, $\frac34 \varepsilon$ and $\det X_\varepsilon = \frac34 \varepsilon^{3/2} - \frac14 \varepsilon^{3/2} = \frac12 \varepsilon^{3/2}$, all positive. So $X_\varepsilon \succ 0$ and $\operatorname{dist}(X_\varepsilon, \mathbb{S}^3_+) = 0$. The residual is $A X_\varepsilon - b = (\varepsilon, \varepsilon^{1/2} - 2 \cdot \frac12 \varepsilon^{1/2}) = (\varepsilon, 0)$. The matrices $A_1 = E_{11}$ and $A_2 = E_{33} - E_{12} - E_{21}$ are orthogonal and $\lVert A_1 \rVert = 1$, so $\operatorname{dist}(X_\varepsilon, V) = \varepsilon$. Each solution $t E_{22}$ has the entries $0$ at $(2, 3)$ and $(3, 2)$, so
$$ \operatorname{dist}(X_\varepsilon, \mathcal{S}) \ge \Big( 2 \cdot \tfrac14 \varepsilon^{1/2} \Big)^{1/2} = \frac{\varepsilon^{1/4}}{\sqrt 2} . $$
A bound $c \, \varepsilon^{q}$ with $q > \frac14$ fails for small $\varepsilon$. With $\varepsilon = s^4$ for rational $s$ the matrix is rational, and `TestSturmExample` checks these numbers exactly.
:::

The cost of deciding feasibility is not known. For $A(x) = A_0 + x_1 A_1 + \dots + x_n A_n$ with symmetric $m \times m$ matrices, Porkolab and Khachiyan showed that the emptiness of $\{ x \in \mathbb{R}^n : A(x) \succeq 0 \}$ can be decided in time $O(n m^4) + m^{O(\min \{ n, m^2 \})}$ [@porkolabkhachiyan1997], as stated by Henrion, Naldi and Safey El Din [@henrionnaldisafeyeldin2016, Section 1]. This is polynomial in $m$ for fixed $n$, and linear in $n$ for fixed $m$. Porkolab and Khachiyan also bound the sizes of solutions and the distances of infeasible systems by doubly exponential numbers [@tarasovvyalyi2008, Section 1]. For general rational data, the complexity of the feasibility problem is an open question [@tarasovvyalyi2008, Section 5]. @cor:cdfr-infeasibility-certificate does not settle it: it turns infeasibility into feasibility of another semidefinite system of polynomial size, and the solutions of that system can again be huge.

::: check chk:cdfr-errors
1. For $n = 4$, give the least solution of the system of @ex:cdfr-doubly-exponential, and the number of binary digits of $x_4$.
2. For $\varepsilon = \frac{1}{16}$, write $X_\varepsilon$ and compute $\det X_\varepsilon$.
3. For a system of singularity degree $1$, which exponent does @thm:cdfr-sturm give?
:::
