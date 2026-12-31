---
title: A model from data
---

An experiment gives the response of a system with one input and one output to a short strong push, sampled as the numbers $h_1, h_2, h_3, \dots$. Which sequences come from a system in this way, and what is the least dimension of such a system? The answer uses the matrices $H_{K,K}$ of @eq:obsv-factor.

## The rank test

Let $h_1, h_2, \dots$ be real $p \times m$ matrices. For $r, s \ge 1$ the **block Hankel matrix** $H_{r,s}$ is the $rp \times sm$ matrix with the block $h_{i + j - 1}$ at the place $(i, j)$. The block depends only on $i + j$. We let $H^\sigma_{r,s}$ be the matrix with the block $h_{i + j}$ at the place $(i, j)$; it is $H_{r,s}$ for the shifted sequence $h_2, h_3, \dots$. A system $(A, B, C)$ of dimension $n$ realizes the sequence if $h_k = C A^{k-1} B$ for all $k \ge 1$.

::: theorem thm:obsv-ho-kalman (Ho and Kalman) {lean="none: no Lean tie is planned"}
Let $h_1, h_2, \dots$ be real $p \times m$ matrices.

1. A system realizes the sequence if and only if the ranks of all $H_{r,s}$ have a common bound.
2. Let $\rho$ be the largest of these ranks (not the spectral radius $\rho(A)$ of @sec:obsv-external). Then $\rho$ is the least dimension of a system that realizes the sequence.
3. Let $K \ge 1$ with $\operatorname{rank} H_{K,K} = \rho \ge 1$. Write $H_{K,K} = PQ$ with a $Kp \times \rho$ matrix $P$ and a $\rho \times Km$ matrix $Q$, both of the rank $\rho$. Put $P^L = (P^{\mathsf T} P)^{-1} P^{\mathsf T}$ and $Q^R = Q^{\mathsf T} (Q Q^{\mathsf T})^{-1}$. Let $B$ be the first $m$ columns of $Q$, and let $C$ be the first $p$ rows of $P$. With
$$ A = P^L H^\sigma_{K,K} Q^R $$ {#eq:obsv-ho-kalman}
the system $(A, B, C)$ of dimension $\rho$ realizes the sequence.
:::

The proof has four steps.

1. A realization of dimension $n$ gives $H_{r,s} = \mathcal{O}_r \mathcal{C}_s$, so each rank is at most $n$.
2. If the ranks are bounded, one fixed column space $\mathcal{X}$ of dimension $\rho$ holds the columns of all $H_{K,s}$.
3. The shift that moves each block column of $H_{K,s}$ to the next one is a well defined linear map $\mathcal{A}$ on $\mathcal{X}$.
4. In a basis of $\mathcal{X}$ the map $\mathcal{A}$ becomes $A$, and the first block row of $\mathcal{A}^{k-1}$ applied to the first block column gives $h_k = C A^{k-1} B$.

::: proof
*Step 1.* Let $(A, B, C)$ of dimension $n$ realize the sequence. The block of $\mathcal{O}_r \mathcal{C}_s$ at the place $(i, j)$ is $C A^{i-1} A^{j-1} B = h_{i + j - 1}$, so $H_{r,s} = \mathcal{O}_r \mathcal{C}_s$. This product has an $n \times sm$ factor, so its rank is at most $n$. So the ranks have the bound $n$, and $\rho \le n$. This proves one direction of part 1, and that no realization has a dimension less than $\rho$.

*Step 2.* Let the ranks have a common bound, and let $\rho$ be their largest value. If $\rho = 0$, all $h_k$ are $0$, and the system of dimension $0$ realizes the sequence. Let $\rho \ge 1$. For $r \le r'$ and $s \le s'$ the matrix $H_{r,s}$ is the upper left corner of $H_{r',s'}$, so $\operatorname{rank} H_{r,s} \le \operatorname{rank} H_{r',s'}$. If $\rho$ is attained at $(r_0, s_0)$, then $K = \max(r_0, s_0)$ has $\operatorname{rank} H_{K,K} = \rho$. So a $K$ as in part 3 exists. Fix it. For $s \ge K$ the ranks of $H_{K,s}$ and $H_{K+1,s}$ are at least $\operatorname{rank} H_{K,K}$ and at most $\rho$, so both are $\rho$. The column space of $H_{K,s}$ contains that of $H_{K,K}$, and both have the dimension $\rho$, so they are equal. Call this space $\mathcal{X} \subseteq \mathbb{R}^{Kp}$.

Two facts follow for $s \ge K$. First, $\ker H_{K+1,s} \subseteq \ker H_{K,s}$, since the rows of $H_{K,s}$ are the first rows of $H_{K+1,s}$. Both kernels have the dimension $sm - \rho$, so they are equal. Second, the rows of $H^\sigma_{K,s}$ are the last $Kp$ rows of $H_{K+1,s}$. Hence
$$ H_{K,s} v = 0 \implies H^\sigma_{K,s} v = 0 \qquad (v \in \mathbb{R}^{sm}) . $$ {#eq:obsv-shift-kernel}

*Step 3.* Each $x \in \mathcal{X}$ is $x = H_{K,s} v$ for some $s \ge K$ and $v \in \mathbb{R}^{sm}$. Put $\mathcal{A} x = H^\sigma_{K,s} v$. This does not depend on the choice of $s$ and $v$. Indeed, if $H_{K,s} v = H_{K,s'} v'$ with $s \le s'$, extend $v$ by zeros to a vector $\tilde v \in \mathbb{R}^{s'm}$. Then $H_{K,s'} \tilde v = H_{K,s} v$ and $H^\sigma_{K,s'} \tilde v = H^\sigma_{K,s} v$. Now @eq:obsv-shift-kernel for $\tilde v - v'$ gives $H^\sigma_{K,s} v = H^\sigma_{K,s'} v'$. The map $\mathcal{A}$ is linear. It maps $\mathcal{X}$ into $\mathcal{X}$, since $H^\sigma_{K,s}$ is the matrix of the last $s$ block columns of $H_{K,s+1}$, so $H^\sigma_{K,s} v = H_{K,s+1} (0, v)$.

Let $c_j$ be the $j$-th block column of $H_{K,s}$ for any $s \ge j$, the $Kp \times m$ matrix with the blocks $h_j, h_{j+1}, \dots, h_{j + K - 1}$. We apply $\mathcal{A}$ to a matrix column by column. The $j$-th block column of $H^\sigma_{K,s}$ is $c_{j+1}$, so $\mathcal{A} c_j = c_{j+1}$, and by induction $c_k = \mathcal{A}^{k-1} c_1$.

*Step 4.* Let $H_{K,K} = PQ$ as in part 3. The column space $\mathcal{X}$ of $PQ$ lies in the column space of $P$, and both have the dimension $\rho$. So they are equal, and the $\rho$ columns of $P$ form a basis of $\mathcal{X}$. The matrices $P^{\mathsf T} P$ and $Q Q^{\mathsf T}$ are invertible, as in Step 3 of the proof of @thm:obsv-minimal, so $P^L P = I$ and $Q Q^R = I$. Then $P = H_{K,K} Q^R$, and $\mathcal{A} P = \mathcal{A} H_{K,K} Q^R = H^\sigma_{K,K} Q^R$. For $x = Py$ in $\operatorname{im} P$ we have $P P^L x = P P^L P y = x$. The columns of $\mathcal{A} P$ lie in $\mathcal{X} = \operatorname{im} P$, so
$$ \mathcal{A} P = P P^L \mathcal{A} P = P P^L H^\sigma_{K,K} Q^R = P A . $$
Also $c_1$ is the first block column of $PQ$, so $c_1 = PB$. Hence
$$ c_k = \mathcal{A}^{k-1} P B = P A^{k-1} B . $$
The first block of $c_k$ is $h_k$, and the first $p$ rows of $P$ form $C$. So $h_k = C A^{k-1} B$ for all $k \ge 1$. This proves part 3, the other direction of part 1, and with Step 1 also part 2.
:::

Let $(A, B, C)$ realize the sequence, let $D$ be any real $p \times m$ matrix, and put $G(s) = C (sI - A)^{-1} B + D$. By @prop:obsv-external a system has the rational matrix $G$ if and only if it realizes the sequence and has the same $D$. So $\rho$ is the dimension of the minimal realizations of $G$. By @thm:obsv-minimal all realizations of the sequence of dimension $\rho$ are controllable and observable, and any two of them differ by exactly one change of coordinates $T$.

::: example ex:obsv-fibonacci (The Fibonacci numbers)
Let $h_k = F_k$ with $F_1 = F_2 = 1$ and $F_{k+2} = F_{k+1} + F_k$. In each $H_{r,s}$ the row $i + 2$ is the sum of the rows $i + 1$ and $i$, so each rank is at most $2$. The matrix $H_{2,2}$ has the rows $(1, 1)$ and $(1, 2)$ and the determinant $1$, so $\rho = 2$ and $K = 2$. Take $P = H_{2,2}$ and $Q = I$. Then $P^L = H_{2,2}^{-1}$, $Q^R = I$, $B = e_1$ and $C = \begin{bmatrix} 1 & 1 \end{bmatrix}$. The matrix $H^\sigma_{2,2}$ has the rows $(1, 2)$ and $(2, 3)$, so
$$ A = \begin{bmatrix} 2 & -1 \\ -1 & 1 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 2 & 3 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix} . $$
Check: $CB = 1$, $CAB = 1$ and $CA^2 B = 2$. The familiar realization $\tilde A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$, $\tilde B = e_1$, $\tilde C = e_1^{\mathsf T}$ also gives $F_k$, because $\tilde A^k$ has the rows $(F_{k+1}, F_k)$ and $(F_k, F_{k-1})$. The proof of @thm:obsv-minimal gives $T = \tilde{\mathcal{O}}^{-1} \mathcal{O}$ with the rows $(1, 1)$ and $(0, 1)$, and indeed $T A T^{-1} = \tilde A$, $TB = e_1$ and $C T^{-1} = e_1^{\mathsf T}$.
:::

