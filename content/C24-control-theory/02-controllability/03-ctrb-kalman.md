---
title: The Kalman rank condition
---

Take the diagonal system $x_1' = x_1 + u$, $x_2' = 2 x_2 + u$ with one input. Here $B = (1, 1)^{\mathsf T}$ and $AB = (1, 2)^{\mathsf T}$, and these two columns are independent. By @thm:ctrb-image the reachable space is $\mathbb{R}^2$ in each time. If the second rate were also $1$, the two coordinates would obey the same equation, $x_1 - x_2$ would satisfy $(x_1 - x_2)' = x_1 - x_2$, and the control could not change it. The rank of $\mathcal{C}(A, B)$ sees this difference, and this section turns it into a test.

## The theorem

::: theorem thm:ctrb-kalman (Kalman rank condition) {lean="none: no Lean tie is planned"}
For a pair $(A, B)$ the following five statements are equivalent.

(a) The pair $(A, B)$ is controllable.

(b) There is a $T > 0$ such that $W_T$ is invertible.

(c) For each $T > 0$ the matrix $W_T$ is invertible.

(d) $\operatorname{rank} \mathcal{C}(A, B) = \operatorname{rank} [B, AB, \dots, A^{n-1} B] = n$.

(e) For each $T > 0$ and for each two states $x^0$ and $x^1$ there is an admissible control that steers $x^0$ to $x^1$ in the time $T$.
:::

::: proof
By @thm:ctrb-image, $\operatorname{im} W_T = \operatorname{im} \mathcal{C}(A, B)$ for each $T > 0$. A square matrix is invertible exactly when its image is $\mathbb{R}^n$. So each of (b) and (c) is equivalent to $\operatorname{im} \mathcal{C}(A, B) = \mathbb{R}^n$, which is (d).

If (d) holds, then @thm:ctrb-image gives $R_T(x^0) = e^{AT} x^0 + \mathbb{R}^n = \mathbb{R}^n$ for each $T > 0$ and each $x^0$. This is (e). The statement (e) implies (a), with any $T$.

If (a) holds, then each $x^1$ is steered from $0$ in some time $T > 0$, which can depend on $x^1$. So $x^1 \in R_T(0) = \operatorname{im} \mathcal{C}(A, B)$, and this space does not depend on $T$. Hence $\operatorname{im} \mathcal{C}(A, B) = \mathbb{R}^n$, which is (d).
:::

The statement (d) is the **Kalman rank condition**. It needs only a finite computation with the entries of $A$ and $B$. With rational entries we can compute the rank exactly, for example by row reduction over $\mathbb{Q}$. The statement (e) says that a controllable linear system without a bound on $u$ can do each move in each time, however short. The control of @thm:ctrb-energy does the move with a continuous control.

## Change of coordinates

