---
title: Duality
---

Put the two rank tests side by side. Chapter 2 asks for the rank $n$ of $[B, AB, \dots, A^{n-1} B]$, and @sec:obsv-observability asks for the rank $n$ of the matrix with the blocks $C, CA, \dots, CA^{n-1}$. Transpose the first matrix. Its blocks become $B^{\mathsf T}, B^{\mathsf T} A^{\mathsf T}, \dots, B^{\mathsf T} (A^{\mathsf T})^{n-1}$, and this is the second matrix for the pair $(B^{\mathsf T}, A^{\mathsf T})$. So each test is the other test in disguise. This section makes the link precise, also for the Gramians and for the energy of controls.

## Two pairs with one rank

For $T > 0$ let $L^2(0, T; \mathbb{R}^m)$ carry the inner product $\langle u, v \rangle = \int_0^T u(t)^{\mathsf T} v(t) \, dt$, as in @thm:ctrb-energy. It is a [[hilbert-space|Hilbert space]]. Define the linear map $F : L^2(0, T; \mathbb{R}^m) \to \mathbb{R}^n$ by
$$ F u = \int_0^T e^{A(T - t)} B u(t) \, dt . $$ {#eq:obsv-input-map}
By the variation of constants, $Fu$ is the state at the time $T$ of the solution of $x' = Ax + Bu$ with $x(0) = 0$. We write $W_T$ for the controllability Gramian of $(A, B)$ (@def:ctrb-gramian) and $M_T(C, A)$ for the observability Gramian of a pair $(C, A)$, when we must name the pair.

::: theorem thm:obsv-duality (Duality of controllability and observability) {lean="none: no Lean tie is planned"}
Let $A$ be $n \times n$, let $B$ be $n \times m$, and let $T > 0$.

1. $\mathcal{C}(A, B)^{\mathsf T} = \mathcal{O}(B^{\mathsf T}, A^{\mathsf T})$ and $W_T = M_T(B^{\mathsf T}, A^{\mathsf T})$. So $(A, B)$ is controllable if and only if $(B^{\mathsf T}, A^{\mathsf T})$ is observable, and $\operatorname{im} \mathcal{C}(A, B)$ is the orthogonal complement of $N(B^{\mathsf T}, A^{\mathsf T})$.
2. The map $F$ of @eq:obsv-input-map is linear and bounded. Its adjoint $F^* : \mathbb{R}^n \to L^2(0, T; \mathbb{R}^m)$ is $(F^* p)(t) = B^{\mathsf T} e^{A^{\mathsf T}(T - t)} p$, and $F F^* = W_T$.
3. $F$ is onto if and only if there is a number $c$ such that each $p \in \mathbb{R}^n$ satisfies
$$ |p|^2 \le c \int_0^T \bigl| B^{\mathsf T} e^{A^{\mathsf T} t} p \bigr|^2 \, dt . $$ {#eq:obsv-inequality}
In this case the least such $c$ is $1 / \lambda_{\min}(W_T)$, and it is the largest least energy $d^{\mathsf T} W_T^{-1} d$ of a control that steers $0$ to a unit vector $d$ in the time $T$.
:::

::: proof
*Part 1.* The transpose of the block $A^k B$ is $B^{\mathsf T} (A^{\mathsf T})^k$, so the block columns of $\mathcal{C}(A, B)$ become the block rows of $\mathcal{O}(B^{\mathsf T}, A^{\mathsf T})$. In @eq:obsv-gramian put $C = B^{\mathsf T}$ and replace $A$ by $A^{\mathsf T}$. The integrand becomes $e^{At} B B^{\mathsf T} e^{A^{\mathsf T} t}$, the integrand of @eq:ctrb-gramian. A matrix and its transpose have the same rank, so $\operatorname{rank} \mathcal{C}(A, B) = n$ if and only if $\operatorname{rank} \mathcal{O}(B^{\mathsf T}, A^{\mathsf T}) = n$. By @thm:ctrb-kalman and @thm:obsv-kalman this says that $(A, B)$ is controllable if and only if $(B^{\mathsf T}, A^{\mathsf T})$ is observable. The image of a matrix is the orthogonal complement of the kernel of its transpose, and the kernel of $\mathcal{O}(B^{\mathsf T}, A^{\mathsf T})$ is $N(B^{\mathsf T}, A^{\mathsf T})$.

*Part 2.* The entries of $e^{A(T - t)} B$ are continuous on $[0, T]$, so their absolute values have a common bound $k$. Hölder's inequality (@thm:lsp-holder) with the exponents $2$ and $2$ gives $\int_0^T |u| \le \sqrt{T} \lVert u \rVert_2$, so the integral in @eq:obsv-input-map exists and $|Fu| \le k n m \sqrt{T} \lVert u \rVert_2$. For $p \in \mathbb{R}^n$ and $u \in L^2(0, T; \mathbb{R}^m)$,
$$ p^{\mathsf T} F u = \int_0^T p^{\mathsf T} e^{A(T - t)} B u(t) \, dt = \int_0^T \bigl( B^{\mathsf T} e^{A^{\mathsf T}(T - t)} p \bigr)^{\mathsf T} u(t) \, dt = \langle F^* p, u \rangle , $$
with $F^* p$ as stated. This function is continuous, so it lies in $L^2$, and $F^*$ is the adjoint of $F$. Then
$$ F F^* p = \int_0^T e^{A(T - t)} B B^{\mathsf T} e^{A^{\mathsf T}(T - t)} p \, dt = \int_0^T e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} p \, ds = W_T p , $$
by the substitution $s = T - t$, which maps $[0, T]$ onto itself and turns $e^{A^{\mathsf T}(T - t)}$ into $e^{A^{\mathsf T} s}$.

*Part 3.* The same substitution gives
$$ \lVert F^* p \rVert_2^2 = \int_0^T \bigl| B^{\mathsf T} e^{A^{\mathsf T}(T - t)} p \bigr|^2 \, dt = \int_0^T \bigl| B^{\mathsf T} e^{A^{\mathsf T} s} p \bigr|^2 \, ds = p^{\mathsf T} W_T p , $$ {#eq:obsv-dual-energy}
so the right side of @eq:obsv-inequality is $c \, p^{\mathsf T} W_T p$. By Part 2, $Fu$ is the state that $u$ reaches from $0$, so by @thm:ctrb-image the image of $F$ is $\operatorname{im} W_T$.

Let $F$ be onto. Then $\operatorname{im} W_T = \mathbb{R}^n$, so the symmetric matrix $W_T$ is invertible, and its eigenvalues are positive since it is positive semidefinite. By the theorem of Rayleigh (@thm:rayleigh), $p^{\mathsf T} W_T p \ge \lambda_{\min}(W_T) |p|^2$, so @eq:obsv-inequality holds with $c = 1 / \lambda_{\min}(W_T)$. For a unit eigenvector $v$ of $\lambda_{\min}(W_T)$ the inequality reads $1 \le c \lambda_{\min}(W_T)$, so no smaller $c$ works.

Conversely, let @eq:obsv-inequality hold with some $c$. If $W_T p = 0$, then $p^{\mathsf T} W_T p = 0$, so $|p|^2 \le 0$ and $p = 0$. So $W_T$ is invertible, and $F$ is onto.

For the energy, take $x^0 = 0$ and $x^1 = d$ in @thm:ctrb-energy. The least energy of a control that steers $0$ to $d$ in the time $T$ is $d^{\mathsf T} W_T^{-1} d$. The eigenvalues of $W_T^{-1}$ are the inverses of those of $W_T$, so its largest eigenvalue is $1 / \lambda_{\min}(W_T)$. By @thm:rayleigh the largest value of $d^{\mathsf T} W_T^{-1} d$ on the unit sphere is this eigenvalue.
:::

The correspondence of Part 1 is the **duality of controllability and observability**. It turns each statement about one property into a statement about the other: the pair $(C, A)$ is observable if and only if $(A^{\mathsf T}, C^{\mathsf T})$ is controllable, and $M_T(C, A)$ is the controllability Gramian of $(A^{\mathsf T}, C^{\mathsf T})$. The dual pair $(B^{\mathsf T}, A^{\mathsf T})$ has the output $B^{\mathsf T} e^{A^{\mathsf T} t} p$ from the start $p$, so @eq:obsv-inequality bounds a start by the energy of its output. An inequality of this kind is an **observability inequality**. This duality is a statement about a pair of matrices and its transpose, and it stays apart from the dualities of dual spaces and dual problems in A2, C4 and C17.

When $F$ is not onto, the inequality fails for each $c$. Then $\operatorname{im} W_T \ne \mathbb{R}^n$, and each $p \ne 0$ in $\ker W_T$, the orthogonal complement of $\operatorname{im} W_T$, has $p^{\mathsf T} W_T p = 0 < c^{-1} |p|^2$. Such a $p$ is a direction that the controls cannot reach, and the dual output from the start $p$ is $0$. Part 3 is the form of the theorem that survives in infinite dimension, where no rank test exists. Chapter 12 proves an inequality of this kind for a vibrating string.

::: example ex:obsv-double-integrator-dual (The double integrator and its dual)
Take $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and $B = e_2$. By @ex:ctrb-double-integrator,
$$ W_1 = \begin{bmatrix} 1/3 & 1/2 \\ 1/2 & 1 \end{bmatrix} , \qquad W_1^{-1} = \begin{bmatrix} 12 & -6 \\ -6 & 4 \end{bmatrix} . $$
The dual pair is $B^{\mathsf T} = \begin{bmatrix} 0 & 1 \end{bmatrix}$ and $A^{\mathsf T} = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$, and $e^{A^{\mathsf T} t} = I + t A^{\mathsf T}$. So the dual output is $B^{\mathsf T} e^{A^{\mathsf T} t} p = t p_1 + p_2$, and
$$ \int_0^1 (t p_1 + p_2)^2 \, dt = \tfrac13 p_1^2 + p_1 p_2 + p_2^2 = p^{\mathsf T} W_1 p . $$
The trace of $W_1$ is $4/3$ and its determinant is $1/12$, so its eigenvalues are $(4 \pm \sqrt{13})/6$. The least $c$ in @eq:obsv-inequality is
$$ c = \frac{6}{4 - \sqrt{13}} = 8 + 2 \sqrt{13} \approx 15.211 . $$
To reach the place $1$ at rest costs the energy $12$, and to reach the speed $1$ at the place $0$ costs $4$. The worst unit target is the eigenvector $d \approx (0.8817, -0.4719)$ of the least eigenvalue: a place ahead and a speed backward. It costs the energy $15.211$. $W_1$ is the matrix $M_1$ of @ex:obsv-car with both rows and both columns swapped, so it has the same eigenvalues: $c$ is the square of the bound $3.900$ of @ex:obsv-car-error.
:::

::: example ex:obsv-dual-fails (A push on the place)
Take the same $A$ with $B = e_1$, a push that acts on the place. Then $AB = 0$, so $\mathcal{C}(A, B)$ has the rank $1$ and the pair is not controllable. Here $e^{A(T - t)} e_1 = e_1$, so $Fu = e_1 \int_0^T u \, dt$ and $\operatorname{im} F$ is the span of $e_1$. The dual output is $e_1^{\mathsf T} e^{A^{\mathsf T} t} p = p_1$. For $p = e_2$ it is $0$, and @eq:obsv-inequality would say $1 \le 0$. No control changes the speed, and no output of the dual pair shows the second coordinate.
:::

::: check chk:obsv-duality
1. Write the dual pair of the satellite with the station that measures the distance, from @sec:obsv-opening. Which property of the dual pair fails?
2. Use $W_1^{-1}$ of @ex:obsv-double-integrator-dual to compute the least energy that steers $0$ to $(1, 1)$ in the time $1$.
3. Let $(C, A)$ be observable and $T > 0$. What is the least $c$ with $|z|^2 \le c \int_0^T |C e^{At} z|^2 \, dt$ for all $z$?
:::
