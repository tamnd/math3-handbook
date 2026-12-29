---
title: A dual that never fails
---

Facial reduction needs the minimal face, and finding it takes up to $n$ steps, each of which solves a problem. For $\mathbb{S}^n_+$ the steps can be written as constraints of one semidefinite program. The reason is that $\mathbb{S}^n_+$ is nice: the dual of a face $\mathcal{F}$ is $\mathbb{S}^n_+ + \mathcal{F}^\perp$, and $\mathcal{F}^\perp$ has a description by a semidefinite constraint. In this section $K = \mathbb{S}^n_+$, $A X = (\langle A_1, X \rangle, \dots, \langle A_m, X \rangle)$ and $A^* y = \sum_i y_i A_i$, and we reduce the side (P).

::: lemma lem:cdfr-tangent (The orthogonal space of a face) {lean="none: Mathlib has Matrix.PosSemidef but no faces of the semidefinite cone"}
Let $U \succeq 0$ in $\mathbb{S}^n$, and let $\mathcal{F} = \mathbb{S}^n_+ \cap U^\perp$, the face $\mathcal{F}_L$ with $L = \ker U$. Then
$$ \mathcal{F}^\perp = \Big\{ W + W^{\mathsf T} : W \in \mathbb{R}^{n \times n} , \ \begin{bmatrix} U & W \\ W^{\mathsf T} & \beta I \end{bmatrix} \succeq 0 \text{ for some } \beta \in \mathbb{R} \Big\} . $$ {#eq:cdfr-tangent}
:::

::: proof
Let $Q$ have orthonormal columns that span $L$. By the proof of @prop:cdfr-psd-nice, $\mathcal{F}^\perp = \{ Y : Q^{\mathsf T} Y Q = 0 \}$. Let the block matrix be positive semidefinite, and let $v \in L$, $w \in \mathbb{R}^n$ and $t \in \mathbb{R}$. The vector $(v, t w)$ gives $2 t \, v^{\mathsf T} W w + t^2 \beta \lVert w \rVert^2 \ge 0$ for all $t$, so $v^{\mathsf T} W w = 0$. So $W^{\mathsf T} Q = 0$, and $Q^{\mathsf T} (W + W^{\mathsf T}) Q = 0$.

Conversely, let $Q^{\mathsf T} Y Q = 0$, and let $P$ have orthonormal columns that span $L^\perp = \operatorname{range} U$. If $P$ is empty, then $Y = 0$ and $W = 0$ works. Otherwise put $W = \frac12 P P^{\mathsf T} Y P P^{\mathsf T} + P P^{\mathsf T} Y Q Q^{\mathsf T}$. Since $P P^{\mathsf T} + Q Q^{\mathsf T} = I$ and $Q^{\mathsf T} Y Q = 0$, we get $W + W^{\mathsf T} = Y$. Also $W = P M$ for a matrix $M$, and $U = P \Lambda P^{\mathsf T}$ with $\Lambda \succ 0$. For $\beta > 0$, @eq:cprg-schur says that the block matrix is positive semidefinite if and only if $P (\Lambda - M M^{\mathsf T} / \beta) P^{\mathsf T} \succeq 0$. This holds for $\beta$ large.
:::

Now we write $n$ steps of facial reduction with these blocks. Let $S_0 = 0$ and $S_i = U_1 + \dots + U_i$. The dual of Ramana (D$_R$) maximizes $\langle b, y \rangle$ over $y \in \mathbb{R}^m$ and, for $i = 1, \dots, n + 1$, over $U_i \in \mathbb{S}^n$, $W_i \in \mathbb{R}^{n \times n}$, $\beta_i \in \mathbb{R}$ and, for $i \le n$, $w_i \in \mathbb{R}^m$, subject to
$$ \begin{aligned} & A^* w_i = U_i + W_i + W_i^{\mathsf T} , \quad \langle b, w_i \rangle = 0 \quad (i \le n) , \\ & C - A^* y = U_{n+1} + W_{n+1} + W_{n+1}^{\mathsf T} , \\ & U_i \succeq 0 , \quad \begin{bmatrix} S_{i-1} & W_i \\ W_i^{\mathsf T} & \beta_i I \end{bmatrix} \succeq 0 \quad (i \le n + 1) . \end{aligned} $$ {#eq:cdfr-ramana}
Let $d_R$ be its value. For $i = 1$ the block constraint forces $W_1 = 0$.

::: theorem thm:cdfr-ramana (Dual of Ramana) {lean="none: Mathlib has Matrix.PosSemidef but no semidefinite programs"}
Let $C, A_1, \dots, A_m \in \mathbb{S}^n$ and $b \in \mathbb{R}^m$.

1. If $X$ is feasible for (P) and the variables satisfy @eq:cdfr-ramana, then $\langle C, X \rangle \ge \langle b, y \rangle$. So $d_R \le p$.
2. If $p$ is finite, then $d_R = p$, and (D$_R$) has a solution.
3. (D$_R$) is a semidefinite program with $O(n^3 + n m)$ real variables, $n + 1$ constraints of size $n$ and $n + 1$ of size $2 n$. Its data are $C$, the $A_i$, $b$, zeros and identity matrices.
:::

::: proof
1. We show $S_i X = 0$ for $i = 0, \dots, n$ by induction. For $i = 0$ this is clear. Let $S_{i-1} X = 0$. Then $X$ lies in the face $\mathbb{S}^n_+ \cap S_{i-1}^\perp$, and @lem:cdfr-tangent gives $\langle W_i + W_i^{\mathsf T}, X \rangle = 0$. So $\langle U_i, X \rangle = \langle A^* w_i, X \rangle = \langle w_i, A X \rangle = \langle b, w_i \rangle = 0$. By part 3 of @prop:cdfr-slackness, $U_i X = 0$, so $S_i X = 0$. Since $S_n X = 0$, @lem:cdfr-tangent gives $\langle W_{n+1} + W_{n+1}^{\mathsf T}, X \rangle = 0$, and
$$ \langle C, X \rangle - \langle b, y \rangle = \langle C - A^* y, X \rangle = \langle U_{n+1}, X \rangle \ge 0 . $$
2. Run facial reduction for (P), with vectors $y_1, \dots, y_k$, $z_i = A^* y_i$ and faces $F_i$, where $k \le n$. We choose $U_i$, $W_i$, $\beta_i$ with $F_i = \mathbb{S}^n_+ \cap S_i^\perp$, by induction. For $i = 0$ this holds. Let $F_{i-1} = \mathbb{S}^n_+ \cap S_{i-1}^\perp$. By @prop:cdfr-psd-nice, $z_i \in F_{i-1}^* = \mathbb{S}^n_+ + F_{i-1}^\perp$, so $z_i = U_i + H_i$ with $U_i \succeq 0$ and $H_i \in F_{i-1}^\perp$. By @lem:cdfr-tangent, $H_i = W_i + W_i^{\mathsf T}$ with a block constraint for $S_{i-1}$ and some $\beta_i$. Put $w_i = y_i$. On $F_{i-1}$, $\langle z_i, X \rangle = \langle U_i, X \rangle$. So $F_i$ is the set of $X \succeq 0$ with $S_{i-1} X = 0$ and $U_i X = 0$, which is $\mathbb{S}^n_+ \cap S_i^\perp$, since $\ker (S_{i-1} + U_i) = \ker S_{i-1} \cap \ker U_i$ for positive semidefinite matrices. For $k < i \le n$ put $w_i = 0$, $U_i = 0$, $W_i = 0$ and $\beta_i = 0$. Then $F_{\min} = F_k = \mathbb{S}^n_+ \cap S_n^\perp$.

By @cor:cdfr-reduced-dual there is $y$ with $\langle b, y \rangle = p$ and $C - A^* y \in F_{\min}^* = \mathbb{S}^n_+ + F_{\min}^\perp$. Write $C - A^* y = U_{n+1} + H$ with $U_{n+1} \succeq 0$ and $H \in F_{\min}^\perp$. By @lem:cdfr-tangent, $H = W_{n+1} + W_{n+1}^{\mathsf T}$ with a block constraint for $S_n$. So all constraints hold, and the value is $p$. By part 1 this is a solution, and $d_R = p$.

3. Count: $y$ and the $w_i$ have $m (n + 1)$ entries, and each $i$ adds $U_i$, $W_i$ and $\beta_i$, at most $2 n^2 + 1$ entries.
:::

If $p = -\infty$, part 1 shows that (D$_R$) has no feasible point. If (P) has no feasible point, the theorem says nothing. In (D$_R$) only the side (P) is reduced. To reduce (D), apply the same construction to (D) written as a program of the form (P), as in the proof of @thm:cdfr-conic-duality.

::: corollary cor:cdfr-infeasibility-certificate (An exact certificate of infeasibility) {lean="none: Mathlib has no semidefinite programs"}
Let $A_1, \dots, A_m \in \mathbb{S}^n$ and $b \in \mathbb{R}^m$. There is a semidefinite system of size polynomial in $n$ and $m$ that has a solution if and only if the system $A X = b$, $X \succeq 0$ has none. Its data are built from $A_1, \dots, A_m$, $b$ and matrices with entries $0$, $1$ and $-1$.
:::

::: proof
Consider
$$ p_H = \inf \{ -t : A X - t b = 0 , \ \operatorname{tr} X + t + s = 1 , \ X \succeq 0 , \ t \ge 0 , \ s \ge 0 \} . $$
The point $X = 0$, $t = 0$, $s = 1$ is feasible, and $t \le 1$, so $-1 \le p_H \le 0$. If $X_0$ solves the system, then $(X_0, 1, 0) / (\operatorname{tr} X_0 + 1)$ is feasible with $t > 0$. If a feasible point has $t > 0$, then $X / t$ solves the system. So the system has no solution if and only if $p_H = 0$. Write the variables as the block diagonal matrix $\operatorname{diag}(X, t, s) \in \mathbb{S}^{n+2}_+$, with linear constraints that the other entries are $0$. By @thm:cdfr-ramana for this program, $p_H$ is the value of its dual (D$_R$), and it is attained. So $p_H = 0$ if and only if the constraints @eq:cdfr-ramana of this dual, together with $\langle b', y \rangle \ge 0$ for its objective, have a solution. Here $b'$ is the right-hand side of the program for $p_H$.
:::

For rational data the certificate system has rational data. So the question "is there no solution?" has a certificate of the same type as the question "is there a solution?". Ramana's dual can be built in polynomial time. Tarasov and Vyalyi note that therefore the complement of the semidefinite feasibility problem reduces to the problem itself, so the problem is not NP-complete unless NP = coNP [@tarasovvyalyi2008, Introduction]. The form @eq:cdfr-ramana is the extended dual of Pataki [@pataki2013, Corollary 1], written for (P) in standard form. Pataki states it for a program in inequality form, and he shows that fewer blocks can be enough. Ramana's original dual [@ramana1997] is somewhat different, and Pataki derives it from this form [@pataki2013, Section 5].

::: check chk:cdfr-ramana
1. Why does the constraint for $i = 1$ force $W_1 = 0$?
2. For the opening, give the variables of (D$_R$) for a solution with $\langle b, y \rangle = 1$, using @ex:cdfr-opening-reduced.
3. In part 3 of @thm:cdfr-ramana, why do the identity blocks $\beta_i I$ not make the size depend on the numbers in $C$?
:::
