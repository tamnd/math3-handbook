---
title: Minimal realizations
---

The system of @ex:obsv-cancel has the state dimension $2$, but its rational matrix $1/(s + 2)$ is also the rational matrix of the system $x' = -2x + u$, $y = x$ of dimension $1$. Given a rational matrix $G$, which systems have it, and how small can they be? This section shows that each proper rational matrix comes from a system, and that the smallest systems are exactly the controllable and observable ones. Any two of them differ only by a change of coordinates.

## Each proper rational matrix has a realization

A system $(A, B, C, D)$ is a realization of a $p \times m$ matrix $G$ of rational functions if $G(s) = C(sI - A)^{-1} B + D$ for all $s \in \mathbb{C}$ outside a finite set. By @eq:obsv-g each realization gives a proper $G$. The converse holds too. For a proper rational function the limit at infinity exists, and we write $G(\infty)$ for the matrix of these limits.

::: proposition prop:obsv-realization (Realization of a proper rational matrix) {lean="none: no Lean tie is planned"}
Let $G$ be a $p \times m$ matrix whose entries are proper rational functions with real coefficients. Then $G$ has a realization with real matrices. One realization is built as follows. Let $D = G(\infty)$. If $G = D$, take $n = 0$. Otherwise let $d(s) = s^r + a_{r-1} s^{r-1} + \dots + a_0$ be a monic common denominator of the entries of $G - D$, and write
$$ G(s) - D = \frac{N_0 + N_1 s + \dots + N_{r-1} s^{r-1}}{d(s)} $$ {#eq:obsv-numerator}
with real $p \times m$ matrices $N_j$. Put $n = rm$ and, with blocks of the size $m \times m$,
$$ A = \begin{bmatrix} 0 & I & & \\ & \ddots & \ddots & \\ & & 0 & I \\ -a_0 I & -a_1 I & \cdots & -a_{r-1} I \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ \vdots \\ 0 \\ I \end{bmatrix} , $$ {#eq:obsv-block-companion}
and $C = \begin{bmatrix} N_0 & N_1 & \cdots & N_{r-1} \end{bmatrix}$.
:::

::: proof
Each entry of $G$ is $q/e$ with real polynomials and $\deg q \le \deg e$, so its limit at infinity is the quotient of the leading coefficients if the degrees are equal, and $0$ otherwise. So $D$ is real. Each entry of $G - D$ is then a quotient $q'/e$ with $\deg q' < \deg e$. Let $d$ be the monic product of the denominators $e$ of all entries; it has real coefficients. Multiply the numerator and the denominator of each entry by the product of the other denominators. Each entry becomes a real polynomial of degree less than $r = \deg d$, divided by $d$. Collect the coefficients of $s^j$ in the matrix $N_j$. This gives @eq:obsv-numerator.

Let $X(s)$ be the $rm \times m$ matrix with the blocks $I, sI, \dots, s^{r-1} I$. For each block row $i < r$ of $(sI - A) X(s)$ we get $s \cdot s^{i-1} I - s^i I = 0$. The last block row is
$$ s \cdot s^{r-1} I + a_0 I + a_1 s I + \dots + a_{r-1} s^{r-1} I = d(s) I . $$
So $(sI - A) X(s) = d(s) B$. If $s$ is not an eigenvalue of $A$ and $d(s) \ne 0$, then $(sI - A)^{-1} B = X(s) / d(s)$, and
$$ C (sI - A)^{-1} B = \frac{N_0 + N_1 s + \dots + N_{r-1} s^{r-1}}{d(s)} = G(s) - D . $$
Only finitely many $s$ are left out, so $(A, B, C, D)$ is a realization of $G$.
:::

For $m = p = 1$ the matrix $A$ is the companion matrix of $d$, and $(A, B)$ is the controller form of @thm:ctrb-companion. For $m > 1$ the realization has the dimension $rm$, and it is often too large, as @ex:obsv-two-entries shows.

## The least dimension

A realization of $G$ is a **minimal realization** if no realization of $G$ has a smaller dimension. For a realization of dimension $n$ and for $K \ge 1$ let $\mathcal{O}_K$ be the matrix with the blocks $C, CA, \dots, CA^{K-1}$, and let $\mathcal{C}_K = [B, AB, \dots, A^{K-1} B]$. By @prop:obsv-external the Markov parameters $h_k = CA^{k-1} B$ depend only on $G$, and so does the $Kp \times Km$ matrix
$$ H_{K,K} = \mathcal{O}_K \mathcal{C}_K , $$ {#eq:obsv-factor}
whose block at the place $(i, j)$ is $C A^{i + j - 2} B = h_{i + j - 1}$.

::: theorem thm:obsv-minimal (Minimal realizations) {lean="none: no Lean tie is planned"}
Let $(A, B, C, D)$ be a realization of $G$ of dimension $n$.

1. It is minimal if and only if $(A, B)$ is controllable and $(C, A)$ is observable.
2. Let $(\tilde A, \tilde B, \tilde C, \tilde D)$ be a second minimal realization of $G$. Then $\tilde D = D$, and there is exactly one invertible matrix $T$, even among the complex matrices, with
$$ \tilde A = T A T^{-1} , \qquad \tilde B = T B , \qquad \tilde C = C T^{-1} . $$ {#eq:obsv-similar}
This matrix $T$ is real.
:::

The proof has four steps.

1. If the realization is not controllable or not observable, the part of @thm:obsv-four-parts that is reached and seen realizes $G$ with a smaller dimension.
2. If it is controllable and observable, then $H_{n,n}$ has the rank $n$, and $H_{n,n}$ depends only on $G$, so no realization of $G$ is smaller.
3. For two controllable and observable realizations, $T = (\tilde{\mathcal{O}}_n^{\mathsf T} \tilde{\mathcal{O}}_n)^{-1} \tilde{\mathcal{O}}_n^{\mathsf T} \mathcal{O}_n$ satisfies $T \mathcal{C}_n = \tilde{\mathcal{C}}_n$, and the shifted products give @eq:obsv-similar.
4. Since $\mathcal{C}_n$ has the rank $n$, the equation $T \mathcal{C}_n = \tilde{\mathcal{C}}_n$ fixes $T$.

::: proof
*Step 1.* Let $(A, B)$ be not controllable or $(C, A)$ be not observable. Then $R \ne \mathbb{R}^n$ or $N \ne 0$. In @thm:obsv-four-parts the size of $A_{22}$ is $n_2 = \dim R - \dim (R \cap N)$. If $R \ne \mathbb{R}^n$, then $n_2 \le \dim R < n$. If $R = \mathbb{R}^n$ and $N \ne 0$, then $R \cap N = N$ and $n_2 = n - \dim N < n$. By @prop:obsv-external the system $(A_{22}, B_2, C_2, D)$ of dimension $n_2$ has the same rational matrix. So the realization is not minimal.

*Step 2.* Let $(A, B)$ be controllable and $(C, A)$ observable, and let $(\tilde A, \tilde B, \tilde C, \tilde D)$ be any realization of $G$, of dimension $\tilde n$. If $n = 0$ there is nothing to prove. By @prop:obsv-external, $CA^k B = \tilde C \tilde A^k \tilde B$ for all $k$, so $\mathcal{O}_n \mathcal{C}_n = \tilde{\mathcal{O}}_n \tilde{\mathcal{C}}_n$, since both sides have the blocks $h_{i + j - 1}$. Here $\mathcal{O}_n = \mathcal{O}(C, A)$ has the rank $n$, so it is injective. Also $\mathcal{C}_n = \mathcal{C}(A, B)$ has the rank $n$, so its image is $\mathbb{R}^n$. Hence the image of $\mathcal{O}_n \mathcal{C}_n$ is $\mathcal{O}_n (\mathbb{R}^n)$, of dimension $n$. The matrix $\tilde{\mathcal{O}}_n \tilde{\mathcal{C}}_n$ factors through $\mathbb{R}^{\tilde n}$, so its rank is at most $\tilde n$, and $n \le \tilde n$. With Step 1 this proves part 1.

*Step 3.* Let both realizations be minimal. By part 1 both are controllable and observable, and they have the same dimension $n$. By @prop:obsv-external, $\tilde D = D$. If $n = 0$, nothing more is to be shown, so let $n \ge 1$. Write $\mathcal{O} = \mathcal{O}_n$, $\mathcal{C} = \mathcal{C}_n$ and likewise with tildes. As in Step 2, $\mathcal{O} \mathcal{C} = \tilde{\mathcal{O}} \tilde{\mathcal{C}}$. The matrix $\tilde{\mathcal{O}}^{\mathsf T} \tilde{\mathcal{O}}$ is invertible: if $\tilde{\mathcal{O}}^{\mathsf T} \tilde{\mathcal{O}} x = 0$, then $|\tilde{\mathcal{O}} x|^2 = 0$ and $x = 0$. So $L = (\tilde{\mathcal{O}}^{\mathsf T} \tilde{\mathcal{O}})^{-1} \tilde{\mathcal{O}}^{\mathsf T}$ satisfies $L \tilde{\mathcal{O}} = I$. In the same way $Q = \mathcal{C}^{\mathsf T} (\mathcal{C} \mathcal{C}^{\mathsf T})^{-1}$ satisfies $\mathcal{C} Q = I$. Put $T = L \mathcal{O}$, a real $n \times n$ matrix. Then
$$ T \mathcal{C} = L \mathcal{O} \mathcal{C} = L \tilde{\mathcal{O}} \tilde{\mathcal{C}} = \tilde{\mathcal{C}} . $$
Next, $\mathcal{O} \mathcal{C} = \tilde{\mathcal{O}} \tilde{\mathcal{C}} = \tilde{\mathcal{O}} T \mathcal{C}$, and multiplication by $Q$ on the right gives $\mathcal{O} = \tilde{\mathcal{O}} T$. Since $\mathcal{O}$ has the rank $n$, so has $T$, and $T$ is invertible.

The block at the place $(i, j)$ of $\mathcal{O} A \mathcal{C}$ is $CA^{i + j - 1} B = h_{i + j}$, so $\mathcal{O} A \mathcal{C} = \tilde{\mathcal{O}} \tilde A \tilde{\mathcal{C}}$ as well. Insert $\mathcal{O} = \tilde{\mathcal{O}} T$ and $\tilde{\mathcal{C}} = T \mathcal{C}$:
$$ \tilde{\mathcal{O}} \, T A \, \mathcal{C} = \tilde{\mathcal{O}} \, \tilde A T \, \mathcal{C} . $$
Multiply by $L$ on the left and by $Q$ on the right: $TA = \tilde A T$. The first block column of $T \mathcal{C} = \tilde{\mathcal{C}}$ says $TB = \tilde B$, and the first block row of $\mathcal{O} = \tilde{\mathcal{O}} T$ says $C = \tilde C T$. This is @eq:obsv-similar.

*Step 4.* Let a complex invertible $T'$ satisfy @eq:obsv-similar. Then $T' A^k B = \tilde A^k T' B = \tilde A^k \tilde B$ for each $k$, so $T' \mathcal{C} = \tilde{\mathcal{C}} = T \mathcal{C}$. Multiply by $Q$ on the right: $T' = T$.
:::

So the state of a minimal realization is not a free choice of the modeller. The behaviour from rest fixes it up to a change of coordinates, and the change of coordinates is unique.

::: example ex:obsv-two-entries (Two entries with two denominators)
Take $G(s) = \begin{bmatrix} 1/(s + 1) & 1/(s + 2) \end{bmatrix}$, with $p = 1$ and $m = 2$. Here $D = 0$, $d(s) = (s + 1)(s + 2) = s^2 + 3s + 2$, and the numerator is $\begin{bmatrix} s + 2 & s + 1 \end{bmatrix} = N_0 + N_1 s$ with $N_0 = \begin{bmatrix} 2 & 1 \end{bmatrix}$ and $N_1 = \begin{bmatrix} 1 & 1 \end{bmatrix}$. @prop:obsv-realization gives the realization of dimension $4$
$$ A = \begin{bmatrix} 0 & I \\ -2I & -3I \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ I \end{bmatrix} , \qquad C = \begin{bmatrix} 2 & 1 & 1 & 1 \end{bmatrix} , $$
with $2 \times 2$ blocks. The system with $A' = \operatorname{diag}(-1, -2)$, $B' = I$ and $C' = \begin{bmatrix} 1 & 1 \end{bmatrix}$ has the same $G$. It is controllable since $B' = I$, and observable since $\mathcal{O}(C', A')$ has the rows $(1, 1)$ and $(-1, -2)$ and the determinant $-1$. By @thm:obsv-minimal it is minimal, so the least dimension is $2$. The realization of dimension $4$ is controllable, so it must fail to be observable: its observability matrix has the rank $2$.
:::

::: example ex:obsv-two-forms (Two minimal realizations and the matrix between them)
The function $1/((s + 1)(s + 2))$ has the realization $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$, $b = e_2$, $c = \begin{bmatrix} 1 & 0 \end{bmatrix}$ by @prop:obsv-realization, and the realization $\tilde A = \operatorname{diag}(-1, -2)$, $\tilde b = (1, 1)$, $\tilde c = \begin{bmatrix} 1 & -1 \end{bmatrix}$, since $1/(s + 1) - 1/(s + 2) = 1/((s + 1)(s + 2))$. Both have the dimension $2$, and both are controllable and observable. Here $\mathcal{O}(c, A) = I$, and $\mathcal{O}(\tilde c, \tilde A)$ has the rows $(1, -1)$ and $(-1, 2)$. The proof gives $T = \tilde{\mathcal{O}}^{-1} \mathcal{O}$, so
$$ T = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix} , \qquad T^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix} . $$
Check: $T b = (1, 1) = \tilde b$, $c T^{-1} = \begin{bmatrix} 1 & -1 \end{bmatrix} = \tilde c$, and $T A T^{-1} = \operatorname{diag}(-1, -2) = \tilde A$. The columns of $T^{-1}$ are eigenvectors of $A$ for $-1$ and $-2$.
:::

Without minimality both conclusions of part 2 fail.

::: example ex:obsv-not-similar (Realizations that are not minimal)
The systems $\bigl( \operatorname{diag}(-2, -1), e_1, \begin{bmatrix} 1 & 0 \end{bmatrix} \bigr)$ and $\bigl( \operatorname{diag}(-2, 5), (1, 1), \begin{bmatrix} 1 & 0 \end{bmatrix} \bigr)$ both have the rational function $1/(s + 2)$ and the dimension $2$. The first one is not controllable, and the second one is not observable. Their matrices $A$ have different eigenvalues, so no $T$ connects them. Also, for the first system and itself, each $T = \operatorname{diag}(1, \tau)$ with $\tau \ne 0$ satisfies @eq:obsv-similar, so $T$ is not unique.
:::

::: check chk:obsv-minimal
1. The systems $(1, 1, 3, 0)$ and $(1, 3, 1, 0)$ of dimension $1$ both realize $3/(s - 1)$. Find the matrix $T$ of @thm:obsv-minimal.
2. Write the realization of @prop:obsv-realization for $G(s) = (2s + 3)/(s^2 + 3s + 2) + 1$. Is it minimal?
3. Let $(A, B, C, D)$ be a minimal realization. Which invertible matrices $T$ satisfy $TAT^{-1} = A$, $TB = B$ and $CT^{-1} = C$?
:::
