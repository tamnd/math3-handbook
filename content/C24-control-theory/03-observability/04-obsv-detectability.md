---
title: Tests with eigenvectors, and detectability
---

Two equal masses hang on two equal springs, and they do not touch each other. A sensor measures only the sum $x_1 + x_3$ of the two positions, where $x_2 = x_1'$ and $x_4 = x_3'$. If the masses swing against each other, with $x_3 = -x_1$, the sensor shows $0$ for all time. So the pair is not observable, and the unseen motion goes on for ever. This section finds such motions with eigenvectors, and it asks a weaker question: does each motion that the sensor cannot see die out?

## The test of Hautus

The matrices $A$ and $C$ are real, but their eigenvalues can be complex, and so can the eigenvectors. In the example above $A$ has the eigenvalues $\pm i$ and no real eigenvector at all. So the test must allow complex vectors. The subspace $N = N(C, A)$ is real. Its complex span is the set
$$ N_{\mathbb{C}} = \{ v + i w : v, w \in N \} \subseteq \mathbb{C}^n . $$
Let $v_1, \dots, v_d$ be a basis of $N$ and $V$ the real $n \times d$ matrix with these columns. Since $AN \subseteq N$, each $A v_j$ is a real combination of $v_1, \dots, v_d$, so $AV = V A_N$ for exactly one real $d \times d$ matrix $A_N$. This is the matrix of $A$ on $N$. Another basis of $N$ gives a [[similar-matrices|similar]] matrix, so the eigenvalues of $A_N$ depend only on $(C, A)$. For $d = 0$ the matrix $A_N$ is empty and has no eigenvalues.

::: proposition prop:obsv-hautus (Hautus test for observability) {lean="none: no Lean tie is planned"}
Let $\lambda \in \mathbb{C}$. These statements are equivalent:

(a) The complex $(n + p) \times n$ matrix $\begin{bmatrix} \lambda I - A \\ C \end{bmatrix}$ has a rank less than $n$.

(b) There is a vector $z \in \mathbb{C}^n$, $z \ne 0$, with $Az = \lambda z$ and $Cz = 0$.

(c) The number $\lambda$ is an eigenvalue of $A_N$.

Each $z$ as in (b) lies in $N_{\mathbb{C}}$, and $N_{\mathbb{C}}$ is the complex kernel of $\mathcal{O}(C, A)$. The pair $(C, A)$ is observable if and only if no eigenvector of $A$, real or complex, lies in $\ker C$, that is, if and only if the matrix in (a) has the rank $n$ for each eigenvalue $\lambda$ of $A$.
:::

::: proof
(a) and (b). The columns of the matrix in (a) are dependent over $\mathbb{C}$ exactly when some $z \ne 0$ has $(\lambda I - A) z = 0$ and $Cz = 0$.

The complex kernel. Let $z = v + iw$ with real $v$ and $w$. The matrix $\mathcal{O}(C, A)$ is real, so $\mathcal{O}(C, A) z = \mathcal{O}(C, A) v + i \, \mathcal{O}(C, A) w$ is $0$ if and only if both real vectors $\mathcal{O}(C, A) v$ and $\mathcal{O}(C, A) w$ are $0$, that is, if and only if $v, w \in N$. So the complex kernel of $\mathcal{O}(C, A)$ is $N_{\mathbb{C}}$. Let $z$ be as in (b). Then $CA^k z = \lambda^k C z = 0$ for each $k$, so $z \in N_{\mathbb{C}}$.