The theorem asks for $\operatorname{rank} H_{K,K} = \rho$, the largest rank. Finitely many data can never show that $\rho$ is reached, and a $K$ that is too small gives a wrong model.

::: example ex:obsv-hankel-short (A matrix that is too small)
Let $h_3 = 1$ and $h_k = 0$ for $k \ne 3$. The matrix $H_{2,2}$ has the rows $(0, 0)$ and $(0, 1)$, of the rank $1$. The factors $P = e_2$ and $Q = \begin{bmatrix} 0 & 1 \end{bmatrix}$ give $B = 0$ and $C = 0$, a model with $h_3 = 0$. But $H_{3,3}$ has the ones on its antidiagonal and the rank $3$, and no $H_{r,s}$ has a larger rank. With $K = 3$ and the factors $P = H_{3,3}$, $Q = I$ the construction gives the shift with $A e_1 = e_2$, $A e_2 = e_3$, $A e_3 = 0$, with $B = e_1$ and $C = e_3^{\mathsf T}$. This is a realization of $1/s^3$ of dimension $3$.
:::

Measured data carry noise, and then $H_{K,K}$ has full rank as a rule. A practical choice of $P$ and $Q$ uses the singular value decomposition $H_{K,K} = U \Sigma V^{\mathsf T}$ of @thm:svd. One keeps the $\rho$ largest singular values, where the list shows a wide gap, and puts $P = U_\rho \Sigma_\rho^{1/2}$ and $Q = \Sigma_\rho^{1/2} V_\rho^{\mathsf T}$, with the first $\rho$ columns of $U$ and $V$. For exact data of rank $\rho$ this is a factorization as in part 3. For data with noise we prove no bound on the error of the model. @fig:obsv-hankel shows the gap for data of a system of dimension $3$.

::: figure fig:obsv-hankel {fig=c24-obsv-hankel width=0.6}
The singular values of $H_{10,10}$ for the data $h_k = 2 (0.8)^{k-1} - (0.5)^{k-1} + 0.5 (-0.6)^{k-1}$, on a logarithmic scale. Hollow dots: exact data, with three singular values that are not $0$. Filled dots: the same data plus $10^{-3}$ times standard normal numbers from the generator `numpy.random.default_rng` with the seed $1$. The first three values hardly change, and the other seven stay near $10^{-3}$.
:::

::: check chk:obsv-hankel
1. Find $\rho$ and a realization for $h_k = 3 \cdot 2^{k-1}$.
2. Find $\rho$ and a realization for $h_1 = 1$ and $h_k = 0$ for $k \ge 2$.
3. Why can the rank of $H_{r,s}$ not fall when $r$ or $s$ grows?
:::
