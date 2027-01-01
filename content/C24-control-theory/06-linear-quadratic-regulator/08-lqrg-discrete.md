---
title: Discrete time
---

A computer applies a new control once in each period, as in @prop:fbck-sampling. Then the state obeys $x_{k+1} = A x_k + B u_k$, and the price is a sum. Take one state with $x_{k+1} = 2 x_k + u_k$ and the price $\sum_k (x_k^2 + u_k^2)$. If the best price from $x$ with $j$ steps to go is $p_j x^2$, then one more step costs $\min_u \bigl( x^2 + u^2 + p_j (2x + u)^2 \bigr)$. The minimum is at $u = -2 p_j x / (1 + p_j)$, and its value is $p_{j+1} x^2$ with $p_{j+1} = 1 + 4 p_j / (1 + p_j)$. There is no differential equation: the Riccati equation becomes a map.

## The Riccati map

The data are $A \in \mathbb{R}^{n \times n}$, $B \in \mathbb{R}^{n \times m}$, a symmetric $Q \succeq 0$ and a symmetric $R \succ 0$. For a symmetric $X \succeq 0$ the matrix $M_X = R + B^{\mathsf T} X B$ is positive definite. Put
$$ \mathcal{F}(X) = Q + A^{\mathsf T} X A - A^{\mathsf T} X B \, M_X^{-1} B^{\mathsf T} X A , \qquad K_X = -M_X^{-1} B^{\mathsf T} X A . $$ {#eq:lqrg-riccati-map}
We call $\mathcal{F}$ the Riccati map. The discrete form of the square is the identity
$$ x^{\mathsf T} Q x + u^{\mathsf T} R u + (Ax + Bu)^{\mathsf T} X (Ax + Bu) = x^{\mathsf T} \mathcal{F}(X) x + (u - K_X x)^{\mathsf T} M_X (u - K_X x) $$ {#eq:lqrg-discrete-square}
for all $x \in \mathbb{R}^n$ and $u \in \mathbb{R}^m$. To check it, expand both sides and use $M_X K_X = -B^{\mathsf T} X A$. With $u = Kx$ for a gain $K$, and $A_K = A + BK$, it reads
$$ Q + K^{\mathsf T} R K + A_K^{\mathsf T} X A_K = \mathcal{F}(X) + (K - K_X)^{\mathsf T} M_X (K - K_X) . $$ {#eq:lqrg-discrete-any-gain}
So $\mathcal{F}(X)$ is the least of the matrices on the left, and it is attained at $K = K_X$. Three facts follow. First, $\mathcal{F}(X) = Q + K_X^{\mathsf T} R K_X + A_{K_X}^{\mathsf T} X A_{K_X} \succeq 0$. Second, $\mathcal{F}$ is monotone: if $X \preceq Y$, then $\mathcal{F}(X) \preceq Q + K_Y^{\mathsf T} R K_Y + A_{K_Y}^{\mathsf T} X A_{K_Y} \preceq \mathcal{F}(Y)$. Third, $\mathcal{F}$ is continuous on the positive semidefinite matrices.

::: proposition prop:lqrg-discrete-finite (Discrete finite horizon) {lean="none: Mathlib has no control systems"}
Let $N \ge 1$ and $S \succeq 0$, and let the price of a control sequence $u_0, \dots, u_{N-1}$ be
$$ J_N(x_0, u) = \sum_{k=0}^{N-1} \bigl( x_k^{\mathsf T} Q x_k + u_k^{\mathsf T} R u_k \bigr) + x_N^{\mathsf T} S x_N . $$
Put $P_N = S$ and $P_k = \mathcal{F}(P_{k+1})$ for $k = N - 1, \dots, 0$. Then $P_k \succeq 0$, the least price is $x_0^{\mathsf T} P_0 x_0$, and a control is optimal if and only if $u_k = K_{P_{k+1}} x_k$ for each $k$.
:::

::: proof
Each $P_k$ is positive semidefinite by the first fact. Apply @eq:lqrg-discrete-square with $X = P_{k+1}$, $x = x_k$ and $u = u_k$. Since $A x_k + B u_k = x_{k+1}$,
$$ x_k^{\mathsf T} Q x_k + u_k^{\mathsf T} R u_k + x_{k+1}^{\mathsf T} P_{k+1} x_{k+1} - x_k^{\mathsf T} P_k x_k = (u_k - K_{P_{k+1}} x_k)^{\mathsf T} M_{P_{k+1}} (u_k - K_{P_{k+1}} x_k) . $$
The sum over $k = 0, \dots, N - 1$ telescopes to $J_N(x_0, u) - x_0^{\mathsf T} P_0 x_0$ on the left. Each term on the right is at least $0$, and it vanishes exactly when $u_k = K_{P_{k+1}} x_k$, because $M_{P_{k+1}} \succ 0$.
:::

## The infinite horizon

A matrix whose eigenvalues all lie in the open unit disc plays the part of a Hurwitz matrix. By @thm:man-gelfand, for such a matrix $F$ there are $c$ and $\theta < 1$ with $\|F^k\| \le c \, \theta^k$ for all $k$. The discrete Lyapunov equation has the name of Stein.

::: lemma lem:lqrg-stein (Stein equation) {lean="none: Mathlib has no discrete Lyapunov equations"}
Let all eigenvalues of $F \in \mathbb{R}^{n \times n}$ lie in the open unit disc, and let $M$ be symmetric. Then $X = F^{\mathsf T} X F + M$ has exactly one solution, $X = \sum_{k=0}^\infty (F^{\mathsf T})^k M F^k$. If $M \succeq 0$, then $X \succeq 0$. Along $x_{k+1} = F x_k$ we have $\sum_{k=0}^\infty x_k^{\mathsf T} M x_k = x_0^{\mathsf T} X x_0$.
:::

::: proof
The series converges, since its terms have norms at most $c^2 \theta^{2k} \|M\|$. Its sum $X$ satisfies $F^{\mathsf T} X F = X - M$, because the series of $F^{\mathsf T} X F$ is the series of $X$ without its first term. If $X$ and $Y$ are solutions, then $D = X - Y$ satisfies $D = F^{\mathsf T} D F = (F^{\mathsf T})^k D F^k$ for all $k$, and the right side tends to $0$. The last two claims hold term by term, since $x_k^{\mathsf T} M x_k = x_0^{\mathsf T} (F^{\mathsf T})^k M F^k x_0$.
:::

::: theorem thm:lqrg-discrete (The discrete algebraic Riccati equation) {lean="none: Mathlib has no control systems"}
Let $Q \succeq 0$ and $R \succ 0$, and assume:

(a) for some $K_0$ all eigenvalues of $A + B K_0$ lie in the open unit disc;

(b) each eigenvalue $\lambda$ of $A$ with an eigenvector $v \in \mathbb{C}^n$ such that $Q v = 0$ satisfies $|\lambda| < 1$.

Then the following hold.

1. The map $\mathcal{F}$ has exactly one fixed point $P \succeq 0$.
2. All eigenvalues of $A_P = A + B K_P$ lie in the open unit disc.
3. For each $P_0 \succeq 0$, the iterates $\mathcal{F}^k(P_0)$ converge to $P$.
4. For each $x_0$ and each control sequence, $\sum_{k=0}^\infty (x_k^{\mathsf T} Q x_k + u_k^{\mathsf T} R u_k) \ge x_0^{\mathsf T} P x_0$, with equality for the law $u_k = K_P x_k$.
:::

Condition (b) is the discrete form of detectability. It holds if $A - LQ$ has all eigenvalues in the open unit disc for some $L$: an eigenvector $v$ of $A$ with $Q v = 0$ is an eigenvector of $A - LQ$ with the same eigenvalue. It also holds if $Q \succ 0$.

The plan of the proof has four steps.

- The iterates $\Pi_k = \mathcal{F}^k(0)$ are the prices of the finite horizons; they increase, and the price matrix of $K_0$ bounds them, so they converge to a fixed point $P$.
- At each positive semidefinite fixed point, @eq:lqrg-discrete-any-gain with $K = K_P$ and condition (b) show that the closed loop is stable.
- From any start, the iterates lie between $\Pi_k$ and $P + (A_P^{\mathsf T})^k (P_0 - P) A_P^k$, and both bounds tend to $P$.
- The finite horizons bound the infinite price from below, and the law $K_P$ attains the bound.

::: proof
Step 1: a fixed point. Put $\Pi_k = \mathcal{F}^k(0)$. Then $\Pi_1 = Q \succeq 0 = \Pi_0$, and by monotonicity $\Pi_{k+1} \succeq \Pi_k$ for all $k$. Let $F_0 = A + B K_0$, and let $X_0$ solve $X_0 = F_0^{\mathsf T} X_0 F_0 + Q + K_0^{\mathsf T} R K_0$ by @lem:lqrg-stein. Then $X_0 \succeq 0$, and @eq:lqrg-discrete-any-gain gives $\mathcal{F}(X_0) \preceq X_0$. By monotonicity and induction, $\Pi_k \preceq \mathcal{F}^k(X_0) \preceq X_0$. As in step 4 of the proof of @thm:lqrg-infinite, $\Pi_k$ converges to a matrix $P \succeq 0$, and $\mathcal{F}(P) = P$ because $\mathcal{F}$ is continuous.

Step 2: stability at each fixed point. Let $\tilde P \succeq 0$ with $\mathcal{F}(\tilde P) = \tilde P$. By @eq:lqrg-discrete-any-gain with $K = K_{\tilde P}$, $\tilde P = Q + K_{\tilde P}^{\mathsf T} R K_{\tilde P} + A_{\tilde P}^{\mathsf T} \tilde P A_{\tilde P}$. Let $A_{\tilde P} v = \lambda v$ with $v \ne 0$. Then
$$ (1 - |\lambda|^2) \, v^* \tilde P v = v^* Q v + |R^{1/2} K_{\tilde P} v|^2 . $$
If $|\lambda| \ge 1$, the left side is at most $0$, so $Q v = 0$ and $K_{\tilde P} v = 0$. Then $A v = \lambda v$, against (b). So all eigenvalues of $A_{\tilde P}$ lie in the open unit disc. For $\tilde P = P$ this is part 2.

Step 3: convergence. Let $P_0 \succeq 0$ and $X_k = \mathcal{F}^k(P_0)$. By monotonicity, $X_k \succeq \Pi_k$. By @eq:lqrg-discrete-any-gain with $K = K_P$ and the equation of step 2, $\mathcal{F}(X) \preceq Q + K_P^{\mathsf T} R K_P + A_P^{\mathsf T} X A_P = P + A_P^{\mathsf T} (X - P) A_P$ for each $X \succeq 0$. By induction, $X_k \preceq P + (A_P^{\mathsf T})^k (P_0 - P) A_P^k$, since $Y \preceq Z$ implies $A_P^{\mathsf T} Y A_P \preceq A_P^{\mathsf T} Z A_P$. Both bounds tend to $P$, the upper one by @cor:jor-stability. So $X_k \to P$. This proves part 3. A second fixed point $\tilde P \succeq 0$ would give the constant sequence $X_k = \tilde P$, so $\tilde P = P$. This proves part 1.

Step 4: the least price. By @prop:lqrg-discrete-finite with $S = 0$, the least price over $N$ steps is $x_0^{\mathsf T} \Pi_N x_0$. So each control sequence has an infinite price of at least $x_0^{\mathsf T} \Pi_N x_0$ for each $N$, hence at least $x_0^{\mathsf T} P x_0$. For the law $u_k = K_P x_k$, @eq:lqrg-discrete-square with $X = P$ gives $x_k^{\mathsf T} Q x_k + u_k^{\mathsf T} R u_k = x_k^{\mathsf T} P x_k - x_{k+1}^{\mathsf T} P x_{k+1}$. The sum over $k < N$ is $x_0^{\mathsf T} P x_0 - x_N^{\mathsf T} P x_N$, and $x_N = A_P^N x_0 \to 0$ by part 2.
:::

::: example ex:lqrg-discrete-scalar (One unstable state)
Take $x_{k+1} = 2 x_k + u_k$ with $q = r = 1$, as in the opening. Then $\mathcal{F}(p) = 1 + 4p / (1 + p)$. From $p = 0$ the iterates are
$$ 0 , \quad 1 , \quad 3 , \quad 4 , \quad 4.2 , \quad 55/13 = 4.230769 , \quad 72/17 = 4.235294 , \dots $$
The fixed points solve $p^2 - 4p - 1 = 0$, and the nonnegative one is $p = 2 + \sqrt5 = 4.236068$. The gain is $K_P = -2p / (1 + p) = -(1 + \sqrt5)/2$, and the closed loop is $x_{k+1} = \frac{3 - \sqrt5}{2} x_k$, with $\frac{3 - \sqrt5}{2} = 0.382$.
:::

## When detectability fails

With $q = 0$ in the last example, condition (b) fails, since $A = 2$ and $Q = 0$. Now $\mathcal{F}(p) = 4p / (1 + p)$ has the two fixed points $0$ and $3$. The iterates from $p_0 = 0$ stay at $0$, with the gain $0$ and the unstable loop $x_{k+1} = 2 x_k$. From each $p_0 > 0$ they converge to $3$, with the gain $-1.5$ and the loop $x_{k+1} = 0.5 \, x_k$. So part 3 fails, and the fixed point depends on the start.

Chapter 7 uses this map for the Kalman filter, with the pair $(A^{\mathsf T}, C^{\mathsf T})$ in place of $(A, B)$ and a noise covariance $W \succeq 0$ in place of $Q$. Condition (a) then says that $A - LC$ has all eigenvalues in the open unit disc for some $L$. Condition (b) holds when $A + W^{1/2} F$ has this property for some $F$: an eigenvector $v$ of $A^{\mathsf T}$ with $W v = 0$ is an eigenvector of $A^{\mathsf T} + F^{\mathsf T} W^{1/2}$ with the same eigenvalue.

::: check chk:lqrg-discrete
1. For $A = 0$, what are $\mathcal{F}(X)$ and $K_X$? Why is the optimal law $u = 0$?
2. Why does condition (b) hold when $Q \succ 0$?
3. In the example with $q = 0$, which fixed point do the iterates from $p_0 = 0.001$ reach?
:::