(b) and (c). The columns of $V$ are independent over $\mathbb{C}$ too: if $V(a + ib) = 0$ with real $a$ and $b$, then $Va = 0$ and $Vb = 0$, so $a = b = 0$. They span $N_{\mathbb{C}}$, so each $z \in N_{\mathbb{C}}$ is $z = V \xi$ for exactly one $\xi \in \mathbb{C}^d$. Let $z$ be as in (b). Then $z = V \xi$ with $\xi \ne 0$, and $V A_N \xi = A V \xi = \lambda V \xi$. Since $V$ is injective, $A_N \xi = \lambda \xi$, so (c) holds. Conversely, let $A_N \xi = \lambda \xi$ with $\xi \ne 0$, and put $z = V \xi \ne 0$. Then $Az = V A_N \xi = \lambda z$, and $z \in N_{\mathbb{C}} \subseteq \ker C$ because $C$ is the first block of $\mathcal{O}(C, A)$.

The last statement. By @thm:obsv-kalman, $(C, A)$ is observable if and only if $d = 0$. If $d \ge 1$, the characteristic polynomial of $A_N$ has a complex zero $\lambda$, and (c) gives an eigenvector of $A$ in $\ker C$. If $d = 0$, then $A_N$ has no eigenvalue, and by (c) no eigenvector of $A$ lies in $\ker C$. An eigenvector in $\ker C$ for $\lambda$ is a vector as in (b), so it exists exactly when the rank in (a) is less than $n$.
:::

By @thm:obsv-duality the proposition is also the test of Hautus for controllability (@thm:ctrb-hautus), applied to the dual pair $(A^{\mathsf T}, C^{\mathsf T})$: a row vector $q$ with $q A^{\mathsf T} = \lambda q$ and $q C^{\mathsf T} = 0$ is the transpose of a vector $z$ as in (b). The proof above gives more: the eigenvalues of rank loss are the eigenvalues of $A_N$, the motions that the output cannot see.

## Detectability

::: definition def:obsv-detectable (Detectable pair) {lean="none: no Lean tie is planned"}
The pair $(C, A)$ is detectable if each solution of $x' = Ax$ with $Cx(t) = 0$ for all $t \ge 0$ satisfies $x(t) \to 0$ as $t \to \infty$. This property is the **detectability** of the pair.
:::

For the system @eq:obsv-system the condition reads: $u = 0$ and $y = 0$ on $[0, \infty)$ imply $x(t) \to 0$. Each observable pair is detectable, because then $y = 0$ forces $x^0 = 0$. A detectable pair can still hide motions, but only motions that die out by themselves. Then an estimate of the state, built from the output, can still converge, and the next chapters use this.

::: theorem thm:obsv-detectable (Detectability by eigenvalues) {lean="none: no Lean tie is planned"}
These statements are equivalent:

(a) The pair $(C, A)$ is detectable.

(b) The complex matrix $\begin{bmatrix} \lambda I - A \\ C \end{bmatrix}$ has the rank $n$ for each $\lambda \in \mathbb{C}$ with $\operatorname{Re} \lambda \ge 0$.

(c) Each eigenvalue of $A_N$ has a negative real part.

For $N = 0$ all three statements hold.
:::

::: proof
(b) and (c) are equivalent by @prop:obsv-hautus: the rank is less than $n$ exactly at the eigenvalues of $A_N$.

Let $x$ be a solution of $x' = Ax$ with $x(0) = x^0$, so $x(t) = e^{At} x^0$. By @thm:obsv-kalman, applied for each $T > 0$, the output $C e^{At} x^0$ is $0$ on $[0, \infty)$ if and only if $x^0 \in N$. So (a) says: $e^{At} x^0 \to 0$ for each $x^0 \in N$.