Let $S$ be an invertible $n \times n$ matrix and put $x = Sz$. Then $z' = S^{-1} A S z + S^{-1} B u$, a new pair $(\tilde A, \tilde B) = (S^{-1} A S, S^{-1} B)$. Since $\tilde A^k \tilde B = S^{-1} A^k S S^{-1} B = S^{-1} A^k B$,
$$ \mathcal{C}(\tilde A, \tilde B) = S^{-1} \mathcal{C}(A, B) , \qquad \operatorname{rank} \mathcal{C}(\tilde A, \tilde B) = \operatorname{rank} \mathcal{C}(A, B) . $$ {#eq:ctrb-coordinates}
So controllability does not depend on the coordinates, and the reachable space moves with them: $\operatorname{im} \mathcal{C}(\tilde A, \tilde B) = S^{-1} \operatorname{im} \mathcal{C}(A, B)$.

::: example ex:ctrb-tanks (Three tanks in a row)
Three equal tanks stand in a row, and pipes join the first to the second and the second to the third. The flow in a pipe is proportional to the difference of the levels. With the levels $x_1, x_2, x_3$ and one inflow $u$,
$$ A = \begin{bmatrix} -1 & 1 & 0 \\ 1 & -2 & 1 \\ 0 & 1 & -1 \end{bmatrix} . $$
The inflow into the first tank gives $b = e_1$, $Ab = (-1, 1, 0)^{\mathsf T}$ and $A^2 b = (2, -3, 1)^{\mathsf T}$. The matrix $\mathcal{C}(A, b)$ is upper triangular with the diagonal $1, 1, 1$, so its determinant is $1$, and the pair is controllable.

The inflow into the middle tank gives $b = e_2$, $Ab = (1, -2, 1)^{\mathsf T}$ and $A^2 b = (-3, 6, -3)^{\mathsf T} = -3 Ab$. The rank is $2$, and the reachable space is the span of $e_2$ and $e_1 + e_3$, the plane $x_1 = x_3$. The reason is the symmetry: $(x_1 - x_3)' = -(x_1 - x_3)$ for each control. The difference of the outer tanks decays, but no inflow in the middle can change it.
:::

## Discrete time

In discrete time the system is $x_{k+1} = A x_k + B u_k$ with $u_k \in \mathbb{R}^m$, and induction gives
$$ x_N = A^N x_0 + \sum_{j=0}^{N-1} A^{N-1-j} B u_j , \qquad \text{so} \qquad x_N \in A^N x_0 + K_N , $$ {#eq:ctrb-discrete}
where $K_N = \operatorname{im} [B, AB, \dots, A^{N-1} B]$, and each point of $A^N x_0 + K_N$ is a value of $x_N$. The spaces $K_N$ grow with $N$, and $K_N = K_n = \operatorname{im} \mathcal{C}(A, B)$ for $N \ge n$ by @thm:minp-cayley-hamilton. Here three notions differ, because $A^N$ need not be invertible.

::: proposition prop:ctrb-discrete (Three notions in discrete time) {lean="none: no Lean tie is planned"}
Let $V = \operatorname{im} \mathcal{C}(A, B)$.

1. These three statements are equivalent: each state is reached from $0$ in some number of steps; each state is steered to each state in $n$ steps; $\operatorname{rank} \mathcal{C}(A, B) = n$.
2. Each state can be steered to $0$ in some number of steps if and only if $\operatorname{im} A^n \subseteq V$. Then $n$ steps are enough for each state.
3. If $A$ is invertible, the statements of parts 1 and 2 are all equivalent.
:::

::: proof
Part 1. If each state is reached from $0$, then $\mathbb{R}^n = \bigcup_N K_N = V$, since all $K_N$ lie in $V$. If $V = \mathbb{R}^n$, then $A^n x_0 + K_n = \mathbb{R}^n$ by @eq:ctrb-discrete, so each state goes to each state in $n$ steps. This contains the first statement.

Part 2. By @eq:ctrb-discrete, all states go to $0$ in $N$ steps exactly when $\operatorname{im} A^N \subseteq K_N$. So the condition $\operatorname{im} A^n \subseteq V = K_n$ is enough, with $n$ steps. Conversely, let each state go to $0$ in some number of steps, which can depend on the state. If $x_0$ goes to $0$ in $N_0$ steps, then the control $0$ after that keeps it at $0$, so it goes to $0$ in each number $N \ge N_0$ of steps. Let $N$ be the largest of these numbers for the vectors of a basis. A combination of the controls for the basis vectors steers the same combination of the starts, by @eq:ctrb-discrete, so each state goes to $0$ in $N$ steps. Hence $\operatorname{im} A^N \subseteq K_N \subseteq V$. Put $E_k = V + \operatorname{im} A^k$. Since $AV \subseteq V$ by @thm:minp-cayley-hamilton, we have $A E_k \subseteq E_{k+1}$ and $E_{k+1} = V + A E_k$. The spaces $E_k$ decrease, from $E_0 = \mathbb{R}^n$. If $E_k = E_{k+1}$ for one $k$, then $E_{k+2} = V + A E_{k+1} = V + A E_k = E_{k+1}$, and the chain stays constant from $k$ on. So it falls strictly at most $n - \dim V$ times, and $E_k = E_n$ for all $k \ge n$. We have $E_N = V$, so $E_n = E_{\max(n, N)} = V$, and $\operatorname{im} A^n \subseteq V$.

Part 3. Part 1 gives $V = \mathbb{R}^n$, and then $\operatorname{im} A^n \subseteq V$. If $A$ is invertible and $\operatorname{im} A^n \subseteq V$, then $V \supseteq \operatorname{im} A^n = \mathbb{R}^n$.
:::

The difference in part 2 is real. Take $n = 1$, $A = 0$ and $B = 0$. Then $x_1 = 0$ for each start, so each state goes to $0$ in one step, but no state other than $0$ is ever reached. With $n = 2$, $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and $B = e_1$ we have $A^2 = 0$, so each state reaches $0$ after two steps with $u = 0$, but $AB = 0$ and $V$ is the axis of $x_1$. The number $n$ of steps cannot be smaller in general: for the same $A$ with $B = e_2$, one step reaches only $K_1 = \operatorname{span}(e_2)$, and two steps reach $\mathbb{R}^2$.

In continuous time the three notions agree, for each pair. By @thm:ctrb-image, $0 \in R_T(x^0)$ means $-e^{AT} x^0 \in V$. The space $V$ is invariant under $A$, so it is invariant under each power of $A$ and under $e^{-AT} = \sum_k (-T)^k A^k / k!$. The matrix $e^{AT}$ is invertible by @prop:jor-det-exp, with the inverse $e^{-AT}$. So $-e^{AT} x^0 \in V$ exactly when $x^0 \in V$, for each $T > 0$. Hence each state can be steered to $0$, in a time that may depend on it, exactly when $V = \mathbb{R}^n$.

::: check chk:ctrb-kalman
1. Compute the rank of $\mathcal{C}(A, B)$ for $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ and $B = e_1$, and for $A = I_2$ and $B = e_1$.
2. In @ex:ctrb-tanks with the inflow in the middle, start at $x = (1, 0, 0)$. Which states can the system reach at the time $T = 1$?
3. Find a discrete pair with $n = 2$ and $A^2 \ne 0$ in which each state goes to $0$ in two steps but $(A, B)$ is not controllable.
:::
