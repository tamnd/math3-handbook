---
title: What the outside sees
---

Take $x' = Ax + bu$ and $y = cx$ with
$$ A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix} , \qquad b = \begin{bmatrix} 0 \\ 1 \end{bmatrix} , \qquad c = \begin{bmatrix} 1 & 1 \end{bmatrix} . $$
The eigenvalues of $A$ are $-1$ and $-2$, so we expect the modes $e^{-t}$ and $e^{-2t}$ in the output. Start at $x(0) = 0$ and push with the control $u$. Which modes does the output show? This section shows that only the part of the state that the control reaches and the output sees matters for such experiments, and it computes the answer: only $e^{-2t}$.

## The four parts

The state space can have the dimension $n = 0$. Then $A$, $B$ and $C$ are empty matrices, the state is the single point $0$, and the output is $y = Du$. Such a system counts as controllable and observable. In this section $R = \operatorname{im} \mathcal{C}(A, B)$ is the reachable space of Chapter 2, the space $V$ of @thm:ctrb-decomposition, and $N = N(C, A)$. Both are invariant under $A$: for $R$ by @thm:ctrb-decomposition, for $N$ by @thm:obsv-kalman.

::: theorem thm:obsv-four-parts (The four parts of a system) {lean="none: no Lean tie is planned"}
Put $V_1 = R \cap N$. Choose subspaces $V_2$, $V_3$ and $V_4$ with
$$ R = V_1 \oplus V_2 , \qquad N = V_1 \oplus V_3 , \qquad \mathbb{R}^n = (R + N) \oplus V_4 . $$
Then $\mathbb{R}^n = V_1 \oplus V_2 \oplus V_3 \oplus V_4$. Let $n_j = \dim V_j$, where each $n_j = 0$ is allowed, and let $S$ have as columns a basis of $V_1$, then of $V_2$, of $V_3$ and of $V_4$. With blocks of the sizes $n_1, \dots, n_4$,
$$ S^{-1} A S = \begin{bmatrix} A_{11} & A_{12} & A_{13} & A_{14} \\ 0 & A_{22} & 0 & A_{24} \\ 0 & 0 & A_{33} & A_{34} \\ 0 & 0 & 0 & A_{44} \end{bmatrix} , $$ {#eq:obsv-four-parts}
$$ S^{-1} B = \begin{bmatrix} B_1 \\ B_2 \\ 0 \\ 0 \end{bmatrix} , \qquad CS = \begin{bmatrix} 0 & C_2 & 0 & C_4 \end{bmatrix} . $$
The pair $(A_{22}, B_2)$ is controllable, the pair $(C_2, A_{22})$ is observable, and
$$ C A^k B = C_2 A_{22}^k B_2 \quad (k \ge 0) , \qquad C e^{At} B = C_2 e^{A_{22} t} B_2 \quad (t \in \mathbb{R}) . $$ {#eq:obsv-markov-part}
The spaces $R$, $N$, $V_1$ and $R + N$, and so the sizes $n_1, \dots, n_4$, depend only on $(A, B, C)$. The spaces $V_2$, $V_3$, $V_4$ and the bases are choices.
:::

::: proof
The sum. Since $V_1 \subseteq R \cap N$, we have $R + N = V_1 + V_2 + V_3$, and
$$ \dim (R + N) = \dim R + \dim N - \dim (R \cap N) = n_1 + n_2 + n_3 . $$
So the sum $V_1 + V_2 + V_3$ is direct, and with $V_4$ it fills $\mathbb{R}^n$. Hence $S$ is invertible.

The zero blocks. Column block $j$ of $S^{-1} A S$ holds the coordinates of $A v$ for the basis vectors $v$ of $V_j$. The subspace $V_1 = R \cap N$ is invariant under $A$, so $A V_1 \subseteq V_1$, and the blocks $2$, $3$, $4$ of the first column block are $0$. Next, $A V_2 \subseteq R = V_1 \oplus V_2$, so the blocks $3$ and $4$ of the second column block are $0$. Next, $A V_3 \subseteq N = V_1 \oplus V_3$, so the blocks $2$ and $4$ of the third column block are $0$. The columns of $B$ lie in $R$, so the last two blocks of $S^{-1} B$ are $0$. Finally $V_1$ and $V_3$ lie in $N \subseteq \ker C$, so the first and the third blocks of $CS$ are $0$.

Write $\tilde A = S^{-1} A S$, $\tilde B = S^{-1} B$ and $\tilde C = CS$. A vector of the form $(\xi_1, \xi_2, 0, 0)$ goes under $\tilde A$ to $(A_{11} \xi_1 + A_{12} \xi_2, A_{22} \xi_2, 0, 0)$. By induction, $\tilde A^k$ maps $(\xi_1, \xi_2, 0, 0)$ to a vector $(\ast, A_{22}^k \xi_2, 0, 0)$.

Controllability. The columns of $\tilde A^k \tilde B = S^{-1} A^k B$ have the form $(\ast, A_{22}^k B_2, 0, 0)$. Their span is $S^{-1} R$, the set of all vectors $(\xi_1, \xi_2, 0, 0)$. So the second blocks, the columns of $A_{22}^k B_2$ for $k = 0, \dots, n - 1$, span $\mathbb{R}^{n_2}$. By @thm:minp-cayley-hamilton for $A_{22}$ the first $n_2$ of these blocks span the same space, so $(A_{22}, B_2)$ is controllable by @thm:ctrb-kalman.

Observability. Let $C_2 A_{22}^k \xi = 0$ for all $k \ge 0$, and put $x = S (0, \xi, 0, 0) \in V_2$. Then $C A^k x = \tilde C \tilde A^k (0, \xi, 0, 0) = C_2 A_{22}^k \xi = 0$ for all $k$, so $x \in N$. Also $x \in V_2 \subseteq R$, so $x \in R \cap N = V_1$. Since $V_1 \cap V_2 = \{0\}$, $x = 0$ and $\xi = 0$. So $N(C_2, A_{22}) = 0$, and $(C_2, A_{22})$ is observable by @thm:obsv-kalman.

The products. $C A^k B = \tilde C \tilde A^k \tilde B$, and the columns of $\tilde A^k \tilde B$ are $(\ast, A_{22}^k B_2, 0, 0)$. The row blocks of $\tilde C$ that meet the blocks $1$ and $3$ are $0$, and the blocks $3$ and $4$ of the vector are $0$. So $C A^k B = C_2 A_{22}^k B_2$. Multiply by $t^k / k!$ and add: this gives the second formula of @eq:obsv-markov-part.

The last sentence holds because $R$ and $N$ are defined by $(A, B, C)$ alone.
:::

The four parts are: $V_1$ reached and not seen, $V_2$ reached and seen, $V_3$ neither reached nor seen, $V_4$ not reached and seen. The blocks of @eq:obsv-four-parts say how they act on each other. @fig:obsv-four-parts draws the result. A control enters the parts $1$ and $2$. The parts $2$ and $4$ act on the output. The only way from $u$ to $y$ goes through part $2$.

::: figure fig:obsv-four-parts {fig=c24-obsv-four-parts width=0.75}
The four parts of @thm:obsv-four-parts as boxes. An arrow from box $j$ to box $i$ stands for a block $A_{ij}$, $B_i$ or $C_j$ that can be different from $0$. The only path from the control $u$ to the output $y$, through box $2$, is in colour.
:::

## The rational matrix and the Markov parameters

Let $x(0) = 0$. By @eq:obsv-output the output is
$$ y(t) = \int_0^t C e^{A(t - s)} B u(s) \, ds + D u(t) . $$ {#eq:obsv-zero-start}
It depends only on $D$ and on the matrix function $\Psi(t) = C e^{At} B$. Engineers call $\Psi$ the impulse response of the system. For $s \in \mathbb{C}$ that is not an eigenvalue of $A$ put
$$ G(s) = C (sI - A)^{-1} B + D . $$ {#eq:obsv-g}
By Cramer's rule each entry of $(sI - A)^{-1}$ is a polynomial of degree at most $n - 1$ divided by $\det (sI - A)$, which has the degree $n$. So each entry of $G$ is a [[rational-function|rational function]] whose numerator has a degree at most that of its denominator. A matrix of such functions is called proper. Engineers call $G$ the transfer function of the system. C6 reaches it with the Laplace transform, and here we do not need that transform: we compare rational matrices by their expansions at infinity.

Let $\rho(A)$ be the largest absolute value of an eigenvalue of $A$. For a real $w$ with $|w| \rho(A) < 1$ the matrix $wA$ has the spectral radius $|w| \rho(A) < 1$, so by @prop:man-neumann $(I - wA)^{-1} = \sum_k w^k A^k$. For $w \ne 0$ put $s = 1/w$. Then $(sI - A)^{-1} = w (I - wA)^{-1}$, and
$$ G(1/w) = D + \sum_{k=0}^{\infty} C A^k B \, w^{k+1} . $$ {#eq:obsv-expansion}
The matrices $h_k = C A^{k-1} B$ for $k \ge 1$ are the **Markov parameters** of the system. They are the coefficients of $G$ at infinity, and by @prop:lsys-exp-derivative they are also the derivatives $\Psi^{(k-1)}(0)$ of the impulse response.

::: proposition prop:obsv-external (Equal behaviour from rest) {lean="none: no Lean tie is planned"}
Let $(A, B, C, D)$ and $(\tilde A, \tilde B, \tilde C, \tilde D)$ be two systems with the same numbers $m$ and $p$ of inputs and outputs, and with the dimensions $n \ge 0$ and $\tilde n \ge 0$. These statements are equivalent:

(a) For each $T > 0$ and each admissible control $u$ on $[0, T]$, the outputs @eq:obsv-zero-start of the two systems are equal on $[0, T]$.

(b) $D = \tilde D$, and $C e^{At} B = \tilde C e^{\tilde A t} \tilde B$ for all $t \ge 0$.

(c) $D = \tilde D$, and $C A^k B = \tilde C \tilde A^k \tilde B$ for all $k \ge 0$.

(d) $G(s) = \tilde G(s)$ for each $s$ that is not an eigenvalue of $A$ or $\tilde A$.

In particular $G(s) = C_2 (sI - A_{22})^{-1} B_2 + D$ with the blocks of @thm:obsv-four-parts: the rational matrix and the Markov parameters depend only on the part that is reached and seen.
:::

::: proof
Write $\Psi(t) = C e^{At} B$ and $\tilde \Psi(t) = \tilde C e^{\tilde A t} \tilde B$, and put $\Delta \Psi = \Psi - \tilde \Psi$ and $\Delta D = D - \tilde D$. For $n = 0$ we read $\Psi = 0$ and $G = D$.

(a) implies (b). Fix $T > 0$ and $v \in \mathbb{R}^m$, and take the constant control $u = v$. By @eq:obsv-zero-start the difference of the two outputs at $t \in [0, T]$ is
$$ \int_0^t \Delta \Psi(r) v \, dr + \Delta D \, v = 0 . $$
At $t = 0$ the integral is $0$, so $\Delta D \, v = 0$ for each $v$, and $\Delta D = 0$. Then $\int_0^t \Delta \Psi(r) v \, dr = 0$ for all $t \in [0, T]$. The integrand is continuous, so the derivative in $t$ gives $\Delta \Psi(t) v = 0$ for $0 < t < T$, and by continuity also at $t = 0$ and $t = T$. This holds for each $v$ and each $T$, so $\Delta \Psi = 0$ on $[0, \infty)$.

(b) implies (a) by @eq:obsv-zero-start.

(b) and (c). By @prop:lsys-exp-derivative, $\Psi$ has the continuous derivatives $\Psi^{(k)}(t) = C A^k e^{At} B$, and likewise $\tilde \Psi$. If $\Delta \Psi = 0$ on $[0, \infty)$, its derivatives vanish on $(0, \infty)$, and $t \to 0$ gives $C A^k B = \tilde C \tilde A^k \tilde B$. Conversely, equal products give equal series $\sum_k t^k C A^k B / k!$.

(c) and (d). Let $\delta > 0$ with $\delta \rho(A) < 1$ and $\delta \rho(\tilde A) < 1$. On the interval $(-\delta, \delta)$ put $\hat G(w) = D + \sum_k C A^k B \, w^{k+1}$, and define $\hat{\tilde G}$ in the same way. By @eq:obsv-expansion, $\hat G(w) = G(1/w)$ and $\hat{\tilde G}(w) = \tilde G(1/w)$ for $0 < |w| < \delta$. If (c) holds, then $\hat G = \hat{\tilde G}$, so $G(s) = \tilde G(s)$ for all real $s$ with $|s| > 1/\delta$. Each entry of $G - \tilde G$ is a rational function, a polynomial divided by $\det(sI - A) \det(sI - \tilde A)$. A polynomial with infinitely many zeros is $0$, so (d) holds. Conversely, let (d) hold. Then $\hat G(w) = \hat{\tilde G}(w)$ for $0 < |w| < \delta$, and at $w = 0$ both series are continuous, so $D = \hat G(0) = \hat{\tilde G}(0) = \tilde D$. The two power series agree on $(-\delta, \delta)$, entry by entry, and by @cor:ps-uniqueness their coefficients agree. So (c) holds.

The last sentence. By @eq:obsv-markov-part the systems $(A, B, C, D)$ and $(A_{22}, B_2, C_2, D)$ satisfy (c), so they satisfy (d).
:::

::: example ex:obsv-cancel (A mode that cancels)
Take the system of the opening question. Since $A$ is in the controller form of @thm:ctrb-companion, $(sI - A)^{-1} b = (1, s)^{\mathsf T} / (s^2 + 3s + 2)$, and
$$ G(s) = \frac{s + 1}{s^2 + 3s + 2} = \frac{s + 1}{(s + 1)(s + 2)} = \frac{1}{s + 2} . $$
The pair $(A, b)$ is controllable, so $R = \mathbb{R}^2$. The rows of $\mathcal{O}(c, A)$ are $(1, 1)$ and $(-2, -2)$, so its rank is $1$, and $N$ is the span of $(1, -1)$. This vector is an eigenvector of $A$ for $-1$. So $V_1 = N$, $n_1 = n_2 = 1$ and $n_3 = n_4 = 0$. Choose $V_2$ as the span of $e_2$, so
$$ S = \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix} , \qquad S^{-1} A S = \begin{bmatrix} -1 & 1 \\ 0 & -2 \end{bmatrix} , $$
with $S^{-1} b = e_2$ and $cS = \begin{bmatrix} 0 & 1 \end{bmatrix}$. The reached and seen part is $A_{22} = -2$, $B_2 = 1$, $C_2 = 1$, with $G(s) = 1/(s + 2)$. The Markov parameters are $(-2)^{k-1}$, that is $1, -2, 4, -8, \dots$. The mode $e^{-t}$ is reached, but the output never shows it.
:::

The proposition compares outputs only from the start $0$. The next example shows that this hypothesis matters.

::: example ex:obsv-external-fails (Equal rational matrices, different outputs)
Take $n = 1$ with $A = 1$, $B = 0$, $C = 1$ and $D = 0$. Then $G = 0$, the rational matrix of the system of dimension $0$ with $D = 0$, and from the start $0$ both systems give $y = 0$ for each control. From the start $x(0) = 1$ the first system gives $y(t) = e^t$, which grows without bound. The part $V_4 = \mathbb{R}$, not reached and seen, does not appear in $G$, and only an experiment from another start shows it.
:::

::: check chk:obsv-external
1. Compute $G(s)$ for $A = \operatorname{diag}(-1, -3)$, $B = (1, 1)$ and $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$. Which part of the four is the second coordinate?
2. Compute the first three Markov parameters of the system of the opening question directly from $c A^k b$.
3. Can a system with $D = 0$ and $G = 0$ be controllable and observable? Of which dimension?
:::