If $d = 0$, then $N = 0$, only the solution $0$ has the output $0$, and (a) holds. The matrix $A_N$ has no eigenvalue, so (c) holds too. Let $d \ge 1$. From $AV = V A_N$ we get $A^k V = V A_N^k$ by induction, and the series of the exponential gives $e^{At} V = V e^{A_N t}$. Each $x^0 \in N$ is $V \xi$ for exactly one $\xi \in \mathbb{R}^d$, and then
$$ e^{At} x^0 = V e^{A_N t} \xi . $$
The map $\xi \mapsto V \xi$ is linear and injective, so there is a $c > 0$ with $|\xi| \le c |V \xi|$ for all $\xi$. Hence $e^{At} x^0 \to 0$ if and only if $e^{A_N t} \xi \to 0$. So (a) holds if and only if $e^{A_N t} \xi \to 0$ for each $\xi \in \mathbb{R}^d$. Apply this to the unit vectors: (a) holds if and only if $e^{A_N t} \to 0$, that is, if and only if the system $\xi' = A_N \xi$ is stable. By @cor:jor-stability this holds if and only if each eigenvalue of $A_N$ has a negative real part.
:::

::: example ex:obsv-springs (Two equal springs and their sum)
Take the state $x = (x_1, x_2, x_3, x_4)$ with $x_1'' = -x_1$, $x_3'' = -x_3$, $x_2 = x_1'$ and $x_4 = x_3'$, and the output $y = x_1 + x_3$. With $J = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ the matrix $A$ has the blocks $J$ and $J$ on its diagonal, and $C = \begin{bmatrix} 1 & 0 & 1 & 0 \end{bmatrix}$. Then
$$ \mathcal{O}(C, A) = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & -1 & 0 \\ 0 & -1 & 0 & -1 \end{bmatrix} , $$
with the rank $2$. Its kernel $N$ has the basis $v_1 = (1, 0, -1, 0)$ and $v_2 = (0, 1, 0, -1)$, the motions against each other. Since $A v_1 = -v_2$ and $A v_2 = v_1$,
$$ A_N = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} , $$
with the eigenvalues $\pm i$. The vector $z = v_1 + i v_2 = (1, i, -1, -i)$ satisfies $Az = iz$ and $Cz = 0$. The matrix of @prop:obsv-hautus has the rank $3$ at $\lambda = \pm i$, and the pair is not observable. The real parts of $\pm i$ are $0$, so by @thm:obsv-detectable the pair is not detectable either. Indeed $x_1 = \cos t$, $x_3 = -\cos t$ gives $y = 0$ and does not die out.
:::

The example also shows why the test needs complex vectors. Here $A$ has no real eigenvector, because its eigenvalues $\pm i$ are not real. A test that looks only at real eigenvectors in $\ker C$ finds none, and it would call the pair observable.

::: example ex:obsv-friction (A detectable pair that is not observable)
Now let the second mass have friction, $x_3'' = -x_3 - x_3'$, and let the sensor measure only $y = x_1$. Then $A$ has the blocks $J$ and $\begin{bmatrix} 0 & 1 \\ -1 & -1 \end{bmatrix}$ on its diagonal, and $C = e_1^{\mathsf T}$. The rows $C$, $CA$, $CA^2$, $CA^3$ are $e_1^{\mathsf T}$, $e_2^{\mathsf T}$, $-e_1^{\mathsf T}$, $-e_2^{\mathsf T}$, so the rank is $2$ and $N$ is the span of $e_3$ and $e_4$. On $N$ the matrix is $A_N = \begin{bmatrix} 0 & 1 \\ -1 & -1 \end{bmatrix}$, with the characteristic polynomial $\lambda^2 + \lambda + 1$ and the eigenvalues $(-1 \pm i\sqrt{3})/2$. Their real parts are $-1/2$, so the pair is detectable and not observable. The sensor never sees the second mass, but that mass comes to rest by itself.
:::

::: check chk:obsv-detectability
1. Let $A = \operatorname{diag}(-1, 2)$. Is $(C, A)$ observable, and is it detectable, for $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$ and for $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$?
2. For the car with $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$ of @ex:obsv-speed-only, compute the rank of the matrix of @prop:obsv-hautus at $\lambda = 0$. Is the pair detectable?
3. Find a real $2 \times 2$ matrix $A$ and a row $C$ such that $A$ has no real eigenvalue and $(C, A)$ is not observable.
:::
